# [F-05b] Registrierung im Client: Fenster "Konto erstellen" (root/uiregister.py).
# Texte setzt uiregister.py aus locale_game.txt (REGISTER_*), daher hier leer.

BOARD_WIDTH = 300
BOARD_HEIGHT = 236
LABEL_X = 18
SLOT_X = 128
SLOT_WIDTH = 154

window = {
	"name" : "RegisterWindow",
	"x" : 0,
	"y" : 0,
	"style" : ("movable", "float",),
	"width" : BOARD_WIDTH,
	"height" : BOARD_HEIGHT,
	"children" :
	(
		{
			"name" : "Board",
			"type" : "board_with_titlebar",
			"x" : 0,
			"y" : 0,
			"width" : BOARD_WIDTH,
			"height" : BOARD_HEIGHT,
			"title" : "",
			"children" :
			(
				{
					"name" : "Login_Text", "type" : "text", "x" : LABEL_X, "y" : 42, "text" : "",
				},
				{
					"name" : "Login_Slot", "type" : "slotbar", "x" : SLOT_X, "y" : 40, "width" : SLOT_WIDTH, "height" : 18,
					"children" :
					(
						{
							"name" : "LoginValue", "type" : "editline", "x" : 3, "y" : 3, "width" : SLOT_WIDTH - 6, "height" : 18,
							"input_limit" : 16,
						},
					),
				},
				{
					"name" : "Password_Text", "type" : "text", "x" : LABEL_X, "y" : 68, "text" : "",
				},
				{
					"name" : "Password_Slot", "type" : "slotbar", "x" : SLOT_X, "y" : 66, "width" : SLOT_WIDTH, "height" : 18,
					"children" :
					(
						{
							"name" : "PasswordValue", "type" : "editline", "x" : 3, "y" : 3, "width" : SLOT_WIDTH - 6, "height" : 18,
							"input_limit" : 16, "secret_flag" : 1,
						},
					),
				},
				{
					"name" : "Password2_Text", "type" : "text", "x" : LABEL_X, "y" : 94, "text" : "",
				},
				{
					"name" : "Password2_Slot", "type" : "slotbar", "x" : SLOT_X, "y" : 92, "width" : SLOT_WIDTH, "height" : 18,
					"children" :
					(
						{
							"name" : "Password2Value", "type" : "editline", "x" : 3, "y" : 3, "width" : SLOT_WIDTH - 6, "height" : 18,
							"input_limit" : 16, "secret_flag" : 1,
						},
					),
				},
				{
					"name" : "Email_Text", "type" : "text", "x" : LABEL_X, "y" : 120, "text" : "",
				},
				{
					"name" : "Email_Slot", "type" : "slotbar", "x" : SLOT_X, "y" : 118, "width" : SLOT_WIDTH, "height" : 18,
					"children" :
					(
						{
							"name" : "EmailValue", "type" : "editline", "x" : 3, "y" : 3, "width" : SLOT_WIDTH - 6, "height" : 18,
							"input_limit" : 64,
						},
					),
				},
				{
					"name" : "Hint_Text", "type" : "text", "x" : LABEL_X, "y" : 150, "text" : "",
				},
				{
					"name" : "Hint2_Text", "type" : "text", "x" : LABEL_X, "y" : 166, "text" : "",
				},
				{
					"name" : "AcceptButton",
					"type" : "button",
					"x" : - 61 - 5 + 30,
					"y" : BOARD_HEIGHT - 36,
					"horizontal_align" : "center",
					"text" : "",
					"default_image" : "d:/ymir work/ui/public/middle_button_01.sub",
					"over_image" : "d:/ymir work/ui/public/middle_button_02.sub",
					"down_image" : "d:/ymir work/ui/public/middle_button_03.sub",
				},
				{
					"name" : "CancelButton",
					"type" : "button",
					"x" : 5 + 30,
					"y" : BOARD_HEIGHT - 36,
					"horizontal_align" : "center",
					"text" : "",
					"default_image" : "d:/ymir work/ui/public/middle_button_01.sub",
					"over_image" : "d:/ymir work/ui/public/middle_button_02.sub",
					"down_image" : "d:/ymir work/ui/public/middle_button_03.sub",
				},
			),
		},
	),
}
