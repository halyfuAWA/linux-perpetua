# Ruyi panel command analysis

Private source: running-device FDT collected read-only from ruyi on 2026-12-23. Raw FDT remains outside this Git repository.

The FDT contains four Qualcomm downstream N8 panel variants:

- `qcom,mdss_dsi_n8_42_02_0a_prim_dsc_cmd`
- `qcom,mdss_dsi_n8_42_02_0b_prim_dsc_cmd`
- `qcom,mdss_dsi_n8_42_02_0a_sec_dsc_cmd`
- `qcom,mdss_dsi_n8_42_02_0a_sec_p11_dsc_cmd`

The first two are the inner/primary panel variants. The last two are cover/secondary variants. The FDT also contains additional timing nodes under each panel.

The active primary and secondary panel strings can be confirmed from Android `/proc/cmdline` and device tree `qcom,mdss-dsi-panel` property. Do not infer active variants from the mere presence of nodes.

Command records in the primary `on-command` timing node were parsed with a local decoder based on the Qualcomm downstream 7-byte record header. It found 162 or 163 records per primary timing entry, with 2150–2198 bytes. Secondary variants contain separate sequences. The command decoder validates record boundaries only. It does not prove command semantics, panel identity or compatibility with an upstream DRM panel driver.

Next step is to build a Linux DRM panel driver around the confirmed active sequence and mode timings, then add it to the board DTS. The stock Qualcomm MDSS node format cannot be copied verbatim into an upstream DRM panel node.
