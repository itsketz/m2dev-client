import uiScriptLocale

ROOT = "d:/ymir work/ui/game/"

## [F-18] Handelsraster je Seite 4 x 6 Felder (vorher 4 x 3). Muss zu EXCHANGE_ITEM_MAX_NUM passen
## (Client src/UserInterface/PythonExchange.h, Server src/game/exchange.h). Nur GRID_Y_COUNT aendern:
## Yang-/Won-Zeile, Annehmen, Trennbalken und Fensterhoehe rutschen um GRID_EXTRA mit.
GRID_X_COUNT = 4
GRID_Y_COUNT = 6
GRID_EXTRA = (GRID_Y_COUNT - 3) * 32	## Zusatzhoehe gegenueber dem alten 4 x 3-Raster (96 px bei 6 Reihen)
MIDDLE_BAR_HEIGHT = 129	## windows/middlebar.sub (4 x 129, ueber die ganze Hoehe gleich, ohne Enden)
MIDDLE_BAR_LENGTH = 144 + GRID_EXTRA	## Trennbalken von y 31 bis unter die Won-Zeile

window = {
	"name" : "ExchangeDialog",

	"x" : 0,
	"y" : 0,

	"style" : ("movable", "float",),

	"width" : 282,
	"height" : 188 + GRID_EXTRA,	# [F-15] +21 fuer die Won-Zeile, [F-18] + GRID_EXTRA

	"children" :
	(
		{
			"name" : "board",
			"type" : "board",
			"style" : ("attach",),

			"x" : 0,
			"y" : 0,

			"width" : 282,
			"height" : 188 + GRID_EXTRA,	# [F-15] +21 fuer die Won-Zeile, [F-18] + GRID_EXTRA

			"children" :
			(
				## Title
				{
					"name" : "TitleBar",
					"type" : "titlebar",
					"style" : ("attach",),

					"x" : 8,
					"y" : 8,
 
					"width" : 266,
					"color" : "gray",

					"children" :
					(
						{ "name":"TitleName", "type":"text", "x":133, "y":3, "text":uiScriptLocale.EXCHANGE_TITLE, "text_horizontal_align":"center" },
					),
				},

				## MiddleBar - [F-18] bis unter die Won-Zeile verlaengert (MIDDLE_BAR_LENGTH, vorher 129 px = ein Bild,
				## endete ueber der Won-Zeile): Bilder ungestreckt aneinander, das letzte endet genau am Ende (darf
				## ueberlappen - das Bild ist ueber die ganze Hoehe gleich)
			) + tuple(
				{
					"name" : "Middle_Bar" if i == 0 else "Middle_Bar%d" % (i + 1),
					"type" : "image",

					"x" : 139,
					"y" : 31 + min(i * MIDDLE_BAR_HEIGHT, MIDDLE_BAR_LENGTH - MIDDLE_BAR_HEIGHT),

					"image" : ROOT + "windows/middlebar.sub",
				} for i in range((MIDDLE_BAR_LENGTH + MIDDLE_BAR_HEIGHT - 1) // MIDDLE_BAR_HEIGHT)
			) + (

				## Owner
				{
					"name" : "Owner",
					"type" : "window",

					"x" : 144,
					"y" : 33,

					"width" : 138,	## [C-DESIGN-i] 130 -> 138 (bis 8 px vor den Tafelrand): Platz fuer einen gewachsenen Annehmen-Knopf
					"height" : 151 + GRID_EXTRA,

					"children" :
					(
						{
							"name" : "Owner_Slot",
							"type" : "grid_table",

							"start_index" : 0,

							"x" : 0,
							"y" : 0,

							"x_count" : GRID_X_COUNT,
							"y_count" : GRID_Y_COUNT,
							"x_step" : 32,
							"y_step" : 32,
							"x_blank" : 0,
							"y_blank" : 0,

							"image" : "d:/ymir work/ui/public/slot_base.sub",
						},
						{
							"name" : "Owner_Money",
							"type" : "button",

							"x" : 0,
							"y" : 102 + GRID_EXTRA,

							#"image" : "d:/ymir work/ui/public/parameter_slot_02.sub",

							"default_image" : "d:/ymir work/ui/public/parameter_slot_02.sub",
							"over_image" : "d:/ymir work/ui/public/parameter_slot_02.sub",
							"down_image" : "d:/ymir work/ui/public/parameter_slot_02.sub",

							"children" :
							(
								{
									"name" : "Owner_Money_Value",
									"type" : "text",

									"x" : 59,
									"y" : 2,

									"text" : "1234567",

									"text_horizontal_align" : "right",
								},
							),
						},
						## [F-15] Won
						{
							"name" : "Owner_Won",
							"type" : "button",

							"x" : 0,
							"y" : 123 + GRID_EXTRA,

							"default_image" : "d:/ymir work/ui/public/parameter_slot_02.sub",
							"over_image" : "d:/ymir work/ui/public/parameter_slot_02.sub",
							"down_image" : "d:/ymir work/ui/public/parameter_slot_02.sub",

							"children" :
							(
								{
									"name" : "Owner_Won_Icon",
									"type" : "image",
									"style" : ("not_pick",),

									"x" : 2,
									"y" : 1,

									"image" : "d:/ymir work/ui/game/windows/sw2_won_icon.tga",
								},
								{
									"name" : "Owner_Won_Value",
									"type" : "text",

									"x" : 59,
									"y" : 2,

									"text" : "0",

									"text_horizontal_align" : "right",
								},
							),
						},
						{
							"name" : "Owner_Accept_Light",
							"type" : "button",

							"x" : 62,
							"y" : 101 + GRID_EXTRA,

							"default_image" : "d:/ymir work/ui/game/windows/accept_button_off.sub",
							"over_image" : "d:/ymir work/ui/game/windows/accept_button_off.sub",
							"down_image" : "d:/ymir work/ui/game/windows/accept_button_on.sub",
						},
						{
							"name" : "Owner_Accept_Button",
							"type" : "toggle_button",

							## [C-DESIGN-i] vorher x 85, y 101 (rechts neben dem Licht, nur 1 px Luft): jetzt in der Won-Zeile rechts neben
							## dem Won-Feld, mittig im freien Bereich x 62..138 - dort kann der Knopf mit langem Text wachsen
							"x" : 79,
							"y" : 122 + GRID_EXTRA,

							"text" : uiScriptLocale.EXCHANGE_ACCEPT,

							"default_image" : "d:/ymir work/ui/public/small_button_01.sub",
							"over_image" : "d:/ymir work/ui/public/small_button_02.sub",
							"down_image" : "d:/ymir work/ui/public/small_button_03.sub",
						},
					),
				},

				## Target
				{
					"name" : "Target",
					"type" : "window",

					"x" : 10,
					"y" : 33,

					"width" : 130,
					"height" : 151 + GRID_EXTRA,

					"children" :
					(
						{
							"name" : "Target_Slot",
							"type" : "grid_table",

							"start_index" : 0,

							"x" : 0,
							"y" : 0,

							"x_count" : GRID_X_COUNT,
							"y_count" : GRID_Y_COUNT,
							"x_step" : 32,
							"y_step" : 32,
							"x_blank" : 0,
							"y_blank" : 0,

							"image" : "d:/ymir work/ui/public/slot_base.sub",
						},
						{
							"name" : "Target_Money",
							"type" : "image",

							"x" : 0,
							"y" : 102 + GRID_EXTRA,

							"image" : "d:/ymir work/ui/public/parameter_slot_02.sub",

							"children" :
							(
								{
									"name" : "Target_Money_Value",
									"type" : "text",

									"x" : 59,
									"y" : 2,

									"text" : "1234567",

									"text_horizontal_align" : "right",
								},
							),
						},
						## [F-15] Won
						{
							"name" : "Target_Won",
							"type" : "image",

							"x" : 0,
							"y" : 123 + GRID_EXTRA,

							"image" : "d:/ymir work/ui/public/parameter_slot_02.sub",

							"children" :
							(
								{
									"name" : "Target_Won_Icon",
									"type" : "image",
									"style" : ("not_pick",),

									"x" : 2,
									"y" : 1,

									"image" : "d:/ymir work/ui/game/windows/sw2_won_icon.tga",
								},
								{
									"name" : "Target_Won_Value",
									"type" : "text",

									"x" : 59,
									"y" : 2,

									"text" : "0",

									"text_horizontal_align" : "right",
								},
							),
						},
						{
							"name" : "Target_Accept_Light",
							"type" : "button",

							"x" : 62,
							"y" : 101 + GRID_EXTRA,

							"default_image" : "d:/ymir work/ui/game/windows/accept_button_off.sub",
							"over_image" : "d:/ymir work/ui/game/windows/accept_button_off.sub",
							"down_image" : "d:/ymir work/ui/game/windows/accept_button_on.sub",
						},
					),
				},
			),
		},
	),
}