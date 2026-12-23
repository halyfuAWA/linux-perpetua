# Confirmed active ruyi panels

The active Android command line from the running device selects these two panels.

- Primary/internal `qcom,mdss_dsi_n8_42_02_0a_prim_dsc_cmd`
- Secondary/cover `qcom,mdss_dsi_n8_42_02_0a_sec_p11_dsc_cmd`

The values below come from the live FDT. They are downstream Qualcomm MDSS properties and need conversion into upstream DRM panel and DSI bindings.

## Primary

- resolution 1224 x 2912
- 120 Hz
- horizontal porch 42 / 16 / 16
- vertical porch 73 / 63 / 4
- reset GPIO TLMM 133, active low in the downstream representation
- ESD IRQ GPIO TLMM 92
- four DSI data lanes
- PHY timing bytes `00 24 0a 0a 1a 19 09 0a 09 02 04 00 1e 0f`
- downstream initialization stream 2150 bytes, 162 command records for timing 0

The stock FDT resolves the DSI0 panel supply phandles to these RPMh VRM
resources. The regulator constraints, initial voltages, and panel supply
entries agree.

| Supply | Stock rail | RPMh resource | Voltage |
| --- | --- | --- | --- |
| `vddio` | `pm_v6d_l3` | `ldod3` | 1.800 V |
| `vddd` | `pm_v6g_l2` | `ldog2` | 1.250 V |
| `vci` | `pm_humu_l13` | `ldob13` | 3.000 V |

- Mainline SM8650 MTP regulator instances are mapped: `d` has only LDO1; `g` has LDO1 and LDO3. It has no D LDO3 or G LDO2 node. The live stock FDT unambiguously reports `L3D` as PM8550VS `ldod3` / 1.800 V and `L2G` as PM8550VS `ldog2` / 1.250 V. Mainline driver uses `pmic5_nldo515`, 320 mV + 8 mV steps, so the neighboring legal voltages are 1.248 V and 1.256 V, not stock 1.250 V. PMIC/resource identity is established; modeling the two regulators and validating their parent-input supplies remain open. The inherited MTP `d` node supplies only `vdd-l1` from `vreg_s3c_0p9` (0.912–0.920 V), and its `g` node supplies `vdd-l1`/`vdd-l3` from the same 0.9 V rail; neither is evidence for the stock panel rails, and neither parent can be reused for a 1.25 V LDO output without board-specific evidence. L13B still maps exactly to mainline PM8550 LDO13 at 3.000 V. DSI0 and the primary panel remain disabled.

## Secondary

- resolution 1208 x 1392
- 120 Hz
- horizontal porch 14 / 8 / 8
- vertical porch 32 / 310 / 2
- reset GPIO TLMM 128, active low in the downstream representation
- ESD IRQ GPIO TLMM 137
- two DSI data lanes
- same downstream PHY timing bytes
- downstream initialization stream 2080 bytes, 157 command records for timing 0

The active strings are confirmed from `/proc/cmdline`, so the other N8 variants are fallback hardware definitions. No panel driver is claimed yet. The raw command streams remain private because they were collected from the phone.
