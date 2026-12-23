# Ruyi downstream source evidence

Verified locally against commit `25446a168427695fed4adecb61fd63926f12bc17` of [lolipuru/kernel_xiaomi_sm8650-devicetrees](https://github.com/lolipuru/kernel_xiaomi_sm8650-devicetrees/tree/25446a168427695fed4adecb61fd63926f12bc17).

The repository contains genuine Android downstream board source for ruyi. It has not been translated to mainline bindings or verified against the connected phone.

## Verified files

- `qcom/ruyi-sm8650-overlay.dts` identifies Ruyi based on SM8650, board ID `<8 0>` and Xiaomi board ID `<0x6 0>`.
- `qcom/ruyi-sm8650.dtsi` has 1042 lines and includes `ruyi-pinctrl.dtsi` and `xiaomi-sm8650-common.dtsi`.
- The board DTSI contains `synaptics,tcm-spi`, `goodix,marseille`, `pm8550b_eusb2_repeater` and `xiaomi_wifi_gpio` nodes.

Use these as evidence when mapping supplies, GPIOs and bus wiring. Downstream driver bindings and labels require translation and driver support checks before use in the Perpetua tree.

## Outstanding evidence

Ruyi-specific display panel initialization remains unresolved. The source investigation reported missing n8 display panel DTS files in this repository. Do not copy bixi or generic pineapple display initialization.

Phone-derived FDT, DTBO and boot metadata are still needed to check shipping firmware differences. Local network wireless ADB is preferred. Use the existing Tailscale network as fallback when the local connection fails.

## Milestones

1. Record source provenance and compare the phone FDT when available.
2. Implement a minimal mainline board DTS for serial or USB diagnostics and bootloader handoff.
3. Validate its dependencies and compile the DTB and matching kernel.
4. Integrate an initramfs before attempting persistent storage installation.
5. Bring up charging and thermal protection, USB networking, then Wi-Fi and cellular data.

Current rootfs preparation does not establish any of these hardware milestones and does not provide OpenWrt sysupgrade support.
