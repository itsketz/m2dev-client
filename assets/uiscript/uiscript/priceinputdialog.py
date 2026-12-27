import uiScriptLocale

# [F-15] Preis im Privatladen: Won + Yang (z. B. "10 Won 5.000.000 Yang").
# Aufbau wie moneyinputdialog.py (board_with_titlebar, slotbar, mittlere Knoepfe), eine Zeile mehr.
window = {
	"name" : "PriceInputDialog",

	"x" : 0,
	"y" : 0,

	"style" : ("movable", "float",),

	"width" : 220,
	"height" : 134,

	"children" :
	(
		{
			"name" : "board",
			"type" : "board_with_titlebar",

			"x" : 0,
			"y" : 0,

			"width" : 220,
			"height" : 134,

			"title" : "",

			"children" :
			(
				## Won
				{
					"name" : "WonIcon",
					"type" : "image",
					"style" : ("not_pick",),

					"x" : 28,
					"y" : 35,

					"image" : "d:/ymir work/ui/game/windows/sw2_won_icon.tga",
				},
				{
					"name" : "WonSlot",
					"type" : "slotbar",

					"x" : 48,
					"y" : 34,
					"width" : 90,
					"height" : 18,

					"children" :
					(
						{
							"name" : "WonValue",
							"type" : "editline",

							"x" : 3,
							"y" : 3,

							"width" : 90,
							"height" : 18,

							"input_limit" : 6,
						},
					),
				},
				{
					"name" : "WonUnit",
					"type" : "text",

					"x" : 144,
					"y" : 36,

					"text" : "Won",
				},

				## Yang
				{
					"name" : "YangIcon",
					"type" : "image",
					"style" : ("not_pick",),

					"x" : 28,
					"y" : 57,

					"image" : "d:/ymir work/ui/game/windows/money_icon.sub",
				},
				{
					"name" : "YangSlot",
					"type" : "slotbar",

					"x" : 48,
					"y" : 56,
					"width" : 90,
					"height" : 18,

					"children" :
					(
						{
							"name" : "YangValue",
							"type" : "editline",

							"x" : 3,
							"y" : 3,

							"width" : 90,
							"height" : 18,

							"input_limit" : 9,
						},
					),
				},
				{
					"name" : "YangUnit",
					"type" : "text",

					"x" : 144,
					"y" : 58,

					"text" : "Yang",
				},

				## Gesamtpreis
				{
					"name" : "PriceText",
					"type" : "text",

					"x" : 0,
					"y" : 81,
					"text" : "10 Won 5.000.000 Yang",
					"text_horizontal_align" : "center",
					"horizontal_align" : "center",
				},

				## Button
				{
					"name" : "AcceptButton",
					"type" : "button",

					"x" : - 61 - 5 + 30,
					"y" : 102,
					"horizontal_align" : "center",

					"text" : uiScriptLocale.OK,

					"default_image" : "d:/ymir work/ui/public/middle_button_01.sub",
					"over_image" : "d:/ymir work/ui/public/middle_button_02.sub",
					"down_image" : "d:/ymir work/ui/public/middle_button_03.sub",
				},
				{
					"name" : "CancelButton",
					"type" : "button",

					"x" : 5 + 30,
					"y" : 102,
					"horizontal_align" : "center",

					"text" : uiScriptLocale.CANCEL,

					"default_image" : "d:/ymir work/ui/public/middle_button_01.sub",
					"over_image" : "d:/ymir work/ui/public/middle_button_02.sub",
					"down_image" : "d:/ymir work/ui/public/middle_button_03.sub",
				},
			),
		},
	),
}
