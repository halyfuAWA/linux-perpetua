# Ruyi Downstream Hardware Evidence

The following files are verbatim excerpts from the public Android downstream device-tree repository `lolipuru/kernel_xiaomi_sm8650-devicetrees`, commit `25446a168427695fed4adecb61fd63926f12bc17` (2024-10-27). They are preserved as hardware evidence and are not mainline-compatible DTS includes.

- `board-downstream.txt` contains the Ruyi board DTSI excerpt, including SPI4/SPI8 touchscreen wiring and Android-only device properties.
- `pinctrl-downstream.txt` contains the Ruyi pinctrl DTSI excerpt.

Verified hardware endpoints from the stock FDT and downstream DTS are:

- Inner display Synaptics TCM touchscreen on SM8650 GENI SPI4 at `0x00a90000`, chip select 0, up to 15 MHz. IRQ GPIO 162, reset GPIO 161, AVDD L14B and IOVDD L12B.
- Cover display Goodix Marseille touchscreen on SM8650 GENI SPI8 at `0x00880000`, chip select 0, up to 10 MHz. IRQ GPIO 63, reset GPIO 62, IOVDD GPIO 105 and AVDD L8B.

The inner controller has an upstream Synaptics TCM SPI driver matching `syna,s3910`. The Ruyi downstream compatible is `synaptics,tcm-spi`, so the current driver does not bind to the stock node as written. The driver requests `vdd-supply`, `avdd-supply`, and `reset-gpios`; Ruyi downstream names its rails `iovdd` (L12B) and `avdd` (L14B), with reset GPIO 161. Mapping `vdd` to L12B and `avdd` to L14B is a plausible translation of the documented rail roles, but it has not been validated against the exact electrical ranges and upstream binding. A Xiaomi Bixi DTS uses the upstream compatible and these supply-property names, but its fixed AVDD GPIO rail and board wiring do not establish Ruyi electrical compatibility.

The cover controller is identified downstream as `goodix,marseille`. Goodix's public Berlin porting guide names Marseille as GT9615 and documents `goodix,marseille` as a supported compatible in its vendor driver. This confirms a controller-family mapping, but the current upstream Linux Berlin SPI driver uses separate register-layout data for only GT9897 and GT9916 and does not match Marseille. The vendor guide alone does not establish that its driver can be transplanted into this kernel or that firmware/configuration requirements and Ruyi electrical integration are satisfied. Do not alias Marseille to either upstream model. The current local DTS change enables the two SPI controllers only. It does not add touchscreen children or enable touchscreen functionality. [Goodix Berlin Porting Guide](https://github.com/goodix/goodix_ts_berlin/blob/6c4b81587d43cf4ebf59cc63fe2916d77e4e8ce2/docs/Porting_Guide.md)
