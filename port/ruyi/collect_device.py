#!/usr/bin/env python3
"""Collect read-only Android diagnostics. Never writes phone partitions."""
import argparse
import json
from pathlib import Path
import subprocess

parser = argparse.ArgumentParser()
parser.add_argument("--adb", default="adb")
parser.add_argument("--output", required=True)
args = parser.parse_args()
out = Path(args.output)
out.mkdir(parents=True, exist_ok=True)

def run(command):
    return subprocess.run([args.adb, "shell", command], capture_output=True, timeout=60)

identity = run("getprop ro.product.device")
if identity.returncode or identity.stdout.decode().strip() != "ruyi":
    raise SystemExit("Expected one connected ruyi device. No collection performed.")
commands = {
    "identity.txt": "getprop ro.product.device; getprop ro.product.model; getprop ro.build.fingerprint; uname -a",
    "cmdline.txt": "cat /proc/cmdline",
    "bootconfig.txt": "cat /proc/bootconfig",
    "partitions.txt": "ls -l /dev/block/by-name",
    "modules.txt": "cat /proc/modules",
    "power.txt": "dumpsys battery",
    "fdt.dtb": "su -c 'cat /sys/firmware/fdt'",
    "config.gz": "su -c 'cat /proc/config.gz'",
    "iomem.txt": "su -c 'cat /proc/iomem'",
}
results = {}
for filename, command in commands.items():
    result = run(command)
    (out / filename).write_bytes(result.stdout)
    results[filename] = {"exit_code": result.returncode, "stderr": result.stderr.decode(errors="replace")}
(out / "collection.json").write_text(json.dumps(results, indent=2) + "\n")
print("Collection finished. Review collection.json for access failures and redact identifiers before sharing.")
