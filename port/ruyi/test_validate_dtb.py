import copy
import struct
import unittest

from validate_dtb import validate_usb


USB = "/soc@0/usb@a600000"
HSPHY = "/soc@0/phy@88e3000"
SSPHY = "/soc@0/phy@88e8000"
REPEATER = "/soc@0/spmi@c400000/pmic@7/phy@fd00"
REGULATORS = "/soc@0/rsc@17a00000"


def usb_nodes():
    """Synthetic mainline USB graph with no phone-derived data."""
    nodes = {
        USB: {
            "status": b"okay\0",
            "maximum-speed": b"high-speed\0",
            "phy-names": b"usb2-phy\0",
            "phys": struct.pack(">I", 1),
            "dr_mode": b"otg\0",
            "usb-role-switch": b"",
            "qcom,select-utmi-as-pipe-clk": b"",
        },
        HSPHY: {
            "status": b"okay\0",
            "phandle": struct.pack(">I", 1),
            "phys": struct.pack(">I", 2),
            "vdd-supply": struct.pack(">I", 3),
            "vdda12-supply": struct.pack(">I", 4),
        },
        SSPHY: {"status": b"disabled\0"},
        REPEATER: {
            "phandle": struct.pack(">I", 2),
            "vdd18-supply": struct.pack(">I", 5),
            "vdd3-supply": struct.pack(">I", 6),
            "qcom,tune-usb2-amplitude": b"\x0f",
            "qcom,tune-res-fsdif": b"\x04",
            "qcom,tune-usb2-disc-thres": b"\x07",
            "qcom,tune-usb2-preem": b"\x07",
            "qcom,squelch-detector-bp": struct.pack(">i", -4000),
        },
    }
    for name, phandle, minimum, maximum in (
            ("regulators-5/ldo1", 3, 880000, 912000),
            ("regulators-5/ldo3", 4, 1200000, 1200000),
            ("regulators-0/ldo15", 5, 1800000, 1800000),
            ("regulators-0/ldo5", 6, 3104000, 3104000)):
        nodes[REGULATORS + "/" + name] = {
            "phandle": struct.pack(">I", phandle),
            "regulator-min-microvolt": struct.pack(">I", minimum),
            "regulator-max-microvolt": struct.pack(">I", maximum),
        }
    return nodes


class UsbDtbTests(unittest.TestCase):
    def test_high_speed_wiring(self):
        self.assertEqual(validate_usb(usb_nodes()), [])

    def test_reject_inherited_superspeed_phy(self):
        nodes = usb_nodes()
        nodes[USB]["phys"] += struct.pack(">II", 7, 0)
        self.assertTrue(validate_usb(nodes))

    def test_reject_tuning_encoded_as_u32(self):
        nodes = usb_nodes()
        nodes[REPEATER]["qcom,tune-usb2-amplitude"] = struct.pack(">I", 15)
        self.assertTrue(validate_usb(nodes))

    def test_reject_wrong_supply(self):
        nodes = usb_nodes()
        nodes[REPEATER]["vdd3-supply"] = nodes[REPEATER]["vdd18-supply"]
        self.assertTrue(validate_usb(nodes))

    def test_reject_missing_dependency(self):
        nodes = usb_nodes()
        del nodes[REPEATER]
        self.assertTrue(validate_usb(nodes))

    def test_reject_superspeed_graph(self):
        baseline = usb_nodes()
        for path in (USB + "/ports/port@1", SSPHY + "/ports/port@1",
                     "/pmic-glink/connector@0/ports/port@1"):
            with self.subTest(path=path):
                nodes = copy.deepcopy(baseline)
                nodes[path] = {}
                self.assertTrue(validate_usb(nodes))

    def test_reject_inherited_orientation_gpio(self):
        for path in ("/pmic-glink", "/pmic-glink/connector@0"):
            with self.subTest(path=path):
                nodes = usb_nodes()
                nodes[path] = {
                    "orientation-gpios": struct.pack(">3I", 9, 29, 0),
                }
                self.assertIn(
                    f"Unverified UCSI orientation GPIO at {path}",
                    validate_usb(nodes),
                )

    def test_reject_mtp_tuning_and_voltage(self):
        for path, prop, value in (
                (REPEATER, "qcom,tune-usb2-preem", b"\x05"),
                (REGULATORS + "/regulators-0/ldo5",
                 "regulator-min-microvolt", struct.pack(">I", 3000000))):
            with self.subTest(prop=prop):
                nodes = usb_nodes()
                nodes[path][prop] = value
                self.assertTrue(validate_usb(nodes))


if __name__ == "__main__":
    unittest.main()
