#!/usr/bin/env python3
"""Download a pinned official OpenWrt initramfs without modifying it."""
import hashlib
import json
from pathlib import Path
import sys
import urllib.request

VERSION = "24.10.4"
NAME = f"openwrt-{VERSION}-armsr-armv8-rootfs.cpio.gz"
SHA256 = "4463883ca8a62772e1a7c4e6400cf6f263628efdbaebabfb3fc7de7b6b36fd44"
URL = f"https://downloads.openwrt.org/releases/{VERSION}/targets/armsr/armv8/{NAME}"

def main():
    output = Path(sys.argv[1])
    output.mkdir(parents=True, exist_ok=True)
    destination = output / NAME
    temporary = destination.with_suffix(".partial")
    try:
        with urllib.request.urlopen(URL, timeout=120) as response, temporary.open("wb") as stream:
            while chunk := response.read(1024 * 1024):
                stream.write(chunk)
        actual = hashlib.sha256(temporary.read_bytes()).hexdigest()
        if actual != SHA256:
            raise RuntimeError(f"SHA256 mismatch {actual}")
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)
    manifest = {"device": "ruyi", "soc": "sm8650", "stage": "userspace-preparation", "flashable": False,
                "openwrt_version": VERSION, "url": URL, "sha256": actual,
                "note": "Kernel, device tree, firmware and boot integration are not included."}
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))

if __name__ == "__main__":
    main()
