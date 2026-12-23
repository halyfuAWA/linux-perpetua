// SPDX-License-Identifier: GPL-2.0-only
// Copyright (c) 2026 FIXME
// Generated with linux-mdss-dsi-panel-driver-generator from vendor device tree:
//   Copyright (c) 2013, The Linux Foundation. All rights reserved. (FIXME)

#include <linux/delay.h>
#include <linux/device-id/of.h>
#include <linux/gpio/consumer.h>
#include <linux/module.h>
#include <linux/regulator/consumer.h>

#include <video/mipi_display.h>

#include <drm/display/drm_dsc.h>
#include <drm/display/drm_dsc_helper.h>
#include <drm/drm_mipi_dsi.h>
#include <drm/drm_modes.h>
#include <drm/drm_panel.h>
#include <drm/drm_probe_helper.h>

struct n8_42_02_0a_prim_dsc {
	struct drm_panel panel;
	struct mipi_dsi_device *dsi;
	struct drm_dsc_config dsc;
	struct regulator_bulk_data *supplies;
	struct gpio_desc *reset_gpio;
};

static const struct regulator_bulk_data n8_42_02_0a_prim_dsc_supplies[] = {
	{ .supply = "vddio" },
	{ .supply = "vddd" },
	{ .supply = "vci" },
};

static inline
struct n8_42_02_0a_prim_dsc *to_n8_42_02_0a_prim_dsc(struct drm_panel *panel)
{
	return container_of_const(panel, struct n8_42_02_0a_prim_dsc, panel);
}

static void n8_42_02_0a_prim_dsc_reset(struct n8_42_02_0a_prim_dsc *ctx)
{
	gpiod_set_value_cansleep(ctx->reset_gpio, 0);
	usleep_range(1000, 2000);
	gpiod_set_value_cansleep(ctx->reset_gpio, 1);
	usleep_range(1000, 2000);
	gpiod_set_value_cansleep(ctx->reset_gpio, 0);
	usleep_range(10000, 11000);
}

static int n8_42_02_0a_prim_dsc_on(struct n8_42_02_0a_prim_dsc *ctx)
{
	struct mipi_dsi_multi_context dsi_ctx = { .dsi = ctx->dsi };

	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x03);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x0b);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc6, 0x06);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0xa4);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xba,
				     0x03, 0x03, 0x03, 0x06, 0x01, 0x01, 0x01,
				     0x06, 0x00, 0x01, 0x01, 0x14, 0x00, 0x00,
				     0x01, 0x16);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x1c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xba,
				     0x01, 0x01, 0x01, 0x01, 0x00, 0x00, 0x00,
				     0x00, 0x01, 0x01, 0x01, 0x01, 0x00, 0x00,
				     0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x2c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xba,
				     0x01, 0x01, 0x01, 0x01, 0x01, 0x01, 0x01,
				     0x01, 0x01, 0x01, 0x01, 0x01, 0x00, 0x00,
				     0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x3c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xba,
				     0x01, 0x01, 0x01, 0x01, 0x03, 0x03, 0x03,
				     0x03, 0x01, 0x01, 0x01, 0x01, 0x00, 0x00,
				     0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x4c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xba,
				     0x01, 0x01, 0x01, 0x01, 0x0b, 0x0b, 0x04,
				     0x0b, 0x01, 0x01, 0x01, 0x01, 0x00, 0x00,
				     0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x08);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc2, 0x22, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc7, 0x13);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xcb,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xcc,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xce,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd3, 0x80, 0x01);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x02);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd3,
				     0x10, 0x00, 0x98, 0x00, 0x6b);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x67, 0x80, 0x40, 0x80, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x07);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x03);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc0, 0x00, 0x00, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc1,
				     0x30, 0x0f, 0x02, 0x71, 0x09, 0x61, 0xf6,
				     0x6e, 0x3f, 0xfd, 0xba, 0xf2, 0x3f, 0xf9,
				     0xae, 0x9e, 0x00, 0x00, 0x89, 0x54, 0x40);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc1,
				     0x0f, 0x00, 0x37, 0xaf, 0x00, 0x00, 0x19,
				     0x37, 0xf0, 0xe7, 0x89, 0x0b, 0x9f, 0x30,
				     0xff, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc1,
				     0x00, 0x2f, 0x37, 0x00, 0x10, 0x18, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc2,
				     0x30, 0x0f, 0x27, 0x10, 0x00, 0x64, 0xf8,
				     0x30, 0x3f, 0xfa, 0xaa, 0x38, 0x3f, 0xff,
				     0x84, 0x90, 0x00, 0x00, 0x27, 0x10, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc2,
				     0x03, 0x00, 0x00, 0x0a, 0x00, 0x56, 0xf6,
				     0xb3, 0xf0, 0x62, 0xf6, 0x06, 0x2c, 0xc0,
				     0x00, 0xfe);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc2,
				     0x00, 0x01, 0x09, 0x00, 0x4f, 0x56, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc3,
				     0x30, 0x0f, 0x01, 0x69, 0x01, 0x21, 0xfd,
				     0x7a, 0x3f, 0xfe, 0x6a, 0x5a, 0x3f, 0xfe,
				     0xc1, 0xf2, 0x00, 0x00, 0x3c, 0xc7, 0x39);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc3,
				     0x0c, 0x00, 0x0a, 0x36, 0x00, 0x19, 0x55,
				     0x44, 0xf0, 0xc5, 0xd5, 0x09, 0xe9, 0xf0,
				     0xff, 0xff);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc3,
				     0x44, 0x91, 0x99, 0x00, 0x10, 0x18, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc4,
				     0x3c, 0x00, 0x2f, 0x44, 0x00, 0x64, 0x08,
				     0x98, 0x3f, 0xf5, 0x0a, 0x60, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc4,
				     0x99, 0x00, 0x00, 0x0a, 0xab, 0x69, 0x09,
				     0xb3, 0xc0, 0x62, 0x0a, 0x00, 0x00, 0x00,
				     0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc4,
				     0x44, 0xbf, 0xc7, 0x00, 0x4f, 0x57, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc5,
				     0x3c, 0x00, 0x01, 0x69, 0x01, 0x21, 0x02,
				     0x86, 0x3f, 0xfd, 0xd5, 0x78, 0x00, 0x00,
				     0xb8, 0xd8, 0x00, 0x00, 0x02, 0x2b, 0xf1);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc5,
				     0x2e, 0x00, 0x0a, 0x36, 0xbb, 0x0a, 0x46,
				     0x44, 0xc0, 0xc5, 0x2b, 0x00, 0x00, 0x30,
				     0xff, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc5,
				     0x00, 0x2f, 0x37, 0xbb, 0x47, 0x4f, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc6,
				     0x3c, 0x00, 0x02, 0x71, 0x0b, 0x64, 0x0a,
				     0x8c, 0x3f, 0xfc, 0x9a, 0xdc, 0x00, 0x04,
				     0xc0, 0xcc, 0x00, 0x00, 0x03, 0x67, 0x95);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc6,
				     0x09, 0x00, 0x37, 0xb4, 0xbb, 0x46, 0x5f,
				     0x37, 0xc0, 0xe7, 0x7c, 0x00, 0x00, 0x30,
				     0xff, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc6,
				     0x00, 0x01, 0x09, 0xbb, 0x07, 0x0f, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc7,
				     0x31, 0x00, 0x06, 0xe4, 0x06, 0xe4, 0x00,
				     0x00, 0x3f, 0xfd, 0xbd, 0x30, 0x3f, 0xfd,
				     0xbd, 0x30, 0x00, 0x00, 0x34, 0x0e, 0x78);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc7,
				     0x0c, 0x22, 0x38, 0x63, 0x00, 0x23, 0x4e,
				     0x44, 0xf0, 0xd6, 0xd6, 0x06, 0xe4, 0xf0,
				     0xff, 0xff);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc7,
				     0x44, 0x91, 0x99, 0xbb, 0x47, 0x4f, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc8,
				     0x3d, 0x00, 0x06, 0xe4, 0x06, 0xe4, 0x00,
				     0x00, 0x3f, 0xfd, 0xbd, 0x30, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00, 0x02, 0x49, 0xb4);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc8,
				     0x1d, 0x22, 0x38, 0x63, 0x00, 0x4f, 0x7a,
				     0x44, 0xc0, 0xd6, 0x2a, 0x00, 0x00, 0x30,
				     0xff, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x25);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc8,
				     0x44, 0xbf, 0xc7, 0xbb, 0x07, 0x0f, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd1,
				     0x80, 0x00, 0x00, 0x00, 0x00, 0x04, 0xc7,
				     0x80, 0x00, 0x01, 0x94, 0xb0, 0x04, 0xc7);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x0e);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd1,
				     0x80, 0x00, 0x01, 0xab, 0xb1, 0x04, 0xc7,
				     0xff, 0xff, 0xa4, 0xde, 0x50, 0x04, 0xc7);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x1c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd1,
				     0xff, 0xff, 0xad, 0x0a, 0x89, 0x04, 0xc7,
				     0xff, 0xfe, 0xed, 0xa5, 0xa0, 0x04, 0xc7);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x2a);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd1,
				     0x80, 0x00, 0x02, 0x49, 0xb4, 0x04, 0xc7,
				     0xff, 0xff, 0xd0, 0x84);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd2,
				     0xf0, 0x04, 0xc7, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00, 0x00, 0x00, 0x00, 0x00,
				     0x00, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xbe, 0x47, 0x45);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x05);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xbe, 0x28);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x19);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xbe, 0x10, 0x91, 0x00, 0xab);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x0d);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xd8, 0x42);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0xd9);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xba, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x01);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x05);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc5, 0x00, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xe5, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x32);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf9, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x81);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x02);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf9, 0x84);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x81);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x13);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf9, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x81);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x0c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xfd, 0x08);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x81);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x10);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xfb, 0x40);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x42);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf4, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x49);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf2, 0x10);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x01);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc3,
				     0xdd, 0x06, 0x20, 0x11, 0xff, 0x00, 0x06,
				     0x20, 0x11, 0xff, 0x00, 0x06, 0x29, 0x1f,
				     0x06, 0x51, 0x19, 0x06, 0x29, 0x1f, 0x06,
				     0x51, 0x19, 0x06, 0x29, 0x1f, 0x06, 0x51,
				     0x19, 0x06, 0x29, 0x1f, 0x06, 0x51, 0x19,
				     0x06, 0x29, 0x1f, 0x06, 0x51, 0x19);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xe0, 0x1c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x31);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf8, 0x01, 0x8e);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x15);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf8, 0x01, 0x8d);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x16);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf4, 0x02, 0x74);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x81);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x05);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xfe, 0x3c, 0x3c);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x0d);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xfb, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x0a);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf6,
				     0x70, 0x70, 0x70, 0x70, 0x70);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x17, 0x30);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x80);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x2a);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf4, 0x08);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x82);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x09);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf2, 0xff);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x08, 0x01);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x06);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xc5, 0x0a, 0x0a);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xf0,
				     0x55, 0xaa, 0x52, 0x00, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0xff, 0xaa, 0x55, 0xa5, 0x00);
	mipi_dsi_dcs_set_column_address_multi(&dsi_ctx, 0x0000, 0x04c7);
	mipi_dsi_dcs_set_page_address_multi(&dsi_ctx, 0x0000, 0x0b5f);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x90, 0x03);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x01);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x90, 0x43);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x91,
				     0xab, 0xa8, 0x00, 0x20, 0xc2, 0x00, 0x02,
				     0x32, 0x03, 0x47, 0x00, 0x08, 0x03, 0x19,
				     0x02, 0xce, 0x10, 0xf0);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x06);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6d, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6d, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x2f, 0x30);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x5f, 0x00);
	mipi_dsi_dcs_set_tear_on_multi(&dsi_ctx, MIPI_DSI_DCS_TEAR_MODE_VBLANK);
	mipi_dsi_dcs_set_display_brightness_multi(&dsi_ctx, 0x0000);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, MIPI_DCS_WRITE_CONTROL_DISPLAY,
				     0x20);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, MIPI_DCS_SET_GAMMA_CURVE, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x5a, 0x00);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x6f, 0x03);
	mipi_dsi_dcs_write_seq_multi(&dsi_ctx, 0x35, 0x00, 0x00);
	mipi_dsi_dcs_exit_sleep_mode_multi(&dsi_ctx);
	mipi_dsi_msleep(&dsi_ctx, 120);
	mipi_dsi_dcs_set_display_on_multi(&dsi_ctx);

	return dsi_ctx.accum_err;
}

static int n8_42_02_0a_prim_dsc_off(struct n8_42_02_0a_prim_dsc *ctx)
{
	struct mipi_dsi_multi_context dsi_ctx = { .dsi = ctx->dsi };

	mipi_dsi_dcs_set_display_off_multi(&dsi_ctx);
	mipi_dsi_usleep_range(&dsi_ctx, 10000, 11000);
	mipi_dsi_dcs_enter_sleep_mode_multi(&dsi_ctx);
	mipi_dsi_msleep(&dsi_ctx, 120);

	return dsi_ctx.accum_err;
}

static int n8_42_02_0a_prim_dsc_prepare(struct drm_panel *panel)
{
	struct n8_42_02_0a_prim_dsc *ctx = to_n8_42_02_0a_prim_dsc(panel);
	struct device *dev = &ctx->dsi->dev;
	struct drm_dsc_picture_parameter_set pps;
	int ret;

	ret = regulator_bulk_enable(ARRAY_SIZE(n8_42_02_0a_prim_dsc_supplies), ctx->supplies);
	if (ret < 0) {
		dev_err(dev, "Failed to enable regulators: %d\n", ret);
		return ret;
	}

	n8_42_02_0a_prim_dsc_reset(ctx);

	ret = n8_42_02_0a_prim_dsc_on(ctx);
	if (ret < 0) {
		dev_err(dev, "Failed to initialize panel: %d\n", ret);
		gpiod_set_value_cansleep(ctx->reset_gpio, 1);
		regulator_bulk_disable(ARRAY_SIZE(n8_42_02_0a_prim_dsc_supplies), ctx->supplies);
		return ret;
	}

	drm_dsc_pps_payload_pack(&pps, &ctx->dsc);

	ret = mipi_dsi_picture_parameter_set(ctx->dsi, &pps);
	if (ret < 0) {
		dev_err(panel->dev, "failed to transmit PPS: %d\n", ret);
		return ret;
	}

	ret = mipi_dsi_compression_mode(ctx->dsi, true);
	if (ret < 0) {
		dev_err(dev, "failed to enable compression mode: %d\n", ret);
		return ret;
	}

	msleep(28); /* TODO: Is this panel-dependent? */

	return 0;
}

static int n8_42_02_0a_prim_dsc_unprepare(struct drm_panel *panel)
{
	struct n8_42_02_0a_prim_dsc *ctx = to_n8_42_02_0a_prim_dsc(panel);
	struct device *dev = &ctx->dsi->dev;
	int ret;

	ret = n8_42_02_0a_prim_dsc_off(ctx);
	if (ret < 0)
		dev_err(dev, "Failed to un-initialize panel: %d\n", ret);

	gpiod_set_value_cansleep(ctx->reset_gpio, 1);
	regulator_bulk_disable(ARRAY_SIZE(n8_42_02_0a_prim_dsc_supplies), ctx->supplies);

	return 0;
}

static const struct drm_display_mode n8_42_02_0a_prim_dsc_mode = {
	.clock = (1224 + 42 + 16 + 16) * (2912 + 73 + 4 + 63) * 120 / 1000,
	.hdisplay = 1224,
	.hsync_start = 1224 + 42,
	.hsync_end = 1224 + 42 + 16,
	.htotal = 1224 + 42 + 16 + 16,
	.vdisplay = 2912,
	.vsync_start = 2912 + 73,
	.vsync_end = 2912 + 73 + 4,
	.vtotal = 2912 + 73 + 4 + 63,
	.width_mm = 675,
	.height_mm = 1606,
	.type = DRM_MODE_TYPE_DRIVER,
};

static int n8_42_02_0a_prim_dsc_get_modes(struct drm_panel *panel,
					  struct drm_connector *connector)
{
	return drm_connector_helper_get_modes_fixed(connector, &n8_42_02_0a_prim_dsc_mode);
}

static const struct drm_panel_funcs n8_42_02_0a_prim_dsc_panel_funcs = {
	.prepare = n8_42_02_0a_prim_dsc_prepare,
	.unprepare = n8_42_02_0a_prim_dsc_unprepare,
	.get_modes = n8_42_02_0a_prim_dsc_get_modes,
};

static int n8_42_02_0a_prim_dsc_probe(struct mipi_dsi_device *dsi)
{
	struct device *dev = &dsi->dev;
	struct n8_42_02_0a_prim_dsc *ctx;
	int ret;

	ctx = devm_drm_panel_alloc(dev, struct n8_42_02_0a_prim_dsc, panel,
				   &n8_42_02_0a_prim_dsc_panel_funcs,
				   DRM_MODE_CONNECTOR_DSI);
	if (IS_ERR(ctx))
		return PTR_ERR(ctx);

	ret = devm_regulator_bulk_get_const(dev,
					    ARRAY_SIZE(n8_42_02_0a_prim_dsc_supplies),
					    n8_42_02_0a_prim_dsc_supplies,
					    &ctx->supplies);
	if (ret < 0)
		return ret;

	ctx->reset_gpio = devm_gpiod_get(dev, "reset", GPIOD_OUT_HIGH);
	if (IS_ERR(ctx->reset_gpio))
		return dev_err_probe(dev, PTR_ERR(ctx->reset_gpio),
				     "Failed to get reset-gpios\n");

	ctx->dsi = dsi;
	mipi_dsi_set_drvdata(dsi, ctx);

	dsi->lanes = 4;
	dsi->format = MIPI_DSI_FMT_RGB101010;
	dsi->mode_flags = MIPI_DSI_CLOCK_NON_CONTINUOUS | MIPI_DSI_MODE_LPM;

	ctx->panel.prepare_prev_first = true;

	ret = devm_drm_panel_add(dev, &ctx->panel);
	if (ret)
		return ret;

	/* This panel only supports DSC; unconditionally enable it */
	dsi->dsc = &ctx->dsc;

	ctx->dsc.dsc_version_major = 1;
	ctx->dsc.dsc_version_minor = 2;

	ctx->dsc.slice_per_pkt = 2;
	ctx->dsc.slice_height = 32;
	ctx->dsc.slice_width = 612;
	/*
	 * TODO: hdisplay should be read from the selected mode once
	 * it is passed back to drm_panel (in prepare?)
	 */
	WARN_ON(1224 % ctx->dsc.slice_width);
	ctx->dsc.slice_count = 1224 / ctx->dsc.slice_width;
	ctx->dsc.bits_per_component = 10;
	ctx->dsc.bits_per_pixel = 8 << 4; /* 4 fractional bits */
	ctx->dsc.block_pred_enable = true;

	return devm_mipi_dsi_attach(dev, dsi);
}

static const struct of_device_id n8_42_02_0a_prim_dsc_of_match[] = {
	{ .compatible = "xiaomi,n8-prim-42-02-0a" }, // FIXME
	{ /* sentinel */ }
};
MODULE_DEVICE_TABLE(of, n8_42_02_0a_prim_dsc_of_match);

static struct mipi_dsi_driver n8_42_02_0a_prim_dsc_driver = {
	.probe = n8_42_02_0a_prim_dsc_probe,
	.driver = {
		.name = "panel-n8-42-02-0a-prim-dsc",
		.of_match_table = n8_42_02_0a_prim_dsc_of_match,
	},
};
module_mipi_dsi_driver(n8_42_02_0a_prim_dsc_driver);

MODULE_AUTHOR("Xiaomi MIX Flip ruyi community");
MODULE_DESCRIPTION("DRM driver for xiaomi n8 42 02 0a prim cmd mode dsc dsi panel");
MODULE_LICENSE("GPL");
