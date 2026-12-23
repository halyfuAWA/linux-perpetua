#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-only
"""Stage locally held Xiaomi MDT firmware under Linux's requested names.

No firmware is downloaded or shipped by this tool. Inputs must be supplied by
an authorized local source; output is intended for a private firmware tree.
"""
import argparse
import hashlib
import json
import struct
from pathlib import Path

ELF32_LE = struct.Struct("<16sHHIIIIIHHHHHH")
PHDR32_LE = struct.Struct("<IIIIIIII")
PT_LOAD = 1
QCOM_MDT_TYPE_MASK = 0x07000000
QCOM_MDT_TYPE_HASH = 0x02000000


def inspect_mdt(metadata: bytes) -> list[tuple[int, int]]:
    """Return (segment index, p_filesz) for non-empty PT_LOAD segments."""
    if len(metadata) < ELF32_LE.size:
        raise ValueError("MDT is shorter than an ELF32 header")
    header = ELF32_LE.unpack_from(metadata)
    ident = header[0]
    if ident[:4] != b"\x7fELF" or ident[4] != 1 or ident[5] != 1:
        raise ValueError("expected a little-endian ELF32 MDT")
    phoff, phentsize, phnum = header[5], header[9], header[10]
    if phentsize != PHDR32_LE.size:
        raise ValueError(f"unexpected program-header size {phentsize}")
    if phoff + phentsize * phnum > len(metadata):
        raise ValueError("program-header table extends beyond MDT")
    segments = []
    for index in range(phnum):
        fields = PHDR32_LE.unpack_from(metadata, phoff + index * phentsize)
        p_type, _offset, _vaddr, _paddr, p_filesz, _memsz, p_flags, _align = fields
        if p_type == PT_LOAD and p_filesz and (p_flags & QCOM_MDT_TYPE_MASK) != QCOM_MDT_TYPE_HASH:
            segments.append((index, p_filesz))
    return segments


def count_loadable_segments(metadata: bytes) -> int:
    """Count segments Linux's MDT loader treats as loadable, including BSS."""
    if len(metadata) < ELF32_LE.size:
        raise ValueError("MDT is shorter than an ELF32 header")
    header = ELF32_LE.unpack_from(metadata)
    phoff, phentsize, phnum = header[5], header[9], header[10]
    if phentsize != PHDR32_LE.size:
        raise ValueError(f"unexpected program-header size {phentsize}")
    if phoff + phentsize * phnum > len(metadata):
        raise ValueError("program-header table extends beyond MDT")
    count = 0
    for index in range(phnum):
        p_type, _offset, _vaddr, _paddr, _filesz, p_memsz, p_flags, _align = PHDR32_LE.unpack_from(
            metadata, phoff + index * phentsize
        )
        if p_type == PT_LOAD and p_memsz and (p_flags & QCOM_MDT_TYPE_MASK) != QCOM_MDT_TYPE_HASH:
            count += 1
    return count


def validate_pair(source: Path, source_stem: str) -> tuple[bytes, list[tuple[int, Path]], int]:
    metadata = (source / f"{source_stem}.mdt").read_bytes()
    segments = inspect_mdt(metadata)
    validated = []
    for index, expected_size in segments:
        input_path = source / f"{source_stem}.b{index:02d}"
        if not input_path.is_file():
            raise ValueError(f"missing segment {input_path.name} (expected {expected_size} bytes)")
        actual_size = input_path.stat().st_size
        if actual_size != expected_size:
            raise ValueError(f"segment {input_path.name} has {actual_size} bytes; expected {expected_size}")
        validated.append((index, input_path))
    return metadata, validated, count_loadable_segments(metadata)


def stage_pair(source: Path, destination: Path, source_stem: str, target_stem: str) -> dict:
    metadata, validated, loadable_count = validate_pair(source, source_stem)
    destination.mkdir(parents=True, exist_ok=True)
    outputs = []
    mapped_metadata = destination / f"{target_stem}.mbn"
    mapped_metadata.write_bytes(metadata)
    outputs.append(mapped_metadata)
    for index, input_path in validated:
        output_path = destination / f"{target_stem}.b{index:02d}"
        output_path.write_bytes(input_path.read_bytes())
        outputs.append(output_path)
    return {
        "source": source_stem,
        "target": target_stem,
        "loadable_segments": loadable_count,
        "split_file_segments": len(validated),
        "files": [{"path": p.name, "size": p.stat().st_size,
                   "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in outputs],
    }


def stage(source: Path, destination: Path) -> dict:
    pairs = [("adsp", "adsp"), ("adsp_dtb", "adsp_dtb")]
    # Validate every input before writing either firmware pair. A bad ADSP-DTB
    # must not leave a seemingly complete ADSP in the destination.
    for source_stem, _target_stem in pairs:
        validate_pair(source, source_stem)
    results = [stage_pair(source, destination, source_stem, target_stem)
               for source_stem, target_stem in pairs]
    return {"format": 1, "firmware_directory": "qcom/sm8650", "pairs": results}


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="private directory containing Xiaomi .mdt/.bNN files")
    parser.add_argument("destination", type=Path, help="private qcom/sm8650 firmware directory")
    args = parser.parse_args()
    manifest = stage(args.source, args.destination)
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()
