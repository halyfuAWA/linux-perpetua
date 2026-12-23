# Ruyi USB-C role and orientation evidence

This note records only properties present in the privately collected stock
`/sys/firmware/fdt` from Ruyi. It does not claim that the upstream board DTS is
complete or that USB networking works at runtime.

## Stock FDT observations

- `/soc/ssusb@a600000` is `qcom,dwc-usb3-msm` and has `usb-role-switch`.
- Its DWC3 child `/soc/ssusb@a600000/dwc3@a600000` has `dr_mode = "otg"`,
  `maximum-speed = "high-speed"`, and `usb-role-switch`.
- `/soc/qcom,pmic_glink/qcom,ucsi` is `qcom,ucsi-glink`. Its connector port
  endpoint links to the DWC3 port endpoint in both directions.
- The UCSI node has no `orientation-gpios` property in this FDT.
- GPIO29 appears under `/soc/pinctrl@f000000/usb_phy_ps`: its default state
  selects `usb_phy`, and an alternate state selects GPIO input with pull-down.
  This establishes a USB-PHY port-select function, not that it is the UCSI
  orientation signal or that it matches the SM8650 MTP board wiring.
- The stock SuperSpeed PHY `/soc/ssphy@88e8000` is disabled. This project keeps
  the initial upstream wiring high-speed-only and does not enable the SS path.

## Upstream implications

The role-switch and high-speed UCSI/DWC3 endpoint graph have direct stock-FDT
support and can be represented as an upstream board override. Do not copy
`orientation-gpios = <&tlmm 29 ...>` from SM8650 MTP: the Ruyi FDT does not
associate GPIO29 with UCSI orientation, and its pinctrl states alone do not
prove signal polarity or role. Do not enable SuperSpeed until the board path is
verified.

The Ruyi override removes the MTP parent's `orientation-gpios` property.
In this kernel, `pmic_glink_ucsi_probe()` iterates connector children and calls
`devm_gpiod_get_index_optional()` on the auxiliary UCSI device. PMIC GLINK shares
the parent's firmware node with that device, so the inherited property can
cause GPIO29 to be requested as an orientation input. The compiled-DTB validator
checks the PMIC GLINK node and its children for this unverified property.

UDC binding, host enumeration, ECM, and DHCP operation still require runtime
verification.
