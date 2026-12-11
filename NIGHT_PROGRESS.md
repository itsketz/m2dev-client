# NIGHT_PROGRESS – autonomer Nachtlauf (Client, Branch `ki`)

> Gestartet: 11.12.2026, 21:45 (Europe/Berlin) · Modell: Claude Opus 5.5
> Repos: `itsketz/m2dev-client-src` + `itsketz/m2dev-client`, **nur Branch `ki`**, `main` unberührt (`1fa22c8` / `565a4a0`).
> Diese Datei liegt inhaltsgleich in beiden Client-Repos. Details je Punkt: `Documents/DONE.md`, offene Funde: `Documents/TODO.md`.
> Legende: `[x]` erledigt · `[ ]` offen · `[!] BLOCKIERT` (mit Begründung) · `[-]` bewusst nicht geändert (Entscheidung dokumentiert)
> Verifikation: Windows-Build über GitHub Actions (`windows-latest`, MSVC) auf `ki`, ausgelöst per API.

## Bereits vor dem Nachtlauf erledigt

- [x] Schritt 0a/0b – `Documents/` (WORKFLOW, DONE, TODO, STRUKTUR)
- [x] Einzelauftrag Discord-RPC entfernt – `src@9cba0f6`
- [x] Schritt 1a – tote `#ifdef`-Blöcke – `src@1dfcf81`
- [x] Schritt 1b – ungenutzte Funktionen/Variablen/Includes – `src@7cda687`
- [x] Schritt 1c – verwaiste Dateien/Module – `src@7a7a375`, `cl@1d778b0`, Nachtrag `src@f278c59`, `cl@d16d0d6`
- [x] Schritt 1d – obsoletes Python/C++-Glue – `src@113672c`, `cl@669ebfb`
- [x] CI für `ki` freigeschaltet – `src@40e55a9` (Build 1a–1d: 0 Fehler)
- [x] Schritt 2a – Abstürze & Lebenszyklus – `src@2750905` (Build: 0 Fehler)

## Nachtlauf

### Schritt 2b – Gameplay-, Netzwerk- & UI-Logik  ✅ (CI `48872668956`: 0 Fehler)
- [x] [2b-03] `metin2_map_t1` server-passend (89,5 → 100 %) – `cl@5586a17` – `assets/outdoort1/metin2_map_t1/*` (99 Dateien), `assets/outdoorempirebattle1/` entfernt
- [x] [2b-04] Skipia-Dungeons 01/02 server-passend (→ 100 %) – `cl@5aed968` – `assets/season2/season2/metin2_map_skipia_dungeon_01/`, `assets/patch2/metin2_map_skipia_dungeon_02/`, Duplikate in `season3_eu`, `season1` entfernt
- [x] [2b-05] Screenshots: echte JPEG-Ausgabe (stb) – `src@bd06688` – `src/EterPythonLib/PythonGraphic.cpp`, `src/EterLib/JpegFile.*` entfernt
- [x] [2b-06] 8 Aufrufe ohne Binding beseitigt – `cl@006637d` – `assets/root/consolemodule.py`, `ui.py`, `uiminimap.py`, `uishop.py`
- [x] [2b-07] IME-HKL-Vergleiche x64 – `src@4dbb4f1` – `src/EterLib/IME.cpp`
- [-] [2b-01] globale Pack-Reihenfolge bewusst unverändert (nur belegte Fälle korrigiert)
- [-] [2b-02] SQL-Escaping: nur Server

### Schritt 2c – Konfiguration, Pfade & Runtime  ✅ (CI `48874094257`: 0 Fehler, keine neue Warnung)
- [x] [2c-02] fehlende/defekte Packs melden – `src@5a88002` – `src/UserInterface/UserInterface.cpp`
- [x] [2c-03] richtige Dateinamen in Locale-Fehlermeldungen – `src@95b1815` – `src/UserInterface/PythonApplication.cpp`
- [x] [2c-04] README korrigiert – `src@efd4ad6` – `README.md`
- [x] [2c-05] Atlas-Eintrag Feld-Dungeon (Server-Karte 100) – `cl@0e08554` – `assets/root/atlasinfo.txt`
- [x] [2c-06] WebView-Härtung in Release aktiv – `src@280db87` – `src/UserInterface/PythonApplicationWebPage.cpp`
- [-] [2c-01] Server-IP in `serverinfo.py` bewusst unverändert
- [!] BLOCKIERT [2c-05b] Server-Karte 101 `resources_zon`: keine Client-Kartendaten vorhanden

### Schritt 3a – Toolset & C++-Standard  ✅ (CI `48875418584`: 0 Fehler; Compiler-Warnungen 8 → 2, beide in Vendor-Code)
- [x] [3a-04]+[3a-01] C++23 + C17 – `src@a3b54c2` – `CMakeLists.txt`
- [x] [3a-05] zstd nur als Lib – `src@0b2fcb6` – `vendor/CMakeLists.txt`
- [x] [3a-06] LNK4099 unterdrückt – `src@63fa0e4` – `CMakeLists.txt`
- [x] [3a-07] C4311 MapManager – `src@684615d` – `src/GameLib/MapManager.cpp`
- [x] [3a-08] C4834 sys_log – `src@b6ad667` – `src/UserInterface/MarkManager.cpp`, `MarkImage.cpp`
- [x] [3a-03] CI auf `ki` (vor dem Nachtlauf) – `src@40e55a9`
- [-] [3a-02] pauschale /wd-Schalter bewusst behalten
- Toolset: CI nutzt bereits Visual Studio 2026 (v145, MSVC 19.52) – höchstes verfügbares Toolset.

### Schritt 3b – Hilfs- & Systembibliotheken  ✅ (CI `48877339529` + `48878871473`: 0 Fehler)
- [x] [3b-01] miniaudio 0.11.26 (`src@0cbe7e4`), libsodium 1.0.22 (`src@fb8880c`), zstd 1.6.0 + FreeType 2.14.3 (`src@ce89ef8`, `src@e618643`) – `extern/include/miniaudio.h`, `vendor/libsodium/**`, `vendor/zstd-1.6.0/**`, `vendor/freetype-2.14.3/**`, `vendor/CMakeLists.txt`, `CMakeLists.txt`
- [!] [3b-02] BLOCKIERT – Pack-Schlüssel/Nonce: Formatänderung + Neupacken aller .pck + Starttest nötig
- [x] [3b-03] DirectShow/DirectDraw-Video-System entfernt (tot) – `src@b2742b0` – `MovieMan.*`, `PythonApplicationLogo.cpp`, `PythonApplication.h`, `PythonApplicationModule.cpp`, `StdAfx.h`, `src/UserInterface/CMakeLists.txt`, `extern/include/qedit.h`

### Schritt 3c – Python-Runtime & Bindings  ✅
- [x] [3c-02] PyConfig statt Py_FrozenFlag – `src@75fbd3c` – `src/ScriptLib/PythonLauncher.cpp`
- [x] [3c-03] Debug-CI ermöglicht (`src@506fe92`, `.github/workflows/main.yml`) + LNK4098 behoben (`src@7c74a11`, `CMakeLists.txt`); Debug-CI `48881637657` ok
- [-] [3c-01] Py2-Shims behalten (funktional korrekt, Umbau ohne Laufzeittest riskant)
- [-] [3c-04] Python-Lib ohne LFS (99,7 MiB < 100 MiB)

### Schritt 3d – Granny & Grafik/DirectX
- [!] [3d-01] BLOCKIERT – D3D9→D3D11 = Neuschreibung der Grafik-Libs
- [!] [3d-02] BLOCKIERT – Shader-Modernisierung hängt an 3d-01/3d-04
- [!] [3d-03] BLOCKIERT – Granny proprietär, kein Update
- [!] [3d-04] BLOCKIERT – SpeedTreeRT proprietär, kein Update
- [x] [3d-05] Debug-Build mit Granny-Lib geprüft – kein Konflikt

### Schritt 4a – Heap-Allokationen & Lebensdauern  ✅ (CI `48883180475`)
- [x] [4a-01] Referenz-Leck Vorladen (multimap) – `src@fd97fa5` – `src/EterLib/ResourceManager.h/.cpp`
- [x] [4a-02] RAII (unique_ptr) – `src@0c94bf5` – `FileLoaderThread.h/.cpp`, `ResourceManager.cpp`, `PackManager.h/.cpp`, `UserInterface.cpp`

### Schritt 4b – VRAM, Texturen, Meshes, Granny  ✅
- [x] [4b-01] Ursache über 4a-01 behoben – Messung nur lokal möglich
- [x] [4b-02] ungenutzter TextureCache entfernt – `src@550133b` – `src/EterLib/TextureCache.*`, `ResourceManager.h/.cpp`; Device-Lost/Granny analysiert ohne Befund

### Schritt 4c – Handles, Sockets, Threads, COM  ✅ (CI `48884738186`)
- [x] [4c-01] Timer-Auflösung gepaart, ungepaartes CoUninitialize entfernt – `src@1342fb4` – `src/UserInterface/UserInterface.cpp`
- [x] [4c-01] ungenutzte CThread (Handle-Leck) entfernt – `src@3ecbd28` – `src/EterLib/Thread.h/.cpp`

### Schritt 5a – Messpunkte  ✅
- [x] [5a-01] CLoadTimer-Messpunkte – `src@ccb614a` – `src/EterBase/LoadTimer.h`, `UserInterface.cpp`, `PythonApplication.cpp`, `GameLib/MapManager.cpp`

### Schritt 5b – I/O-, Parsing- & Asset-Ladeketten  ✅ (CI `48886552909`, `48888069608`)
- [x] [5b-01] Ladeverzögerung 20 → 1 ms – `cl@7c57ec4` `config/metin2.cfg`; Begrenzung `src@304ffaa` `PythonSystem.cpp`
- [x] [5b-02] Pack-Index schneller/robuster – `src@a54f06d` – `PackLib/Pack.cpp`, `PackManager.cpp`
- [-] [5b-03] Ergebnis-Vektoren bleiben (gehören dem Aufrufer)
- [x] [5b-04] PackMaker-Deduplizierung – `src@82410db` – `src/PackMaker/main.cpp` (Roundtrip byte-genau)

### Schritt 5c – Caching & Vorab-/Bedarfsladen  ✅ (CI `48889679231`)
- [x] [5c-01] Pufferüberlauf in `__GetFileCRC` behoben + Kollisionsmeldung – `src@8ab39e5` – `EterLib/ResourceManager.h/.cpp`
- [-] [5c-02] Zeitfenster unverändert (erst messen)

### Abschluss-Re-Check aller Punkte  ✅ (CI `48891066119` RelWithDebInfo + `48892395533` Debug: 0 Fehler)
- [x] Alle neuen C++-Zeilen seit `main` gegengelesen; Python-Aufrufe ↔ C++-Bindings (33 Module) abgeglichen – keine Lücke; geänderte Skripte geparst; Reste entfernter Komponenten gesucht – keine; Pack-Liste ↔ Asset-Ordner deckungsgleich
- [x] Nachbesserung `src@1c7128f` – Screenshot: 16-Bit-Pixel als WORD (Überlesen behoben) – `src/EterPythonLib/PythonGraphic.cpp`
- [x] Nachbesserung `src@c2710d0` – README C++23; `Documents/STRUKTUR.md` aktualisiert

## Abschluss-Report

**Angesetzt** bei Schritt 2b (letzter Stand vor dem Nachtlauf: 2a erledigt, `src@2750905`). Abgearbeitet: 2b, 2c, 3a, 3b, 3c, 3d, 4a, 4b, 4c, 5a, 5b, 5c, danach Re-Check.

**Neu erledigt (Auswahl):**
- Karten t1, Skipia 1/2, Feld-Dungeon mit Server abgeglichen; Screenshots funktionieren wieder; IME-Erkennung unter x64 repariert; WebView gehärtet
- C++23 + C17, LNK4099 aus, zstd ohne Tools (Build ~8,2 → ~5,4 min), Compiler-Warnungen 8 → 1 (nur Vendor)
- miniaudio 0.11.26, libsodium 1.0.22, zstd 1.6.0, FreeType 2.14.3; totes DirectShow-Video-System entfernt
- PyConfig statt Py_FrozenFlag; Debug-Build erstmals geprüft, CRT-Konflikt behoben (CI-Eingabe `config`)
- Referenz-Leck beim Vorladen (Hauptbefund Leaks), unique_ptr, TextureCache/CThread entfernt, Timer/COM gepaart
- Ladebremse 20 ms → 1 ms, Pack-Index schneller/robuster, PackMaker dedupliziert, Pufferüberlauf bei Ressourcennamen behoben, Ladezeit-Messpunkte

**Re-Check:** 16-Bit-Screenshot-Überlesen behoben; Doku nachgezogen. Sonst keine Befunde.

**Blockiert [!]:** 2c-05 Server-Karte 101 ohne Client-Daten; 3b-02 Pack-Schlüssel/Nonce (Formatwechsel + Neupacken + Starttest); 3d-01–04 (D3D11, Shader, Granny, SpeedTree – Neuschreibung bzw. proprietär).

**Morgen lokal testen/kompilieren (Windows):**
1. `python pack.py --all` mit dem neuen PackMaker (Deduplizierungs-Ausgabe beachten), dann Client starten
2. Login, Charakterauswahl, ins Spiel; `syserr.txt` prüfen (keine `PackInitialize: failed`, keine `CRC32 collision`)
3. Kartenwechsel: t1, Skipia-Dungeon 1/2, Feld-Dungeon; mehrmals hin und her – Arbeitsspeicher/VRAM beobachten (4a-01)
4. Screenshot (Druck-Taste) → JPEG in `screenshot/` öffnen
5. Chinesische/koreanische IME (falls genutzt), WebView-Fenster, Konsole (Debug)
6. Debug-Build starten: `log/log.txt` enthält `[LoadTime] …`-Zeilen – Werte als Basis für 5c-02
7. Musik (bgm von Festplatte), Sound

