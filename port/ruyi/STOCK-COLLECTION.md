# Stock device collection

Read-only collection succeeded over SSH port 2222 through the existing mixflip-server Tailscale node. Android host identity returned ruyi. No reboot, flashing or configuration changes were performed.

Private raw collection directory is `/opt/data/private/ruyi-bringup`. Raw files must be reviewed and redacted before publication because cmdline and bootconfig can contain device identifiers. These files are outside the Git worktree.

## Verified results

- Stock FDT collected with 1034557 bytes. Magic is 0xd00dfeed and declared total size matches the complete file.
- Compressed stock kernel configuration collected with 44480 bytes and successfully decompressed.
- Boot command line, bootconfig, partition symlink listing, loaded modules and device tree directory inventory collected.
- Per-file collection status, sizes and SHA256 digests are saved in the private manifest.

## Built-in configuration findings

Enabled settings include NET_NS, CGROUPS, VETH, BRIDGE, TUN, USB_CONFIGFS and USB_CONFIGFS_NCM.

PID_NS, USER_NS, BRIDGE_NETFILTER, NF_TABLES and USB_CONFIGFS_RNDIS are absent or disabled in the collected static configuration. Runtime modules can change effective capabilities. The existing Debian installation reports a droidspaces-lkm deployment, so the static configuration alone does not establish current runtime namespace functionality.

These findings describe the running Android kernel. They do not establish native OpenWrt kernel support. Next inspect the stock FDT panel, regulator, reserved-memory and USB nodes and map them to supported mainline bindings.
