# Ruyi USB integration

The collected read-only stock FDT configures the DWC3 controller at
`0x0a600000` for OTG at high speed and disables the QMP SuperSpeed PHY at
`0x088e8000`. The Ruyi DTS now selects only the eUSB2 HS PHY at `0x088e3000`,
uses UTMI as the pipe clock, and removes the inherited SuperSpeed connector
and controller graph ports.

`configure_rootfs.py` validates the pinned upstream archive hash and emits an
uncompressed newc archive for the kernel's `INITRAMFS_SOURCE`. The original
`/init` switches to tmpfs and starts `/sbin/init`. A generated network file
contains explicit loopback and USB interface stanzas; this matters because
OpenWrt `config_generate` exits early when both network and system files
already exist. The ECM service starts at S19, before S20 network, and is
invoked again on a `gadget` add event when the UDC appears later. Both paths
use BusyBox `flock` on a shared lock, preventing concurrent gadget setup; the
pinned rootfs has `/usr/bin/flock` symlinked to BusyBox and lists that applet
in its package manifest. The USB `usb` interface requests `192.168.7.1/24` on
`usb0` with DHCP. This management-only lease omits the default gateway and
DNS server, so it does not advertise the phone as the host's uplink. The USB
firewall zone permits device input but not forwarding. `firewall4` uses an
`inet` nftables ruleset with conntrack, NAT, masquerade, rate limiting and
reject expressions. The kernel fragment makes these features built-in so
early firewall setup does not depend on the incompatible release-kernel
modules packaged in the OpenWrt rootfs.

## Supplies and tuning
The stock FDT resolves the HS PHY supplies to PM8550VE L1I and L3I and the
PM8550B repeater supplies to L15B and L5B. Their inherited mainline regulator
constraints match the collected values.

| Consumer | Supply | Rail | Voltage |
| --- | --- | --- | --- |
| HS PHY | vdd | L1I | 0.880–0.912 V |
| HS PHY | vdda12 | L3I | 1.200 V |
| PM8550B repeater | vdd18 | L15B | 1.800 V |
| PM8550B repeater | vdd3 | L5B | 3.104 V |

The stock repeater tuning matches `board-downstream.txt` lines 996–1035,
from public downstream commit `25446a168427695fed4adecb61fd63926f12bc17`.
The standard device and host sequences agree on the five settings supported
by the existing mainline repeater binding.

| Mainline property | Register offset | Value |
| --- | --- | --- |
| qcom,tune-usb2-amplitude | 0x51 | 0x0f |
| qcom,tune-res-fsdif | 0x52 | 0x04 |
| qcom,tune-usb2-disc-thres | 0x53 | 0x07 |
| qcom,squelch-detector-bp | 0x54 | -4000 basis points, register value 2 |
| qcom,tune-usb2-preem | 0x57 | 0x07 |

The four unsigned tuning properties use 8-bit DTS cells because the driver
reads them with `of_property_read_u8()`.

## Validation and remaining work

`validate_dtb.py` checks the compiled USB PHY references, repeater supplies,
fixed supply voltages, tuning values and widths, disabled QMP PHY, and
removed SuperSpeed graph links. The kernel workflow runs this validator on
both the standalone DTB and the kernel build's DTB. Synthetic regression
tests cover stale SuperSpeed references, wrong supplies and tuning widths.

The DTS still includes the MTP board. USB role switching through PMIC GLINK
and UCSI remains inherited, including the MTP orientation GPIO. Ruyi Type-C
firmware integration, connector events, VBUS control and charging require
further evidence and runtime validation.

The Ruyi kernel fragment enables the ADSP remoteproc PAS driver, sysmon,
SMEM-backed GLINK, QRTR/SMD transport and PDR helpers as built-ins. The
inherited MTP ADSP node names `qcom/sm8650/adsp.mbn` and
`qcom/sm8650/adsp_dtb.mbn`, which are required by the PMIC GLINK charger
service path `tms/servreg` / `msm/adsp/charger_pd`. The OpenWrt initramfs
currently does not provide those firmware files. The merged kernel
configuration is checked after `olddefconfig` in the kernel workflow, while
firmware availability and PMIC GLINK operation still need separate validation.

The remaining downstream repeater register overrides and the separate
`qcom,param-override-seq-host-ms` sequence require additional driver and
binding analysis. Mainline currently supplies generic initialization for
those registers. The current DTS translates the five existing binding
properties only.

The kernel workflow validates the merged configuration and produces an Image
and DTB for build validation only. This does not verify that firewall4 loads
its rules on the device or that the host can enumerate and use the USB gadget.
