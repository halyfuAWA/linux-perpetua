# Ruyi Downstream Hardware Evidence

The following files are verbatim excerpts from the public Android downstream device-tree repository `lolipuru/kernel_xiaomi_sm8650-devicetrees`, commit `25446a168427695fed4adecb61fd63926f12bc17` (2024-10-27). They are preserved as hardware evidence and are not mainline-compatible DTS includes.

- `board-downstream.txt` contains the Ruyi board DTSI excerpt, including SPI4/SPI8 touchscreen wiring and Android-only device properties.
- `pinctrl-downstream.txt` contains the Ruyi pinctrl DTSI excerpt.

Verified hardware endpoints from the stock FDT and downstream DTS are:

- Inner display Synaptics TCM touchscreen on SM8650 GENI SPI4 at `0x00a90000`, chip select 0, up to 15 MHz. IRQ GPIO 162, reset GPIO 161, AVDD L14B and IOVDD L12B.
- Cover display Goodix Marseille touchscreen on SM8650 GENI SPI8 at `0x00880000`, chip select 0, up to 10 MHz. IRQ GPIO 63, reset GPIO 62, IOVDD GPIO 105 and AVDD L8B.

The downstream compatibles `synaptics,tcm-spi` and `goodix,marseille` are not currently supported by corresponding upstream drivers in this kernel source. Do not represent either touch controller as operational until a compatible upstream driver or a properly reviewed driver port is added. The current local DTS change only enables the two SPI controllers. It does not add touchscreen children or enable touchscreen functionality.
