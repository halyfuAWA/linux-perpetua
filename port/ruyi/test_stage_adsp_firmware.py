# SPDX-License-Identifier: GPL-2.0-only
import struct
import tempfile
import unittest
from pathlib import Path

from stage_adsp_firmware import count_loadable_segments, stage, stage_pair

ELF32 = struct.Struct("<16sHHIIIIIHHHHHH")
PHDR = struct.Struct("<IIIIIIII")


def make_mdt(size=4):
    ident = b"\x7fELF" + bytes((1, 1, 1)) + bytes(9)
    phoff, phentsize, phnum = ELF32.size, PHDR.size, 3
    header = ELF32.pack(ident, 2, 40, 1, 0, phoff, 0, 0, ELF32.size, phentsize, phnum, 0, 0, 0)
    # PT_LOAD index 0 empty (BSS-only), index 1 and 2 carry file data.
    phdrs = [PHDR.pack(1, 0, 0, 0, 0, 8, 0, 4),
             PHDR.pack(1, 0, 0, 0, size, size, 0, 4),
             PHDR.pack(1, 0, 0, 0, 2, 2, 0, 4)]
    return header + b"".join(phdrs)


class StageFirmwareTests(unittest.TestCase):
    def test_two_pairs_map_mdt_metadata_and_keep_segment_prefix(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, dest = root / "src", root / "out" / "qcom" / "sm8650"
            source.mkdir()
            for stem in ("adsp", "adsp_dtb"):
                (source / f"{stem}.mdt").write_bytes(make_mdt())
                (source / f"{stem}.b01").write_bytes(b"data")
                (source / f"{stem}.b02").write_bytes(b"xy")
            manifest = stage(source, dest)
            self.assertEqual({p.name for p in dest.iterdir()},
                             {"adsp.mbn", "adsp.b01", "adsp.b02",
                              "adsp_dtb.mbn", "adsp_dtb.b01", "adsp_dtb.b02"})
            self.assertEqual(manifest["pairs"][0]["loadable_segments"], 3)
            self.assertEqual(manifest["pairs"][0]["split_file_segments"], 2)
            self.assertEqual((dest / "adsp.mbn").read_bytes(), make_mdt())

    def test_loadable_segment_count_includes_bss_segments(self):
        self.assertEqual(count_loadable_segments(make_mdt()), 3)

    def test_missing_segment_fails_before_output_creation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, dest = root / "src", root / "out"
            source.mkdir()
            (source / "adsp.mdt").write_bytes(make_mdt())
            (source / "adsp.b01").write_bytes(b"data")
            with self.assertRaisesRegex(ValueError, "missing segment adsp.b02"):
                stage_pair(source, dest, "adsp", "adsp")
            self.assertFalse(dest.exists())

    def test_stage_validates_both_pairs_before_writing_any_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, dest = root / "src", root / "out"
            source.mkdir()
            (source / "adsp.mdt").write_bytes(make_mdt())
            (source / "adsp.b01").write_bytes(b"data")
            (source / "adsp.b02").write_bytes(b"xy")
            (source / "adsp_dtb.mdt").write_bytes(make_mdt())
            (source / "adsp_dtb.b01").write_bytes(b"data")
            # The second pair is invalid. The first pair must not be staged.
            with self.assertRaisesRegex(ValueError, "missing segment adsp_dtb.b02"):
                stage(source, dest)
            self.assertFalse(dest.exists())

    def test_wrong_segment_size_fails_before_output_creation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, dest = root / "src", root / "out"
            source.mkdir()
            (source / "adsp.mdt").write_bytes(make_mdt())
            (source / "adsp.b01").write_bytes(b"x")
            (source / "adsp.b02").write_bytes(b"xy")
            with self.assertRaisesRegex(ValueError, "expected 4$"):
                stage_pair(source, dest, "adsp", "adsp")
            self.assertFalse(dest.exists())

    def test_invalid_metadata_rejected(self):
        with self.assertRaisesRegex(ValueError, "ELF32"):
            from stage_adsp_firmware import inspect_mdt
            inspect_mdt(b"not-elf".ljust(64, b"\0"))


if __name__ == "__main__":
    unittest.main()
