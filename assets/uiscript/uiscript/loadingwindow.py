import uiScriptLocale

window = {
	"name" : "LoginWindow",
    # MR-15: FIx loading background for Arabic
	"style" : ("movable", "ltr",),
    # MR-15: -- END OF -- Fix loading background for Arabic

	"x" : 0,
	"y" : 0,

	"width" : SCREEN_WIDTH,
	"height" : SCREEN_HEIGHT,

	"children" :
	(
		## Board
		{
			"name" : "BackGround",
			"type" : "expanded_image",

			"x" : 0,
			"y" : 0,

			"image" : "d:/ymir work/ui/intro/pattern/Line_Pattern.tga",

			"x_scale" : float(SCREEN_WIDTH) / 800.0,
			"y_scale" : float(SCREEN_HEIGHT) / 600.0,
		},
		{ 
			"name":"ErrorMessage", 
			"type":"text", "x":10, "y":10, 
			"text": uiScriptLocale.LOAD_ERROR, 
		},
		{
			"name" : "GageBoard",
			"type" : "window",
			"style" : ("ltr",),
			"x" : float(SCREEN_WIDTH) * 400 / 800.0 - 200,
			"y" : float(SCREEN_HEIGHT) * 500 / 600.0 ,
			"width" : 400, 
			"height": 80,

			"children" :
			(
				## [C-DESIGN-a] StarWorld 2: Glutring statt Zahnrad, Ladebalken rot -> gold
				{
					"name" : "BackGage",
					"type" : "ani_image",


					"x" : 0,
					"y" : 0,

					"delay" : 1,

					"images" :
					(
						"d:/ymir work/ui/intro/loading/sw2_spin_00.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_01.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_02.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_03.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_04.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_05.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_06.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_07.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_08.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_09.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_10.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_11.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_12.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_13.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_14.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_15.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_16.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_17.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_18.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_19.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_20.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_21.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_22.tga",
						"d:/ymir work/ui/intro/loading/sw2_spin_23.tga",
					)
				},
				{
					"name" : "BackGage",
					"type" : "expanded_image",

					"x" : 70,
					"y" : 25,

					"image" : "d:/ymir work/ui/intro/loading/sw2_gauge_empty.tga",
				},
				{
					"name" : "FullGage",
					"type" : "expanded_image",

					"x" : 70,
					"y" : 25,

					"image" : "d:/ymir work/ui/intro/loading/sw2_gauge_full.tga",
				},
				## [C-DESIGN-h] Stern aus dem Logo als Kopf des Ladebalkens (31x21, introloading.py setzt x ans Ende der Fuellung)
				{
					"name" : "GageHead",
					"type" : "image",
					"style" : ("not_pick",),

					"x" : 70 - 15,
					"y" : 25 + 14 - 10,

					"image" : "d:/ymir work/ui/intro/loading/sw2_gauge_star.tga",
				},
			),
		},
	),
}
