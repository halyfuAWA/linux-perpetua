import struct
import unittest

from inspect_fdt import parse_fdt
from panel_commands import decode_commands


def make_fdt(name, key, value):
    strings = key.encode() + b"\0"
    name_bytes = name.encode() + b"\0"
    struct_block = struct.pack(">I", 1) + name_bytes
    struct_block += b"\0" * ((-len(struct_block)) % 4)
    struct_block += struct.pack(">III", 3, len(value), 0) + value
    struct_block += b"\0" * ((-len(struct_block)) % 4)
    struct_block += struct.pack(">II", 2, 9)
    reserve = b"\0" * 16
    off_struct = 40 + len(reserve)
    off_strings = off_struct + len(struct_block)
    total = off_strings + len(strings)
    header = struct.pack(">10I", 0xD00DFEED, total, off_struct, off_strings,
                         40, 17, 16, 0, len(strings), len(struct_block))
    return header + reserve + struct_block + strings


class FdtToolTests(unittest.TestCase):
    def test_parse_fdt_string_property(self):
        nodes = parse_fdt(make_fdt("", "model", b"test board\0"))
        self.assertEqual(nodes["/"]["model"], b"test board\0")

    def test_decode_command_record(self):
        record = bytes([0x39, 0, 0, 0x40, 5, 0, 2, 0x11, 0x29])
        self.assertEqual(decode_commands(record), [{
            "type": 0x39, "last": 0, "channel": 0, "ack": 0x40,
            "wait_ms": 5, "payload": "1129"}])

    def test_reject_truncated_command(self):
        with self.assertRaises(ValueError):
            decode_commands(bytes([0x39, 0, 0, 0, 0, 0, 4, 0x11]))


if __name__ == "__main__":
    unittest.main()
