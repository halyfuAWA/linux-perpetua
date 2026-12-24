# Ruyi Downstream Hardware Evidence

The following files are verbatim excerpts from the public Android downstream device-tree repository `lolipuru/kernel_xiaomi_sm8650-devicetrees`, commit `25446a168427695fed4adecb61fd63926f12bc17` (2024-10-27). They are preserved as hardware evidence and are not mainline-compatible DTS includes.

- `board-downstream.txt` contains the Ruyi board DTSI excerpt, including SPI4/SPI8 touchscreen wiring and Android-only device properties.
- `pinctrl-downstream.txt` contains the Ruyi pinctrl DTSI excerpt.

Verified hardware endpoints from the stock FDT and downstream DTS are:

- Inner display Synaptics TCM touchscreen on SM8650 GENI SPI4 at `0x00a90000`, chip select 0, up to 15 MHz. IRQ GPIO 162, reset GPIO 161, AVDD L14B and IOVDD L12B.
- Cover display Goodix Marseille touchscreen on SM8650 GENI SPI8 at `0x00880000`, chip select 0, up to 10 MHz. IRQ GPIO 63, reset GPIO 62, IOVDD GPIO 105 and AVDD L8B.

The inner controller has an upstream Synaptics TCM SPI driver matching `syna,s3910`. The Ruyi downstream compatible is `synaptics,tcm-spi`, so the current driver does not bind to the stock node as written. The driver requests `vdd-supply`, `avdd-supply`, and `reset-gpios`; Ruyi downstream names its rails `iovdd` (L12B) and `avdd` (L14B), with reset GPIO 161. Mapping `vdd` to L12B and `avdd` to L14B is a plausible translation of the documented rail roles, but it has not been validated against the exact electrical ranges and upstream binding. A Xiaomi Bixi DTS uses the upstream compatible and these supply-property names, but its fixed AVDD GPIO rail and board wiring do not establish Ruyi electrical compatibility.

The cover controller is identified downstream as `goodix,marseille`. The current upstream Goodix Berlin SPI driver matches only `goodix,gt9897` and `goodix,gt9916`, so Marseille is unsupported by the current match table. Do not alias either unverified model to a supported compatible. The current local DTS change enables the two SPI controllers only. It does not add touchscreen children or enable touchscreen functionality.
