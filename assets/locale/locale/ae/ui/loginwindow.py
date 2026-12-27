import uiScriptLocale

LOCALE_PATH = uiScriptLocale.LOGIN_PATH
ROOT_PATH = "d:/ymir work/ui/intro/"

#Big-List
#SERVER_BOARD_HEIGHT = 180 + 390
#SERVER_LIST_HEIGHT = 171 + 350

#Small list like german
SERVER_BOARD_HEIGHT = 220 + 180
SERVER_LIST_HEIGHT = 171 + 180

ID_LIMIT_COUNT = 19
PW_LIMIT_COUNT = 16

## [C-DESIGN-a] StarWorld 2: Hintergrund (1920x1080, 16:9) wird ohne Verzerrung
## bildschirmfuellend skaliert (Seiten bzw. oben/unten werden mittig beschnitten),
## das Logo sitzt zwischen Sprachleiste (y 20..55) und Serverliste/Login-Feld.
SW2_SW = SCREEN_WIDTH
SW2_SH = SCREEN_HEIGHT
SW2_BG_W = 1920.0
SW2_BG_H = 1080.0
SW2_BG_SCALE = max(SW2_SW / SW2_BG_W, SW2_SH / SW2_BG_H)
SW2_BG_X = int((SW2_SW - SW2_BG_W * SW2_BG_SCALE) / 2)
SW2_BG_Y = int((SW2_SH - SW2_BG_H * SW2_BG_SCALE) / 2)

if SW2_SH >= 900:
	SW2_LOGO_IMAGE, SW2_LOGO_W, SW2_LOGO_H = "d:/ymir work/ui/intro/login/sw2_logo_l.tga", 1024.0, 484.0
else:
	SW2_LOGO_IMAGE, SW2_LOGO_W, SW2_LOGO_H = "d:/ymir work/ui/intro/login/sw2_logo_s.tga", 512.0, 242.0
SW2_LOGO_TOP = 62
SW2_LOGO_SPACE = SW2_SH - 472 - SW2_LOGO_TOP - 14
SW2_LOGO_SCALE = min(1.0 if SW2_SH >= 900 else 1.4, max(90, min(SW2_LOGO_SPACE, SW2_SH * 0.40)) / SW2_LOGO_H)
SW2_LOGO_X = int((SW2_SW - SW2_LOGO_W * SW2_LOGO_SCALE) / 2)
SW2_LOGO_Y = int(SW2_LOGO_TOP + max(0, SW2_LOGO_SPACE - SW2_LOGO_H * SW2_LOGO_SCALE) / 2)

## Textfarben als r/g/b: gepackte Farben >= 0x80000000 laufen ueber PyTuple_GetInteger
## (PyLong_AsLong, 32 Bit unter Windows). Linien behalten den gepackten Wert wie bisher.
SW2_RULE = 0xff4a443e
SW2_INK = 0xff0b0a09

window = {
	"name" : "LoginWindow",
	"sytle" : ("movable",),

	"x" : 0,
	"y" : 0,

	"width" : SCREEN_WIDTH,
	"height" : SCREEN_HEIGHT,

	"children" :
	(

		## Board ([C-DESIGN-a] StarWorld 2: Hintergrund + Logo)
		{
			"name" : "bg1", "type" : "expanded_image", "x" : SW2_BG_X, "y" : SW2_BG_Y,
			"x_scale" : SW2_BG_SCALE, "y_scale" : SW2_BG_SCALE,
			"image" : ROOT_PATH + "login/sw2_login_bg.jpg",
		},
		{
			"name" : "sw2_logo", "type" : "expanded_image", "x" : SW2_LOGO_X, "y" : SW2_LOGO_Y,
			"style" : ("not_pick",),
			"x_scale" : SW2_LOGO_SCALE, "y_scale" : SW2_LOGO_SCALE,
			"image" : SW2_LOGO_IMAGE,
		},

		## VirtualKeyboard
		{
			'name' : 'VirtualKeyboard',
			'type' : 'thinboard',
			'x' : (SCREEN_WIDTH - 564) / 2,
			'y' : SCREEN_HEIGHT - 300,
			'width' : 564,
			'height' : 254,
			'children' : 
			(
				{
					'name' : 'sw2_vkey_panel', 'type' : 'image', 'x' : 0, 'y' : 0,
					'style' : ('not_pick',),
					'image' : ROOT_PATH + 'login/sw2_panel_vkey.tga',
				},
				{
					'name' : 'key_at',
					'type' : 'toggle_button',
					'x' : 40,
					'y' : 186,
					'default_image' : ROOT_PATH + 'login/vkey/key_at.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_at_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_at_over.tga',
				},
				{
					'name' : 'key_backspace',
					'type' : 'button',
					'x' : 498,
					'y' : 186,
					'default_image' : ROOT_PATH + 'login/vkey/key_backspace.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_backspace_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_backspace_over.tga',
				},
				{
					'name' : 'key_enter',
					'type' : 'button',
					'x' : 439,
					'y' : 186,
					'default_image' : ROOT_PATH + 'login/vkey/key_enter.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_enter_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_enter_over.tga',
				},
				{
					'name' : 'key_shift',
					'type' : 'toggle_button',
					'x' : 86,
					'y' : 186,
					'default_image' : ROOT_PATH + 'login/vkey/key_shift.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_shift_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_shift_over.tga',
				},
				{
					'name' : 'key_space',
					'type' : 'button',
					'x' : 145,
					'y' : 186,
					'default_image' : ROOT_PATH + 'login/vkey/key_space.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_space_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_space_over.tga',
				},
				{
					'name' : 'key_1',
					'type' : 'button',
					'x' : 40,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_2',
					'type' : 'button',
					'x' : 80,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_3',
					'type' : 'button',
					'x' : 120,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_4',
					'type' : 'button',
					'x' : 160,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_5',
					'type' : 'button',
					'x' : 200,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_6',
					'type' : 'button',
					'x' : 240,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_7',
					'type' : 'button',
					'x' : 280,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_8',
					'type' : 'button',
					'x' : 320,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_9',
					'type' : 'button',
					'x' : 360,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_10',
					'type' : 'button',
					'x' : 400,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_11',
					'type' : 'button',
					'x' : 440,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_12',
					'type' : 'button',
					'x' : 480,
					'y' : 24,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_13',
					'type' : 'button',
					'x' : 40,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_14',
					'type' : 'button',
					'x' : 80,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_15',
					'type' : 'button',
					'x' : 120,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_16',
					'type' : 'button',
					'x' : 160,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_17',
					'type' : 'button',
					'x' : 200,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_18',
					'type' : 'button',
					'x' : 240,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_19',
					'type' : 'button',
					'x' : 280,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_20',
					'type' : 'button',
					'x' : 320,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_21',
					'type' : 'button',
					'x' : 360,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_22',
					'type' : 'button',
					'x' : 400,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_23',
					'type' : 'button',
					'x' : 440,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_24',
					'type' : 'button',
					'x' : 480,
					'y' : 63,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_25',
					'type' : 'button',
					'x' : 60,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_26',
					'type' : 'button',
					'x' : 100,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_27',
					'type' : 'button',
					'x' : 140,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_28',
					'type' : 'button',
					'x' : 180,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_29',
					'type' : 'button',
					'x' : 220,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_30',
					'type' : 'button',
					'x' : 260,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_31',
					'type' : 'button',
					'x' : 300,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_32',
					'type' : 'button',
					'x' : 340,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_33',
					'type' : 'button',
					'x' : 380,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_34',
					'type' : 'button',
					'x' : 420,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_35',
					'type' : 'button',
					'x' : 460,
					'y' : 104,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_36',
					'type' : 'button',
					'x' : 60,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_37',
					'type' : 'button',
					'x' : 100,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_38',
					'type' : 'button',
					'x' : 140,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_39',
					'type' : 'button',
					'x' : 180,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_40',
					'type' : 'button',
					'x' : 220,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_41',
					'type' : 'button',
					'x' : 260,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_42',
					'type' : 'button',
					'x' : 300,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_43',
					'type' : 'button',
					'x' : 340,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_44',
					'type' : 'button',
					'x' : 380,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_45',
					'type' : 'button',
					'x' : 420,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
				{
					'name' : 'key_46',
					'type' : 'button',
					'x' : 460,
					'y' : 144,
					'default_image' : ROOT_PATH + 'login/vkey/key_normal.tga',
					'down_image' : ROOT_PATH + 'login/vkey/key_normal_dn.tga',
					'over_image' : ROOT_PATH + 'login/vkey/key_normal_over.tga',
				},
			)
		},

		## ConnectBoard
		{
			"name" : "ConnectBoard",
			"type" : "thinboard",
			"style" : ("rtl",),

			"x" : (SCREEN_WIDTH - 208) / 2,
			"y" : (SCREEN_HEIGHT - 434 - 35),	## [C-DESIGN-a] 24 px hoeher (Tafel 132 px, Registrieren ueber der Tastatur)
			"width" : 208,
			"height" : 30,

			"children" :
			(
				{
					"name" : "sw2_connect_panel", "type" : "image", "x" : 0, "y" : 0,
					"style" : ("not_pick",),
					"image" : ROOT_PATH + "login/sw2_panel_connect.tga",
				},
				{
					"name" : "ConnectName",
					"type" : "text",

					"x" : 15,
					"y" : 0,
					"vertical_align" : "center",
					"text_vertical_align" : "center",

					"r" : 0.851, "g" : 0.839, "b" : 0.816,
					"text" : uiScriptLocale.LOGIN_DEFAULT_SERVERADDR,
				},
				{
					"name" : "SelectConnectButton",
					"type" : "button",

					"x" : 150,
					"y" : 0,
					"vertical_align" : "center",

					"default_image" : ROOT_PATH + "login/sw2_btn_small_01.tga",
					"over_image" : ROOT_PATH + "login/sw2_btn_small_02.tga",
					"down_image" : ROOT_PATH + "login/sw2_btn_small_03.tga",

					"text" : uiScriptLocale.LOGIN_SELECT_BUTTON,
				},
			),
		},

		## LoginBoard
		{
			"name" : "LoginBoard",
			"type" : "image",
			"style" : ("rtl",),

			"x" : (SCREEN_WIDTH - 208) / 2,
			"y" : (SCREEN_HEIGHT - 434),	## [C-DESIGN-a] 24 px hoeher

			"image" : ROOT_PATH + "login/sw2_loginboard.tga",

			"children" :
			(
				{
					"name" : "ID_Text_window", "type" : "window", "x" : 45, "y" : 4, "width" : 120, "height" : 18,
					"children" :
					(
						{"name":"ID_Text", "type":"text", "x":0, "y":0, "text":uiScriptLocale.LOGIN_ID, "all_align" : "center", "r" : 0.851, "g" : 0.839, "b" : 0.816},
					),
				},
				{
					"name" : "Password_Text_window", "type" : "window", "x" : 45, "y" : 41, "width" : 120, "height" : 18,
					"children" :
					(
						{"name":"Password_Text", "type":"text", "x":0, "y":0, "text":uiScriptLocale.LOGIN_PASSWORD, "all_align" : "center", "r" : 0.851, "g" : 0.839, "b" : 0.816},
					),
				},
				{
					"name" : "ID_EditLine",
					"type" : "editline",

					"x" : 48,
					"y" : 23,

					"width" : 120,
					"height" : 18,

					"input_limit" : ID_LIMIT_COUNT,

					"r" : 0.894,
					"g" : 0.867,
					"b" : 0.824,
					"a" : 1.0,
				},
				{
					"name" : "Password_EditLine",
					"type" : "editline",

					"x" : 48,
					"y" : 58,

					"width" : 120,
					"height" : 18,

					"input_limit" : PW_LIMIT_COUNT,
					"secret_flag" : 1,

					"r" : 0.894,
					"g" : 0.867,
					"b" : 0.824,
					"a" : 1.0,
				},
				{
					"name" : "LoginButton",
					"type" : "button",

					"x" : 15,
					"y" : 79,

					"default_image" : ROOT_PATH + "login/sw2_btn_red_01.tga",
					"over_image" : ROOT_PATH + "login/sw2_btn_red_02.tga",
					"down_image" : ROOT_PATH + "login/sw2_btn_red_03.tga",

					"text" : uiScriptLocale.LOGIN_CONNECT,
				},
				{
					"name" : "LoginExitButton",
					"type" : "button",

					"x" : 105,
					"y" : 79,

					"default_image" : ROOT_PATH + "login/sw2_btn_dark_01.tga",
					"over_image" : ROOT_PATH + "login/sw2_btn_dark_02.tga",
					"down_image" : ROOT_PATH + "login/sw2_btn_dark_03.tga",

					"text" : uiScriptLocale.LOGIN_EXIT,
				},
				## [F-05b] Registrierung (Text setzt intrologin.py: localeInfo.REGISTER_BUTTON)
				{
					"name" : "RegisterButton",
					"type" : "button",

					"x" : 60,
					"y" : 104,

					"default_image" : ROOT_PATH + "login/sw2_btn_dark_01.tga",
					"over_image" : ROOT_PATH + "login/sw2_btn_dark_02.tga",
					"down_image" : ROOT_PATH + "login/sw2_btn_dark_03.tga",

					"text" : "",
				},
			),
		},

		## ServerBoard
		{
			"name" : "ServerBoard",
			"type" : "thinboard",

			"x" : 0,
			"y" : SCREEN_HEIGHT - SERVER_BOARD_HEIGHT - 72,
			"width" : 375,
			"height" : SERVER_BOARD_HEIGHT,
			"horizontal_align" : "center",

			"children" :
			(
				{
					"name" : "sw2_server_panel", "type" : "image", "x" : 0, "y" : 0,
					"style" : ("not_pick",),
					"image" : ROOT_PATH + "login/sw2_panel_server.tga",
				},

				## Title
				{
					"name" : "Title",
					"type" : "text",

					"x" : 0,
					"y" : 12,
					"horizontal_align" : "center",
					"text_horizontal_align" : "center",
					"r" : 0.957, "g" : 0.949, "b" : 0.933,
					"text" : uiScriptLocale.LOGIN_SELECT_TITLE,
				},

				## Horizontal
				{
					"name" : "HorizontalLine1",
					"type" : "line",

					"x" : 10,
					"y" : 34,
					"width" : 354,
					"height" : 0,
					"color" : SW2_RULE,
				},
				{
					"name" : "HorizontalLine2",
					"type" : "line",

					"x" : 10,
					"y" : 35,
					"width" : 355,
					"height" : 0,
					"color" : SW2_INK,
				},

				## Vertical
				{
					"name" : "VerticalLine1",
					"type" : "line",

					"x" : 246,
					"y" : 38,
					"width" : 0,
					"height" : SERVER_LIST_HEIGHT + 4,
					"color" : SW2_RULE,
				},
				{
					"name" : "VerticalLine2",
					"type" : "line",

					"x" : 247,
					"y" : 38,
					"width" : 0,
					"height" : SERVER_LIST_HEIGHT + 4,
					"color" : SW2_INK,
				},

				## ListBox
				{
					"name" : "ServerList",
					"type" : "listbox",

					"x" : 10,
					"y" : 40,
					"width" : 232,
					"height" : SERVER_LIST_HEIGHT,
					"row_count" : 15,
					"item_align" : 0,
				},
				{
					"name" : "ChannelList",
					"type" : "listbox",

					"x" : 255,
					"y" : 40,
					"width" : 109,
					"height" : SERVER_LIST_HEIGHT-40,

					"item_align" : 0,
				},

				## Buttons
				{
					"name" : "ServerSelectButton",
					"type" : "button",

					"x" : 267,
					"y" : SERVER_LIST_HEIGHT,

					"default_image" : ROOT_PATH + "login/sw2_btn_red_01.tga",
					"over_image" : ROOT_PATH + "login/sw2_btn_red_02.tga",
					"down_image" : ROOT_PATH + "login/sw2_btn_red_03.tga",

					"text" : uiScriptLocale.OK,
				},
				{
					"name" : "ServerExitButton",
					"type" : "button",

					"x" : 267,
					"y" : SERVER_LIST_HEIGHT + 22,

					"default_image" : ROOT_PATH + "login/sw2_btn_dark_01.tga",
					"over_image" : ROOT_PATH + "login/sw2_btn_dark_02.tga",
					"down_image" : ROOT_PATH + "login/sw2_btn_dark_03.tga",

					"text" : uiScriptLocale.LOGIN_SELECT_EXIT,
				},

			),

		},

	),
}
