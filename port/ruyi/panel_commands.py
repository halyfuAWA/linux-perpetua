#!/usr/bin/env python3
"""Validate Qualcomm downstream DSI command records without hardware access."""
import json
from pathlib import Path
import sys
from inspect_fdt import parse_fdt


def decode_commands(data):
    records = []
    offset = 0
    while offset < len(data):
        if len(data) - offset < 7:
            raise ValueError(f"Truncated command header at {offset}")
        dtype, last, vc, ack, wait = data[offset:offset + 5]
        length = int.from_bytes(data[offset + 5:offset + 7], "big")
        end = offset + 7 + length
        if end > len(data):
            raise ValueError(f"Truncated payload at {offset}")
        records.append({"type": dtype, "last": last, "channel": vc,
                        "ack": ack, "wait_ms": wait,
                        "payload": data[offset + 7:end].hex()})
        offset = end
    return records


def main():
    nodes = parse_fdt(Path(sys.argv[1]).read_bytes())
    result = []
    for path, properties in nodes.items():
        if "mdss_dsi_n8_" not in path:
            continue
        for key, data in properties.items():
            if key not in ("qcom,mdss-dsi-on-command", "qcom,mdss-dsi-off-command",
                           "qcom,mdss-dsi-timing-switch-command", "qcom,mdss-dsi-nolp-command"):
                continue
            records = decode_commands(data)
            result.append({"node": path, "property": key, "bytes": len(data),
                           "records": records})
    if not result:
        raise ValueError("No N8 panel command streams found")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
