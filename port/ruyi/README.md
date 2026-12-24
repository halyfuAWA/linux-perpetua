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
- Stage ADSP firmware locally from a verified private source when needed; this tool maps Xiaomi MDT metadata names to Linux `.mbn` requests, preserves `.bNN` segment names, validates ELF32/LE `PT_LOAD` segment sizes, and stages ADSP plus ADSP-DTB only after all inputs validate. It neither fetches nor bundles firmware; keep source and destination private. Synthetic tests cover mappings, invalid metadata, missing segments and wrong sizes.
- Validate charging, thermals, modem data and Wi-Fi AP operation.

A generic armsr rootfs supplies userspace. Its packaged kernel modules are built for the OpenWrt release kernel and must not be loaded into the Perpetua kernel. Required modules must be built from the matching kernel source and configuration. Normal OpenWrt sysupgrade support is not implemented.

The private stock Ruyi FDT confirms the USB controller's OTG/role-switch property and a high-speed UCSI-to-DWC3 endpoint link. It does not identify the USB-PHY GPIO29 pinctrl signal as the UCSI orientation GPIO; do not copy the MTP orientation wiring without board evidence. The stock SuperSpeed PHY is disabled, and the initial upstream path remains high-speed-only. See `USB-ROLE.md` for the observations and limits. These facts do not establish runtime UDC, host enumeration, ECM or DHCP operation.

The first boot should use an initramfs and avoid mounting Android userdata. Storage layout changes and persistent rootfs installation remain undecided.

The inner Ruyi touchscreen uses downstream compatible `synaptics,tcm-spi`, while this tree's Synaptics TCM SPI driver matches `syna,s3910` and requests `vdd-supply`, `avdd-supply`, and `reset-gpios`. The cover touchscreen is `goodix,marseille`. Goodix's vendor guide maps Marseille to GT9615, while this tree's upstream Berlin SPI driver has register-layout support only for GT9897 and GT9916. See `TOUCHSCREEN-STATUS.md` for the documented Ruyi wiring and driver comparison. Both SPI controllers are enabled, but touchscreen child nodes and touch functionality remain disabled pending binding, driver, and electrical review.

## Local preparation

A pinned official OpenWrt 24.10.4 rootfs can be prepared with `prepare_rootfs.py` and passed through `configure_rootfs.py` to add an early ECM configfs gadget, explicit loopback and static `192.168.7.1/24` USB interface, DHCP service, and a firewall zone that permits input only from USB while denying forwarding. The gadget starts before netifd. This supplies userspace configuration only; the target USB controller must expose a working UDC and the host must accept the ECM function before USB networking can operate.

Run `python3 port/ruyi/prepare_rootfs.py OUTPUT_DIRECTORY` from the repository root. The downloaded initramfs archive is left unchanged. The configured archive can be produced with `python3 port/ruyi/configure_rootfs.py OUTPUT_DIRECTORY/openwrt-24.10.4-armsr-armv8-rootfs.cpio.gz OUTPUT_DIRECTORY/ruyi-openwrt-rootfs.cpio`. Boot integration is a subsequent step.

Run `python3 port/ruyi/collect_device.py --adb /path/to/adb --output /private/path` with an authorized connected phone to collect read-only diagnostic data. Collected material can contain device identifiers and must be reviewed before publication.

## Private ADSP firmware staging

`stage_adsp_firmware.py SOURCE DESTINATION` locally maps Xiaomi MDT metadata names to Linux `.mbn` requests, preserves `.bNN` segment names, validates ELF32/LE `PT_LOAD` segment sizes, and stages ADSP plus ADSP-DTB only after all inputs validate. It neither fetches nor bundles firmware; keep source and destination private. Synthetic tests cover mappings, invalid metadata, missing segments and wrong sizes.
