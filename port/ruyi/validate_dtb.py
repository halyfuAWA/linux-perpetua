#!/usr/bin/env python3
"""Check Ruyi board overrides in a compiled mainline DTB."""
import struct
import sys
from pathlib import Path

from inspect_fdt import parse_fdt


def validate(nodes):
    errors = []
    expected = {
        ("/", "compatible"): b"xiaomi,ruyi\0qcom,sm8650\0",
        ("/reserved-memory/adspslpi@9df00000", "reg"):
            struct.pack(">4I", 0, 0x9df00000, 0, 0x4800000),
    }
    disabled = [
        "/soc@0/pcie@1c08000",
        "/soc@0/phy@1c0e000",
        "/soc@0/mmc@8804000",
        "/sound",
        "/soc@0/soundwire@6b10000",
        "/soc@0/display-subsystem@ae00000/dsi@ae94000",
        "/soc@0/display-subsystem@ae00000/dsi@ae94000/panel@0",
        "/soc@0/display-subsystem@ae00000/phy@ae95000",
    ]
    for path in disabled:
        expected[(path, "status")] = b"disabled\0"
    for (path, prop), value in expected.items():
        actual = nodes.get(path, {}).get(prop)
        if actual != value:
            errors.append(f"{path} {prop}: expected {value!r}, got {actual!r}")
    rails = [props for props in nodes.values()
             if props.get("regulator-name") == b"vreg_l14b_3p3\0"]
    if len(rails) != 1:
        errors.append("Expected exactly one vreg_l14b_3p3 regulator")
    else:
        for prop in ("regulator-min-microvolt", "regulator-max-microvolt"):
            if rails[0].get(prop) != struct.pack(">I", 3300000):
                errors.append(f"L14B {prop} must be 3300000")
    return errors


def main():
    nodes = parse_fdt(Path(sys.argv[1]).read_bytes())
    errors = validate(nodes)
    if errors:
        raise SystemExit("\n".join(errors))
    print("Ruyi compiled DTB board overrides verified")


if __name__ == "__main__":
    main()
