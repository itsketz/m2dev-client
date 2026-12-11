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

### Schritt 3a – Toolset & C++-Standard
- [ ] wird bearbeitet …

### Schritt 3b – Hilfs- & Systembibliotheken
- [ ] offen

### Schritt 3c – Python-Runtime & Bindings
- [ ] offen

### Schritt 3d – Granny & Grafik/DirectX
- [ ] offen

### Schritt 4a – Heap-Allokationen & Lebensdauern
- [ ] offen

### Schritt 4b – VRAM, Texturen, Meshes, Granny
- [ ] offen

### Schritt 4c – Handles, Sockets, Threads, COM
- [ ] offen

### Schritt 5a – Messpunkte
- [ ] offen

### Schritt 5b – I/O-, Parsing- & Asset-Ladeketten
- [ ] offen

### Schritt 5c – Caching & Vorab-/Bedarfsladen
- [ ] offen

### Abschluss-Re-Check aller Punkte
- [ ] offen

## Abschluss-Report
*(folgt am Ende)*
