#!/usr/bin/env python3
"""Check Ruyi board overrides in a compiled mainline DTB."""
import struct
import sys
from pathlib import Path

from inspect_fdt import parse_fdt


def validate_usb(nodes):
    errors = []
    usb = "/soc@0/usb@a600000"
    hsphy = "/soc@0/phy@88e3000"
    ssphy = "/soc@0/phy@88e8000"
    repeater = "/soc@0/spmi@c400000/pmic@7/phy@fd00"
    regulators = "/soc@0/rsc@17a00000"
    expected = {
        (usb, "status"): b"okay\0",
        (usb, "maximum-speed"): b"high-speed\0",
        (usb, "phy-names"): b"usb2-phy\0",
        (usb, "dr_mode"): b"otg\0",
        (usb, "usb-role-switch"): b"",
        (usb, "qcom,select-utmi-as-pipe-clk"): b"",
        (hsphy, "status"): b"okay\0",
        (ssphy, "status"): b"disabled\0",
        (repeater, "qcom,tune-usb2-amplitude"): b"\x0f",
        (repeater, "qcom,tune-res-fsdif"): b"\x04",
        (repeater, "qcom,tune-usb2-disc-thres"): b"\x07",
        (repeater, "qcom,tune-usb2-preem"): b"\x07",
        (repeater, "qcom,squelch-detector-bp"): struct.pack(">i", -4000),
    }
    references = {
        (usb, "phys"): hsphy,
        (hsphy, "phys"): repeater,
        (hsphy, "vdd-supply"): regulators + "/regulators-5/ldo1",
        (hsphy, "vdda12-supply"): regulators + "/regulators-5/ldo3",
        (repeater, "vdd18-supply"): regulators + "/regulators-0/ldo15",
        (repeater, "vdd3-supply"): regulators + "/regulators-0/ldo5",
    }
    for key, target in references.items():
        phandle = nodes.get(target, {}).get("phandle")
        if phandle is None:
            errors.append(f"Missing USB dependency {target}")
        else:
            expected[key] = phandle
    for target, voltage in (
            (regulators + "/regulators-0/ldo5", 3104000),
            (regulators + "/regulators-0/ldo15", 1800000),
            (regulators + "/regulators-5/ldo3", 1200000)):
        for prop in ("regulator-min-microvolt", "regulator-max-microvolt"):
            expected[(target, prop)] = struct.pack(">I", voltage)
    for (path, prop), value in expected.items():
        if nodes.get(path, {}).get(prop) != value:
            errors.append(f"{path} {prop} differs from Ruyi USB wiring")
    for path in (usb + "/ports/port@1", ssphy + "/ports/port@1",
                 "/pmic-glink/connector@0/ports/port@1"):
        if path in nodes:
            errors.append(f"Unexpected SuperSpeed graph port {path}")
    if "remote-endpoint" in nodes.get(ssphy + "/ports/port@0/endpoint", {}):
        errors.append("Disabled QMP PHY still links to the USB connector")
    for path, props in nodes.items():
        if (path == "/pmic-glink" or path.startswith("/pmic-glink/")) and (
                "orientation-gpios" in props):
            errors.append(f"Unverified UCSI orientation GPIO at {path}")
    return errors


def validate(nodes):
    errors = validate_usb(nodes)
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
