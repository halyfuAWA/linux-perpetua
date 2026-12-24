# SPDX-License-Identifier: GPL-2.0-only
import shlex
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

from configure_rootfs import GADGET_HOTPLUG, GADGET_INIT, configure_entries, encode_newc, parse_newc


class RootfsTests(unittest.TestCase):
    def test_hotplug_and_boot_entry_archive_round_trip(self):
        def file(mode, payload):
            return (stat.S_IFREG | mode, 0, 0, 1, 0, 0, 0, 0, 0, payload)

        original_init = file(0o755, b"#!/bin/sh\nexec switch_root /new_root /sbin/init\n")
        entries = {"init": original_init, "etc/config/dhcp": file(0o600, b"config dnsmasq\n"),
                   "etc/config/firewall": file(0o600, b"config defaults\n\toption input REJECT\n"),
                   "usr/bin/flock": (stat.S_IFLNK | 0o777, 0, 0, 1, 0, 0, 0, 0, 0, b"../../bin/busybox"),
                   "usr/lib/opkg/info/busybox.list": file(0o644, b"/usr/bin/flock\n")}
        configure_entries(entries)
        entries = parse_newc(encode_newc(entries))
        self.assertEqual(entries["init"], original_init)
        self.assertEqual(entries["etc/rc.d/S19ruyi-usb-gadget"][9], b"../init.d/ruyi-usb-gadget")
        self.assertEqual(entries["usr/bin/flock"][9], b"../../bin/busybox")
        self.assertIn(b"/usr/bin/flock\n", entries["usr/lib/opkg/info/busybox.list"][9])
        self.assertTrue(stat.S_ISLNK(entries["usr/bin/flock"][0]))
        self.assertTrue(stat.S_ISLNK(entries["etc/rc.d/S19ruyi-usb-gadget"][0]))
        self.assertTrue(stat.S_ISDIR(entries["etc/hotplug.d/gadget"][0]))
        self.assertEqual(entries["etc/hotplug.d/gadget/20-ruyi-usb"][9], GADGET_HOTPLUG.encode())
        self.assertIn(b"config interface 'loopback'", entries["etc/config/network"][9])
        self.assertIn(b"option device 'lo'", entries["etc/config/network"][9])
        self.assertIn(b"option ipaddr '127.0.0.1'", entries["etc/config/network"][9])
        self.assertIn(b"config interface 'usb'", entries["etc/config/network"][9])
        self.assertIn(b"option device 'usb0'", entries["etc/config/network"][9])
        self.assertIn(b"config dhcp 'usb'", entries["etc/config/dhcp"][9])
        firewall = entries["etc/config/firewall"][9]
        self.assertIn(b"config zone\n\toption name 'usb'\n\tlist network 'usb'", firewall)
        self.assertIn(b"option input 'ACCEPT'", firewall)
        self.assertIn(b"option forward 'REJECT'", firewall)

    def test_usb_dhcp_does_not_advertise_gateway_or_dns(self):
        regular = stat.S_IFREG | 0o644
        original = b"config dhcp 'lan'\n\toption interface 'lan'\n"
        entries = {"init": (regular | 0o100, 0, 0, 1, 0, 0, 0, 0, 0, b""),
                   "etc/config/firewall": (regular, 0, 0, 1, 0, 0, 0, 0, 0, b""),
                   "etc/config/dhcp": (regular, 0, 0, 1, 0, 0, 0, 0, 0, original)}
        configure_entries(entries)
        preserved, usb = parse_newc(encode_newc(entries))["etc/config/dhcp"][9].split(b"config dhcp 'usb'\n")
        self.assertEqual(preserved, original + b"\n")
        self.assertIn(b"\toption interface 'usb'", usb)
        self.assertIn(b"\tlist dhcp_option 'option:router'", usb.splitlines())
        self.assertIn(b"\tlist dhcp_option 'option:dns-server'", usb.splitlines())

    def test_late_gadget_event_binds_once(self):
        # Exercise the generated shell paths on a temporary filesystem.
        with tempfile.TemporaryDirectory() as workdir:
            root = Path(workdir)
            udcs = root / "udc"
            configfs = root / "config"
            udcs.mkdir()
            gadget = configfs / "usb_gadget" / "ruyi"
            init = root / "gadget-init"
            init.write_text(
                GADGET_INIT.replace("UDCS=/sys/class/udc", f"UDCS={shlex.quote(str(udcs))}")
                .replace("CONFIGFS=/sys/kernel/config", f"CONFIGFS={shlex.quote(str(configfs))}")
                .replace("/tmp/ruyi-usb-gadget.lock", shlex.quote(str(root / "lock")))
                + '\ngrep() { return 0; }\nstart\n'
            )
            hotplug = GADGET_HOTPLUG.replace(
                "/etc/init.d/ruyi-usb-gadget start", f"sh {shlex.quote(str(init))}"
            )
            hook = root / "hook"
            hook.write_text(hotplug)

            subprocess.run(["sh", str(init)], check=True)
            self.assertFalse(gadget.exists())
            (udcs / "a600000.usb").mkdir()
            subprocess.run(["sh", "-c", 'ACTION=change . "$1"', "sh", str(hook)], check=True)
            self.assertFalse(gadget.exists())
            for _ in range(2):
                subprocess.run(["sh", "-c", 'ACTION=add . "$1"', "sh", str(hook)], check=True)
            self.assertEqual((gadget / "UDC").read_text(), "a600000.usb")
            self.assertEqual((gadget / "configs/c.1/ecm.usb0").resolve(), gadget / "functions/ecm.usb0")


if __name__ == "__main__":
    unittest.main()
