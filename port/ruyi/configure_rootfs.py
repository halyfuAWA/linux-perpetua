#!/usr/bin/env python3
"""Add the Ruyi USB Ethernet management configuration to an OpenWrt rootfs."""
import argparse
import gzip
import hashlib
import json
from pathlib import Path
import stat

VERSION = "24.10.4"
NAME = f"openwrt-{VERSION}-armsr-armv8-rootfs.cpio.gz"
SHA256 = "4463883ca8a62772e1a7c4e6400cf6f263628efdbaebabfb3fc7de7b6b36fd44"
URL = f"https://downloads.openwrt.org/releases/{VERSION}/targets/armsr/armv8/{NAME}"
NETWORK = """config interface 'loopback'
\toption device 'lo'
\toption proto 'static'
\toption ipaddr '127.0.0.1'
\toption netmask '255.0.0.0'

config interface 'usb'
\toption device 'usb0'
\toption proto 'static'
\toption ipaddr '192.168.7.1'
\toption netmask '255.255.255.0'
"""
FIREWALL = """config zone
\toption name 'usb'
\tlist network 'usb'
\toption input 'ACCEPT'
\toption output 'ACCEPT'
\toption forward 'REJECT'
"""
# Empty dnsmasq options suppress the default route and resolver on this link.
DHCP = """config dhcp 'usb'
	option interface 'usb'
	option start '100'
	option limit '32'
	option leasetime '12h'
	list dhcp_option 'option:router'
	list dhcp_option 'option:dns-server'
"""
GADGET_INIT = """#!/bin/sh /etc/rc.common

START=19
STOP=81

UDCS=/sys/class/udc
CONFIGFS=/sys/kernel/config
GADGET=$CONFIGFS/usb_gadget/ruyi

start() (
	# rcS and gadget hotplug can both run while DWC3 is probing.
	exec 9>/tmp/ruyi-usb-gadget.lock || exit 1
	flock -x 9 || exit 1
	set -- "$UDCS"/*
	[ -e "$1" ] || exit 0
	udc=$1

	grep -q " $CONFIGFS configfs " /proc/mounts ||
		mount -t configfs none "$CONFIGFS" || exit 1
	if [ -f "$GADGET/UDC" ]; then
		bound=$(cat "$GADGET/UDC") || exit 1
		[ -z "$bound" ] || exit 0
	fi

	mkdir -p "$GADGET/strings/0x409" "$GADGET/configs/c.1/strings/0x409" || exit 1
	printf '%s' '0x1d6b' > "$GADGET/idVendor" || exit 1
	printf '%s' '0x0104' > "$GADGET/idProduct" || exit 1
	printf '%s' 'Ruyi' > "$GADGET/strings/0x409/manufacturer" || exit 1
	printf '%s' 'MIX Flip Linux' > "$GADGET/strings/0x409/product" || exit 1
	printf '%s' 'Ruyi USB Ethernet' > "$GADGET/configs/c.1/strings/0x409/configuration" || exit 1
	mkdir -p "$GADGET/functions/ecm.usb0" || exit 1
	link=$GADGET/configs/c.1/ecm.usb0
	if [ ! -L "$link" ]; then
		ln -s "$GADGET/functions/ecm.usb0" "$link" || exit 1
	fi
	# The add event can arrive just before the device is ready to probe.
	for attempt in 1 2 3; do
		[ -e "$udc" ] || exit 0
		if printf '%s' "${udc##*/}" > "$GADGET/UDC"; then
			exit 0
		fi
		[ "$attempt" = 3 ] || sleep 1
	done
	exit 1
)
"""

# The class device in /sys/class/udc appears before the bindable gadget bus
# device. OpenWrt procd routes the latter's add event to hotplug.d/gadget.
GADGET_HOTPLUG = """[ "$ACTION" = add ] || return 0
/etc/init.d/ruyi-usb-gadget start
"""


def configure_entries(entries):
    if "init" not in entries:
        raise ValueError("OpenWrt archive does not contain /init")
    regular = stat.S_IFREG | 0o644
    entries["etc/config/network"] = (regular, 0, 0, 1, 0, 0, 0, 0, 0, NETWORK.encode())
    entries["etc/config/firewall"] = (regular, 0, 0, 1, 0, 0, 0, 0, 0, entries["etc/config/firewall"][9] + b"\n" + FIREWALL.encode())
    entries["etc/config/dhcp"] = (regular, 0, 0, 1, 0, 0, 0, 0, 0, entries["etc/config/dhcp"][9] + b"\n" + DHCP.encode())
    executable = stat.S_IFREG | 0o755
    entries["etc/init.d/ruyi-usb-gadget"] = (executable, 0, 0, 1, 0, 0, 0, 0, 0, GADGET_INIT.encode())
    directory = stat.S_IFDIR | 0o755
    entries.setdefault("etc/hotplug.d/gadget", (directory, 0, 0, 2, 0, 0, 0, 0, 0, b""))
    entries["etc/hotplug.d/gadget/20-ruyi-usb"] = (regular, 0, 0, 1, 0, 0, 0, 0, 0, GADGET_HOTPLUG.encode())
    symlink = stat.S_IFLNK | 0o777
    entries["etc/rc.d/S19ruyi-usb-gadget"] = (symlink, 0, 0, 1, 0, 0, 0, 0, 0, b"../init.d/ruyi-usb-gadget")

def parse_newc(data):
    entries = {}
    offset = 0
    while offset < len(data):
        header = data[offset:offset + 110]
        if len(header) != 110 or header[:6] not in (b"070701", b"070702"):
            raise ValueError(f"Invalid newc header at byte {offset}")
        fields = [int(header[index:index + 8], 16) for index in range(6, 110, 8)]
        inode, mode, uid, gid, nlink, mtime, size, devmajor, devminor, rdevmajor, rdevminor, namesize, check = fields
        name_start = offset + 110
        name = data[name_start:name_start + namesize - 1].decode()
        payload_start = (name_start + namesize + 3) & ~3
        payload = data[payload_start:payload_start + size]
        if name == "TRAILER!!!":
            return entries
        entries[name] = (mode, uid, gid, nlink, mtime, devmajor, devminor, rdevmajor, rdevminor, payload)
        offset = (payload_start + size + 3) & ~3
    raise ValueError("newc archive has no trailer")

def encode_newc(entries):
    output = bytearray()
    for index, (name, values) in enumerate(sorted(entries.items())):
        mode, uid, gid, nlink, mtime, devmajor, devminor, rdevmajor, rdevminor, payload = values
        encoded_name = name.encode() + b"\0"
        fields = (index + 1, mode, uid, gid, nlink, mtime, len(payload), devmajor, devminor,
                  rdevmajor, rdevminor, len(encoded_name), 0)
        output.extend(b"070701" + b"".join(f"{value:08x}".encode() for value in fields))
        output.extend(encoded_name)
        output.extend(b"\0" * (-len(output) % 4))
        output.extend(payload)
        output.extend(b"\0" * (-len(output) % 4))
    name = b"TRAILER!!!\0"
    fields = (0,) * 11 + (len(name), 0)
    output.extend(b"070701" + b"".join(f"{value:08x}".encode() for value in fields))
    output.extend(name)
    output.extend(b"\0" * (-len(output) % 4))
    return bytes(output)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("archive", type=Path, help="verified gzip-compressed OpenWrt newc archive")
    parser.add_argument("output", type=Path, help="configured, uncompressed initramfs archive")
    args = parser.parse_args()
    compressed = args.archive.read_bytes()
    if hashlib.sha256(compressed).hexdigest() != SHA256:
        raise ValueError("OpenWrt archive SHA256 does not match the pinned release")
    entries = parse_newc(gzip.decompress(compressed))
    configure_entries(entries)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_bytes(encode_newc(entries))
    result = {"source_sha256": SHA256, "entries": len(entries), "network_address": "192.168.7.1/24",
              "gadget_function": "ECM", "output_sha256": hashlib.sha256(args.output.read_bytes()).hexdigest()}
    print(json.dumps(result, indent=2))

if __name__ == "__main__":
    main()
