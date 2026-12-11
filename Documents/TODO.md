# TODO – Fundstellen je Unterschritt

> Einträge aus der Analyse; noch nichts davon ist umgesetzt.
> Format: `[ID]` Befund – Fundstelle – Hinweis. „zu prüfen“ = statisch nicht abschließend belegbar.
> `src:` = `m2dev-client-src`, `cl:` = `m2dev-client`.
> Erledigte Punkte werden abgehakt (`- [x]`) und in `Documents/DONE.md` referenziert.

---

## Schritt 0 — Bestandsaufnahme

### Schritt 0a
- [x] `Documents/WORKFLOW.md`, `DONE.md`, `TODO.md` angelegt.

### Schritt 0b
- [x] `Documents/STRUKTUR.md` erstellt (vorher `Documentation/STRUKTUR.md`, verschoben).

---

## Schritt 1 — Dead Code entfernen

### Schritt 1a
*Tote `#ifdef`-Blöcke & ungenutzte Feature-Flags*
- [ ] `[1a-01]` `__PERFORMANCE_CHECK__` wird nirgends definiert – `src:src/UserInterface/PythonApplication.cpp` (Messblöcke in `Process()`), `src:src/UserInterface/PythonNetworkStreamPhaseGame.cpp`. Hinweis: Für Schritt 5a ggf. durch echte Messpunkte ersetzen statt nur löschen.
- [ ] `[1a-02]` `__VTUNE__` wird nirgends definiert – `src:src/UserInterface/PythonApplication.cpp` (`Process()`).
- [ ] `[1a-03]` `NANOBEGIN`/`NANOEND` sind leere Makros (Rest alter Schutzsoftware) – Definition u. a. `src:src/EterGrnLib/StdAfx.h`, Verwendung in mehreren Libs (`PythonApplication.cpp`, `PythonNetworkStream*.cpp`, `EterLib/Input.cpp`, `GameLib/MapOutdoorLoad.cpp`, `SphereLib/spherepack.cpp`, `PRTerrainLib/TextureSet.cpp` …).
- [ ] `[1a-04]` CMake-Defines `USE_LOD` und `DUNGEON_WORK` werden im Code nicht abgefragt – `src:CMakeLists.txt`.
- [ ] `[1a-05]` `ENABLE_DISCORD_RPC` ist auskommentiert (`src:src/UserInterface/Locale_inc.h`); zugehörige `#if`-Blöcke in `PythonApplication.cpp`, `PythonNetworkStream.h/.cpp`, `PythonNetworkStreamPhaseGame.cpp`. **Entscheidung nötig:** Feature behalten (dann aktiv lassen) oder samt Modul entfernen (→ 1c-04).
- [ ] `[1a-06]` Auskommentierte Altlogik: zweiter Frame-Skip-Block in `PythonApplication::Process()`, `m_pyNetworkDatagram.Process()`, `wndText`/`wndSlot`-Registrierung in `src:src/EterPythonLib/PythonWindowManagerModule.cpp` (Z. ~2672), ~310 Kommentarzeilen in `src:src/EterLib/JpegFile.cpp`.

### Schritt 1b
*Ungenutzte Funktionen, Klassen, Variablen & Includes*
- [ ] `[1b-01]` `sc_apszPythonLibraryFilenames` (Python-2-`.pyc`-Liste) unbenutzt – `src:src/UserInterface/UserInterface.cpp`.
- [ ] `[1b-02]` `GrannyError()` definiert, aber nie registriert (Callback wird mit `nullptr` gesetzt) – `UserInterface.cpp`. Alternative: Callback stattdessen aktivieren (dann eher Schritt 2c).
- [ ] `[1b-03]` Label `Clean:` ohne `goto` – `UserInterface.cpp` (`WinMain`).
- [ ] `[1b-04]` `#include "ProcessScanner.h"` ohne Nutzung – `UserInterface.cpp`, `PythonApplication.cpp`.
- [ ] `[1b-05]` `CPythonLauncher::RunMemoryTextFile` und `RunCompiledFile` werden außerhalb von `PythonLauncher.*` nicht aufgerufen – `src:src/ScriptLib/PythonLauncher.cpp/.h`.
- [ ] `[1b-06]` `CVertexShader`/`CPixelShader` (Assemblieren von Shader-Dateien) werden außerhalb ihrer eigenen Dateien nicht verwendet – `src:src/EterLib/GrpVertexShader.*`, `GrpPixelShader.*` (zu prüfen, ob über Makros/Vererbung doch genutzt).
- [ ] `[1b-07]` `m_pyNetworkDatagram` nur noch in einem Kommentar – `PythonApplication.cpp`.

### Schritt 1c
*Verwaiste Dateien & tote Module*
- [ ] `[1c-01]` `ProcessScanner.cpp/.h` – nur inkludiert, keine Aufrufe – `src:src/UserInterface/`.
- [ ] `[1c-02]` `PythonExceptionSender.cpp/.h` – Klasse wird nirgends verwendet – `src:src/UserInterface/`.
- [ ] `[1c-03]` `vendor/DirectXMath` – nicht im Build, nirgends inkludiert – `src:vendor/DirectXMath`.
- [ ] `[1c-04]` Modul `src/Discord` + `UserInterface/Discord.h` – gebaut und gelinkt, Feature aus (hängt an Entscheidung 1a-05).
- [ ] `[1c-05]` `src:src/UserInterface/Version.py` – erzeugt `Version.h` per Perforce (`p4`), im Git-Workflow unbrauchbar.
- [ ] `[1c-06]` `cl:assets/root/rootlibcythonizer.py`, `makepackscript_onlyrootnopython.txt`, `test_affect.py` – Altlasten, werden in `root.pck` mitgepackt (`rootlibcythonizer.py` nutzt `imp`, in Python 3.12 entfernt). `test_affect.py` wird von keinem Skript importiert (geprüft).
- [ ] `[1c-07]` `vssver.scc` und `thumbs.db` in mehreren Asset-Ordnern (u. a. `cl:assets/Terrain/ymir work/terrainmaps/...`, `cl:assets/icon/icon/hair/`, `cl:assets/Zone/...`) – werden mitgepackt.
- [ ] `[1c-08]` Asset-Ordner `cl:assets/Outdoor` und `cl:assets/outdoorempirebattle1` werden gepackt, aber nie geladen (nicht in der Pack-Liste in `UserInterface.cpp`). **Entscheidung nötig:** löschen oder in die Pack-Liste aufnehmen (zu prüfen, ob eine Map sie braucht).

### Schritt 1d
*Obsoletes Python <-> C++-Glue*
- [ ] `[1d-01]` Python-Modul `grpThing` (`src:src/EterPythonLib/PythonGraphicThingModule.cpp`) – `initgrpThing()` wird nie aufgerufen, kein Python-Import gefunden.
- [ ] `[1d-02]` `psyco`-Block in `cl:assets/root/system.py` (Python-2-JIT, unter Python 3 nie vorhanden).
- [ ] `[1d-03]` Builtins `TRUE`/`FALSE` werden in `CPythonLauncher::Create` angelegt – werden noch in 4 Skripten unter `cl:assets/` genutzt → nur zusammen mit Umstellung der Skripte auf `True`/`False` entfernen.

---

## Schritt 2 — Bekannte Bugs fixen

### Schritt 2a
*Crashs & Instabilitäten / Lebenszyklus*
- [ ] `[2a-01]` `CFileLoaderThread::m_bShutdowned` ist ein normales `bool`, wird aber aus Pool-Threads gelesen und vom Hauptthread geschrieben (Data Race) – `src:src/EterLib/FileLoaderThread.h/.cpp`.
- [ ] `[2a-02]` `CPackManager::GetFileWithPool`/`IsExist` lesen `m_entries` ohne Lock, `AddPack` sperrt – aktuell unkritisch, solange Packs nur beim Start geladen werden – `src:src/PackLib/PackManager.cpp`.
- [ ] `[2a-03]` Shutdown-Reihenfolge prüfen: `CGameThreadPool` (statisch in `Main`) vs. `CFileLoaderThread` (statisches Member von `CResourceManager`) vs. `Py_Finalize` – zu prüfen auf Aufgaben, die nach dem Zerstören noch laufen.

### Schritt 2b
*Gameplay-, Netzwerk- & UI-Logik*
- [ ] `[2b-01]` **Pack-Priorität:** `AddPack` überschreibt → der zuletzt geladene Pack gewinnt; die Patch-/Season-Packs stehen in der Liste **vor** den Basis-Packs. 889 Pfade, bei denen eine Basis-Version eine abweichende Patch-Version verdrängt (z. B. `ymir work/effect/background/*.mse`: `metin2_patch_eu3` ← `Effect`) – `src:src/UserInterface/UserInterface.cpp` (`PackInitialize`), `src:src/PackLib/PackManager.cpp`. Zu prüfen, welche Version korrekt ist.
- [ ] `[2b-02]` `Discord.h`: `case JOB_WOLFMAN` ohne `break` (derzeit folgenlos, Feature aus) – `src:src/UserInterface/Discord.h`.

### Schritt 2c
*Konfiguration, Pfade & Runtime*
- [ ] `[2c-01]` Fest eingetragene öffentliche Server-IP `SERVER_IP = "178.18.255.214"` – `cl:assets/root/serverinfo.py` (landet in `root.pck`).
- [ ] `[2c-02]` Pack-Liste (88 Einträge + `root`) fest im Code – `src:src/UserInterface/UserInterface.cpp`. Neue Asset-Ordner erfordern eine Code-Änderung; Option: Liste aus Datei/Ordner-Scan.
- [ ] `[2c-03]` Fehlermeldungen in `LoadLocaleData` geben bei SkillDesc/SkillTable den falschen Dateinamen aus (`szMobProto` statt des jeweiligen Pfads) – `src:src/UserInterface/PythonApplication.cpp`.
- [ ] `[2c-04]` README `m2dev-client-src`: nennt C17 „wie in CMakeLists“ (nicht gesetzt) und `MinSizeRel` (nicht in `CMAKE_CONFIGURATION_TYPES`); empfiehlt `Metin2_<Config>.exe`, das Repo enthält aber eine vorgebaute `Metin2.exe`.

---

## Schritt 3 — Dependencies & C++ anheben

### Schritt 3a
*Toolset & C++-Standard*
- [ ] `[3a-01]` `CMAKE_C_STANDARD` nicht gesetzt (README fordert C17) – `src:CMakeLists.txt`.
- [ ] `[3a-02]` Pauschal unterdrückte Warnungen `/wd4828 /wd4996 /wd5033` – `src:CMakeLists.txt`; 4828 betrifft koreanische CP949-Kommentare (Umkodierung nach UTF-8 prüfen).
- [ ] `[3a-03]` CI baut nur `main` – `src:.github/workflows/main.yml`. Option: Trigger um `ki` erweitern, damit jeder Schritt automatisch gebaut wird.
- [ ] `[3a-04]` Ausgangsbasis: C++20, MSVC v143/v145 – nächster Standard (C++23 `/std:c++latest`) prüfen.

### Schritt 3b
*Hilfs- & Systembibliotheken*
- [ ] `[3b-01]` Versionen prüfen/aktualisieren: zstd 1.5.7, LZO 2.10, libsodium 1.0.20, FreeType 2.13.3, mio, miniaudio 0.11.22, rapidjson, stb, utf8-cpp, argparse, WIL, WebView2-Loader.
- [ ] `[3b-02]` Pack-Verschlüsselung: Schlüssel ist ein Platzhalter (`00 11 22 33 …`) und der Index aller Einträge nutzt dieselbe Nonce (Keystream-Wiederverwendung) – `src:src/PackLib/config.h`, `Pack.cpp`, `src:src/PackMaker/main.cpp`. Änderung erfordert neues Packen aller Assets.
- [ ] `[3b-03]` `MovieMan` nutzt DirectShow-`IMultiMediaStream` + DirectDraw (veraltet) – `src:src/UserInterface/MovieMan.cpp`.

### Schritt 3c
*Python-Runtime & Bindings*
- [ ] `[3c-01]` Python-2-Kompatibilitäts-Shims (`Py_InitModule`, `PyString_AsString` …) – `src:src/ScriptLib/PythonUtils.h`; auf native Py3-Modul-Definition (`PyModuleDef`) umstellen.
- [ ] `[3c-02]` `Py_FrozenFlag = 1` (veraltet seit Python 3.12) – `src:src/ScriptLib/PythonLauncher.cpp`; Umstieg auf `PyConfig`.
- [ ] `[3c-03]` Nur Release-Lib `python314_static.lib` vorhanden, Debug-Build nutzt `/MTd` – mögliche CRT-Konflikte (zu prüfen) – `src:extern/library/Python`.
- [ ] `[3c-04]` `python314_static.lib` (~105 MB) direkt in Git ohne LFS.

### Schritt 3d
*Granny & Grafik/DirectX*
- [ ] `[3d-01]` Direct3D 9Ex + **D3DX9** aus dem Legacy-DirectX-SDK – `src:src/EterLib/GrpDevice.cpp`, `extern/library/DirectX`.
- [ ] `[3d-02]` Shader: nur Inline-Assembler `vs.1.1` für SpeedTree (`src:src/SpeedTreeLib/VertexShaders.h`), sonst Fixed-Function-Pipeline.
- [ ] `[3d-03]` Granny 2.11.8 (2017), Skinning auf der CPU (`GrannyDeformPositionNormal`) – `src:src/EterGrnLib/Mesh.cpp`.
- [ ] `[3d-04]` SpeedTreeRT 1.6.0 (2003) – `src:extern/include/SpeedTreeRT.h`.
- [ ] `[3d-05]` Für Granny gibt es nur eine Lib für alle Konfigurationen (zu prüfen auf Debug-CRT-Konflikte).

---

## Schritt 4 — Memory Leaks entfernen

### Schritt 4a
*CPU-/Heap-Allokationen & Lebensdauern*
- [ ] `[4a-01]` **Referenz-Leak beim Vorladen:** `TResourceRefDecreaseWaitingMap` ist `std::map<long, CResource*>` mit dem Zeitstempel als Schlüssel; alle in einem Frame geladenen Ressourcen bekommen denselben Zeitstempel → nur die erste wird eingetragen, die per `AddReferenceOnly()` erhöhte Referenz der übrigen wird nie freigegeben – `src:src/EterLib/ResourceManager.h:63`, `ResourceManager.cpp` (`ProcessBackgroundLoading`). Fix-Idee: `std::multimap` oder Liste.
- [ ] `[4a-02]` Raw `new`/`delete` für `CFileLoaderThread::TData`, `CPackManager::m_pBufferPool`, `new CPythonApplication` – auf RAII umstellen.

### Schritt 4b
*VRAM, Texturen, Meshes, Granny*
- [ ] `[4b-01]` Folge von 4a-01: betroffene Ressourcen (u. a. Texturen/Modelle) bleiben auch im VRAM. Nach 4a-01 erneut messen.
- [ ] `[4b-02]` Noch nicht analysiert: Freigabe von Granny-Dateien/Deformern beim Map-Wechsel, Textur-Cache (`TextureCache`), Schattentextur bei Device-Lost.

### Schritt 4c
*Handles, Sockets, Threads, COM*
- [ ] `[4c-01]` Noch nicht analysiert: Socket-Schließen bei Reconnect, WebView2-/DirectShow-COM-Objekte, `timeBeginPeriod`/`timeEndPeriod`-Paarung, Beenden des Thread-Pools.

---

## Schritt 5 — Ladezeiten verbessern

### Schritt 5a
*Messpunkte & Engpass-Analyse*
- [ ] `[5a-01]` Bisher nur eine Messung (`PackInitialize`, `GetTickCount`) – `src:src/UserInterface/UserInterface.cpp`. Messpunkte fehlen für Python-Start, Locale-Daten, Map-Load, Modell-/Textur-Load.

### Schritt 5b
*I/O, Parsing & Asset-Ladeketten*
- [ ] `[5b-01]` **Ladebremse:** `cl:config/metin2.cfg` setzt `PRE_LOADING_DELAY_TIME 20` und überschreibt damit den im Code auf 1 ms gesenkten Default; jeder Hintergrund-Ladeauftrag blockiert einen Pool-Worker 20 ms per `Sleep` (derselbe Pool lädt Karten-Areas) – `src:src/EterLib/FileLoaderThread.cpp:87`, `ResourceManager.cpp:13`, `src:src/UserInterface/PythonSystem.cpp`.
- [ ] `[5b-02]` Pack-Start: 89 Packs sequenziell, jeder Index-Eintrag einzeln entschlüsselt und mit 261-Byte-Namensfeld in eine `unordered_map<string,…>` kopiert – `PackInitialize`, `src:src/PackLib/Pack.cpp`, `PackManager.cpp`.
- [ ] `[5b-03]` Pro Datei neue `std::vector`-Allokation; `BufferPool` wird für das Ergebnis nur im Festplatten-Fallback genutzt – `src:src/PackLib/Pack.cpp`.
- [ ] `[5b-04]` ~15.300 inhaltsgleiche Dateikopien (~367 MB) über verschiedene Asset-Ordner verteilt (MD5-Vergleich) – `cl:assets/`.

### Schritt 5c
*Caching & Vorab-/Bedarfsladen*
- [ ] `[5c-01]` Ressourcen werden über CRC32 des Dateinamens identifiziert (Kollisionsrisiko) – `src:src/EterLib/ResourceManager.cpp`.
- [ ] `[5c-02]` Fest verdrahtete 30-s-Fenster (Vorlade-Referenz, Lösch-Wartezeit) und 30 Prüfungen pro Frame – `ResourceManager.cpp`; erst nach 4a-01 sinnvoll zu bewerten.
