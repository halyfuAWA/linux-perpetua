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

The MTP DTS defines PM8550VS instances `d` and `g` and PM8550 LDO13 on
instance `b`. Only the latter already provides the matching `ldob13` node at
3.000 V. The PM8550VS driver uses 8 mV voltage increments from 320 mV, so
1.250 V is absent from the exposed table. The D and G LDO input supplies
also need board-specific evidence. DSI0 and the primary panel remain
disabled pending resolution.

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
