# Ruyi boot integration decision

The user approved preserving Android A/B and investigating an additional independent OpenWrt boot option.

## Initial implementation scope

- Keep the stock partition table and existing Android A/B layout unchanged.
- Build on GitHub Actions.
- Bring up the ruyi kernel with an initramfs before choosing persistent storage.
- Validate USB diagnostics or networking, charging and thermal behavior.
- Investigate a boot selection mechanism after a successful temporary boot.

No native C slot is claimed. No boot selector has been implemented or validated. The approved design direction does not establish bootloader support for extra slots.

## Storage and recovery

Android userdata may be encrypted. Do not assume a file in Android /data is readable by a native Linux early boot environment. Persistent rootfs placement remains unresolved.

Before any future boot partition write, identify the active slot, save and verify matching original images, and establish a usable recovery connection. Current work performs no partition writes, repartitioning, slot switching or reboot.

## Acceptance milestones

1. GitHub kernel build passes.
2. Ruyi-specific DTB compiles and is reviewed against collected hardware evidence.
3. Temporary initramfs boot produces observable diagnostics.
4. USB networking and safe power/thermal behavior work.
5. Boot selection and persistent storage are designed and tested with a recovery path.

Passing an SM8650 reference board build establishes build infrastructure only.
