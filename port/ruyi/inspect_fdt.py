#!/usr/bin/env python3
"""Summarize selected hardware properties without exposing boot arguments."""
import json
from pathlib import Path
import struct
import sys


def parse_fdt(data):
    header = struct.unpack_from(">10I", data)
    magic, size, off_struct, off_strings = header[:4]
    if magic != 0xD00DFEED or size > len(data):
        raise ValueError("Invalid or truncated FDT")
    strings = data[off_strings:off_strings + header[8]]
    cursor = off_struct
    end = off_struct + header[9]
    stack = []
    nodes = {}
    while cursor < end:
        token = struct.unpack_from(">I", data, cursor)[0]
        cursor += 4
        if token == 1:
            stop = data.index(b"\0", cursor, end)
            stack.append(data[cursor:stop].decode())
            cursor = (stop + 4) & ~3
            nodes["/" + "/".join(stack[1:])] = {}
        elif token == 2:
            stack.pop()
        elif token == 3:
            length, nameoff = struct.unpack_from(">II", data, cursor)
            cursor += 8
            name = strings[nameoff:strings.index(b"\0", nameoff)].decode()
            nodes["/" + "/".join(stack[1:])][name] = data[cursor:cursor + length]
            cursor = (cursor + length + 3) & ~3
        elif token == 4:
            pass
        elif token == 9:
            return nodes
        else:
            raise ValueError(f"Unknown FDT token {token}")
    raise ValueError("Missing FDT end token")


def render(value):
    if not value:
        return True
    if value.endswith(b"\0") and all(b == 0 or 32 <= b < 127 for b in value):
        return value.rstrip(b"\0").decode().split("\0")
    if len(value) % 4 == 0:
        return [hex(x[0]) for x in struct.iter_unpack(">I", value)]
    return value.hex()


def main():
    nodes = parse_fdt(Path(sys.argv[1]).read_bytes())
    wanted = ("panel", "dsi", "usb", "repeater", "reserved-memory", "regulator", "touch", "synaptics", "goodix", "wifi", "wlan")
    phandles = {props["phandle"]: path for path, props in nodes.items()
                if "phandle" in props}
    result = {}
    for path, props in nodes.items():
        compatible = props.get("compatible", b"").decode(errors="replace")
        if path == "/" or any(term in (path + compatible).lower() for term in wanted):
            result[path] = {k: render(v) for k, v in props.items()
                            if k in ("compatible", "model", "status", "reg", "regulator-name", "regulator-min-microvolt", "regulator-max-microvolt", "maximum-speed", "dr_mode", "memory-region", "qcom,mdss-dsi-panel-name", "qcom,mdss-dsi-panel-width", "qcom,mdss-dsi-panel-height", "qcom,mdss-dsi-panel-framerate")}
            supplies = {name: phandles.get(value) for name, value in props.items()
                        if name.endswith("-supply")}
            if supplies:
                result[path]["supplies"] = supplies
    print(json.dumps({"node_count": len(nodes), "selected": result}, indent=2))


if __name__ == "__main__":
    main()
