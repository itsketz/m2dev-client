# STRUKTUR – Bestandsaufnahme `m2dev-client-src` + `m2dev-client`

> Dieses Dokument liegt inhaltsgleich in **beiden** Repositories unter `Documents/STRUKTUR.md` (Branch `ki`).
> Zugehörig: `Documents/WORKFLOW.md` (Arbeitsanweisung), `Documents/TODO.md` (Fundstellen je Unterschritt, IDs wie `[4a-01]`), `Documents/DONE.md` (Protokoll).
> Stand der Analyse: 11.12.2026, Basis `main` = `m2dev-client-src@1fa22c8` / `m2dev-client@565a4a0`.
> Ergänzt 24.12.2026 (`[2a-21]`): Server-Befehle und Bonus-Anzeige → Kap. 4.4.
> Ergänzt 25.12.2026 (`[F-08]`): Wochenend-Event-Eintrag `wkdrop` im Event-Symbol → Kap. 4.4.
> Ergänzt 27.12.2026 (`cl:[F-15]`): Won als zweite Geldbörse – `POINT_WON` 138 (`player.GetWon`), Handel `exchange.GetWonFromSelf/Target` + `net.SendExchangeWonAddPacket`, Privatladen `TShopItemTable/TShopItemData.won_price` (`shop.GetItemWonPrice`, `GetPrivateShopItemWonPrice`, `AddPrivateShopItemStock` mit 5. Argument), Oberfläche `uiinventory.py`/`uiexchange.py`/`uiCommon.PriceInputDialog`/`uitooltip.py`; Server-Seite `src:Documents/STRUKTUR.md` Kap. 4.16.
> Änderungen am Code werden hier nachgezogen (zuletzt: Schritt 2a, `m2dev-client-src@2750905`; davor Schritt 1d `@113672c`/`@669ebfb`; davor 1c-Nachtrag `@f278c59`/`@d16d0d6`; davor Schritt 1b `@7cda687`; davor Schritt 1a `@1dfcf81`, Discord-RPC entfernt `@9cba0f6`). Details je Änderung: `Documents/DONE.md`.

---

## Inhalt

1. [Gesamtüberblick & Zusammenhang](#1-gesamtüberblick--zusammenhang)
2. [Verzeichnis- & Modulstruktur](#2-verzeichnis---modulstruktur)
3. [Dependencies & Toolset](#3-dependencies--toolset)
4. [Kern-Systeme & Datenflüsse](#4-kern-systeme--datenflüsse)
5. [Bekanntes / Auffälliges](#5-bekanntes--auffälliges-bei-der-bestandsaufnahme)
6. [Abgleich mit den Server-Repos](#6-abgleich-mit-den-server-repos)

---

## 1. Gesamtüberblick & Zusammenhang

Das Projekt besteht aus vier Repos (Reihenfolge laut README): `m2dev-server-src` → `m2dev-server` → **`m2dev-client-src`** → **`m2dev-client`**. Dieses Dokument behandelt die beiden Client-Repos; Kapitel 6 gleicht sie mit `m2dev-server` (Branch `ki` angelegt) ab.

| Repo | Inhalt | Größe |
|---|---|---|
| `m2dev-client-src` | C++-Quellcode des Spiel-Clients + Tools (`PackMaker`, `DumpProto`), vorkompilierte Fremd-Libs, eingebettete Python-Runtime | ~3.300 Dateien, ~165k LOC eigener Code (+ ~616k LOC generierte Python-Frozen-Module) |
| `m2dev-client` | Laufzeitverzeichnis des Spiels: Assets (Rohordner zum Packen), Python-UI-Skripte, Locale-Daten, Konfiguration, BGM, vorgebaute `Metin2.exe`/`config.exe` | ~54.300 Dateien, ~2,3 GB |

### Build- und Auslieferungskette

```
 m2dev-server (share/conf)                m2dev-client-src
 item_proto.txt, mob_proto.txt,           cmake -S . -B build  →  Visual Studio (x64)
 item_names_XX.txt, mob_names_XX.txt              │
          │                                       ├─ Metin2_<Config>.exe   (Target "UserInterface")
          │                                       ├─ PackMaker.exe
          └──────────► DumpProto.exe ◄────────────┴─ DumpProto.exe
                           │
                           ▼  item_proto / mob_proto (LZO-komprimiert, binär)
 m2dev-client/assets/locale/locale/<xx>/
 m2dev-client/assets/<ordner>/  ──►  python pack.py --all  ──►  PackMaker.exe --input <ordner> --output ../pack
                                                                      │
                                                                      ▼
                                                     m2dev-client/pack/<ordner>.pck   (zstd + XChaCha20)
                                                                      │
 m2dev-client/Metin2_<Config>.exe  ── lädt beim Start root.pck + 87 weitere .pck (fest im Code)
                                   ── liest config/locale.cfg, config/metin2.cfg
                                   ── führt system.py aus root.pck aus → prototype.py → UI
```

- **Binärteil** (`m2dev-client-src`): Engine, Rendering, Netzwerk, Sound, Pack-System und 33 C++-Erweiterungsmodule für Python.
- **Spiellogik der Oberfläche** (`m2dev-client/assets/root`, `uiscript`, `locale/.../ui`): Python-3-Skripte, die die C++-Module (`app`, `net`, `player`, `wndMgr` …) importieren.
- **Schnittstelle C++ ↔ Python:** Python 3.14.11 ist **statisch** eingebettet (`python314_static.lib`), die Standardbibliothek liegt als *frozen modules* im Binary (`src/PythonModules`). Spielskripte kommen **nicht** von der Festplatte, sondern über das C++-Modul `pack` aus den `.pck`-Archiven; `system.py` installiert dafür einen eigenen Import-Hook in `sys.meta_path`.
- **Konfiguration:** `m2dev-client/config/` (`locale.cfg` = Sprache, `metin2.cfg` = Grafik/Sound, `mouse.cfg`, `channel.inf`) sowie `assets/root/serverinfo.py` (Server-IP, Ports, Kanäle – wird mit in `root.pck` gepackt).
- **Server-Kopplung:** Paket-IDs und -Strukturen in `src/UserInterface/Packet.h` + `src/EterLib/ControlPackets.h` müssen zum Server (`m2dev-server-src`) passen; `item_proto`/`mob_proto` werden aus den Server-Textdateien erzeugt.

---

## 2. Verzeichnis- & Modulstruktur

### 2.1 `m2dev-client-src`

```
m2dev-client-src/
├── CMakeLists.txt         Root-Build: C++23 / C23, MSVC-Flags, globale Defines, add_subdirectory(vendor|src|extern)
├── buildtool/Utils.cmake  GroupSourcesByFolder() – nur VS-Ordnerdarstellung
│                          (keine eigene .sln/.vcxproj im Repo – Solution wird von CMake in build/ erzeugt;
│                          alte .sln/.vcproj liegen nur in vendor/-Bibliotheken)
├── .github/workflows/     CI: Windows-Build (Standard RelWithDebInfo), Artefakt output_win mit VERSION.txt + SHA256SUMS.txt
├── src/                   Eigener Code (15 statische Libs + 3 Executables)
├── tools/design/          [C-DESIGN-a] Bild-Generator, Pfad-/Formatprüfung und Vorschau-Simulation für das StarWorld-2-Design (Documents/client_design.md)
├── extern/
│   ├── include/           Header für DirectX 9/D3DX9, DirectInput, Granny, SpeedTree, Python 3.14,
│   │                      WebView2, WIL, stb_image(+write), miniaudio, argparse, pcg; utf8.h = eigener Projekt-Header
│   └── library/           Vorkompilierte Binär-Libs (CMake IMPORTED/INTERFACE-Targets):
│                          DirectX (d3d9, d3dx9, dinput8, dxguid), Granny (granny2_static),
│                          Python (python314_static, ~105 MB), SpeedTree (static + static-debug),
│                          WebView (WebView2LoaderStatic)
└── vendor/                Im Quelltext mitgebaute Fremd-Libs:
                           lzo-2.10, zstd-1.6.0, libsodium 1.0.23, freetype-2.15.0, mio (Memory-Mapped-IO),
                           (DirectXMath in Schritt 1c entfernt)
```

#### Module in `src/` (Abhängigkeitsrichtung: unten → oben)

| Modul | Typ | LOC | Aufgabe |
|---|---|---:|---|
| **EterBase** | lib | 6k | Fundament: Logging/`Debug`, Timer, Datei-Helfer, CRC32, Zufall, LZO-Wrapper (`CLZO`), TEA, `SecureCipher` (libsodium, Paketverschlüsselung), `CSingleton`, Polynom-Parser (`Poly/`) |
| **EterLocale** | lib | 0,5k | Codepage-IDs, Arabisch-Shaping (RTL-Text), Japanisch-Hilfen |
| **PackLib** | lib | 0,3k | `.pck`-Archivformat: `CPack` (mmap via mio, zstd, XChaCha20), `CPackManager` (globale Pfad→Eintrag-Tabelle, Fallback auf Festplatte) |
| **EterImageLib** | lib | 2k | Bild-Decoding: DDS (`DDSTextureLoader9`), stb_image (TGA/JPG/PNG/BMP) |
| **EterLib** | lib | 28k | Engine-Kern: D3D9-Gerät (`GrpDevice`), Zustands-Cache (`StateManager`), Vertex/Index-Buffer, Texturen, Text/Fonts (FreeType), Kamera, Culling, Kollision, Ressourcen-Manager + Hintergrund-Loader, `CGameThreadPool`, Netzwerk-Basis (`NetDevice`, `NetStream`, Paket-Lesen/Schreiben), Fenster (`MSWindow`, `MSApplication`), Eingabe/IME, Skybox, Lensflare, Decals |
| **EterGrnLib** | lib | 6k | Granny-3D-Modelle: Model/Mesh/Material, Motion (Animationen), Deformation (Skinning), LOD-Steuerung, ModelInstance (Update/Render/Collision) |
| **SpeedTreeLib** | lib | 5k | SpeedTree-RT-Wrapper für Bäume/Gras inkl. eigener Vertex-Shader |
| **PRTerrainLib** | lib | 1k | Terrain-Basis: Heightmap, Texture-Sets |
| **SphereLib** | lib | 2k | Bounding-Sphere-Baum + Frustum für Sichtbarkeitsprüfung (genutzt von `CullingManager`) |
| **EffectLib** | lib | 5k | Partikelsysteme, Effekt-Meshes, Lichter, Emitter (`.mse`/`.msf`-Daten) |
| **AudioLib** | lib | 1k | `SoundEngine` auf Basis **miniaudio**: 2D/3D-Sounds (max. 32 3D-Instanzen), Musik mit Fade-in/-out |
| **GameLib** | lib | 29k | Spielwelt: `ActorInstance` (Bewegung, Kampf, Motion-Events, Waffenspuren), Rassen-/Motion-Daten (`.msm`/`.msa`), Karten (`MapOutdoor`, Quadtree, Wasser, Schatten, Terrain-Patches), Area-/Terrain-Loader (asynchron), Items, Flugobjekte (Pfeile/Zauber), Property-System, Schnee |
| **ScriptLib** | lib | 1k | Python-Einbettung: `CPythonLauncher` (Init, `RunFile` aus Pack, Traceback-Formatierung, Debug-Trace), `PythonUtils.h` mit Py2→Py3-Kompatibilitäts-Shims (`Py_InitModule`, `PyString_AsString` …) |
| **EterPythonLib** | lib | 12k | UI-Fenstersystem für Python: `CWindowManager`, Fensterklassen, Slot-/Grid-Fenster, Module `grp`, `grpImage`, `grpText`, `wndMgr` |
| **PythonModules** | lib | 616k (generiert) | Python-Standardbibliothek als *frozen* Bytecode (`M_*.c`, erzeugt mit `Tools/freeze/generate_legacy_frozen.py`) |
| **UserInterface** | **exe** | 61k | Hauptprogramm `Metin2_<Config>.exe`: `WinMain`, `CPythonApplication` (Hauptschleife), `CPythonNetworkStream` (alle Spielphasen + Paketverarbeitung), Instanzen/Charaktere, Spieler, Items, Skills, Chat, Gilde, Shop, Minimap, Quest, Gildenlogos (Mark-Up/-Download), Webseite (WebView2) und alle übrigen Python-Module |
| **PackMaker** | **exe** | 0,1k | Erstellt aus einem Ordner eine `.pck` (zstd Level 17, `.py`-Dateien zusätzlich verschlüsselt) |
| **DumpProto** | **exe** | 3k | Wandelt `item_proto.txt`/`mob_proto.txt` (+ `*_names_XX.txt`) in binäre, LZO-komprimierte Protos je Locale |

#### Einstiegspunkte

| Datei | Funktion |
|---|---|
| `src/UserInterface/UserInterface.cpp` | `WinMain` → `LoadConfig("config/locale.cfg")` → `Main()` → `PackInitialize("pack")` → `CPythonApplication::Initialize` → `RunMainScript` |
| `src/UserInterface/PythonApplication.cpp` | `Create()` (Fenster, D3D-Gerät, Thread-Pool), `Loop()`, `Process()` (ein Frame), `RenderGame()`, `UpdateGame()`, `LoadLocaleData()` |
| `src/PackMaker/main.cpp` | CLI `--input <ordner> --output <ziel>` |
| `src/DumpProto/dump_proto.cpp` | `main()` – verarbeitet alle Proto-Dateien im Arbeitsverzeichnis |

#### Feature-Schalter
- Global (CMake): `BUILDING_GRANNY_STATIC`, `GRANNY_THREADED`, `Py_NO_ENABLE_SHARED`, `UNICODE`, `NOMINMAX`, `_DISTRIBUTE` (Release/RelWithDebInfo), `DEBUG` (Debug); Option `ENABLE_ASAN`.
- Spiel (`src/UserInterface/Locale_inc.h`): `ENABLE_COSTUME_SYSTEM`, `ENABLE_ENERGY_SYSTEM`, `ENABLE_DRAGON_SOUL_SYSTEM`, `ENABLE_NEW_EQUIPMENT_SYSTEM`, `ENABLE_ATLAS_SCALE`. (`ENABLE_DISCORD_RPC` samt Modul `Discord` wurde entfernt.)
- Version: `src/UserInterface/Version.h` + erzeugte `BuildInfo.h` (`[A-02]`) → `1.0.28249.<Build> (<Commit>)`; Build = CI-Laufnummer, lokal 0 bzw. `-DM2_CLIENT_BUILD=<n>`, Stand der letzten CMake-Konfiguration. `CG::CLIENT_VERSION` sendet `1215955205-<Build>-<Commit>`; die führende Zahl prüft der Server (`srv-src:src/game/input_login.cpp`, `input_main.cpp`, `config.cpp`).

### 2.2 `m2dev-client`

```
m2dev-client/
├── Metin2.exe            Vorgebauter Client (x64, FileVersion 1.0.28249.1) – wird durch eigenen Build ersetzt
├── config.exe            Vorgebautes Einstellungs-Tool (x86/32-Bit), Quellcode nicht im Repo
├── config/
│   ├── locale.cfg        Sprachkürzel (aktuell "en") → Pfad locale/<xx>
│   ├── metin2.cfg        Auflösung, Fenstermodus, Sound, Schatten, Nebel, PRE_LOADING_DELAY_TIME …
│   ├── mouse.cfg, channel.inf
├── bgm/                  25 MP3s (~81 MB) – werden direkt von der Platte gelesen (nicht gepackt)
├── mark/, upload/        Gildenlogos (TGA-Atlas) bzw. Upload-Bilder
└── assets/               89 Pack-Quellordner + Werkzeuge (~2,0 GB, Stand nach Schritt 1c)
    ├── pack.py           Packt einen/alle Ordner parallel via PackMaker.exe nach ../pack/
    ├── PackMaker.exe     Vorgebaute Kopie des Tools
    ├── root/             Python-Kern der Oberfläche (~77 Skripte, ~40k Zeilen) → root.pck
    ├── uiscript/         Fenster-Layouts als Python-Dicts (uiscript/*.py)
    ├── uiloading/        Ladebildschirme (seit [C-DESIGN-a] nur noch uiloading/starworld2/loading0..2.jpg, 1920×1080)
    ├── locale/locale/<xx>/  17 Sprachen (ae br cz de dk en es fr gr hu it nl pl pt ro ru tr) + common/:
    │                     item_proto, mob_proto, itemdesc.txt, skilldesc.txt, locale_game.txt,
    │                     locale_interface.txt, insult.txt, ui/ (sprachabhängige Layouts/Bilder)
    ├── PC, pc2, Monster, monster2, NPC, npc2   Charaktere/Monster (.gr2 Modelle, .msa Animationen, .msm Motion-Sets)
    ├── Effect, ETC, item, icon, guild, Sound, sound2, sound_m, Tree, Property, Terrain, textureset, Zone
    ├── Outdoor*/outdoor*/indoor*   Kartendaten je Map (Heightmaps .raw, Attribute .atr, Wasser .wtr, Regen/Properties .txt)
    ├── season1/2, season3_eu, patch1/2, metin2_patch_*   Erweiterungs-/Event-Inhalte
    └── (alle Ordner enthalten intern meist "ymir work/…" – PackMaker bildet das auf "d:/ymir work/…" ab)
```

**Wichtige Dateien in `assets/root/`**

| Datei | Rolle |
|---|---|
| `system.py` | Erster Python-Code (vom C++ ausgeführt): leitet stdout/stderr ins Log, stellt `open()`/Import aus Pack bereit (`custom_import_hook`), startet `prototype.py` |
| `prototype.py` | `RunApp()`: `app.Create(...)`, Maus-Handler, `networkModule.MainStream`, `app.Loop()` |
| `networkmodule.py` | `MainStream` – Phasenwechsel Login → Imperium → Charakterwahl → Laden → Spiel (lädt die `intro*.py`/`game.py`-Fenster) |
| `game.py` | `GameWindow` – Spielbildschirm; ruft pro Frame `app.UpdateGame()` / `app.RenderGame()` |
| `interfacemodule.py`, `ui*.py` | Alle Spielfenster (Inventar, Charakter, Gilde, Chat, Tooltips …), Basisklassen in `ui.py` |
| `serverinfo.py` | Server-Namen, IP, Ports (11000 Auth, 11011–11041 Kanäle) |
| `localeinfo.py`, `uiscriptlocale.py` | Laden der Sprachtexte aus `locale/<xx>/locale_*.txt` |

**Asset-Formate (Anzahl Dateien):** `.gr2` Granny-Modell/-Animation (9.166) · `.dds`/`.tga`/`.jpg` Texturen (≈12.100) · `.msa` Motion-Daten (6.393) · `.msm` Motion-Sets (2.884) · `.mss` Sound-Skripte (3.637) · `.mse`/`.msf` Effekte · `.raw`/`.atr`/`.wtr`/`.mdatr` Karten-Daten · `.spt` SpeedTree · `.prb`/`.prd`/`.prt`/`.pre` Property-Objekte · `.wav` (1.601) · `.py` (169 unter `assets/`, Stand 24.12.2026).

---

## 3. Dependencies & Toolset

| Bereich | Stand | Quelle / Nachweis |
|---|---|---|
| Plattform | **Nur Windows, x64** | Alle `.lib` und `Metin2.exe` sind PE x86-64 |
| Build-System | CMake ≥ 3.19, Konfigurationen `Debug`, `RelWithDebInfo`, `Release` | `CMakeLists.txt` |
| Compiler/Toolset | MSVC, Platform Toolset **v143** (VS 2022) oder **v145** (VS 2026); Windows-10-SDK empfohlen | README |
| C++-Standard | **C++23** (`CMAKE_CXX_STANDARD 23`, seit `src@a3b54c2`; vorher C++20), C: **C23** (`CMAKE_C_STANDARD 23` → MSVC `/std:clatest`, seit `src@07006e6`; das README nennt noch C17) | `CMakeLists.txt` |
| Laufzeit | Statische CRT (`/MT`, `/MTd`), `/MP`, `/utf-8`, PDB auch im Release | `CMakeLists.txt` |
| Rechte | Manifest `requireAdministrator` | `src/UserInterface/CMakeLists.txt` |
| Python | **3.14.11**, statisch gelinkt (2 Teil-Libs wegen GitHub-Grenze 100 MiB, gebaut per CI-Job `target=python-static`), Stdlib frozen (Generator `tools/python/regen_frozen_stdlib.py`) | `extern/include/python/patchlevel.h`, `python314_static.lib` + `python314_static_2.lib` |
| Grafik | **Direct3D 9 / 9Ex** (`Direct3DCreate9Ex`) + **D3DX9** (Legacy DirectX SDK) | `EterLib/GrpDevice.cpp`, `extern/library/DirectX` |
| Eingabe | DirectInput 8 | `dinput8.lib` |
| 3D/Animation | **Granny 2.11.8** (RAD Game Tools), statisch, `GRANNY_THREADED` | `extern/include/granny.h` |
| Vegetation | **SpeedTreeRT 1.6.0** (IDV, 2003) – x64-Neubau der Lib | `extern/include/SpeedTreeRT.h` |
| Audio | **miniaudio 0.11.26** (Header-only) | `extern/include/miniaudio.h` |
| Fonts | **FreeType 2.15.0** (ohne HarfBuzz/PNG/zlib/bzip2/Brotli), Windows-Systemschriften (arial, tahoma …) | `vendor/CMakeLists.txt`, `EterLib/FontManager.cpp` |
| Kompression | **zstd 1.6.0** (Packs), **LZO 2.10** (Protos, Netzwerk-Altlasten) | `vendor/` |
| Kryptografie | **libsodium 1.0.23**: XChaCha20 (Packs), X25519-KX + XChaCha20-Poly1305 (Netzwerk) | `PackLib/config.h`, `EterBase/SecureCipher.h` |
| Dateizugriff | **mio** (Memory-Mapped Files) | `vendor/mio` |
| Bilder | stb_image **2.34** / stb_image_write **1.19** (seit Audit-Punkt 5, `[3b-09]`, `nothings/stb` `21866938dc82`, gleich im Server), DDSTextureLoader9 | `extern/include`, `EterImageLib` |
| Web | **WebView2** (statischer Loader) + WIL v1.0.260126.7 | `PythonApplicationWebPage.cpp` |
| Video | ~~DirectShow / DirectDraw (`MovieMan.cpp`)~~ – **entfernt in [3b-03]** (`src@b2742b0`, war ungenutzt) | – |
| Sonstiges | eigener UTF-8/BiDi-Header `utf8.h` (keine utf8-cpp-Kopie), argparse (PackMaker), PCG-Random | `extern/include` |
| Systembibliotheken | `ws2_32`, `version`, `Dbghelp`, `pathcch`, `bcrypt` | `UserInterface/CMakeLists.txt`, `extern/library/Python` |
| Werkzeuge Client-Repo | Python 3 auf dem Build-Rechner für `pack.py` | `assets/pack.py` |

---

## 4. Kern-Systeme & Datenflüsse

### 4.1 Startablauf

1. **`WinMain`** → `LoadConfig("config/locale.cfg")` setzt `locale/<xx>` und `locale/common`.
2. **`Main`** → Zufalls-Seed, `Setup()` (Timer-Auflösung 1 ms via `timeBeginPeriod`, Granny-Log-Callback), Logdateien (`syserr.txt`, im Debug zusätzlich `log.txt` + Konsole), `sodium_init()`, FreeType-Init.
3. **`PackInitialize("pack")`**: lädt zuerst `root.pck` (Pflicht), dann **87 fest im Code stehende** `.pck` der Reihe nach. Jede Datei wird gemappt, ihr Index entschlüsselt und in die globale Tabelle `CPackManager::m_entries` übernommen (**später geladene Packs überschreiben frühere Einträge**).
4. `CGameThreadPool` wird angelegt (Worker = `hardware_concurrency`, Initialisierung in `CPythonApplication::Create`).
5. `CPythonApplication::Initialize`, `CPythonLauncher` → `Py_Initialize` (frozen Stdlib).
6. **`RunMainScript`**: ruft 33 `init*()`-Funktionen auf (nach Schritt 1d: 1.008 statt 1.158 Methoden in den Modultabellen, `grpThing` entfernt) und registriert damit die C++-Module (`pack`, `dbg`, `ime`, `grp`, `grpImage`, `grpText`, `wndMgr`, `app`, `systemSetting`, `chr`, `chrmgr`, `player`, `item`, `nonplayer`, `exchange`, `chat`, `textTail`, `net`, `miniMap`, `profiler`, `event`, `effect`, `fly`, `snd`, `eventMgr`, `shop`, `skill`, `quest`, `background`, `messenger`, `safebox`, `guild`, `ServerStateChecker` …), setzt `__DEBUG__`, führt **`system.py`** aus `root.pck` aus.
7. `system.py` → Import-Hook → `prototype.py` → `app.Create(...)` (Fenster, D3D9-Gerät, Thread-Pool, IME) → `networkModule.MainStream` → **`app.Loop()`** (blockiert bis zum Beenden).
8. Beim Beenden: `app.Clear()`, `Py_Finalize`, `app.Destroy()` (beendet seit Schritt 2a **zuerst** den `CGameThreadPool`, danach Fenster, Karten, Charaktere, Ressourcen), FreeType-Destroy.
9. **Neustart** (`[F-04a]`): Hat Python `app.RestartClient(text)` aufgerufen (Sprachwechsel im Login-Fenster), startet `WinMain` nach dem Ende von `Main` dieselbe Programmdatei mit derselben Befehlszeile im selben Ordner neu (`RestartClientIfRequested`, `UserInterface/Locale.cpp`); schlägt `CreateProcessW` fehl, erscheint `text` als Hinweisfenster.

### 4.2 Hauptschleife (`CPythonApplication::Process`, ein Thread)

```
Loop(): Windows-Nachrichten? → MessageProcess()  sonst → Process()
Process():
  Timer.Advance
  Netzwerk:  CPythonNetworkStream::Process  (+ GuildMark Up/Download, AccountConnector)
  Eingabe:   Tastatur, Maus
  Kamera, CResourceManager::Update (Hintergrund-Laden einsammeln), OnUIUpdate (→ Python OnUpdate → app.UpdateGame)
  Frame-Skip-Logik (bei Rückstand > 500 ms Timer-Korrektur)
  Rendern:   Gerät prüfen/wiederherstellen → Begin → OnUIRender (→ Python OnRender → app.RenderGame) → End → Present
  Auto-Sichtweite: bei > 5.000 Polygonen pro Frame wird die Sichtweite an die Renderzeit angepasst
  Frame-Limiter: Sleep(rest)
```

Bemerkenswert: Die **3D-Szene wird aus Python heraus angestoßen** (`game.py: OnRender → app.RenderGame()`); C++ rendert direkt nur die UI-Ebene. `RenderGame()` zeichnet in fester Reihenfolge Schatten-Textur → Himmel → Wolken → Terrain/Objekte → Charaktere → Wasser → Schnee → Effekte → Items → Flugobjekte → PC-Blocker → Lensflare.

### 4.3 Netzwerk & Paketverarbeitung

- **Transport:** `CNetworkDevice`/`CNetworkStream` (EterLib), Winsock, nicht-blockierend (`FIONBIO`, Abfrage per `select` mit Timeout 0); `RingBuffer` für Senden/Empfangen.
- **Verschlüsselung:** Schlüsseltausch per `KEY_CHALLENGE`/`KEY_RESPONSE`/`KEY_COMPLETE` (libsodium `crypto_kx`), danach XChaCha20-Poly1305 für den Datenstrom (`SecureCipher`).
- **Framing:** einheitlich `[header:uint16][length:uint16][payload]`, Längenprüfung 4…65.000 Byte, unbekannter Header → Puffer leeren + Fehler-Log.
- **Mindestgröße und Lesegrenze je Paket** (`[2b-10]`): `EterLib/PacketReadLimit.h` (`CPacketReadLimit`, `PacketGuard::RunHandler`/`RunFramed`). `DispatchPacket` verwirft Pakete mit `length` < `minSize` der Handler-Tabelle, ruft den Handler mit Lesegrenze `length` auf (`CNetworkStream::Peek`/`Recv` über das Paketende schlagen fehl) und verwirft danach ungelesene Restbyte; Meldungen über `__ReportBadPacket`. Anmeldung (`CAccountConnector`) und Gildenzeichen (`CGuildMarkUploader`/`CGuildMarkDownloader`) nutzen dasselbe über `CNetworkStream::__RunFramedPacket` (Ausnahme `MARK_IDXLIST`/`MARK_BLOCK`: `length` umfasst dort nur den Kopf).
- **Gildensymbole prüfen** (`[2d-c2]`, PNG/TGA seit 24.12.2026): `UserInterface/GuildSymbolCheck.h` (ohne Windows-Abhängigkeit, **gleiche Datei** wie `srv-src:src/game/GuildSymbolCheck.h`) erkennt das Format an den ersten Bytes und prüft ohne Dekodieren: **JPEG** (Markerstruktur bis SOS, nur SOF0/1/2, 8 Bit, 1/3 Komponenten, Ende EOI), **PNG** (Chunks mit CRC, IHDR zuerst, PLTE/tRNS/IDAT-Regeln, IEND zuletzt, kein APNG), **TGA** Typ 2/10 mit 24/32 Bit (exakte Größe bzw. RLE genau 8192 Pixel, optional TGA-2.0-Fuß); genau 64 × 128, ≤ 64 KB. `UserInterface/GuildSymbolFile.*`: `GuildSymbol_CheckData` (dazu `stbi_info2_from_memory`: gleicher Decoder-Typ und Größe, Meldungen max. 20/min) vor dem Speichern in `CGuildMarkDownloader::__LoginState_RecvSymbolData`, `GuildSymbol_CheckFile` (ungültige Datei wird gelöscht) vor `ChangeMaterial` in `CInstanceBase` (Rasse 14200); `CGuildMarkUploader::__LoadSymbol` prüft dasselbe vor dem Senden. Beim Laden als Textur lässt `CGraphicImageTexture::CreateFromMemoryFile` für `mark/…/*.jpg` (`EterLib/GuildSymbolImagePath.h`; Name gilt für alle Formate) nur stb mit JPEG-/PNG-/TGA-Kennung zu, Textur immer `A8R8G8B8` – kein DDS-Lader, kein D3DX-Rückfall (`[2d-c6]`). Die Gildenfahne (Rasse 14200) zeichnet mit `CActorInstance::SetDiffuseAlphaTest` im Diffuse-Durchgang mit Alphatest (Alpha < 128 unsichtbar).
- **Phasen** (`EPhases`): Offline → HandShake → Login → Select → Loading → Game. Jede Phase hat eine eigene Handler-Tabelle (`m_loginHandlers`, `m_gameHandlers` …); `DispatchPacket()` sucht den Header in der Tabelle der aktuellen Phase und ruft die Member-Funktion. In der Spielphase werden max. 32 Pakete pro Frame verarbeitet (außer der Puffer ist voll).
- **Längenprüfung variabler Pakete** (`[2a-13]`): `UserInterface/PacketLengthGuard.h` (`PacketGuard::RecvHead`/`RecvString`/`RecvBounded`/`RecvCountedString`/`Skip`) – Chat, Flüstern, Messenger, Shop nutzen es; zu kurze Pakete werden ganz verworfen, zu langer Text auf den Puffer gekürzt, Meldungen über `CPythonNetworkStream::__ReportBadPacket` (max. 20 je Minute in `syserr.txt`). Feste Textfelder (`char[N]`) empfangener Pakete schließt `PacketGuard::TerminateField` ab (`[2a-14]`).
- **Kanalstatus** (`[2b-15]`): `CServerStateChecker` (eigene Verbindung, nur `RESPOND_CHANNELSTATUS`) wertet über `UserInterface/ServerStateCheckerPacket.h` aus: erst bei vollständigem Paket (`PacketGuard::RunFramed`), `nSize` gegen `length` geprüft.
- **Sprache an den Server** (`[F-04a]`): `SendLoginPacketNew` sendet `CG::LOGIN2` als `TPacketCGLogin2WithLanguage` (47 Byte = 39 + Anhang `TPacketCGLogin2Language` mit `GetLocaleName()`, z. B. `de`) – bei jeder Kernverbindung, auch nach dem Kernwechsel. Der Server nimmt die Sprache für Server-Texte; Server vor `[F-04a]` ignorieren den Anhang.
- **Registrierung** (`[F-05b]`): Knopf `RegisterButton` im Login-Fenster (`cl:assets/uiscript/uiscript/loginwindow.py`, auch `locale/ae/ui`), Fenster `cl:assets/root/uiregister.py` + `uiscript/registerwindow.py` (Vorprüfung wie Server `common/account_rules.h`, Passwort-Wiederholung) → `net.ConnectToAccountServerForRegister` (`PythonNetworkStreamModule.cpp`) → `CAccountConnector::ConnectForRegister`: eigene Verbindung zur Auth, nach dem Schlüsseltausch (`PHASE_AUTH`) `CG::ACCOUNT_REGISTER` (125 Byte, `Packet.h` `TPacketCGAccountRegister`) statt `LOGIN3`; Antwort `GC::ACCOUNT_REGISTER_RESULT` (9 Byte) → Python `OnRegisterResult(result, deleteCode)` (`-1` = Server trennte ohne Antwort; Zeitgrenze 30 s in Python). Login-Fehler `UNCONF` → `LOGIN_FAILURE_UNCONFIRMED`. Texte `REGISTER_*` in allen 17 `locale_game.txt`.
- **Paketdefinitionen:** `UserInterface/Packet.h` (Namespaces `CG` = Client→Server, `GC` = Server→Client, Sub-Header für Gilde/Shop/Handel/Messenger/Angeln/Dungeon), Steuerpakete in `EterLib/ControlPackets.h`.
- **Python-Seite:** Modul `net` (`PythonNetworkStreamModule.cpp`, ~1.800 Zeilen) + Rückrufe in die Python-Phasenfenster (`networkmodule.py`, `intro*.py`, `game.py`).

### 4.4 Python-/UI-Anbindung

- C++ registriert Module per `Py_InitModule`-Shim (`ScriptLib/PythonUtils.h`, Python-2-Stil auf Python-3-API).
- Fenster-Hierarchie lebt in C++ (`EterPythonLib/PythonWindow*`), Logik und Layout in Python (`ui.py` kapselt `wndMgr`, Layouts in `uiscript/*.py` und `locale/<xx>/ui/`).
- Skript-Lookup: Dateinamen werden beim Packen **klein geschrieben**, `CPackManager::NormalizePath` macht Lookups ebenfalls klein → `import localeInfo` findet `localeinfo.py`.
- `.py`-Dateien liegen im Pack verschlüsselt; `system.py` dekodiert Text (Encoding-Erkennung via `coding:`-Kommentar) und führt ihn mit `exec(compile(...))` aus.
- **Server-Befehle** (`CHAT_TYPE_COMMAND`): `CPythonNetworkStream::ServerCommand` (`src/UserInterface/PythonNetworkStreamCommand.cpp`) gibt die Zeile an `game.py` `BINARY_ServerCommand_Run` → `stringCommander.Analyzer` (Tabelle `__ServerCommand_Build`); unbekannte Befehle landen als `Unknown Server Command` in `syserr.txt`. Seit `[2a-21]`: `BonusInfo <exp> <gold> <drop> <events>` → `uiaffectshower.AffectShower.SetBonusInfo` (Grundbonus- und Event-Symbol ganz links in der Affekt-Leiste, Format in `srv:Documents/STRUKTUR.md` Kap. 4.10). Seit `[F-08]`: Event-Eintrag `wkdrop:<fieldboss|dungeonboss|metin>:<prozent>:<rest>` (Wochenend-Event, mehrfacher Drop-Wurf) → eigene Tooltip-Zeile über `_BonusWeekendLine` (`uiaffectshower.py`), Texte `BONUS_WEEKEND_*`; nicht in der Summe.

### 4.5 Asset-/Resource-Laden

```
Anfrage (Modell, Textur, Sound …)
  └─ CResourceManager (Map CRC32(Dateiname) → CResource, Referenzzählung)
       ├─ synchron:  CPackManager::GetFile → zstd-Dekompression (+ ggf. XChaCha20) → CResource::OnLoad
       └─ asynchron: PushBackgroundLoadingSet → CFileLoaderThread::Request
                       → CGameThreadPool-Worker: CPackManager::GetFile, danach Sleep(PRE_LOADING_DELAY_TIME)
                       → Hauptthread: ProcessBackgroundLoading → OnLoad, Referenz 30 s halten
  Karten: AreaLoaderThread lädt Terrain-/Area-Blöcke über denselben Thread-Pool
  Freigabe: Ressourcen ohne Referenz werden nach 30 s gelöscht (max. 30 Prüfungen pro Frame)
```

- **Pack-Format** (`PackLib/config.h`): Header (Anzahl, Datenbeginn, Nonce) + Index aus `TPackFileEntry` (Name max. 260 Zeichen, Offset, Größen, Verschlüsselungs-Flag, Nonce) + Daten. Index ist mit dem Header-Nonce verschlüsselt, Nutzdaten zstd-komprimiert, nur `.py` zusätzlich verschlüsselt. Schlüssel ist fest einkompiliert und muss zwischen PackMaker und Client identisch sein.
- **Festplatten-Fallback:** Nicht in Packs gefundene Pfade werden von der Platte gelesen (z. B. `bgm/*.mp3`).
- **UI-Bilder/Design** (Bestandsaufnahme `[C-DESIGN-a]`, Details `Documents/client_design.md` Kap. 1): Bildlader `CGraphicImageTexture::CreateFromMemoryFile` DDS → stb_image → D3DX, Größen ohne Zweierpotenz-Zwang; `.sub` = Rechteck in einem Atlas (`version 1.0` Suchpfad `d:/ymir work/ui/`, `2.0` Ordner der `.sub`); Pack-Liste fest in `UserInterface.cpp` (`packFiles`); Schrift FreeType, `fonts/<name>.ttf` vor `C:\Windows\Fonts`; Fenstertitel `localeInfo.APP_TITLE` („StarWorld 2“), Symbol `src/UserInterface/starworld2.ico`. Seit `[C-DESIGN-b]`: Rahmen-/Titelleisten-/ThinBoard-Texturen `ETC/ymir work/ui/pattern/*` im Website-Look (Erzeugung `tools/design/gen_assets.py`), Farben in Python über `ui.HexColor(0xRRGGBB[, alpha])` (sicher statt gepackter `0xff…`-Literale), Tooltip-Palette in `uitooltip.py`.
- **Locale-Daten** (`LoadLocaleData`): `item_list.txt`, `item_proto`, `itemdesc.txt`, `mob_proto`, `SkillDesc.txt`, `SkillTable.txt`, `insult.txt` aus `locale/<xx>` bzw. `locale/common`.

### 4.6 Rendering

- `CGraphicDevice` erzeugt ein **D3D9Ex**-Gerät (Hardware-/Pure-/Mixed-/Software-Vertex-Processing je nach Caps; ohne T&L → Granny-Min-LOD), 2 Backbuffer, Device-Lost-Handling.
- `CStateManager` cached Render-States; Vertex-/Index-Buffer statisch/dynamisch; Schatten über eine Charakter-Schattentextur.
- Modelle: Granny `.gr2` → `CGrannyModel`/`CGrannyModelInstance` mit Mesh-Deformern (Skinning auf CPU, `GrannyDeformPositionNormal`).
- Sichtbarkeit: `CCullingManager` mit SphereLib-Sphere-Tree; Terrain-Quadtree; dynamische Sichtweite nach Renderzeit.
- Text: FreeType-Glyph-Texturen (`GrpFontTexture`), Arabisch-Shaping aus EterLocale.
- **Shader:** Es gibt keine Shader-Dateien (`.fx`/`.hlsl`/`.vsh`/`.psh`) in beiden Repos. Einzige aktive Shader sind Inline-Assembler-Programme `vs.1.1` für SpeedTree-Blätter/-Stämme (`SpeedTreeLib/VertexShaders.h`, `D3DXAssembleShader`). Die früheren generischen Klassen `CVertexShader`/`CPixelShader` wurden in Schritt 1c entfernt (ungenutzt). Ansonsten Fixed-Function-Pipeline.

### 4.7 Audio

- `SoundEngine` (miniaudio `ma_engine`): Sounds werden über `CPackManager` aus Packs geladen und gecacht; 3D-Sounds (Charaktere, Effekte, Umgebung) mit Positionsupdate, Musik (`bgm/`) mit Fades, Lautstärken aus `metin2.cfg`.
- Python-Modul `snd`; Motion-Events (`.msa`/`.mss`) lösen Sounds aus.

---

## 5. Bekanntes / Auffälliges bei der Bestandsaufnahme

> Reine Beobachtungen zur späteren Bewertung. Nichts davon wurde geändert. Jeder Punkt ist mit ID in `Documents/TODO.md` unter dem passenden Unterschritt eingetragen. Angaben mit „zu prüfen“ konnten ohne Windows-Build nicht bestätigt werden.

### 5.1 Ladezeit- und Speicher-Hotspots

| # | Fundstelle | Beobachtung | Mögliche Auswirkung |
|---|---|---|---|
| L1 `[5b-01]` ✅ behoben (`src@304ffaa`, `cl@7c57ec4`) | `config/metin2.cfg` (`PRE_LOADING_DELAY_TIME 20`) ↔ `EterLib/ResourceManager.cpp` (Default 1 ms) ↔ `FileLoaderThread.cpp:87` | Im Code wurde die Pause auf 1 ms gesenkt, die mitgelieferte Konfiguration setzt sie aber wieder auf **20 ms**. Jeder Hintergrund-Ladeauftrag blockiert danach einen Pool-Worker 20 ms per `Sleep` – derselbe Pool lädt auch Karten-Areas. | Spürbar langsameres Nachladen bei Kartenwechsel/vielen Objekten |
| L2 `[4a-01]` ✅ behoben (`src@fd97fa5`) | `EterLib/ResourceManager.h:63` (`std::map<long, CResource*>`) + `ResourceManager.cpp` (`ProcessBackgroundLoading`) | Die Liste „Referenz nach 30 s freigeben“ ist nach **Zeitstempel** geschlüsselt. Alle in einem Frame fertig geladenen Ressourcen haben denselben Zeitstempel → `insert` übernimmt nur die erste; die zusätzliche Referenz der übrigen wird **nie freigegeben**. | Speicherleck: vorab geladene Ressourcen bleiben dauerhaft im RAM |
| L3 `[5b-02]` ✅ entschärft (`src@a54f06d`) | `UserInterface.cpp` `PackInitialize` | 88 Packs werden sequenziell gemappt und **jeder Index-Eintrag einzeln** entschlüsselt und in eine `unordered_map<string,…>` kopiert (jeder Eintrag enthält ein 261-Byte-Namensfeld). | Startzeit und RAM steigen mit der Gesamtzahl der Dateien (~54k) |
| L4 `[5b-03]` | `CPack::GetFileWithPool` | Pro Datei neuer `std::vector` (Ergebnis) + bei verschlüsselten Dateien Kopie der komprimierten Daten. Der `BufferPool` wird für das Ergebnis nur im Festplatten-Fallback genutzt. | Viele Allokationen beim Laden |
| L5 `[5b-04]` | `m2dev-client/assets` | **~15.300 redundante Dateikopien (~367 MB)** mit identischem Inhalt (MD5) in verschiedenen Ordnern, z. B. die fünf `indoor*dungeon*`-Ordner. | Größere Packs, längeres Packen, mehr Download-Volumen |
| L6 `[3d-03]` | `PythonApplication::Process` | Ein Thread für Netzwerk, Update und Render; Frame-Begrenzung per `Sleep`; Skinning auf der CPU (Granny). | CPU-gebunden bei vielen Charakteren |
| L7 `[5c-01]` | `ResourceManager` | Ressourcen werden über **CRC32 des Dateinamens** identifiziert. | Theoretische Kollisionen → falsche Ressource (selten) |

### 5.2 Kopplungen und Reihenfolge-Abhängigkeiten

- **Pack-Liste fest im Code** (`UserInterface.cpp`): Neue Asset-Ordner werden ohne Code-Änderung nicht geladen. Der Ordner `outdoorempirebattle1` wird gepackt, aber **nie geladen** (enthält die richtige `t1`-Fassung → TODO `[2b-03]`); `Outdoor` wurde in Schritt 1c entfernt.
- **Pack-Priorität:** `CPackManager::AddPack` überschreibt bestehende Einträge, d. h. der **zuletzt** geladene Pack gewinnt. In der Liste stehen die `patch*`/`metin2_patch_*`/`season*`-Packs **vor** den Basis-Packs (`pc`, `monster`, `effect`, `ETC` …). Byte-Vergleich: **1.158** virtuelle Pfade existieren in mehreren geladenen Ordnern mit unterschiedlichem Inhalt; in **889** Fällen gewinnt dabei ein Basis-Ordner gegen einen Patch-Ordner (z. B. `ymir work/effect/background/*.mse`: `metin2_patch_eu3` ← `Effect`). Ob das gewollt ist, ist **zu prüfen**.
- **Python ↔ C++:** Die 3D-Szene wird aus `game.py` gerendert; Modulnamen/Funktionssignaturen der 33 C++-Module sind die API der gesamten UI → jede Umbenennung erfordert Änderungen in beiden Repos.
- **Client ↔ Server:** `Packet.h`, `item_proto`/`mob_proto`-Strukturen (`DumpProto` hat eigene Kopien der Structs) und der Paket-Kryptoablauf müssen zu `m2dev-server-src` passen.
- **PackMaker ↔ Client:** gleicher fest einkompilierter Schlüssel aus `PackLib/config.h`; der Schlüssel ist ein offensichtlicher Platzhalter (`00 11 22 33 …`), und der Index aller Einträge wird mit derselben Nonce verschlüsselt (Keystream-Wiederverwendung). Für Asset-Schutz faktisch wirkungslos.
- **Feste Server-IP** in `assets/root/serverinfo.py` (`SERVER_IP = "178.18.255.214"`) – landet in `root.pck`.
- `CPackManager::GetFileWithPool` liest `m_entries` ohne Lock (nur `AddPack` sperrt). Unkritisch, solange Packs ausschließlich beim Start geladen werden.

### 5.3 Potenzieller Dead Code / Altlasten

| Bereich | Befund |
|---|---|
| ~~`__PERFORMANCE_CHECK__`, `__VTUNE__`, `NANOBEGIN/NANOEND` u. a.~~ | **Entfernt in Schritt 1a** (`src@1dfcf81`); bewusst behaltene Schalter siehe TODO `[1a-08]` |
| ~~`EterLib/JpegFile.*`~~ | **Behoben in [2b-05]** (`src@bd06688`): Screenshots über `stb_image_write` |
| ~~`UserInterface/MovieMan.cpp`~~ | **Entfernt in [3b-03]** (`src@b2742b0`) |
| `ScriptLib/PythonLauncher.cpp` | ~~`Py_FrozenFlag`~~ → `PyConfig` in [3c-02] (`src@75fbd3c`); `RunMemoryTextFile`/`RunCompiledFile` vermutlich ungenutzt (zu prüfen) |
| `config.exe` | 32-Bit-Binary ohne Quellcode |

### 5.4 Build-/Doku-Unstimmigkeiten

- README nennt **C17** als C-Standard „wie in CMakeLists definiert“ – tatsächlich steht dort `CMAKE_C_STANDARD 23`.
- README erwähnt die Konfiguration **MinSizeRel**, `CMAKE_CONFIGURATION_TYPES` enthält sie nicht.
- Für **Python** und **Granny** gibt es nur eine (Release-)Lib, während der Debug-Build `/MTd` nutzt – mögliche CRT-Mismatch-Warnungen/-Fehler im Debug-Build (zu prüfen).
- `python314_static.lib` (~105 MB) und weitere Binär-Libs liegen direkt in Git (kein LFS, `.gitattributes` leer).
- CI (`.github/workflows/main.yml`): Auslöser `push` (`main`, `ki`) und `workflow_dispatch` sind eingetragen, die Actions-API verzeichnet aber keinen einzigen `push`-Lauf (Stand 24.12.2026, Ursache nicht geklärt) – gebaut wird per manuellem Start.
- Viele koreanische Kommentare (CP949/EUC-KR) erscheinen in UTF-8-Editoren als Zeichensalat; `/utf-8` ist gesetzt, `/wd4828` unterdrückt die Warnung dazu.

### 5.5 Kennzahlen

| Kennzahl | Wert |
|---|---|
| Eigener C/C++-Code (ohne frozen Python) | ~165.000 Zeilen |
| Größte Dateien | `PythonNetworkStreamPhaseGame.cpp` (4.357), `InstanceBase.cpp` (3.179), `PythonPlayerModule.cpp` (2.571) |
| Python-UI-Code (`assets/root`) | ~40.300 Zeilen; größte: `ui.py` (3.716), `uiguild.py` (2.886), `uitooltip.py` (2.718), `game.py` (2.232) |
| Pack-Quellordner | 89 (88 werden geladen; Stand nach Schritt 1c) |
| Asset-Dateien | ~54.200 (~2,2 GB) |
| Sprachen | 17 (+ `common`) |

---

## 6. Abgleich mit den Server-Repos

> Grundlage: `m2dev-server@baece27` (Branch `ki`). Verglichen wurde, welche Client-Asset-Ordner der Server tatsächlich braucht.
> Skripte der Analyse liegen nicht im Repo; Methode unten beschrieben, Ergebnisse sind reproduzierbar.

### 6.1 Wie Client und Server Karten zuordnen

- Der Server kennt Karten über `share/locale/english/map/index` (Index → Name) und `<karte>/Setting.txt` (`BasePosition`, `MapSize`). Welche Karten ein Kanal betreibt, steht in `channels.py` (`MAP_ALLOW_NORMAL` für Kanal 1–4, `MAP_ALLOW_SPECIAL` für Kanal 99) – **66 aktive Karten**.
- Der Client wählt die Karte **nicht über den Namen, sondern über die Weltposition**: `CPythonBackground::Warp` → `GlobalPositionToMapInfo` → Einträge aus `atlasinfo.txt` (`CMapManager::__LoadMapInfoVector`, zuerst `locale/<xx>/AtlasInfo.txt`, sonst `root/atlasinfo.txt`; im Repo existiert nur `root/atlasinfo.txt`).
- Dadurch dürfen Namen abweichen (Server `metin2_map_monkey_dungeon` = Client `metin2_map_monkeydungeon`, Server `map_n_threeway` = Client `map_a2`, Server `metin2_map_devilcatacomb` = Client `metin2_map_devilsCatacomb`). Mehrere Server-Karten können dieselben Client-Daten nutzen (z. B. 5 Affen-Dungeons → `indoormonkeydungeon1`).
- `mapproperty.txt` kann per `ParentMapName` auf eine andere Karte verweisen (Gildendörfer `_01/_02/_03` → `metin2_guild_village`).

### 6.2 Methode

1. Aktive Server-Karten → `BasePosition` → passender Eintrag in `atlasinfo.txt` → Client-Kartenpfad → Asset-Ordner, die diesen Pfad liefern (inkl. Parent-Karten).
2. Inhaltlicher Abgleich je Karte: Server-`server_attr` (LZO, 128×128 Zellen à 50 Einheiten je Sectree) mit den Client-`attr.atr` (256×256 Zellen à 100 Einheiten je Area) verglichen; Bit 0 = blockiert. Ergebnis in % gleicher Zellen.
3. Monster/NPCs: Server-`share/conf/mob_proto.txt` (Vnum + Ordner) gegen `root/npclist.txt` und Modellordner `ymir work/monster|monster2|npc|npc2`.

### 6.3 Ergebnis je Asset-Ordner

| Ordner | Benötigt? | Befund |
|---|---|---|
| `Outdoor` | **nein → in 1c gelöscht** | Karte `metin2_map`, `MapType "Invalid"`, kein Atlas-Eintrag, keine Server-Karte → Editor-Vorlage. TODO `[1c-08]` |
| `outdoorempirebattle1` | **ja – richtige Fassung** | Enthält `metin2_map_t1` (Server-Index 103). Begehbarkeit **100 %** identisch mit dem Server, `Environment map_b_fielddungeon2.msenv` wie auf dem Server. Wird aktuell **nicht geladen**. TODO `[2b-03]` |
| `outdoort1` | Ordner ja, **Inhalt falsch** | Liefert die geladene `metin2_map_t1`, stimmt aber nur zu **89,5 %** mit dem Server überein (`t1.msenv`). TODO `[2b-03]` |
| `outdoorfielddungeon1` | **ja**, aber nicht erreichbar | `map_b_fielddungeon` passt zu Server-Karte 100 `metin2_map_fielddungeon` (gleiche Größe 2×2, gleiches Environment, 95,8 % Begehbarkeit). In `atlasinfo.txt` fehlt der Eintrag für Position (3200000, 0) → Client kann die Karte nicht laden. TODO `[2c-05]` |
| `metin2_patch_pet2` | **nein → in 1c gelöscht** | 5 Modelle (`leopard`, `turkey`, `leopard_young1`, `egg_pet`, `rabbit_pet`), keines im Server-`mob_proto`. TODO `[1c-10]` |
| alle übrigen 86 geladenen Ordner | **ja** | Liefern mindestens eine aktive Karte und/oder vom Server genutzte Modelle bzw. allgemeine Assets (PC, Effekte, Items, UI, Sound, Locale). |

**Auffällige Kartenfassungen (geladene Fassung < 100 % Übereinstimmung):**

| Karte (Server-Index) | Geladen aus | % | Besser passende Fassung |
|---|---|---:|---|
| `metin2_map_t1` (103) | `outdoort1` | 89,5 | `outdoorempirebattle1` = 100 |
| `season2/metin2_map_skipia_dungeon_01` (72) | `season2` (gewinnt wegen Ladereihenfolge) | 94,8 | `season3_eu` = 100 (wird von `season2` überschrieben) |
| `metin2_map_skipia_dungeon_02` (73) | `patch2` | 96,9 | `season1/metin2_map_skipia_dungeon_02` = 100 (anderer Pfad, nicht im Atlas) |
| `metin2_map_deviltower1` (66) | `indoordeviltower1` | 92,6 | – |
| `metin2_map_milgyo` (65), `_t2/_t3/_t4` (105/110/111), `_guild_01–03` (4/24/44), `wl_01` (69), `sungzi` (114) | jeweilige Ordner | 97–99,6 | – |
| `metin2_map_trent02` (68) | `outdoortrent02` | – | Größe abweichend: Client 4×4 Areas, Server 3×3 |
| `sungzi_*_hill_01–03`, `sungzi_snow_pass01–03` (118–128) | `season1` | 2,5–6,4 | Werte so niedrig, dass ein Format-/Koordinatenunterschied wahrscheinlicher ist als falsche Daten – zu prüfen |

Ziel-Zustand je Karte ist 100 % (die meisten Karten erreichen das bereits). Abweichungen bedeuten, dass Client und Server unterschiedliche begehbare Flächen annehmen (Laufen gegen unsichtbare Wände bzw. durch Hindernisse).

**Weitere Befunde**
- Server-Karte 101 `metin2_map_resources_zon` (Kanal 99) hat **keine** Client-Daten und keinen Atlas-Eintrag. TODO `[2c-05]`
- *(in Schritt 1c bereinigt, 26 gelöscht, 1 behalten)* In `season1`, `season2` und `season3_eu` lagen **27 Kartenkopien ohne aktive Server-Karte**: 18 ohne Atlas-Eintrag (u. a. `siege_01–03`, `sungzi_milgyo_pass_01–03`, `shinsutest_01`, `guild_inside01`) und 9 mit Atlas-Eintrag, aber ohne Server-Karte (u. a. `*_a`-Varianten, `n_desert_02`, `n_flame_02`, `ew02`). TODO `[1c-09]`
- *(in Schritt 1c entfernt)* `atlasinfo.txt` enthielt 22 Einträge ohne aktive Server-Karte (z. B. `map_b2`, `map_c2`, `metin2_map_bf*`, `metin2_map_t5`). TODO `[1c-09]`
- Monster/NPC: Zuordnung über `npclist.txt` (`vnum ordner` bzw. Alias-Zeilen `0 alias ordner`, `mob_proto`-Spalte `FOLDER` nennt den Alias). Korrekt ausgewertet waren 11 Modellordner ungenutzt; sie wurden in Schritt 1c gelöscht (TODO `[1c-10]`). Die frühere Zahl „464 von 488“ war wegen fehlender Alias-Auswertung zu niedrig.

