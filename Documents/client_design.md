# Client-Design „StarWorld 2“ – Bestandsaufnahme, Phase 1, Plan Phase 2+

> Schritt `cl:[C-DESIGN-a]` (27.12.2026). Auftrag Projektinhaber (27.12.2026 01:02): „Ich möchte das Design des Clients an die homepage anpassen, bitte bereite dies vor/setzte um wenn du kannst“.
> Vorbild: die StarWorld-2-Website (nicht im Repo; Stylesheet `public/assets/css/style.css`). Abkürzungen: `cl:` = `m2dev-client`, `src:` = `m2dev-client-src`.
> Phase 1 ist umgesetzt (Login, Ladebildschirm, Fenstertitel, Programmsymbol). Phase 2 ist umgesetzt (`[C-DESIGN-b]`…`[C-DESIGN-g]`, Stand: Kap. 4.5; Windows-Prüfung Kap. 3.2); Logo-Stern und Drachen-Münze `[C-DESIGN-h]` Kap. 4.6; Auftrag Projektinhaber 27.12.2026 03:40 „erst die Sicherheitfixes, anschließend Phase 2 des Designs starten“.

## Inhalt
1. Bestandsaufnahme – woher der Client sein Aussehen bekommt
2. Phase 1 – umgesetzt
3. Was der Projektinhaber unter Windows bauen und prüfen muss
4. Phase 2+ – Plan (Farben, Schrift, Asset-Liste, Schritte, Aufwand)
5. Werkzeuge (`src:tools/design/`)

---

## 1. Bestandsaufnahme

### 1.1 Kette vom Bild bis zum Bildschirm

| Stufe | Wo | Was passiert |
|---|---|---|
| Quellordner | `cl:assets/<pack>/ymir work/...` | Bilder liegen in Pack-Ordnern; die UI-Bilder fast alle in `cl:assets/ETC/ymir work/ui/`, Ladebilder in `cl:assets/uiloading/ymir work/uiloading/`, sprachabhängige Bilder in `cl:assets/locale/locale/<xx>/ui/` |
| Packen | `cl:assets/pack.py` → `PackMaker.exe` (`src:src/PackMaker/main.cpp` Z. 75–82) | Ordner → `../pack/<ordner>.pck`; relativer Pfad `ymir work/…` wird zu `d:/ymir work/…`, alles klein geschrieben. Gleicher Inhalt wird dedupliziert |
| Pack-Liste | `src:src/UserInterface/UserInterface.cpp` Z. 46 ff. (`packFiles`) | **Feste Liste** der Packs, die der Client lädt (`root.pck` zuerst, dann u. a. `locale`, `uiscript`, `ETC`, `uiloading`). Neue Dateien in **bestehenden** Ordnern brauchen keine Änderung; ein **neuer** Pack-Ordner muss hier eingetragen werden (C++-Build) |
| Pfad-Normalisierung | `src:src/PackLib/PackManager.cpp` `NormalizePath` Z. 100 | `\` → `/`, klein |
| Ressourcen-Typen | `src:src/ScriptLib/Resource.cpp` Z. 92–97 | `.sub` (Teilbild), `.dds`, `.jpg`, `.tga`, `.bmp`, `.png` → Bild |
| Bild laden | `src:src/EterLib/GrpImageTexture.cpp` `CreateFromMemoryFile` Z. 197–205 | Reihenfolge **DDS** (DirectXTex-Lader, `DDSTextureLoader9`) → **stb_image** (JPG/PNG/TGA/BMP …, immer RGBA; 4 Kanäle → `A8R8G8B8`, sonst `X8R8G8B8`) → D3DX (`D3DX_DEFAULT_NONPOW2`). **Keine Zweierpotenz nötig** – der Bestand nutzt schon z. B. 41×40, 293×40, 285×521 TGA |
| Teilbild `.sub` | `src:src/EterLib/GrpSubImage.cpp` `OnLoad` Z. 65 ff. | Textdatei: `title subImage`, `version`, `image "<datei>"`, `left/top/right/bottom` (Pixel-Rechteck im Atlas). `version 1.0`: Atlas relativ zum Suchpfad (`d:/ymir work/ui/`, z. B. `public.dds`, `severflags_01.dds`); `version 2.0`: Atlas im Ordner der `.sub` (z. B. `intro/login/login.jpg` 1024×1024 mit Rechteck 1024×768). Neue Phase-1-Bilder verwenden **keine** `.sub`, sondern direkte TGA/JPG-Pfade |
| Fenster-Layouts | `cl:assets/uiscript/uiscript/*.py` (RTL: `cl:assets/locale/locale/ae/ui/*.py`) | Python-Dicts; `ui.PythonScriptLoader.LoadScriptFile` (`cl:assets/root/ui.py` Z. 2839) führt sie mit `SCREEN_WIDTH`/`SCREEN_HEIGHT` aus. Positionen → `int()` (`LoadDefaultData` Z. 3100), `expanded_image` kennt `x_scale/y_scale` (Skalierung um die linke obere Ecke), `rect`, `x_origin/y_origin`; Kinder können `"style" : ("not_pick",)` tragen |
| Basisklassen | `cl:assets/root/ui.py` | `Board` Z. 1798 (`pattern/board_*`, 32er Ecken), `BoardWithTitleBar` Z. 1895, `TitleBar` Z. 1616 (`pattern/titlebar_*`), `ThinBoard` Z. 1937 (`pattern/thinboard_*` 16×16 + schwarze Fläche 51 %), `HorizontalBar` Z. 1687, `Gauge` Z. 1732, `ScrollBar` Z. 2031, `Button` Z. 1004 |
| Tooltips | `cl:assets/root/uitooltip.py` `ToolTip(ui.ThinBoard)` Z. 79 | Farben als Klassenkonstanten (Z. 86–102: Titel `#F2E7C1`, normal `#C2C2C2`, positiv `#8AB98E`, negativ `#E67976`) |
| Texte/Schrift | `locale_game.txt` `UI_DEF_FONT Tahoma:12`, `UI_DEF_FONT_LARGE Tahoma:14`, `UI_DEF_FONT_SMALL Tahoma:9` (alle 17 Sprachen) → `cl:assets/root/ui.py` Z. 31 `app.SetDefaultFontName` → `src:src/UserInterface/GameType.cpp` `DefaultFont_SetName` (`<name>:<größe>.fnt`) → `GrpText`/`GrpFontTexture` → `src:src/EterLib/FontManager.cpp` | **FreeType 2.15**; `ResolveFontPath` (Z. 98) sucht `<name>.ttf` (bzw. `.ttc`) zuerst in **`fonts/`** neben der `Metin2.exe` (Z. 113), dann in `C:\Windows\Fonts`. Feste Zuordnungen für Tahoma/Arial/Verdana/Gulim usw. (Z. 63 ff.) |
| Textfarben in Layouts | `ui.py` `LoadElementText` | `"r","g","b"` (0..1) oder `"color"` (gepackt). Gepackte Werte ≥ `0x80000000` gehen über `PyTuple_GetInteger` → `PyLong_AsLong` (32 Bit unter Windows) – deshalb nutzt Phase 1 für Texte `r/g/b` (s. TODO-Prüfpunkt) |
| Fenstertitel | `cl:assets/root/prototype.py` Z. 29 `app.Create(localeInfo.APP_TITLE, …)` → `src:src/UserInterface/PythonApplication.cpp` Z. 709/733 → `CMSWindow::Create` (`src:src/EterLib/MSWindow.cpp` Z. 63, `CreateWindowW`) | Text aus `cl:assets/root/localeinfo.py` Z. 7 (`APP_TITLE`), von keiner `locale_game.txt` überschrieben |
| Programmsymbol | `src:src/UserInterface/UserInterface.rc` `IDI_METIN2 ICON` → `PythonApplication.cpp` Z. 733 `LoadIcon(IDI_METIN2)` | Symbol der `.exe` und des Fensters; Versionsinfo und `STRINGTABLE` in derselben `.rc` |

### 1.2 Bildschirme und ihre Quellen

| Bildschirm | Python | Layout | Bilder (Auswahl) |
|---|---|---|---|
| Login + Server-/Kanalwahl | `cl:assets/root/intrologin.py` (Sprachwahl `uilocaleselector.py` [F-04a], Registrieren `uiregister.py` [F-05b]) | `uiscript/loginwindow.py` (RTL `locale/ae/ui/loginwindow.py`) | **Phase 1 neu:** `ETC/ymir work/ui/intro/login/sw2_*`; Flaggen `intro/login/server_flag_<xx>.sub` → `severflags_01.dds`; Bildschirmtastatur `intro/login/vkey/key_*.tga` |
| Reichswahl | `introempire.py` | `uiscript/selectempirewindow.py` | `intro/empire/*.sub` → `introempire.dds` (512×1024, DXT3), `intro/select/*`, `intro/pattern/*` |
| Charakterwahl | `introselect.py` | `uiscript/selectcharacterwindow.py` | Hintergrund `intro/select/select.sub` → `select.jpg` (1024×1024, Rechteck 1024×768, **verzerrt** auf den Bildschirm skaliert), Klassennamen `locale/<xx>/ui/select/name_*.sub`, Pfeile `intro/select/*_button_0x.sub` → `introselect.dds` |
| Charaktererstellung | `introcreate.py` | `uiscript/createcharacterwindow.py` | `game/windows/*`, `intro/select/*` |
| Laden | `cl:assets/root/introloading.py` | `uiscript/loadingwindow.py` | **Phase 1 neu:** `uiloading/ymir work/uiloading/starworld2/loading0..2.jpg`, `intro/loading/sw2_*` |
| Spiel: Fenster | `interfacemodule.py`, `ui*.py` | `uiscript/inventorywindow.py`, `characterwindow.py`, `systemdialog.py` … | `pattern/board_*`, `pattern/titlebar_*`, `game/windows/*` (133 Dateien), `public.dds` (256×512, DXT3, Knöpfe/Slots/Ziffern), `windows.dds` (512×512, DXT3) |
| Spiel: Taskleiste | `uitaskbar.py` | `uiscript/taskbar.py` (+ Saisonvarianten `taskbar_easter/haloween/valentine.py`) | `game/taskbar/*` (76 Dateien), `pattern/taskbar_base.tga` (256×37), `ui/taskbar.tga` (512×256) |
| Spiel: HUD | `game.py`, `uiaffectshower.py`, `uiminimap.py`, `uitarget.py` | `uiscript/minimap.py`, `gamewindow.py`, `energybar.py` | `minimap.dds`, `pattern/hpgauge`, `spgauge`, `stgauge`, `gauge_*.tga` (16×8) |
| Chat | `uichat.py` | – (Code) | `pattern/chat_bar_*.tga` (64×32), `pattern/chatlogwindow_titlebar_*` |
| Tooltips | `uitooltip.py` | – (Code) | `pattern/thinboard_*` + Farbkonstanten |
| Mauszeiger | `.rc` `IDC_CURSOR_*` (`src:src/UserInterface/Cursors/*.cur`) und `ETC/ymir work/ui/cursor.dds` | – | unverändert |

### 1.3 Befunde beim Lesen (nur dokumentiert, nicht geändert)
- Login-Hintergrund, Lade- und Charakterwahl-Bild wurden **nicht seitentreu** skaliert (`x_scale = W/1024`, `y_scale = H/768` bzw. `W/800`, `H/600`) → bei 16:9 gestreckt. Phase 1 behebt das für Login und Laden; Charakterwahl in Phase 2.
- `loginwindow.py` hatte den Hintergrund doppelt (`bg1` und `bg2`, gleiche Datei) – Phase 1 nutzt nur noch ein Bild.
- `introloading.py` teilte durch `GetWidth()` ohne Prüfung (bei fehlendem Bild `ZeroDivisionError`) – Phase 1 prüft vorher.
- Seit [F-05b] ragte der Knopf „Registrieren“ (y 104 + 21) aus der 107 px hohen Login-Tafel und lag über der Bildschirmtastatur – Phase 1: Tafel 132 px, Login-/Verbindungstafel 24 px höher.
- In `ETC/ymir work/ui/intro/login/` liegen weiter unbenutzte Teilbilder (`metin2_logo_1/2.sub`, `copyright.sub`, `background_alpha.sub` → `intrologin.dds`), in `intro/loading/` die alten `00–23.sub`, `gauge_*.sub`, `loading.sub` → `introloading.dds` (jetzt unbenutzt). Aufräumen in Phase 2.

---

## 2. Phase 1 – umgesetzt (`cl:[C-DESIGN-a]`)

### 2.1 Login-Bildschirm
- **Hintergrund** `cl:assets/ETC/ymir work/ui/intro/login/sw2_login_bg.jpg` (1920×1080, eigener Rauch + Körnung + Glut, Pagode und Bergkette aus dem Original-Logo des Inhabers weich eingeblendet). Skalierung in `uiscript/loginwindow.py` (Kopf, `SW2_BG_*`): einheitlicher Faktor `max(W/1920, H/1080)`, mittig, überstehende Ränder werden abgeschnitten → **keine Verzerrung** bei 4:3, 16:10, 16:9, 21:9.
- **Logo** `sw2_logo_l.tga` (1024×484) ab Bildschirmhöhe 900, sonst `sw2_logo_s.tga` (512×242) – aus dem freigestellten Original-Logo. Platz zwischen Sprachleiste (y 20–55) und Serverliste (`H-472`); Höhe höchstens 40 % des Bildschirms, nie über 100 % (groß) hochskaliert. Ergebnis (gerechnet): 1024×768 465×220 px, 1280×720 364×172 px, 1920×1080 914×432 px, 2560×1440 1024×484 px.
- **Tafeln**: `sw2_loginboard.tga` (208×132, ersetzt `loginwindow.sub`) mit zwei Eingabefeldern; `sw2_panel_server.tga` (375×400), `sw2_panel_connect.tga` (208×30), `sw2_panel_vkey.tga` (564×254) liegen als erstes Kind (`not_pick`) über der `ThinBoard`-Fläche. Fast schwarz (`#0b0a09`, 86 %), Rand `#34302d`, goldene Haarlinie oben, rote Eckmarken.
- **Knöpfe** (88×21 bzw. 43×21, je normal/über/gedrückt): `sw2_btn_red_0x.tga` (Verbinden, Server-OK), `sw2_btn_dark_0x.tga` (Beenden, Registrieren, Server-Beenden), `sw2_btn_small_0x.tga` (Wählen). Über-Zustand der dunklen Knöpfe mit rotem Strich wie die Website-Navigation.
- **Bildschirmtastatur**: die 18 Dateien `intro/login/vkey/key_*.tga` in **gleicher Größe** ersetzt (dunkel, Silber-Symbole für @, Umschalt, Eingabe, Rücktaste); Beschriftung in `intrologin.py` Z. 553 jetzt Silber statt Schwarz.
- **Texte**: Beschriftungen Silber `#d9d6d0`, Titel „Server wählen“ `#f4f2ee`, Eingabetext `#e4ddd2`; Trennlinien der Serverliste `#4a443e`/`#0b0a09`.
- **Unverändert**: alle Namen/Funktionen (`GetChild`), Sprachwahl [F-04a] (Leiste oben, Flaggen), Knopf Registrieren [F-05b], Server-/Kanalliste, RTL-Variante (gleiche Änderungen in `locale/ae/ui/loginwindow.py`, RTL-Stile erhalten).
- Entfernt (unbenutzt geworden, in der git-Historie): `intro/login/login.jpg`, `login.sub`, `login.dds`, `loginwindow.sub`.

### 2.2 Ladebildschirm
- 3 eigene Bilder `cl:assets/uiloading/ymir work/uiloading/starworld2/loading0.jpg` (Original-Logo des Inhabers, unten abgedunkelt), `loading1.jpg` (Rauch, großer Drachenkopf, Schriftzug), `loading2.jpg` (Pagode/Berge, Schriftzug oben, roter Schimmer) – je 1920×1080. Zufallsauswahl und seitentreue Skalierung in `cl:assets/root/introloading.py` Z. 79 ff.
- Ladeanzeige: `intro/loading/sw2_spin_00..23.tga` (70×74, Glutring statt Zahnrad), `sw2_gauge_empty.tga`/`sw2_gauge_full.tga` (336×30, Balken rot → gold) in `uiscript/loadingwindow.py`.
- Entfernt: die 23 Metin2-Ladebilder (`uiloading/.../base`, `grotto`, `catacomb`, `dark_dragons`, `purgatory`, `sura_with_whitehorse.jpg`, ≈ 11 MB).

### 2.3 Fenstertitel, Symbol, Versionsinfo
- Fenstertitel `StarWorld 2`: `cl:assets/root/localeinfo.py` Z. 7 (`APP_TITLE`, vorher `METIN2`).
- Programmsymbol `src:src/UserInterface/starworld2.ico` (Drachenkopf aus dem Website-Symbol `icon-512.png`, 16/24/32/48/64/128/256 px) statt `metin2.ico`; `UserInterface.rc`: `IDI_METIN2` → `starworld2.ico`, `FileDescription`/`ProductName` „StarWorld 2“, `IDS_APP_NAME` „StarWorld 2“; `StdAfx.h` `APP_NAME` (unbenutzt) angeglichen; Titel des Neustart-Hinweises `Locale.cpp` Z. 175 „StarWorld 2“. `CompanyName`, `InternalName`, `OriginalFilename` und der Datenordner `%TEMP%/Metin2` (`PythonApplicationWebPage.cpp`) bewusst unverändert.

### 2.4 Prüfung (Linux)
- Vorschau-**Simulation** (Pillow, Positionen aus den uiscript-Dateien, echte Bilddateien, DejaVu statt Tahoma): `/tmp/cdesign/preview/` – `login_neu_{server,login}_{1920x1080,1280x720}.png`, `login_neu_login_{2560x1440,1024x768}.png`, `login_vorher_login_1920x1080.png`, `loading0_1920x1080.png`, `loading1_1920x1080.png`, `loading2_1280x720.png`. **Kein echter Client.**
- `check_assets.py`: 64 Bildpfade aus `loginwindow.py` (beide), `loadingwindow.py` und `introloading.py` für 6 Auflösungen aufgelöst – alle vorhanden; alle TGA Typ 2, 32 Bit, 8 Bit Alpha; JPG baseline 1920×1080; ICO 7 Größen.
- `py_compile` aller geänderten Python-Dateien; `pyflakes`: keine neue Meldungsart (nur weniger `SCREEN_WIDTH/HEIGHT`-Falschmeldungen in `loginwindow.py`, die anderen Dateien unverändert).

---

## 3. ⚑ Projektinhaber – Windows

1. **Neue `Metin2.exe`** aus dem CI-Artefakt (Symbol, Versionsinfo).
2. **Packs neu bauen:** `cd assets` → `python pack.py root`, `python pack.py uiscript`, `python pack.py locale`, `python pack.py ETC`, `python pack.py uiloading` (oder `--all`).
3. **Sichtprüfung** bei 1280×720, 1920×1080 und – falls möglich – 2560×1440 bzw. 1024×768 (Fenstermodus reicht):
   - Login: Hintergrund unverzerrt, Logo mittig zwischen Flaggenleiste und Tafeln, nichts überdeckt; Serverliste lesbar; Knöpfe zeigen Über/Gedrückt; Tastatur-Beschriftung silbern lesbar; „Registrieren“ unter Verbinden/Beenden über der Tastatur; Arabisch (`ae`) einmal prüfen.
   - Laden: Bild füllt den Schirm ohne Verzerrung, Glutring dreht sich, Balken läuft rot → gold.
   - Fenstertitel „StarWorld 2“, Symbol in Taskleiste/Explorer (ggf. Symbol-Cache: Datei umbenennen).
   - `syserr.txt`: keine `CreateFromMemoryFile`- oder `LoadScriptFile`-Fehler, keine `OverflowError`/`SystemError`.
4. Bei Abweichungen: Positionen im Kopf von `uiscript/loginwindow.py` (`SW2_LOGO_TOP`, Faktor `0.40`, Tafel-y `SCREEN_HEIGHT - 434`) anpassen.

### 3.2 Phase 2 – je Schritt (zusätzlich zu Punkt 1–4 oben)

| Schritt | Packs neu bauen | Was ansehen |
|---|---|---|
| `[C-DESIGN-b]` | `ETC`, `locale`, `root` | Inventar, Charakterfenster, Optionen, Handel, Lager: Rahmen ohne sichtbare Nähte bei verschiedenen Breiten/Höhen (Fenster mit Größenänderung, z. B. Chatprotokoll/Gildenfenster), rote Eckmarken nur links oben/rechts unten; Titelleiste mit rotem Strich, Schließen-Knopf sitzt in der Vertiefung; **Arabisch (`ae`)**: Knopf links, Strich gespiegelt; Tooltip (Gegenstand, Fertigkeit) dunkel und gut lesbar, Boni blau, Preise gold; Ziel-HP-Balken (`ui.Gauge`), Bildlauf-Griff, Eingabefelder (SlotBar) eingelassen; Auswahl in Listen rot statt blau; `syserr.txt` |
| `[C-DESIGN-c]` | `ETC` | alle Dialoge mit Knöpfen (Optionen, Systemmenü, Frage-/Eingabe-Dialoge, Handel, Shop): Knöpfe dunkel, Über-Zustand mit rotem Strich, gedrückt dunkler, Beschriftung lesbar; Schließen-× (über: rot); Bildlauf-Pfeile/-Griffe; Inventar-/Lager-Slots quadratisch dunkel, Symbole darauf gut sichtbar; Schnellleiste: Deckel über Fertigkeiten (über: gold, gesperrt: abgedunkelt); Wertefelder im Charakterfenster; Gilden-Haken; Ziffern und Abklingzeit-Effekte **unverändert** |
| `[C-DESIGN-d]` | `ETC`, `uiscript`, `locale` | Charakterwahl bei 1280×720, 1920×1080, 1024×768 (und 21:9, falls vorhanden): Hintergrund unverzerrt, **Figuren stehen im warmen Lichtkreis** auf dem Steinboden, Pfeile (roter Pinselstrich) links/rechts unter der Figur, Über/Gedrückt sichtbar; Charaktererstellung gleich; Reichswahl: Titel nicht gestreckt, Karte erdfarben, gewähltes Reich in Rot/Gold/Blau mit Silberrand, Pfeile, Leisten oben/unten; `ae` einmal ansehen |
| `[C-DESIGN-e]` | `ETC`, `root` | Taskleiste bei 1280×720 und 1920×1080: Grund durchgehend ohne Naht, Leisten-Tafel links (Kugel sitzt in der Fassung, HP rot/SP blau/Ausdauer gold liegen genau in den Rinnen, Glanz läuft), EXP-Kugeln füllen sich, Maus-/Menü-Knöpfe silbern mit sichtbarem Über/Gedrückt, Schnellleiste und F-Tasten-Ziffern; Chat: Ziehleiste mit roten Rauten (ziehen ändert die Höhe wie bisher), Hintergrund dunkel-warm, Chatprotokoll-Fenster (Kopf, Schließen-×, Größe ändern) |
| `[C-DESIGN-f]` | `root`, `locale` + Ordner **`fonts/`** neben der `Metin2.exe` | Fenstertitel (Inventar, Charakter, Optionen, Handel, Lager, Gilde …) in Cinzel, silbern, mittig, nicht abgeschnitten; lange Titel (z. B. „Privaten Laden einrichten“) in Tahoma; Sprachen `ru`/`gr`/`ae` Tahoma; **Gegenprobe:** `fonts/` kurz umbenennen → Titel erscheinen in Tahoma (kein leerer Titel); `syserr.txt` ohne `FT_New_Face failed` |
| `[C-DESIGN-g]` | `ETC`, `metin2_patch_w21_etc`, `metin2_patch_dss_box` | Inventar: Ausrüstungs-Puppe dunkel mit silbernem Umriss, Gegenstände darauf gut sichtbar; Reiter I/II (aktiv: roter Strich); Charakterfenster: Statuspunkte-Plus rot, Minus silbern, Gesichtsrahmen; Fertigkeitsfenster-Reiter; Ausrüstung eines anderen Spielers ansehen; Login/Laden/Charakterwahl laufen weiter ohne `syserr`-Fehler (35 alte Dateien entfernt) |
| `[C-DESIGN-h]` | `ETC`, `uiscript`, `locale`, `root` | **Stern:** Titelleiste eines Fensters (Inventar, Optionen …) – kleiner Lichtstern am linken Anfang des roten Strichs, nicht über dem Titel; `ae`: rechts; Login: Maus über „Verbinden“ → Glanzstern oben rechts auf dem roten Knopf; Ladebildschirm: Stern läuft mit dem Ende des Ladebalkens mit. **Itemshop-Münze** unten links: goldener Drache auf dunkler Münze mit Goldring, sitzt mittig in der Fassung; Glanz läuft, Stern blitzt; Maus darüber → heller, Stern pulsiert; Klick öffnet weiter den Itemshop; Saison-Taskleisten unverändert; `syserr.txt` ohne Fehler zu `mall/sw2_over_*.sub`, `sw2_gauge_star.tga` |
| `[F-15]` (Won) | `root`, `uiscript`, `locale`, `ETC` + neue `Metin2.exe` **mit neuem Server** | **Inventar** (1280×720, 1920×1080): Fenster 22 px höher, unten Yang-Zeile und darunter Won-Zeile mit rotem Sternsymbol, Zahl „1.234 Won“ rechtsbündig, nichts abgeschnitten, Tooltip über dem Won-Feld; `ae` einmal ansehen. **Handel**: unter jedem Yang-Feld ein Won-Feld mit Symbol, Klick auf das eigene öffnet „Won anbieten“. **Privatladen einrichten**: Gegenstand ablegen → Dialog mit Won- und Yang-Feld (Tab wechselt), Zeile „Verkaufspreis: 10 Won 5.000.000 Yang“; Tooltip/Kauffrage beim Käufer zeigt denselben Preis in Gold. `syserr.txt` ohne `LoadScriptFile`-Fehler |

---

## 4. Phase 2+ – Plan

### 4.1 Farbpalette (aus `style.css :root` der Website)

| Name | Hex | Client-Verwendung |
|---|---|---|
| `--ink` | `#0b0a09` | Fensterflächen (86–92 % deckend), Hintergrund |
| `--rule` | `#34302d` | Rahmen, Trennlinien (hell: `#4a443e`) |
| `--text` | `#e4ddd2` | Fließtext, Eingaben |
| `--muted` | `#a39a8c` | Nebentext, Über-Rand dunkler Knöpfe |
| `--faint` | `#7a7166` | deaktiviert, Unterkante der Eingabefelder |
| `--silver` / `--silver-hi` | `#d9d6d0` / `#f4f2ee` | Beschriftungen / Titel |
| `--gold` / `--gold-hi` | `#d7a64a` / `#f0c46a` | sparsam: Haarlinien, Ladebalken-Ende, besondere Titel (Tooltip `SPECIAL_TITLE_COLOR`) |
| `--red` / `--red-hi` | `#c8231b` / `#e8473a` | Hauptknöpfe, aktiver Reiter, Auswahl, Eckmarken |
| `--jade` | `#5fbf8f` | positive Werte (statt `#8AB98E`) |
| Reiche | Shinsoo `#c8231b`, Chunjo `#d9a62a`, Jinno `#3d7fd0` | Reichsfarben in Reichswahl/Namen |

### 4.2 Schrift
- **Vorschlag:** Titel (Fenstertitel, Charakterwahl, Ladebildschirm-Texte) **Cinzel**, Fließtext bleibt **Tahoma** (gut lesbar bei 12 px, alle Schriftsysteme). Alegreya nur, falls Fließtext später serifig werden soll (bei 12 px weniger lesbar – vorher testen).
- **Lizenz:** Cinzel (© 2020 The Cinzel Project Authors) und Alegreya (© 2011 The Alegreya Project Authors) stehen unter der **SIL Open Font License 1.1** (Lizenztexte liegen der Website bei). Die OFL erlaubt ausdrücklich das Bündeln/Einbetten in Software, auch kommerziell; Bedingungen: Lizenztext mitliefern (z. B. `fonts/Cinzel-OFL.txt`), die Schrift nicht allein verkaufen, veränderte Fassungen nicht unter einem reservierten Namen weitergeben. → Für den Client unproblematisch.
- **Umgesetzt in `[C-DESIGN-f]`** (DONE). **Laden im Client:** keine Code-Änderung nötig – `fonts/cinzel.ttf` neben die `Metin2.exe` legen (FreeType, `ResolveFontPath` sucht `fonts/<name>.ttf`), im Python z. B. `SetFontName("Cinzel:16")` bzw. neuer Schlüssel `UI_TITLE_FONT Cinzel:16` in allen `locale_game.txt`. `fonts/` liegt **nicht** im Pack – in den Client-Ordner bzw. Installer/Patcher aufnehmen.
- **Achtung Zeichenvorrat:** Die Website-Dateien sind Teilmengen (`cinzel.woff2` 212, `alegreya.woff2` 219 Zeichen; z. B. ő ş ț č ř ł Ž Ж λ ع fehlen) und variable WOFF2. Für den Client die **vollständigen TTF** aus den Upstream-Projekten (Adressen in den OFL-Dateien) nehmen, die Abdeckung mit `fontTools` prüfen und eine feste Stärke ausschneiden (`fontTools.varLib.instancer`, z. B. wght 700 → `cinzel bold.ttf`, Name „Cinzel Bold“). Für `ru`, `gr`, `ae` (und Zeichen außerhalb der Abdeckung) Titel weiter in Tahoma – Auswahl über `UI_TITLE_FONT` je Sprache.

### 4.3 Asset-Liste Phase 2 (Pfade unter `cl:assets/ETC/ymir work/ui/`, Größen = Bestand, gleiche Größe beibehalten)

| Gruppe | Dateien | Größe/Format | Wirkung |
|---|---|---|---|
| Fensterrahmen | `pattern/board_corner_{lefttop,righttop,leftbottom,rightbottom}.tga`, `pattern/board_line_{left,right,top,bottom}.tga`, `pattern/board_base.tga` | 32×32, 32×128/128×32, 128×128 TGA | **alle** `Board`-Fenster (Inventar, Charakter, Optionen …) |
| Titelleiste | `pattern/titlebar_{left,center,right}.tga` (+ RTL `locale/ae/ui/pattern/titlebar_*.tga`) | 32×32 TGA | alle `BoardWithTitleBar` |
| Dünne Tafel | `pattern/thinboard_corner_*.tga`, `pattern/thinboard_line_*.tga`; `ui.ThinBoard.BOARD_COLOR` | 16×16 TGA | Tooltips, Sprachleiste, Dialoge |
| Leisten/Balken | `pattern/horizontalbar_*.tga` (32×32), `pattern/gauge_slot_*.tga`, `pattern/gauge_{red,blue,pink,purple}.tga` (16×8), `pattern/scrollbar_*.tga` (16×4) | TGA | Überschriftsbalken, HP/SP-Leisten, Bildlauf |
| Knöpfe/Slots | `public.dds` (256×512, **DXT3**, Atlas, Rechtecke in `public/*.sub`) | DDS | alle `large/middle/small_button`, Slots, Häkchen, Ziffern |
| Fensterteile | `windows.dds` (512×512, DXT3) + `game/windows/*` (133 Dateien) | DDS/TGA/SUB | Inventar-, Charakter-, Reiterbilder |
| Taskleiste | `pattern/taskbar_base.tga` (256×37), `taskbar.tga` (512×256), `game/taskbar/*` (76) | TGA/SUB | Taskleiste, Schnellleiste (+ 3 Saison-Layouts) |
| Chat | `pattern/chat_bar_*.tga` (64×32), `pattern/chatlogwindow_titlebar_*` | TGA | Chat-Eingabe, Chatprotokoll |
| Charakterwahl | `intro/select/select.jpg` (1024×1024), `introselect.dds` (512×256, Pfeile), `locale/<xx>/ui/select/name_*.sub` | JPG/DDS | neues 16:9-Bild (1920×1080 JPG direkt), seitentreue Skalierung wie Login in `uiscript/selectcharacterwindow.py` (+ `ae`) |
| Reichswahl/Erstellung | `introempire.dds` (512×1024), `intro/empire/*.sub`, `uiscript/selectempirewindow.py`, `createcharacterwindow.py` | DDS | Reichskarten in den Website-Reichsfarben |
| Aufräumen | unbenutzte `intro/login/{metin2_logo_*,copyright,background_alpha}.sub`, `intrologin.dds`, `intro/loading/{00..23,gauge_*,loading}.sub`, `introloading.dds` | – | kleiner Pack |

Werkzeuge: TGA mit Pillow (unkomprimiert, 32 Bit); DDS: **nicht** mit Pillow 13 schreiben (DXT3-Alpha fehlerhaft, s. DONE `[C-DESIGN-c]`) – eigener Kodierer `gen_assets.write_dxt3` – Atlas dekodieren, Rechtecke aus den `.sub`-Dateien gezielt neu zeichnen, wieder als DXT3 speichern. Vorher/Nachher immer über `tools/design/preview.py`-artige Simulation und unter Windows prüfen.

### 4.4 Schritte (je ein Unterschritt, einzeln abnehmbar)

| Schritt | Inhalt | Packs | Aufwand* |
|---|---|---|---|
| `[C-DESIGN-b]` | Rahmen/Titelleiste/ThinBoard/Balken (Tabelle oben, Zeilen 1–4) + Tooltip-Farben (`uitooltip.py` Z. 86–102 auf Palette) | `ETC`, `root` | 0,5–1 Tag |
| `[C-DESIGN-c]` | `public.dds`-Knöpfe (rot/dunkel wie Login), Slots dunkler | `ETC` | 1 Tag |
| `[C-DESIGN-d]` | Charakterwahl + Reichswahl + Erstellung (16:9-Hintergründe, seitentreue Skalierung, Knöpfe) | `ETC`, `uiscript`, `locale` | 1–1,5 Tage |
| `[C-DESIGN-e]` | Taskleiste, Chat, HUD-Leisten (HP rot `#c8231b`, SP blau `#3d7fd0`, Ausdauer gold) | `ETC` | 1 Tag |
| `[C-DESIGN-f]` | Schrift Cinzel für Titel (TTF + Lizenz in `fonts/`, Schlüssel `UI_TITLE_FONT`, Fenstertitel/Charakterwahl) | `locale`, `root` + Client-Ordner | 0,5 Tag |
| `[C-DESIGN-g]` | Inventar/Charakterfenster-Detailbilder (`windows.dds`, `game/windows/*`), Aufräumen | `ETC` | 1–2 Tage |

\* Schätzung inkl. Simulation; jeder Schritt braucht danach einen Windows-Sichttest.

### 4.5 Stand Phase 2

| Schritt | Stand | Commits | Vorschau (Simulation, nicht im Repo) |
|---|---|---|---|
| `[C-DESIGN-b]` | **erledigt 27.12.2026** – 36 Bilder in `pattern/` (+ `ae`-Titelleiste), `ui.py` (`HexColor`, ThinBoard-Fläche, Auswahl, SlotBar/Bar3D), `uitooltip.py`-Palette; Details DONE | `cl@a96cf76f`, `src@faeb0d6` | `/tmp/cdesign2/preview/b_*.png` |
| `[C-DESIGN-c]` | **erledigt 27.12.2026** – `public.dds`: 66 von 118 Rechtecken neu (Knöpfe, Schließen/Minimieren, Bildlauf, Wertefelder, Slots, Haken), Geometrie unverändert, eigener DXT3-Kodierer | `cl@e7db0ce2`, `src@e900182` | `/tmp/cdesign2/preview/c_*.png` |
| `[C-DESIGN-d]` | **erledigt 27.12.2026** – Charakterwahl/-erstellung: neuer Hintergrund 1920×1080 seitentreu; Reichswahl: Titel unverzerrt, Kachel/Leisten neu, Reichsfarben der Website, Pinselstrich-Pfeile | `cl@b7f29369`, `src@b50cc98` | `/tmp/cdesign2/preview/d_*.png` |
| `[C-DESIGN-e]` | **erledigt 27.12.2026** – Taskleiste (Grund, Leisten-/EXP-Tafel, silberne Knöpfe), HP/SP/Ausdauer-Animationen, Chat-Ziehleiste, Chatprotokoll-Kopf, Chat-Hintergrund | `cl@8b005220`, `src@3643502` | `/tmp/cdesign2/preview/e_*.png` |
| `[C-DESIGN-f]` | **erledigt 27.12.2026** – `fonts/cinzel.ttf` (OFL, Stärke 700) + `fonts/OFL.txt`, Schlüssel `UI_TITLE_FONT` (17 Sprachen), Fenstertitel in Cinzel/Silber mit Rückfall auf Tahoma | `cl@d3a2c9f8`, `src@29af574` | `/tmp/cdesign2/preview/f_*.png`, `*_f_*.png` |
| `[C-DESIGN-g]` | **erledigt 27.12.2026** – Ausrüstungs-Puppe, Reiter (aktiv mit rotem Strich), Gesichtsrahmen, Plus/Minus, Schieberegler; 35 unbenutzte Intro-Dateien entfernt | `cl@ecb9c9ae`, `cl@26508b5d`, `src@3439b0f` | `/tmp/cdesign2/preview/g_*.png`, `*_g_*.png` |
| `[C-DESIGN-h]` | **erledigt 27.12.2026** – Stern aus dem Logo (nachgezeichnet) an 4 Stellen, Itemshop-Münze mit goldenem Logo-Drachen (normal 16 Bilder, neu: Über-Zustand 8 Bilder); Kap. 4.6 | `cl@f3071ec8`, `src@74add4b` | `/tmp/cdesign3/preview/h_*.png`, `loading*.png` |

Farbwahl Tooltip (Abweichung vom Plan 4.1): Boni (`POSITIVE_COLOR`) **blau `#9ccaf0`** statt Jade – so zeigt die Website die Boni in der Ausrüstungsliste (`.item-list ul`), Spiel und Website sehen damit gleich aus; Jade `#8fe0b6` für „Fertigkeit steigerbar“.

### 4.6 Stern und Drachen-Münze (`[C-DESIGN-h]`, Auftrag 27.12.2026 12:55)

**Stern** – Vorbild: Lichtstern im „A“ des Logos. Nicht freistellbar (liegt auf dem silbernen Buchstaben) → nachgezeichnet in `gen_assets.logo_star(w, h, rx, ry)` (Farben aus dem Original gemessen). Bewusst nur an wenigen Stellen:

| Stelle | Datei(en) | vorher → nachher | Vorschau |
|---|---|---|---|
| Titelleiste (alle `BoardWithTitleBar`) | `pattern/titlebar_left.tga` (32×32), RTL `locale/ae/ui/pattern/titlebar_right.tga` | roter Pinselstrich beginnt dünn → beginnt an einem kleinen Lichtstern (25×15) | `h_titel_{vorher,neu}_zoom.png`, `h_zustaende.png` |
| Login, roter Knopf „über“ | `intro/login/sw2_btn_red_02.tga` (88×21) | nur heller → zusätzlich Glanzstern oben rechts (21×11) | `h_zustaende.png` |
| Ladebalken | neu `intro/loading/sw2_gauge_star.tga` (31×21), Kind `GageHead` in `uiscript/loadingwindow.py`, Position `root/introloading.py` `__SetGage` | Balken ohne Kopf → Stern am Ende der Füllung | `loading0_1920x1080.png`, `loading2_1280x720.png` (vorher `vorher_loading*.png`) |
| Itemshop-Münze | `game/mall/mall.tga` | – → Stern blitzt auf dem Ring (normal), pulsiert (Maus darüber) | `h_zustaende.png` |

Verworfen: Fenster-/ThinBoard-Ecken (Wiederholung, Tooltips), aktiver Reiter (DXT3 zu grob), Charakter-/Reichswahl (kein eigener Marker), Inventar/Handel/Shop/Tooltip (`[F-15]`-Dateien).

**Itemshop-Münze** (`uiscript/taskbar.py` `RampageGauge`/`RampageGauge2`, 40×40, `delay 6`): Atlas `game/mall/mall.tga` (256×320, TGA 32 Bit). Normal = 16 Bilder in den bestehenden Rechtecken `00..16.sub` (Glanzband, dann Stern), Maus darüber = 8 neue Bilder (Zeilen 160–239) mit `game/mall/sw2_over_0..7.sub`, eingetragen in `uiscript/taskbar.py` und `locale/ae/ui/taskbar.py`. Gedrückt-Zustand gibt es im Layout nicht. Saison-Layouts (Ostern/Halloween/Valentin) unverändert. Vorschau: `h_taskbar_{vorher,neu,neu_over}_zoom.png`.


### 4.7 Won-Anzeige (`[F-15]`, 27.12.2026)

Neue UI-Elemente im Phase-2-Stil (dunkle Felder wie die vorhandenen `parameter_slot_*`, Silbertext, Gold für Geldbeträge):

| Element | Datei(en) | Größe/Art | Vorschau |
|---|---|---|---|
| Won-Symbol | neu `ETC/ymir work/ui/game/windows/sw2_won_icon.tga` (Erzeuger `src:tools/design/gen_won_icon.py`) | 16×16 TGA 32 Bit: Goldrand `#d7a64a`/`#f0c46a`, roter Kern `#c8231b`, fünfzackiger Goldstern (Stern-Motiv des Logos, eigene Zeichnung) | `won_inventar_neu_zoom.png` |
| Inventar | `uiscript/inventorywindow.py`, `locale/ae/ui/inventorywindow.py` | Fenster 565 → 587 px, Won-Zeile unter Yang | `won_inventar_{vorher,neu}_zoom.png` |
| Handel | `uiscript/exchangedialog.py` | 167 → 188 px, je Seite ein Won-Feld (`parameter_slot_02` + Symbol) | `won_dialoge_neu_zoom.png` |
| Preisdialog | neu `uiscript/priceinputdialog.py` (`uiCommon.PriceInputDialog`) | 220×134, zwei Eingaben (Won/Yang) mit Symbolen, Summenzeile | `won_dialoge_neu_zoom.png` |
| Preise | `root/uitooltip.py`, `root/uishop.py`, `root/localeinfo.py` | „10 Won 5.000.000 Yang“ in `HIGH_PRICE_COLOR` (Gold) | `won_neu_1280x720.png` |

Vorschau (Simulation, kein echter Client): `preview.py won` → `/tmp/f15/preview/`.

---

## 5. Werkzeuge (`src:tools/design/`)
- Seit `[C-DESIGN-h]`: Schritt `h` (`logo_star`, `paste_star`, `gauge_star`, `dragon_coin`, `mall_coin`); `titlebar_set` und `button` (rot, über) enthalten den Stern jetzt fest – `b`/`a` erzeugen also ebenfalls die Stern-Fassung. `preview.py h` → Titelleiste, Taskleiste (normal/über), Ladebalken, Zustandstafel; Ausgabe mit `SW2_PREVIEW_OUT=/tmp/cdesign3/preview`.
- Seit Phase 2: `gen_assets.py <ausgabe> [a|b|…]` (Schritt wählbar, ohne Angabe alle; `b` braucht nur `assets/grain.png`), `check_assets.py <cl/assets> [ico] [--base <rev>]` (zusätzlich alle 98 Layouts + `root/*.py`, alle `.sub`-Rechtecke im Atlas, geänderte Bilder gleiche Größe/Format seit `<rev>`, nur **neu** fehlende Pfade zählen als Fehler), `preview.py [login|loading|b|…]` (allgemeiner uiscript-Nachbau `Sim` mit der Kachelung aus `root/ui.py`, Ausgabe `/tmp/cdesign2/preview`, „vorher“ aus der git-Revision vor dem Schritt).
- `gen_assets.py` – erzeugt **alle** Phase-1-Bilder deterministisch (feste Seeds) aus dem Website-Build (`SW2_DESIGN_SRC`, Standard `/tmp/w01`: `input/starworld2_logo_original.png`, `assets/_logo_full_src.png`, `_logo_word_src.png`, `_dragon_src.png`, `icon-512.png`, `grain.png`; diese Quellen liegen **nicht** im Repo). Ausgabe nach `cl:assets/ETC/`, `cl:assets/uiloading/` bzw. `src/starworld2.ico` kopieren.
- `check_assets.py <cl/assets> [ico]` – führt die Layouts für 6 Auflösungen aus, prüft alle Bildpfade gegen die Pack-Ordner und die Datei-Köpfe (TGA/JPG/ICO).
- `gen_won_icon.py <ausgabe.tga> <vorschau.png>` (`[F-15]`) – Won-Symbol 16×16, deterministisch; `preview.py won` – Inventar/Handel/Preisdialog/Tooltip mit Won.
- `preview.py` – Simulation des Login-/Ladebildschirms als PNG (`M2DEV_CLIENT`, `SW2_PREVIEW_OUT`); „vorher“ aus der git-Revision vor `[C-DESIGN-a]`.
