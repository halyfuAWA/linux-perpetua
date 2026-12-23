# MIX Flip OpenWrt bring-up

Target Xiaomi MIX Flip 1, ruyi, SM8650.

Status experimental preparation. No verified ruyi DTS, boot image or successful hardware boot exists in this workspace yet. The inherited bixi files describe MIX Flip 2.

The initial workflow prepares an official ARM64 OpenWrt userspace and records its hash. It does not build a flashable ruyi image. Version 24.10.4 is pinned for a reproducible initial experiment, without claiming it is the latest release.

## Work remaining

- Obtain the running stock FDT, boot metadata and configuration from ruyi.
- Translate verified board wiring onto sm8650.dtsi.
- Add a ruyi device entry and an SM8650 configuration fragment.
- Build and validate the DTB and kernel.
- Establish USB console or USB networking with an initramfs.
- Integrate OpenWrt init and firmware loading.
- Validate charging, thermals, modem data and Wi-Fi AP operation.

A generic armsr rootfs supplies userspace. Its packaged kernel modules are built for the OpenWrt release kernel and must not be loaded into the Perpetua kernel. Required modules must be built from the matching kernel source and configuration. Normal OpenWrt sysupgrade support is not implemented.

The first boot should use an initramfs and avoid mounting Android userdata. Storage layout changes and persistent rootfs installation remain undecided.

## Local preparation

Run `python3 port/ruyi/prepare_rootfs.py OUTPUT_DIRECTORY` from the repository root. The downloaded initramfs archive is left unchanged. Boot integration is a subsequent step.

Run `python3 port/ruyi/collect_device.py --adb /path/to/adb --output /private/path` with an authorized connected phone to collect read-only diagnostic data. Collected material can contain device identifiers and must be reviewed before publication.
