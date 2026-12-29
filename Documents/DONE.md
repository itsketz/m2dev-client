# DONE – Protokoll abgeschlossener Schritte

> Ein Eintrag pro abgeschlossenem Schritt/Unterschritt. Neueste Einträge unten.
> Liegt inhaltsgleich in `itsketz/m2dev-client-src` und `itsketz/m2dev-client` (Branch `ki`).

---

## Schritt 0a — `Documents/WORKFLOW.md`, `DONE.md`, `TODO.md` angelegt

- **Durchgang / Zeit:** 1 · 11.12.2026, ca. 13:40 (Europe/Berlin)
- **Modell:** Claude Opus 5.5
- **Branch-Prüfung vorher:** beide Repos auf `ki`; `main` = `1fa22c8` (client-src) / `565a4a0` (client), unverändert.
- **Betroffene Dateien (beide Repos):**
  - `Documents/WORKFLOW.md` – neu: vollständige Arbeitsanweisung + abgesetzter Abschnitt „Hinweise zur Umsetzung“ (Build nur unter Windows möglich, CI nur auf `main`).
  - `Documents/DONE.md` – neu: dieses Protokoll.
  - `Documents/TODO.md` – neu: Überschriften für alle Unterschritte 0a–5c, erste Einträge mit IDs.
- **Änderungen an Code/Assets:** keine.
- **Verifikation:** Dateien vorhanden und in beiden Repos identisch (`diff`); `git diff main..ki` enthält nur Dateien unter `Documents/`.
- **Offene Punkte / Risiken:** Build-/Start-Verifikation ab Schritt 1 nur auf Windows möglich (siehe WORKFLOW, Hinweise).

## Schritt 0b — `Documents/STRUKTUR.md` erstellt

- **Durchgang / Zeit:** 1 · 11.12.2026, ca. 13:40 (Europe/Berlin)
- **Modell:** Claude Opus 5.5
- **Betroffene Dateien (beide Repos):**
  - `Documents/STRUKTUR.md` – aus der vorherigen Bestandsaufnahme `Documentation/STRUKTUR.md` per `git mv` übernommen (Ordner `Documentation/` entfällt) und ergänzt: Shader-Situation, Projekt-/Solution-Dateien, libsodium-Version, Querverweise auf TODO-IDs.
  - `Documents/TODO.md` – Hotspots aus der Analyse unter 1a–5c eingetragen (u. a. `[4a-01]` Referenz-Leak im ResourceManager, `[5b-01]` 20-ms-Ladebremse, `[2b-01]` Pack-Priorität).
- **Analysegrundlage:** Quelltext beider Repos (CMake-Dateien, alle Module unter `src/`, `extern/`, `vendor/`), Python-Skripte in `assets/root`, Konfiguration, Asset-Statistik (Dateitypen, MD5-Duplikate, Pack-Überlappungen), Architektur der Binär-Libs per `objdump`.
- **Änderungen an Code/Assets:** keine.
- **Verifikation:**
  - Stichproben aller zentralen Aussagen gegen den Code geprüft (u. a. Pack-Format, Startablauf, `select`-Timeout 0, Paket-Framing, 33 `init*()`-Aufrufe, Versionen aus Headern).
  - Python-Skripte unter `assets/root`, `uiscript`, `locale` parsen fehlerfrei mit Python 3 (`ast.parse`).
  - Kein Windows-Build durchgeführt (nicht nötig, da nur Dokumentation).
- **Offene Punkte / Risiken:** Punkte mit „zu prüfen“ in TODO (z. B. `[2b-01]` gewollte Pack-Priorität, `[3c-03]` Debug-CRT) brauchen Bestätigung auf Windows bzw. durch den Projektinhaber. Entscheidungen offen: `[1a-05]` Discord behalten/entfernen, `[1c-08]` ungeladene Asset-Ordner.

## Einzelauftrag — Server-Repos angelegt & Asset-Abgleich (Analyse)

- **Durchgang / Zeit:** 2 · 11.12.2026, ca. 13:50–14:15 (Europe/Berlin)
- **Modell:** Claude Opus 5.5
- **Auftrag:** `m2dev-server-src` und `m2dev-server` in Branch `ki` übernehmen, Asset-Ordner des Clients mit dem Server abgleichen.
- **Git:** In beiden Server-Repos `ki` von `main` erstellt und gepusht (`m2dev-server-src@ff37302`, `m2dev-server@baece27`, jeweils identisch mit `main`). In den Server-Repos wurde **nichts** geändert.
- **Betroffene Dateien (Client-Repos):** `Documents/STRUKTUR.md` (neues Kapitel 6), `Documents/TODO.md` (`[1c-08]` präzisiert, neu `[1c-09]`, `[1c-10]`, `[2b-03]`, `[2b-04]`, `[2c-05]`, Ergänzung `[2b-01]`).
- **Änderungen an Code/Assets:** keine.
- **Verifikation / Methode:** Zuordnung Server-Karte → Client über `BasePosition` und `atlasinfo.txt` (wie `CPythonBackground::Warp`); Begehbarkeit `server_attr` (mit LZO aus `vendor/lzo-2.10` entpackt) gegen `attr.atr` verglichen; Monster über `mob_proto.txt` ↔ `npclist.txt`.
- **Ergebnis:** `Outdoor` nicht benötigt. `outdoorempirebattle1` **benötigt** – enthält die zum Server passende `metin2_map_t1` (100 %), geladen wird aber die abweichende Fassung aus `outdoort1` (89,5 %). `outdoorfielddungeon1` benötigt, Atlas-Eintrag fehlt. `metin2_patch_pet2` vermutlich nicht benötigt.
- **Offene Punkte / Risiken:** Sehr niedrige Werte bei `sungzi_*_hill_*`/`sungzi_snow_pass*` (2,5–6,4 %) noch nicht erklärt; vor Änderungen dort Messmethode prüfen.

## Einzelauftrag — Discord-RPC entfernt (`[1a-05]`, `[1c-04]`)

- **Durchgang / Zeit:** 2 · 11.12.2026, ca. 14:15 (Europe/Berlin)
- **Modell:** Claude Opus 5.5
- **Auftrag:** Entscheidung Projektinhaber: „discord funktion entfernen“.
- **Commit:** `m2dev-client-src@9cba0f6` auf `ki` (getrennt von Dokumentations-Commits).
- **Betroffene Dateien:**
  - geändert: `src/CMakeLists.txt` (`add_subdirectory(Discord)` entfernt), `src/UserInterface/CMakeLists.txt` (Link auf `Discord` entfernt), `src/UserInterface/Locale_inc.h` (`//#define ENABLE_DISCORD_RPC` entfernt), `PythonApplication.cpp` (Start/Close), `PythonNetworkStream.cpp` (3× Update bei Phasenwechsel), `PythonNetworkStream.h` (3 Deklarationen), `PythonNetworkStreamPhaseGame.cpp` (Implementierung + `#pragma comment(lib, "discord_rpc_*.lib")`).
  - gelöscht: `src/Discord/` (12 Dateien), `src/UserInterface/Discord.h`, `extern/include/discord_rpc.h`, `extern/include/discord_register.h`.
  - Umfang: 22 Dateien, 1.888 Zeilen entfernt, keine Zeile hinzugefügt.
- **Verifikation (Claude, statisch):** `grep -ri discord` über `src/`, `extern/`, CMake-Dateien → keine Treffer mehr. Alle entfernten Aufrufe lagen in `#if defined(ENABLE_DISCORD_RPC)`, der Schalter war nie gesetzt → der kompilierte Code ändert sich nicht, nur die gebaute/gelinkte Lib entfällt.
- **Verifikation ausstehend (Windows):** `cmake -S . -B build` + Build `RelWithDebInfo`; Client starten, Login → Charakterwahl → Spiel → Beenden.
- **Offene Punkte / Risiken:** `extern/include/rapidjson` jetzt ungenutzt → `[1c-11]`. Hinweis: Dieser Auftrag greift Schritt 1a/1c für genau einen Punkt vor; die übrigen Punkte von 1a/1c bleiben unberührt.

## Schritt 1a — Tote `#ifdef`-Blöcke & ungenutzte Feature-Flags (Client)

- **Durchgang / Zeit:** 3 · 11.12.2026, ca. 14:10–14:35 (Europe/Berlin)
- **Modell:** Claude Opus 5.5 (Empfehlung für 1a war Sonnet 5.5; Auftrag kam in dieser Sitzung)
- **Branch-Prüfung vorher:** `m2dev-client-src` lokal = `origin/ki` = `0515762`, keine lokalen Änderungen; `main` = `1fa22c8`.
- **Commit:** `m2dev-client-src@1dfcf81` (nur Code; Doku separat).
- **Betroffene Bereiche:** 41 Dateien in `EterBase`, `EterLib`, `EterGrnLib`, `EterPythonLib`, `GameLib`, `PRTerrainLib`, `ScriptLib`, `SphereLib`, `UserInterface` + `CMakeLists.txt`. **+0 / −874 Zeilen.**
- **Durchgeführte Änderungen:**
  - 15 nie definierte Debug-/Altschalter samt Blöcken entfernt (`[1a-01]`, `[1a-02]`, `[1a-07]`), dabei bei `#else`-Zweigen der aktive Zweig behalten und bei `#ifndef` der Inhalt behalten. Werkzeug: eigenes `unifdef`-Skript (bricht bei komplexen Ausdrücken/`#elif` ab; kam nicht vor), vorher per Testdatei geprüft.
  - `NANOBEGIN`/`NANOEND`: Definitionen + 26 Verwendungen entfernt (`[1a-03]`).
  - CMake: `USE_LOD`, `DUNGEON_WORK` entfernt (`[1a-04]`).
  - Auskommentierte Altblöcke entfernt (`[1a-06]`).
- **Referenznachweis:** Für jeden Schalter `#define`-Suche in `src/`, `extern/include/` und allen `CMakeLists.txt` → kein Treffer; nach der Änderung keine Restreferenz.
- **Verifikation (Claude, statisch):**
  - **Präprozessor-Äquivalenz:** Alte Fassung (`0515762`) und neue Fassung aller 40 Quelldateien mit `pcpp` 1.30 und denselben undefinierten Schaltern ausgewertet → **40/40 token-identisch** (Kommentare/Leerraum ignoriert). Gegenprobe mit eingeschleuster Änderung wird erkannt.
  - `#if`/`#endif`-Bilanz in allen geänderten Dateien ausgeglichen.
  - Diff enthält ausschließlich gelöschte Zeilen.
- **Verifikation ausstehend (Windows):** `cmake -S . -B build` + Build `RelWithDebInfo` (erwartet: identisches Ergebnis, da token-identisch); Start/Login-Smoke-Test.
- **Neue TODO-Einträge:** `[1a-08]` bewusst behaltene Schalter, `[1b-08]` Nanomite-Dummy-`if`s, `[1c-12]` `JpegFile.cpp`, `[2c-06]` WebView-Härtung `_LIVE` nie aktiv.
- **Offene Punkte / Risiken:** Keine funktionale Änderung zu erwarten. Restrisiko nur, falls einer der Schalter außerhalb von Repo/CMake gesetzt würde (z. B. manuell in Visual-Studio-Projekteinstellungen) – im Repo nicht der Fall.

## Schritt 1b — Ungenutzte Funktionen, Klassen, Variablen & Includes (Client)

- **Durchgang / Zeit:** 4 · 11.12.2026, ca. 14:15–14:30 (Europe/Berlin)
- **Modell:** **Claude Sonnet 5.5** (Agent, ausführend) + Claude Opus 5.5 (Auftrag, unabhängige Prüfung, Doku). Wunsch des Projektinhabers: Schritt 1b mit Sonnet 5.5.
- **Branch-Prüfung:** vorher `ki` = `82d13c0` lokal und remote, keine lokalen Änderungen; `main` = `1fa22c8` unverändert.
- **Commit:** `m2dev-client-src@7cda687` (Code), danach separater Doku-Commit.
- **Betroffene Dateien (9):** `UserInterface/UserInterface.cpp`, `UserInterface/PythonApplication.cpp`, `UserInterface/InstanceBase.h`, `ScriptLib/PythonLauncher.cpp/.h`, `EterBase/Timer.cpp`, `EterGrnLib/LODController.cpp`, `EterLib/GrpDevice.cpp`, `EterPythonLib/PythonGraphic.cpp`. **+6 / −117 Zeilen** (die +6 sind die um eine Ebene ausgerückten Zeilen in `Timer.cpp`).
- **Durchgeführte Änderungen:** `[1b-01]`–`[1b-05]` erledigt, `[1b-08]` teilweise (`if (this)` entfernt, `if (0 != dwServerTime)` bewusst belassen), `[1b-09]` sechs weitere nur definierte Symbole entfernt. `[1b-06]` bestätigt und nach `[1c-13]` verschoben.
- **Verifikation (statisch):**
  - Agent: `grep -rnw` je Symbol vorher/nachher, Klammer-Bilanz je Datei, vollständige Diff-Durchsicht.
  - Opus-Gegenprüfung: alle 11 entfernten Symbole → 0 Treffer in `src/` und `extern/`; `ProcessScanner.h` stellt keine transitiv benötigten Deklarationen bereit; `Timer.cpp`-Änderung verhaltensgleich (Bedingung `this` in Konstruktor immer wahr); Diffs enthalten nur beabsichtigte Zeilen.
  - **Verworfen:** Hinweis des Agenten, `Setup()` werde nie aufgerufen – falsch, Aufruf in `UserInterface.cpp` (`Main`, `if (!Setup(lpCmdLine))`). Nicht in TODO übernommen.
- **Verifikation ausstehend (Windows):** Build `RelWithDebInfo` ohne neue Fehler/Warnungen; Start-Smoke-Test.
- **Neue TODO-Einträge:** `[1b-10]` unsichere/bewusst belassene Kandidaten, `[1c-13]` Shader-Klassen-Dateien; `[1c-01]` präzisiert.
- **Offene Punkte / Risiken:** Nicht-statische Memberfunktionen wurden bewusst nicht systematisch entfernt (ohne Compiler zu riskant) – nach Windows-Build mit Linker-Map nachziehen.

## Schritt 1c — Verwaiste Dateien & tote Module (Client)

- **Durchgang / Zeit:** 5 · 11.12.2026, ca. 20:50–21:05 (Europe/Berlin)
- **Modell:** **Claude Sonnet 5.5** (Agent, ausführend) + Claude Opus 5.5 (Auftrag, Gegenprüfung, Doku).
- **Branch-Prüfung:** vorher `ki` = `89256ef` (src) / `7bf73c7` (client), lokal = remote, keine lokalen Änderungen; `main` unverändert.
- **Commits:** `m2dev-client-src@7a7a375`, `m2dev-client@1d778b0` (je ein Code-/Asset-Commit), danach separate Doku-Commits.
- **m2dev-client-src:** 50 Dateien gelöscht, 1 Zeile geändert (−17.298 Zeilen): `ProcessScanner.*` `[1c-01]`, `PythonExceptionSender.*` + Include in `UserInterface.cpp` `[1c-02]`, `vendor/DirectXMath` `[1c-03]`, `Version.py` `[1c-05]`, `extern/include/rapidjson` (37 Dateien) `[1c-11]`, `GrpVertexShader.*`/`GrpPixelShader.*` `[1c-13]`.
- **m2dev-client:** 253 Dateien gelöscht: 3 Altskripte in `assets/root` `[1c-06]`, 47 `vssver.scc`/`thumbs.db` (674 KB) `[1c-07]`, `assets/Outdoor` (203 Dateien, 9,2 MB) `[1c-08]`.
- **Nicht gelöscht:** `[1c-12]` `JpegFile.*` – Header-Stubs werden von `SaveJPEG` aufgerufen → neuer Fehler `[2a-05]`. `[1c-09]`, `[1c-10]` – Entscheidung des Projektinhabers offen.
- **Verifikation (statisch):**
  - Agent: Referenzsuche je Datei/Bezeichner vorher/nachher, Staging-Durchsicht.
  - Opus-Gegenprüfung: Commit `src` enthält nur Löschungen + 1 entfernte Include-Zeile; Suche nach `ProcessScanner`, `CRCPair`, `PythonExceptionSender.h`, `CPythonExceptionSender`, `GrpVertexShader`, `GrpPixelShader`, `CVertexShader`, `CPixelShader`, `rapidjson`, `DirectXMath`, `Version.py` in `src/`, `extern/`, CMake → 0 Treffer. Commit `client`: genau 203 × `assets/Outdoor/`, 47 Junk-Dateien, 3 Skripte; alle 25 übrigen `outdoor*`-Ordner unverändert; keine `vssver.scc`/`thumbs.db` mehr.
  - Alle Libs sammeln Quellen per `GLOB_RECURSE` → gelöschte Dateien fallen ohne CMake-Änderung aus dem Build.
- **Verifikation ausstehend (Windows):** Build `RelWithDebInfo`; `python pack.py --all` und Client-Start ohne fehlende Dateien.
- **Neue TODO-Einträge:** `[1b-11]` totes `IPythonExceptionSender`-Interface, `[2a-05]` JPEG-Speichern immer fehlerhaft.

## Schritt 1c (Nachtrag) — Ungenutzte Kartenkopien & Modelle (`[1c-09]`, `[1c-10]`)

- **Durchgang / Zeit:** 6 · 11.12.2026, ca. 21:05–21:25 (Europe/Berlin)
- **Modell:** Claude Opus 5.5 (Entscheidungsdaten mussten neu berechnet und abgesichert werden).
- **Auftrag:** Entscheidung Projektinhaber: „Löschen“.
- **Commits:** `m2dev-client@d16d0d6` (3.825 Dateien, ~149 MB), `m2dev-client-src@f278c59` (1 Zeile Pack-Liste).
- **Durchgeführte Änderungen:**
  - `[1c-09]` 26 Kartenkopien gelöscht, 22 Zeilen aus `assets/root/atlasinfo.txt` entfernt. `season1/metin2_map_skipia_dungeon_02` bewusst behalten (100 % Server-Übereinstimmung, für `[2b-04]`).
  - `[1c-10]` 7 Modellordner bzw. Packs gelöscht (u. a. `metin2_patch_pet2` komplett), 16 Zeilen aus `assets/root/npclist.txt`, `"metin2_patch_pet2"` aus der Pack-Liste in `UserInterface.cpp`.
- **Korrektur der Analyse:** Die Modell-Liste aus Schritt 0 berücksichtigte die Alias-Zeilen in `npclist.txt` nicht und war zu groß (z. B. wären `metinstone`, `guild_war_flag`, `reindeer_*` fälschlich gelöscht worden). Neu berechnet: 11 statt 25 ungenutzte Modellordner. Zusätzlich geprüft: keine Nennung der Modelle im C++-Code; `#`-Pfade in `npclist.txt` (lokale Ressourcen, `RaceManager.cpp`) – `sinseon`/`mirinae_brother` werden aus `season1/season1/npc/` geladen, nur die `NPC/`-Kopien gelöscht.
- **Atlas:** Viele Karten stehen mehrfach im Atlas an verschiedenen Positionen; nur Einträge entfernt, deren Name nirgends an einer aktiven Position vorkommt (per Skript geprüft).
- **Verifikation (statisch):**
  - Nach dem Löschen alle 66 aktiven Server-Karten erneut über Position → Atlas → Kartendaten aufgelöst: 64 gefunden, 2 ohne Daten (100, 101 – wie vorher, `[2c-05]`).
  - Kein Parent-Verweis (`ParentMapName`) auf gelöschte Karten.
  - Atlas-/`npclist`-Zeilen byte-genau entfernt, Inhalt jeder Zeile vor dem Löschen geprüft.
  - Fehlender Pack wäre unkritisch (`AddPack`-Fehler wird ignoriert); trotzdem aus der Liste entfernt.
- **Verifikation ausstehend (Windows):** `python pack.py --all`, Client-Start, Login, Teleport auf einige Karten (z. B. Kartenwechsel in `season1`/`season2`-Gebiete), Haustiere/NPCs sichtbar.
- **Offene Punkte / Risiken:** Anzeige-Namen gelöschter Karten bleiben in `uimapnameshower.py`/`locale_game.txt` (harmlos). Zugehörige Sounds/Texturen gelöschter Modelle können jetzt verwaist sein – nicht untersucht.

## Schritt 1d — Obsoletes Python ↔ C++-Glue (Client)

- **Durchgang / Zeit:** 7 · 11.12.2026, ca. 21:25–21:45 (Europe/Berlin)
- **Modell:** **Claude Sonnet 5.5** (Agent, ausführend) + Claude Opus 5.5 (Auftrag, Gegenprüfung, Doku).
- **Branch-Prüfung:** vorher `ki` = `f73b84f` (src) / `8be1f6c` (client); `main` unverändert.
- **Commits:** `m2dev-client-src@113672c` (26 Dateien, −2.349 Zeilen), `m2dev-client@669ebfb` (5 Dateien, +9/−48).
- **Durchgeführte Änderungen:** `[1d-01]` Modul `grpThing` gelöscht; `[1d-02]` `psyco`-Block entfernt; `[1d-03]` `TRUE`/`FALSE` in 4 Skripten → `True`/`False`, Builtins im Launcher entfernt; `[1d-04]` 150 ungenutzte Bindings (Tabelleneintrag + Wrapper) aus 23 Modulen entfernt.
- **Verifikation (statisch):**
  - Agent: Namenssuche über alle 50.136 Dateien unter `assets/`; Neuzählung 1.158 → 1.008 Tabelleneinträge; Klammerbilanz je Datei; `ast.parse` aller Skripte; Vorher/Nachher-Abgleich aller 6.598 `modul.funktion`-Zugriffe in Skripten → **keine neuen fehlenden Bindings**.
  - Opus-Gegenprüfung: `grep -rawoF` der 150 entfernten Namen über alle Assets (Text + Binär) → 0 Treffer; kein C++-Stringliteral (`RunLine` etc.) nutzt einen entfernten Namen oder `TRUE`/`FALSE`; alle 23 geänderten `PyMethodDef`-Tabellen mit `NULL`-Abschluss, ohne fehlende Kommas, jeder Eintrag hat seine Wrapper-Funktion; Klammerbilanz unverändert; 5 geänderte Skripte parsen. `TRUE`/`FALSE` waren Int-Konstanten 1/0 → `True`/`False` verhalten sich in Python identisch.
- **Verifikation ausstehend (Windows):** Build; Client-Start, Login, Charakterwahl, Inventar/Shop/Minimap öffnen, Konsole (`consolemodule`) – Smoke-Test ohne Python-Fehler in `syserr.txt`.
- **Neue TODO-Einträge:** `[1d-05]` 58 weitere Binding-Kandidaten, `[1d-06]` 250 ungenutzte Konstanten, `[1b-12]` danach ungenutzte C++-Methoden, `[1b-13]` `initscriptWindow`, `[1c-14]` Python-2-Hilfsskripte in Assets, **`[2a-06]` 8 Skriptaufrufe auf nicht existierende Bindings** (bestehender Fehler).

## Windows-Build-Verifikation (CI) für Schritte 1a–1d

- **Zeit:** 11.12.2026, 21:19–21:28 (Europe/Berlin)
- **Modell:** Claude Opus 5.5
- **Anlass:** Projektinhaber hat nur ein Handy und kann nicht selbst bauen.
- **Änderung:** `.github/workflows/main.yml` auf `ki` um `ki` und `workflow_dispatch` erweitert – `src@40e55a9` (`[3a-03]`). Der Push löste keinen Lauf aus; gestartet per GitHub-API (`workflow_dispatch`, ref `ki`).
- **Lauf:** GitHub Actions `48867633712`, Commit `40e55a9` (enthält alle Änderungen aus 1a, 1b, 1c, 1d und Discord-Entfernung), `windows-latest`, Visual Studio 18 2026, MSVC 19.52.37029, `RelWithDebInfo`.
- **Ergebnis: Erfolg – 0 Fehler.** Gebaut: `Metin2_RelWithDebInfo.exe`, `PackMaker.exe`, `DumpProto.exe` (Artefakt `output_win`). Dauer Build ~8 min.
- **Warnungen:** 288 Meldungszeilen (MSBuild wiederholt jede Warnung), davon 236 × `LNK4099` (fehlende PDBs vorkompilierter Libs). Compiler-Warnungen im eigenen Code nur in `EterLib/IME.cpp`, `GameLib/MapManager.cpp`, `UserInterface/MarkManager.cpp`, `DumpProto/dump_proto.cpp` – **keine dieser Dateien wurde in 1a–1d geändert** (`git diff 1fa22c8..HEAD`), d. h. keine neuen Warnungen durch unsere Änderungen. Die bestehenden Warnungen sind als `[2a-07]`–`[2a-10]` eingetragen.
- **Damit erfüllt:** Build-Verifikation von 1a („Build läuft fehlerfrei“), 1b („ohne neue Warnungen/Fehler“), 1c und 1d (Build-Teil).
- **Weiterhin offen (nur auf Windows mit Server möglich):** Client-Start und UI-/Skript-Smoke-Test (1c/1d).

## Schritt 2a — Abstürze & Lebenszyklus-Fehler (Client)

- **Durchgang / Zeit:** 8 · 11.12.2026, ca. 21:30–21:45 (Europe/Berlin)
- **Modell:** Claude Opus 5.5 (Empfehlung für komplexe Lebenszyklus-Bugs).
- **Branch-Prüfung:** vorher `ki` = `05b28c0`, keine lokalen Änderungen; `main` = `1fa22c8` unverändert.
- **Commit:** `m2dev-client-src@2750905` (5 Dateien, +20/−10).
- **Behobene Fehler:**
  - `[2a-03]` **Use-after-free beim Beenden:** `CGameThreadPool::Destroy()` lief in `CPythonApplication::Destroy()` erst nach dem Zerstören von Karten, Charakteren und Ressourcen; Hintergrund-Ladeaufträge (`[this, pArea]`, `[this, pTerrain]`, Datei-Lader) konnten auf freigegebene Objekte zugreifen. Pool wird jetzt als Erstes beendet.
  - `[2a-01]` / `[2a-11]` Datenrennen auf `m_bShutdowned` in `CFileLoaderThread` und `TEMP_CAreaLoaderThread` → `std::atomic<bool>`; im Datei-Lader zusätzlich kein Leck mehr für Aufträge, die nach `Shutdown()` fertig werden (Prüfung unter dem Queue-Mutex).
  - `[2a-09]` `DumpProto`: `%s` mit Argument `0` (sicherer Absturz beim Ausgeben der Mob-Tabelle) entfernt; `size_t` mit `%zu`.
- **Umsortiert (kein Absturz):** `[2a-05]`→`[2b-05]`, `[2a-06]`→`[2b-06]`, `[2a-08]`→`[2b-07]`, `[2a-07]`→`[3a-07]`, `[2a-10]`→`[3a-08]`. `[2a-02]` bewusst unverändert (nur beim Start beschrieben).
- **Verifikation:**
  - **Windows-CI-Build** GitHub Actions `48869911743` auf `2750905`: **Erfolg, 0 Fehler**. Compiler-Warnungen 25 → 20 eindeutige; entfallen sind genau die 5 `DumpProto`-Formatwarnungen, **keine neue Warnung**.
  - Statisch: `std::atomic<bool>` wird nur initialisiert, zugewiesen und gelesen (keine Kopie der Klassen – sonst Compilerfehler, CI sauber); `CGameThreadPool::Destroy()` ist idempotent und `Enqueue` nach `Destroy` führt Aufgaben synchron aus.
- **Verifikation ausstehend (Windows mit Server):** Mehrfach Karte wechseln und während des Ladens den Client schließen – kein Absturz beim Beenden.
- **Offene Punkte:** `[2a-12]` Es liegen keine Absturzberichte vor; für weitere Arbeit `syserr.txt`/Crash-Dumps sammeln oder ASan-Build per CI.

## Schritt 2b — Gameplay-, Netzwerk- & UI-Logik (Client) · Nachtlauf

- **Zeit:** 11.12.2026, ca. 21:50–22:25 · **Modell:** Claude Opus 5.5 (autonomer Nachtlauf)
- **Commits:** `cl@5586a17` [2b-03], `cl@5aed968` [2b-04], `src@bd06688` [2b-05], `cl@006637d` [2b-06], `src@4dbb4f1` [2b-07]
- **Änderungen:** siehe TODO `[2b-01]`–`[2b-07]` (Kartenfassungen t1/Skipia auf 100 % Server-Übereinstimmung, Screenshot-JPEG, 8 Aufrufe ohne Binding, IME x64).
- **Verifikation:** Kartenabgleich `server_attr` ↔ `attr.atr` nach der Änderung je 100 %; Objekt-CRCs und Umgebungsdateien im Client vorhanden; geänderte Skripte parsen (ast); **Windows-CI `48872668956` (Commit `4dbb4f1`): Erfolg, 0 Fehler**, IME-Warnungen C4311/C4312 entfallen, keine neue Warnung.
- **Ausstehend (Windows + Server):** Screenshot-Taste im Spiel (Datei in `screenshot/`), Kartenwechsel auf Reichskriegskarte und Skipia-Dungeons (Laufen an Hindernissen), Konsole öffnen.

## Schritt 2c — Konfiguration, Pfade & Runtime (Client) · Nachtlauf

- **Zeit:** 11.12.2026, ca. 22:25–22:40 · **Modell:** Claude Opus 5.5
- **Commits:** `src@95b1815` [2c-03], `src@5a88002` [2c-02], `src@280db87` [2c-06], `src@efd4ad6` [2c-04], `cl@0e08554` [2c-05]
- **Änderungen:** siehe TODO `[2c-01]`–`[2c-06]`.
- **Verifikation:** **Windows-CI `48874094257` (Commit `efd4ad6`): Erfolg, 0 Fehler, keine neue Warnung** – der bisher nie kompilierte WebView-Härtungsblock baut. Atlas-Zuordnung per Skript: Server-Karte 100 → `map_b_fielddungeon` (`outdoorfielddungeon1`).
- **Blockiert:** Server-Karte 101 ohne Client-Daten.
- **Ausstehend (Windows):** In-Game-Webseite öffnen (Release-Build: kein Rechtsklick-Menü/F12 mehr), Warp auf Kanal 99 / Feld-Dungeon.

## Schritt 3a — Toolset & C++-Standard (Client) · Nachtlauf

- **Zeit:** 11.12.2026, ca. 22:40–23:05 · **Modell:** Claude Opus 5.5
- **Commits:** `src@684615d` [3a-07], `src@b6ad667` [3a-08], `src@0b2fcb6` [3a-05], `src@63fa0e4` [3a-06], `src@a3b54c2` [3a-04]+[3a-01]
- **Ergebnis:** C++23 + C17; Toolset VS 2026 (v145) in CI; zstd ohne Programme/Tests; LNK4099 aus; letzte eigene Compiler-Warnungen beseitigt.
- **Verifikation:** **Windows-CI `48875418584` (Commit `a3b54c2`): Erfolg, 0 Fehler.** Eindeutige Compiler-Warnungen 8 → 2 (nur noch Vendor: FreeType C4005, libsodium C4319), LNK4099 236 → 0, Build-Schritt ~8,2 → ~5,4 min. zstd-Konfiguration zusätzlich lokal mit CMake geprüft.
- **Hinweis:** MSBuild-Log zeigt keine Compiler-Kommandozeile; C++23 ist durch `CMAKE_CXX_STANDARD_REQUIRED ON` erzwungen (CMake bricht sonst ab).

## Schritt 3b — Hilfs- & Systembibliotheken (Client) · Nachtlauf

- **Zeit:** 11.12.2026, ca. 23:05–23:45 · **Modell:** Claude Opus 5.5
- **Commits:** `src@0cbe7e4` (miniaudio 0.11.26), `src@fb8880c` (libsodium 1.0.22), `src@ce89ef8` + `src@e618643` (zstd 1.6.0, FreeType 2.14.3), `src@b2742b0` (DirectShow-Video-System entfernt)
- **Ergebnis:** Vier Bibliotheken auf aktuellen Stand; altes Video-/Logo-System (DirectShow + DirectDraw 7, ohne Aufrufer und ohne Videodateien) samt 4 Link-Libs und `qedit.h` entfernt. [3b-02] Pack-Verschlüsselung blockiert (Formatänderung).
- **Verifikation:** Lokale Builds (libsodium inkl. XChaCha20-Smoke-Test, zstd, FreeType), API-Abgleich der genutzten `ma_*`, `FT_*`, `ZSTD_*`-Funktionen; Windows-CI `48877339529` und `48878871473` erfolgreich, 0 Fehler. Der erste CI-Lauf (`48877134525`) scheiterte an fehlenden zstd-Hilfszielen unter MSVC → mit `if(TARGET …)` behoben.

## Schritt 3c — Python-Runtime (Client) · Nachtlauf

- **Zeit:** 11.12.2026, ca. 23:45–00:10 · **Modell:** Claude Opus 5.5
- **Commits:** `src@75fbd3c` (PyConfig), `src@506fe92` (CI: Build-Konfiguration wählbar), `src@7c74a11` (Debug: `/NODEFAULTLIB:LIBCMT`)
- **Ergebnis:** Veraltetes `Py_FrozenFlag` ersetzt; Debug-Build erstmals geprüft und CRT-Konflikt behoben. Shims und LFS bewusst unverändert.
- **Verifikation:** PyConfig-Sequenz lokal gegen Python 3.13 gebaut und ausgeführt; Debug-CI `48880648243` (LNK4098 gefunden) → `48881637657` (behoben, 0 Fehler).

## Schritt 3d — Granny & Grafik/DirectX (Client) · Nachtlauf

- **Zeit:** 12.12.2026, ca. 00:10 · **Modell:** Claude Opus 5.5
- **Ergebnis:** [3d-01]–[3d-04] blockiert (Neuschreibung bzw. proprietäre Bibliotheken ohne Update), [3d-05] per Debug-CI erledigt. Kein Code geändert.

## Schritt 4a/4b/4c — Leaks: Heap, VRAM, Handles (Client) · Nachtlauf

- **Zeit:** 12.12.2026, ca. 00:10–01:00 · **Modell:** Claude Opus 5.5
- **Commits:** `src@fd97fa5` [4a-01], `src@0c94bf5` [4a-02], `src@550133b` [4b-02], `src@1342fb4` + `src@3ecbd28` [4c-01]
- **Ergebnis:** Referenz-Leck beim Hintergrund-Vorladen behoben (Hauptbefund: Ressourcen eines Frames blieben bis Programmende geladen); Besitz-Zeiger auf `unique_ptr`; toter Textur-Cache und tote Thread-Klasse entfernt; Timer-Auflösung und COM-Freigabe korrekt gepaart.
- **Verifikation:** Windows-CI `48883180475` und `48884738186` erfolgreich, 0 Fehler, keine neue Warnung. Speichermessung (vorher/nachher) nur lokal möglich.

## Schritt 5a/5b/5c — Ladezeiten (Client) · Nachtlauf

- **Zeit:** 12.12.2026, ca. 01:00–02:15 · **Modell:** Claude Opus 5.5
- **Commits:** `src@ccb614a` [5a-01], `src@304ffaa` + `cl@7c57ec4` [5b-01], `src@a54f06d` [5b-02], `src@82410db` [5b-04], `src@8ab39e5` [5c-01]
- **Ergebnis:** Messpunkte; Ladebremse 20 ms entfernt; Pack-Index ohne HChaCha20 je Eintrag; PackMaker dedupliziert; Pufferüberlauf beim Normalisieren von Ressourcennamen behoben, CRC-Kollisionen werden gemeldet.
- **Verifikation:** Keystream-Gleichheit lokal an 1000 Zufallseinträgen; PackMaker + Client-Lesecode unter Linux gebaut, `locale` und `sound_m` gepackt und alle 3.197 Dateien byte-genau verglichen; Windows-CI `48886552909`, `48888069608`, `48889679231` erfolgreich, 0 Fehler. Messwerte (5a) nur lokal.

## Abschluss-Re-Check aller Punkte (Client) · Nachtlauf

- **Zeit:** 12.12.2026, ca. 02:15–03:00 · **Modell:** Claude Opus 5.5
- **Geprüft:** Alle seit `main` hinzugefügten C++-Zeilen (ohne Vendor) gegengelesen; alle Python-Aufrufe der 33 C++-Module in den Skripten gegen die registrierten `PyMethodDef`-Tabellen abgeglichen (keine Lücke durch Entfernungen aus 1b/2b-06/3b-03); geänderte Skripte per `ast` geparst; Reste entfernter Komponenten (Discord, MovieMan, JpegFile, TextureCache, CThread) gesucht – keine; Pack-Liste (87 + root) gegen die 88 Asset-Ordner – exakt deckungsgleich; Kanalreihenfolge der Screenshot-Kette (BGRX → RGB) korrekt.
- **Nachgebessert:** `src@1c7128f` – Screenshot las bei 16-Bit-Formaten 4 statt 2 Byte je Pixel (Überlesen am Ende des Surfaces); `src@c2710d0` – README nannte C++20; `Documents/STRUKTUR.md` auf Versionen/Entfernungen aktualisiert.
- **Verifikation:** Windows-CI `48891066119` (RelWithDebInfo) erfolgreich, 0 Fehler, einzige Compiler-Warnung in FreeType (Vendor).

## Nachtrag — Updates: Python 3.14.11, WIL (Client)

- **Zeit:** 12.12.2026, ca. 07:35–08:45 · **Modell:** Claude Opus 5.5
- **Commits:** `src@89049bd` (WIL), `src@e6c3cb3` + `src@e0b2363` (CI-Job `python-static`), `src@fc4644a` (Lib + Header 3.14.11, von CI committet), `src@43856f2` (eingefrorene Stdlib + Generator)
- **Ergebnis:** Python 3.14.11 statt 3.14.3 (8 Bugfix-Releases), reproduzierbarer Lib-Bau aus dem offiziellen CPython-Tag, Generator für die eingefrorene Stdlib; `utf-8-sig`-Fehler behoben; WIL aktuell; argparse war bereits aktuell.
- **Verifikation:** Lib-Aufbau gegen das Original geprüft (237 pythoncore- + 45 zlib-ng-Objekte, kein `DllMain`); Generator gegen 3.14.3 validiert (330/331 inhaltlich identisch, `site.py`-Patch byte-genau rekonstruiert); eingebetteter 3.14.11-Testinterpreter unter Linux ohne `Lib/`: gleiche 179 importierbare Module wie vorher; Windows-CI RelWithDebInfo `48943585876` und Debug `48944167855` ohne Fehler.

## Nachtrag — C-Standard C23 (Client)

- **Zeit:** 12.12.2026, ca. 10:50–11:05 · **Modell:** Claude Opus 5.5
- **Commit:** `src@07006e6` (`CMAKE_C_STANDARD 23` + CI-Ausgabe der Sprachstandards)
- **Ergebnis:** C-Code (eingefrorene Python-Stdlib, FreeType, libsodium, LZO, zstd) wird im C23-Modus von MSVC übersetzt (`/std:clatest`; einen eigenen Schalter `/std:c23` gibt es bei MSVC nicht).
- **Verifikation:** Windows-CI `48959796793`: CMake 4.5.0 setzt 15× `LanguageStandard_C=stdclatest` und 51× `LanguageStandard=stdcpp23`; Build erfolgreich, 0 Fehler, keine neue Warnung.

## Nachtrag — Aufräumrunde Schritt 1 (Client)

- **Zeit:** 12.12.2026, ca. 11:25–12:35 · **Modell:** Claude Opus 5.5
- **Commits:** `cl@97ca190` [1c-14], `src@97851a8` [1b-13], `src@01666ed` + `cl@3c23f90` [1b-11], `src@1477cf6` [1b-12], `src@1cc65fd` [1d-05], `src@f4471b3` [1d-06]
- **Ergebnis:** 5 Py2-Skripte, toter Exception-Sender, 40 ungenutzte C++-Funktionen, 103 ungenutzte Python-Bindings, 221 ungenutzte Konstanten entfernt (rund 2.000 Zeilen, ausschließlich Löschungen). Alle offenen Punkte aus Schritt 1 erledigt.
- **Verifikation:** Fundstellen je Name per Volltextsuche (Code und alle Skripte); dynamische Zugriffe (`getattr`, Aliase, `__import__`, `dir`/`vars`) ausgeschlossen; Rumpfgrenzen per Klammerzählung, Diffs nur mit Löschungen; Gegenprobe Skriptaufrufe ↔ Bindings; Windows-CI `48963120132` und `48964022069` ohne Fehler, keine neue Warnung.

## Einzelauftrag — Audit Client (Quelltext + Daten), 23.12.2026

- **Auftrag (Projektinhaber):** „prüfe nochmals den Client auf den aktuellen stand inkl seiner source. Welche dinge müssen ggf noch angepasst werden oder können verbessert werden?" – reiner Prüfbericht.
- **Modell:** Claude Opus 5.5 · **Branch-Prüfung:** beide Client-Repos auf `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, lokal und auf `origin`); Server-Repos nur gelesen. Kein Code, keine Assets, keine Konfiguration geändert.
- **Ergebnis:** `Documents/audit_client_2026-12.md` (in beiden Client-Repos). Ampel GELB: Build grün (CI `48964022069`, 2 fremde Warnungen), 183/183 Paket-Header identisch mit dem Server, keine Inkompatibilität durch die Server-Schritte 1a–5c/F-12/`[2d-12]`/`[2d-16]`/`[2d-17]`; offen u. a. Laufzeittest des `ki`-Clients, drei kleine Python-Korrekturen, Längenprüfungen im Paketempfang, Server-Authentisierung im Schlüsseltausch, stb-Update.
- **Neue TODO-Einträge (markiert „Audit 23.12.2026"):** `[1b-14]`, `[1b-15]`, `[2a-13]`, `[2b-10]`–`[2b-13]`, `[2c-07]`, `[2c-08]`, `[2d-c1]`–`[2d-c3]`, `[3a-09]`, `[3b-10]`, `[3b-11]`, `[A-01]`–`[A-04]`; Vermerke an `[2b-09]`, `[2d-16]`, `[3b-09]`, `[3c-04]`.
- **Verifikation:** Header-Vergleich, Slash-Befehle gegen `cmd_info`/`CMD`, Locale-Schlüssel aller 17 Sprachen, Python-Kompilierung (170 Dateien, 0 Fehler/Warnungen), pyflakes, CI-Log ausgewertet, Upstream-Versionen per `git ls-remote`/Upstream-Datei. Werkzeuge nur in der Arbeitsumgebung (`/tmp/claudit`).

## Einzelauftrag — Python-Korrekturen aus dem Client-Audit (Punkt 1)

- **Zeit / Modell:** 23.12.2026, ca. 20:35–20:50 (Europe/Berlin) · Claude Opus 5.5 (Hauptsitzung)
- **Auftrag (Projektinhaber):** „starte mit punkt 1“ (Empfehlung aus `audit_client_2026-12.md`).
- **Branch-Prüfung:** `m2dev-client` auf `ki`; `main` unverändert (`565a4a0`). `m2dev-client-src` nur Doku.
- **Commit:** `cl@ac64e81` (4 Dateien, +5/−7).
- **Änderungen (`m2dev-client/assets/root`):**
  - `[2d-16]` `uiguild.py` `__OnClickSelectGuildMarkButton`: Prüfung `guild.GetGuildLevel() < GUILD_MARK_MIN_LEVEL` entfernt (Recht `AUTH_NOTICE` bleibt; der Server lässt seit `srv:[2d-16]` nur den Gildenleiter hochladen); Konstante `GUILD_MARK_MIN_LEVEL` aus `localeinfo.py` entfernt (keine weitere Verwendung). Der Text `GUILD_MARK_NOT_ENOUGH_LEVEL` bleibt in den Sprachdateien (ungenutzt, harmlos).
  - `[2b-09]` `uitarget.py` `Open()`: Knopf „Chat sperren (Abstimmung)“ wird nicht mehr angezeigt (Server-Befehl `/vote_block_chat` bewusst ohne Wirkung). Knopf-Objekt und Handler bleiben (werden nicht mehr erreicht).
  - `[2b-11]` `introcreate.py` Z. 555/557: `MAN_PAGE`/`WOMAN_PAGE` → `MAN`/`WOMAN` (F1/F2 in der Charaktererstellung lösten `NameError` aus).
- **Verifikation:** Syntaxprüfung (`ast`) der vier Dateien, pyflakes ohne „undefined name“, Zeilenenden unverändert, keine weiteren Verweise auf die entfernten Namen. **Nicht im Spiel getestet** – wirkt erst nach Neupacken der Python-Packs (`[A-01]`).

## Audit-Punkt 3 — `[2a-13]` Längenprüfung beim Empfang

- **Zeit / Modell:** 23.12.2026, ca. 20:55–21:40 (Europe/Berlin) · Claude Opus 5.5 (Unteragent)
- **Auftrag (Projektinhaber):** „Ja mach weiter mit punkt 3“ (Empfehlung 3 aus `audit_client_2026-12.md`). `[2b-10]` (allgemeine Prüfung in `DispatchPacket`) bewusst **nicht** umgesetzt (Punkt 4).
- **Branch-Prüfung:** nur `m2dev-client-src` Branch `ki` geändert; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, lokal und `origin`). Server-Repos nur gelesen.
- **Commits:** Code `src@4ac31d7` (6 Dateien, +365/−56); Doku separat (dieser Eintrag, TODO, STRUKTUR).
- **Gemeinsame Hilfe:** neue `src/UserInterface/PacketLengthGuard.h` (ohne Windows-Abhängigkeit): `RecvHead` (Rahmen lesen, `length` < Kopf → ganzes Paket verwerfen, unvollständiges Paket → nichts verbrauchen), `RecvString` (höchstens Puffer − 1 Byte, immer `'\0'`, Rest verwerfen), `RecvBounded`/`RecvCountedString` (nie über das Paketende), `Skip`. Meldungen über `CPythonNetworkStream::__ReportBadPacket` (`PythonNetworkStream.cpp` Z. 384): `TraceError` mit `recv_seq`, höchstens 20 je Minute, danach Zähler der unterdrückten Meldungen.
- **Änderungen je Handler** (Zeilen Stand `src@4ac31d7`):
  - `RecvChatPacket` (`PythonNetworkStreamPhaseGame.cpp` Z. 926): vorher `length` < 10 → Unterlauf (`UINT`) und Lesen in das nächste Paket; Text > 1024 Byte → Stapelüberlauf `buf[1024+1]`. Jetzt: zu kurz → verworfen; zu lang → auf 1024 Byte gekürzt, Rest verworfen. Zusätzlich: `p += 2` nach `':'` las bei Text, der auf `':'` endet, 1 Byte hinter das Ende → jetzt höchstens bis zur Null.
  - `RecvWhisperPacket` (Z. 1063): vorher nur `assert` (Release wirkungslos), Text > 512 → Stapelüberlauf. Jetzt wie Chat (Kürzung auf 512). `szNameFrom` wird abgeschlossen. **Fund im Durchgang:** `static char line[256]` mit `_snprintf("%s : %s")` – schon gültige Nachrichten (Name ≤ 64 + Text ≤ 512) passen nicht, MSVC-`_snprintf` schließt dann **nicht** ab → Überlesen in `Py_BuildValue`. `line` jetzt 582 Byte (Name + „ : “ + Text), zusätzlich Abschluss erzwungen. Folge: lange Flüsternachrichten werden jetzt vollständig statt abgeschnitten angezeigt.
  - `RecvMessenger` (Z. 2535): vorher `char_name[24+1]` mit Länge als Byte (bis 255) → Stapelüberlauf in LIST/LOGIN/LOGOUT/REMOVE_FRIEND; LIST-Schleife `while (iSize)` konnte über das Paket hinaus lesen. Jetzt: Puffer `UCHAR_MAX + 1` (jede Byte-Länge passt, keine Kürzung gültiger Namen), jeder Lesezugriff gegen den Paketrest geprüft, Rest (auch bei unbekanntem `subheader`) verbraucht.
  - Im Durchgang gefunden, gleiche Fehlerart:
    - `RecvShopPacket` (Z. 1326) + `RecvShopSub_Start`/`_StartEx`/`_UpdateItem`/`_UpdatePrice` (Z. 1374/1397/1460/1475): Unter-Handler lasen ohne Größenprüfung aus dem Vektor (leer → `&buf[0]` ungültig); `_StartEx` übernahm `shop_tab_count` ungeprüft → `SetTabCoinType`/`SetTabName` schrieben hinter `CPythonShop::m_aShoptabs[3]` (Prüfung dort nur gegen den selbst gesetzten `m_bTabCount`). Jetzt Mindestgrößen, `shop_tab_count` auf 3 und auf die im Paket enthaltenen Reiter begrenzt, Reitername in einen abgeschlossenen Puffer kopiert (Server sendet ihn ohne sicheren Abschluss, s. `[2d-c4]`).
    - Gilde `RecvGuildSub_List`/`_Grade`/`_GradeName`/`_Comments` (Z. 3244/3301/3327/3390): feste Namensfelder aus dem Paket ohne Abschluss-Null als C-Text weitergereicht → Abschluss erzwungen.
    - `CAccountConnector::__AuthState_RecvAuthFailure` (`AccountConnector.cpp` Z. 187): `szStatus` abgeschlossen.
    - `CGuildMarkDownloader::__LoginState_RecvSymbolData` (`GuildMarkDownloader.cpp` Z. 444): `length` < 8 → `WORD`-Unterlauf (bis 65.535 Byte aus Folgedaten als Symbol gespeichert). Jetzt Paket verworfen bzw. bei kaputtem Rahmen (< 4) Verbindung getrennt.
  - Geprüft, ohne Speicherfehler (nur Gleichlauf, gehört zu `[2b-10]`, dort vermerkt): Duell, SyncPosition, Gilde List/Name/WarList/WarEndList, Land, NPC-Liste, QuestInfo, Script, `GuildMarkDownloader` Mark-Index/-Block (`compSize` bereits begrenzt), `ServerStateChecker`.
- **Was jetzt bei falschen Paketen passiert:** zu groß → Text/Name gekürzt (Chat 1024, Flüstern 512) bzw. vollständig gelesen (Messenger ≤ 255), überzählige Byte verworfen, eine `syserr`-Zeile; zu klein (`length` < Kopf) → ganzes Paket verworfen, `syserr`-Zeile, Spiel läuft weiter; Inhalt länger als `length` (Messenger/Shop) → Rest verworfen. In allen Fällen werden genau `length` Byte verbraucht, das Folgepaket bleibt intakt; kein Absturz.
- **Server-Grenzen (nur gelesen):** Chat ≤ `CHAT_MAX_LEN` + 1 = 513 Byte (`srv-src:src/common/length.h` Z. 28; `DESC::ChatPacket`, `CHARACTER::ChatPacket`, `FYmirChatPacket` mit `[2a-16]`-Begrenzung); einzig Monster-Sprüche (`char.cpp` Z. ~6155, `text.size()+1`) sind nicht begrenzt – längster `monster_chat`-Eintrag in `share/locale` 303 Zeichen samt Schlüssel. Flüstern ≤ 512 (`input_main.cpp`, `pvp.cpp` `MIN(CHAT_MAX_LEN, …)`). Messenger-Namen: `player.name varchar(24)`, `messenger_list varchar(16)` (`srv:sql/player.sql`); `CHARACTER_NAME_MAX_LEN` ist 64. Shop-Reiter ≤ `SHOP_TAB_COUNT_MAX` = 3 (`shop_manager.cpp` Z. 580). **Keine** gültige Server-Nachricht erreicht eine der Grenzen – nichts Legitimes wird gekürzt.
- **Verifikation:**
  - **CI:** Lauf `51430104916` (`workflow_dispatch` auf `ki`, Commit `4ac31d7`) **grün**, 2 Warnungen wie vorher, beide fremd (C4005 FreeType `ftsystem.c`, LNK4075); keine Warnung in eigenem Code.
  - **Host-Testgerüst** (nur Arbeitsumgebung `/tmp/cl2a13/`, nicht im Repo): bindet die **echte** `PacketLengthGuard.h` ein, Attrappe mit der `Peek`/`Recv(int)`-Semantik von `CNetworkStream`/`RingBuffer`, Handler-Logik alt (Stand vor dem Commit) und neu nachgebildet; gcc 13 und clang, `-fsanitize=address,undefined`, `_FORTIFY_SOURCE=0`. Nach jedem Paket folgt ein Kontrollpaket, das danach unverändert lesbar sein muss.
    - **Vorher:** Chat 2000 Byte, Flüstern 600 Byte, Messenger LOGIN 200 / REMOVE 255 / LIST 100 → **stack-buffer-overflow**; gültiges Flüstern 400 Byte → **global-buffer-overflow** (`line[256]` ohne Abschluss, MSVC-`_snprintf` nachgebildet); Shop START_EX `tab_count` 9 → **heap-buffer-overflow** bzw. mit 9 Reitern **Überlauf von `m_aShoptabs`**; Shop ohne Daten → UBSan „reference binding to null pointer“; Chat `length` 8 und Symbol `length` 6 → Kontrollpaket **verloren** (Gleichlauf zerstört).
    - **Nachher:** 37 Fälle (12 gültig inkl. Server-Maxima Chat 513, Flüstern 512, Namen 24/16/12, Shop 3 Reiter; 13 übergroß/Grenze inkl. Chat 1025/2000/64.000, Flüstern 513/600, Messenger-Namen 200/255, Shop 9 Reiter, Namen ohne Null; 11 zu klein bzw. Länge passt nicht zum Inhalt; 1 halb empfangenes Paket) → beide Compiler **0 Sanitizer-Meldungen, 0 Fehler**, Lesezeiger jeweils genau am Paketende, Kontrollpaket immer intakt; gültige Pakete liefern denselben Text wie vorher, ohne Meldung; halb empfangenes Paket verbraucht nichts.
  - Nicht möglich: Laufzeittest im echten Client (Windows, `[A-01]`).
- **Offene Punkte / Folgeeinträge:** `[2b-10]` (Punkt 4) um die Liste der Schleifen-Handler mit möglichem Überlesen ergänzt; neu `[2a-14]` (feste Namensfelder ohne Abschluss in übrigen Handlern, NIEDRIG); neu `[2d-c4]` (Server `shopEx.cpp` Z. 80 liest beim Reiternamen über das String-Ende, **Server-Gegenstück nötig**).

## Audit-Punkt 4 — `[2b-10]` Paketgrößenprüfung in `DispatchPacket`

- **Zeit / Modell:** 23.12.2026, ca. 21:42–22:05 (Europe/Berlin) · Claude Opus 5.5 (Unteragent)
- **Auftrag (Projektinhaber):** Abarbeitung der Audit-Liste der Reihe nach („Ja mach weiter mit punkt 3 … bis dahin erledigen wir die anderen dinge“) – Empfehlung 4 aus `audit_client_2026-12.md`. Nur `[2b-10]` samt nötiger `minSize`-Korrekturen; `[2a-14]`, `[2d-c4]`, stb (Punkt 5) nicht bearbeitet.
- **Branch-Prüfung:** nur `m2dev-client-src` Branch `ki` geändert; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, lokal und `origin`). Server-Repos nur gelesen.
- **Commits:** Code `src@c545279` (7 Dateien, +353/−12); Doku separat (dieser Eintrag, TODO, STRUKTUR).
- **Aufbau:**
  - Neue `src/EterLib/PacketReadLimit.h` (ohne Windows-Abhängigkeit): `CPacketReadLimit` (Lesegrenze: `Begin`/`Allow`/`Consume`/`DiscardRest`/`Reset`), `PacketGuard::RunHandler` (prüft `length` ≥ `minSize`, setzt die Grenze, ruft den Handler, hebt die Grenze auf, verwirft den Rest) und `PacketGuard::RunFramed` (Rahmen lesen + auf das ganze Paket warten, für Verbindungen ohne `DispatchPacket`).
  - `CNetworkStream` (`src/EterLib/NetStream.cpp`): `Peek(int)`/`Peek(int, char*)` (Z. 272–286) prüfen zuerst die Grenze – ein Zugriff über das Paketende liefert `false`, verbraucht nichts und wird vermerkt; `Recv` zählt die gelesenen Byte (Z. 523, 563); `BeginPacketLimit`/`EndPacketLimit` (Z. 288–306); `Clear()`/`ClearRecvBuffer()` heben die Grenze auf (Z. 192, 264) – trennt ein Handler die Verbindung oder baut eine neue auf (Warp, Anmeldung), wird nichts übersprungen; `DecryptPendingRecvData` (Z. 23–27) verwirft den ungelesenen Rest des laufenden Klartext-Pakets **vor** dem Entschlüsseln (sonst liefe bei einem zu langen `KEY_COMPLETE` der Schlüsselstrom aus dem Takt); `__ReportFramedPacket` (Z. 737 ff.) meldet für die Nebenverbindungen, max. 20/min. `NetStream.h`: Member `m_kPacketLimit`, Vorlage `__RunFramedPacket` (Z. 79 ff.).
  - `CPythonNetworkStream::DispatchPacket` (`src/UserInterface/PythonNetworkStream.cpp` Z. 325 ff., neu Z. 373–398): nach „ganzes Paket da“ (unverändert) → `RunHandler` mit `minSize` der Phasen-Tabelle; Meldungen über `__ReportBadPacket` (aus Punkt 3, max. 20/min).
  - Nebenverbindungen: `CAccountConnector::__AnalyzePacket` (`AccountConnector.cpp` Z. 195 ff.; Füllbyte-Header 0 unverändert), `CGuildMarkUploader::__AnalyzePacket` (`GuildMarkUploader.cpp` Z. 350 ff.), `CGuildMarkDownloader::__LoginState_Process` (`GuildMarkDownloader.cpp` Z. 171–192) nutzen `__RunFramedPacket`. **Ausnahme** `MARK_IDXLIST`/`MARK_BLOCK`: der Server setzt dort `length = sizeof(Kopf)` und gibt die Gesamtgröße in `bufSize` an (`srv-src:src/game/input_login.cpp` Z. 967–975, 1008–1019) – eine Grenze `length` würde gültige Gildenzeichen abweisen; diese beiden laufen wie bisher. `CServerStateChecker` (eigener Ablauf, nur `RESPOND_CHANNELSTATUS`) nicht geändert → `[2b-15]`.
- **Verhalten:**
  - *Paket unvollständig:* wie bisher – nichts verbraucht, Rückgabe `false`, Weiterverarbeitung beim nächsten Durchlauf.
  - *`length` < `minSize`:* Handler wird nicht aufgerufen, genau `length` Byte verworfen, eine `syserr`-Zeile, Schleife läuft mit dem nächsten Paket weiter. (`length` < 4 bzw. > 65.000 wie bisher: Puffer leeren + Beenden.)
  - *Handler liest zu viel:* der Zugriff über das Paketende schlägt fehl (vorher: Lesen in das nächste Paket bzw. Warten auf Daten, die nie kommen); die meisten Handler liefern dann `false` (`RecvDuelStartPacket` prüft `Recv` nicht und liefert `true`), in beiden Fällen wird der Rest verworfen, Meldung „wollte N Byte über das Paketende hinaus lesen“.
  - *Handler liest zu wenig (auch bei `false`):* Rest bis `length` verworfen, Meldung „N Byte nicht gelesen“. Vorher blieb der Rest im Puffer und wurde als nächster Header gelesen („Unknown packet header“ → Puffer geleert) bzw. ein Handler mit `false` ohne Verbrauch blockierte die Verarbeitung dauerhaft.
  - *Phasenwechsel im Handler:* die Tabellen werden nicht verändert, der Eintrag wird vor dem Aufruf kopiert; `exitPhase` wie bisher. *Schleifen-Handler* (Duell, SyncPosition, Gilde List/Name/WarList/WarEndList, Land, NPC-Liste, QuestInfo, Script) können nicht mehr über ihr Paket hinaus lesen; bei gültigen Paketen ändert sich nichts.
  - Gültige Pakete: gleiche Byte, gleiche Handler-Aufrufe, keine Meldung, Wire-Format unverändert.
- **Angepasste Handler / `minSize`:** keine Handler-Logik geändert. Einzige Größenkorrektur: `CAccountConnector` wartete bei `LOGIN_FAILURE` auf `sizeof(TPacketGCAuthSuccess)` (9) statt `sizeof(TPacketGCLoginFailure)` (13) → jetzt 13 (`AccountConnector.cpp` Z. 95; Server sendet 13).
- **`minSize`-Abgleich** (Client `sizeof` mit den Client-Headern auf x86-64, Windows-Typbreiten nachgebildet: `DWORD` 4 Byte, `time_t` 8 Byte, `Packet.h` enthält kein `long`/`bool`; Server `sizeof` mit den Server-Headern `srv-src:src/game/packet_structs.h` auf Linux x86-64 übersetzt; Sendestellen per Skript aus `srv-src:src/game/*.cpp` – `header = GC::…` + Typ + `length`-Ausdruck – und alle 67 `BufferedPacket`/`LargePacket`-Stellen von Hand geprüft, ob `length` alle gesendeten Byte umfasst). Ergebnis: **keine falsche `minSize`**; jeder vom Server gesendete Header hat Länge ≥ `minSize`, feste Pakete sind auf beiden Seiten gleich groß. Nebenverbindungen: Phase 5/5, Ping 8/8, `KEY_CHALLENGE` 72/72, `KEY_COMPLETE` 76/76, `AUTH_SUCCESS` 9/9, `LOGIN_FAILURE` 13/13, `SYMBOL_DATA` ≥ 8/8, `MARK_IDXLIST` 10/10, `MARK_BLOCK` 13/13.

| Header | minSize (Client-Struktur) | Server-Struktur → Länge | Ergebnis |
|---|---|---|---|
| `ADD_FLY_TARGETING` | 20 (`TPacketGCFlyTargeting`) | TPacketGCFlyTargeting = 20 → 20 | OK |
| `AFFECT_ADD` | 25 (`TPacketGCAffectAdd`) | TPacketGCAffectAdd = 25 → 25 | OK |
| `AFFECT_REMOVE` | 9 (`TPacketGCAffectRemove`) | TPacketGCAffectRemove = 9 → 9 | OK |
| `CHANGE_NAME` | 73 (`TPacketGCChangeName`) | TPacketGCChangeName = 73 → 73 | OK |
| `CHANGE_SKILL_GROUP` | 5 (`TPacketGCChangeSkillGroup`) | TPacketGCChangeSkillGroup = 5 → 5 | OK |
| `CHANGE_SPEED` | 10 (`TPacketGCChangeSpeed`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `CHANNEL` | 5 (`TPacketGCChannel`) | TPacketGCChannel = 5 → 5 | OK |
| `CHARACTER_ADD` | 38 (`TPacketGCCharacterAdd`) | TPacketGCCharacterAdd = 38 → 38 | OK |
| `CHARACTER_ADD2` | 123 (`TPacketGCCharacterAdd2`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `CHARACTER_DEL` | 8 (`TPacketGCCharacterDelete`) | TPacketGCCharacterDelete = 8 → 8 | OK |
| `CHARACTER_POSITION` | 9 (`TPacketGCPosition`) | packet_position = 9 → 9 | OK |
| `CHARACTER_UPDATE` | 38 (`TPacketGCCharacterUpdate`) | TPacketGCCharacterUpdate = 38 → 38 | OK |
| `CHARACTER_UPDATE2` | 38 (`TPacketGCCharacterUpdate2`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `CHAR_ADDITIONAL_INFO` | 97 (`TPacketGCCharacterAdditionalInfo`) | TPacketGCCharacterAdditionalInfo = 97 → 97 | OK |
| `CHAT` | 10 (`TPacketGCChat`) | TPacketGCChat = 10, packet_chat = 10 → >= 10 (variabel) | OK |
| `CREATE_FLY` | 13 (`TPacketGCCreateFly`) | TPacketGCCreateFly = 13 → 13 | OK |
| `DAMAGE_INFO` | 13 (`TPacketGCDamageInfo`) | TPacketGCDamageInfo = 13 → 13 | OK |
| `DEAD` | 8 (`TPacketGCDead`) | TPacketGCDead = 8 → 8 | OK |
| `DUEL_START` | 4 (`TPacketGCDuelStart`) | TPacketGCDuelStart = 4 → >= 4 (variabel) | OK |
| `DUNGEON` | 5 (`TPacketGCDungeon`) | TPacketGCDungeon = 5 → >= 5 (variabel) | OK |
| `EMPIRE` | 5 (`TPacketGCEmpire`) | TPacketGCEmpire = 5 → 5 | OK |
| `EXCHANGE` | 50 (`TPacketGCExchange`) | packet_exchange = 50 → 50 | OK |
| `FISHING` | 10 (`TPacketGCFishing`) | TPacketGCFishing = 10 → 10 | OK |
| `FLY_TARGETING` | 20 (`TPacketGCFlyTargeting`) | TPacketGCFlyTargeting = 20 → 20 | OK |
| `GUILD` | 5 (`TPacketGCGuild`) | TPacketGCGuild = 5, TPacketGCGuildName = 21 → >= 5 (variabel) | OK |
| `ITEM_DEL` | 7 (`TPacketGCItemDel`) | TPacketGCItemDel = 7 → 7 | OK |
| `ITEM_GET` | 75 (`TPacketGCItemGet`) | TPacketGCItemGet = 75 → 75 | OK |
| `ITEM_GROUND_ADD` | 24 (`TPacketGCItemGroundAdd`) | packet_item_ground_add = 24 → 24 | OK |
| `ITEM_GROUND_DEL` | 8 (`TPacketGCItemGroundDel`) | packet_item_ground_del = 8 → 8 | OK |
| `ITEM_OWNERSHIP` | 73 (`TPacketGCItemOwnership`) | TPacketGCItemOwnership = 73 → 73 | OK |
| `ITEM_SET` | 54 (`TPacketGCItemSet`) | TPacketGCItemSet = 54 → 54 | OK |
| `ITEM_UPDATE` | 41 (`TPacketGCItemUpdate`) | TPacketGCItemUpdate = 41 → 41 | OK |
| `ITEM_USE` | 19 (`TPacketGCItemUse`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `KEY_CHALLENGE` | 72 (`TPacketGCKeyChallenge`) | TPacketGCKeyChallenge = 72 → 72 | OK |
| `KEY_COMPLETE` | 76 (`TPacketGCKeyComplete`) | TPacketGCKeyComplete = 76 → 76 | OK |
| `LAND_LIST` | 4 (`TPacketGCLandList`) | TPacketGCLandList = 4 → >= 4 (variabel) | OK |
| `LOGIN_FAILURE` | 13 (`TPacketGCLoginFailure`) | TPacketGCLoginFailure = 13 → 13 | OK |
| `LOGIN_KEY` | 8 (`TPacketGCLoginKey`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `LOGIN_SUCCESS3` | 372 (`TPacketGCLoginSuccess3`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `LOGIN_SUCCESS4` | 492 (`TPacketGCLoginSuccess4`) | TPacketGCLoginSuccess = 492 → 492 | OK |
| `LOVER_INFO` | 70 (`TPacketGCLoverInfo`) | TPacketGCLoverInfo = 70 → 70 | OK |
| `LOVE_POINT_UPDATE` | 5 (`TPacketGCLovePointUpdate`) | TPacketGCLovePointUpdate = 5 → 5 | OK |
| `MAIN_CHARACTER` | 118 (`TPacketGCMainCharacter`) | TPacketGCMainCharacter = 118 → 118 | OK |
| `MALL_DEL` | 7 (`TPacketGCItemDel`) | TPacketGCItemDel = 7 → 7 | OK |
| `MALL_OPEN` | 5 (`TPacketGCMallOpen`) | TPacketCGSafeboxSize = 5 → 5 | OK |
| `MALL_SET` | 54 (`TPacketGCItemSet`) | TPacketGCItemSet = 54 → 54 | OK |
| `MARK_UPDATE` | 10 (`TPacketGCMarkUpdate`) | TPacketGCMarkUpdate = 10 → 10 | OK |
| `MESSENGER` | 5 (`TPacketGCMessenger`) | TPacketGCMessenger = 5 → >= 5 (variabel) | OK |
| `MOTION` | 14 (`TPacketGCMotion`) | packet_motion = 14 → 14 | OK |
| `MOUNT` | 21 (`TPacketGCMount`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `MOVE` | 27 (`TPacketGCMove`) | TPacketGCMove = 27 → 27 | OK |
| `NPC_POSITION` | 6 (`TPacketGCNPCPosition`) | TPacketGCNPCPosition = 6 → 6 | OK |
| `OBSERVER_ADD` | 12 (`TPacketGCObserverAdd`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `OBSERVER_MOVE` | 12 (`TPacketGCObserverMove`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `OBSERVER_REMOVE` | 8 (`TPacketGCObserverRemove`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `OWNERSHIP` | 12 (`TPacketGCOwnership`) | TPacketGCOwnership = 12 → 12 | OK |
| `PARTY_ADD` | 73 (`TPacketGCPartyAdd`) | TPacketGCPartyAdd = 73 → 73 | OK |
| `PARTY_INVITE` | 8 (`TPacketGCPartyInvite`) | TPacketGCPartyInvite = 8 → 8 | OK |
| `PARTY_LINK` | 12 (`TPacketGCPartyLink`) | TPacketGCPartyLink = 12 → 12 | OK |
| `PARTY_PARAMETER` | 5 (`TPacketGCPartyParameter`) | TPacketGCPartyParameter = 5 → 5 | OK |
| `PARTY_REMOVE` | 8 (`TPacketGCPartyRemove`) | TPacketGCPartyRemove = 8 → 8 | OK |
| `PARTY_UNLINK` | 12 (`TPacketGCPartyUnlink`) | TPacketGCPartyLink = 12 → 12 | OK |
| `PARTY_UPDATE` | 24 (`TPacketGCPartyUpdate`) | TPacketGCPartyUpdate = 24 → 24 | OK |
| `PHASE` | 5 (`TPacketGCPhase`) | TPacketGCPhase = 5 → 5 | OK |
| `PING` | 8 (`TPacketGCPing`) | TPacketGCPing = 8 → 8 | OK |
| `PLAYER_CREATE_FAILURE` | 5 (`TPacketGCCreateFailure`) | TPacketGCCreateFailure = 5 → 5 | OK |
| `PLAYER_CREATE_SUCCESS` | 108 (`TPacketGCPlayerCreateSuccess`) | TPacketGCPlayerCreateSuccess = 108 → 108 | OK |
| `PLAYER_DELETE_SUCCESS` | 5 (`TPacketGCDestroyCharacterSuccess`) | TPacketGCDestroyCharacterSuccess = 5 → 5 | OK |
| `PLAYER_DELETE_WRONG_SOCIAL_ID` | 4 (`TPacketGCBlank`) | TPacketGCBlank = 4 → 4 | OK |
| `PLAYER_POINTS` | 1024 (`TPacketGCPoints`) | TPacketGCPoints = 1024 → 1024 | OK |
| `PLAYER_POINT_CHANGE` | 17 (`TPacketGCPointChange`) | packet_point_change = 17 → 17 | OK |
| `PVP` | 13 (`TPacketGCPVP`) | TPacketGCPVP = 13 → 13 | OK |
| `QUEST_CONFIRM` | 77 (`TPacketGCQuestConfirm`) | TPacketGCQuestConfirm = 77 → 77 | OK |
| `QUEST_INFO` | 7 (`TPacketGCQuestInfo`) | packet_quest_info = 7 → 7 | OK |
| `QUICKSLOT_ADD` | 7 (`TPacketGCQuickSlotAdd`) | packet_quickslot_add = 7 → 7 | OK |
| `QUICKSLOT_DEL` | 5 (`TPacketGCQuickSlotDel`) | packet_quickslot_del = 5 → 5 | OK |
| `QUICKSLOT_SWAP` | 6 (`TPacketGCQuickSlotSwap`) | packet_quickslot_swap = 6 → 6 | OK |
| `REFINE_INFORMATION` | 63 (`TPacketGCRefineInformation`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `REFINE_INFORMATION_NEW` | 63 (`TPacketGCRefineInformationNew`) | TPacketGCRefineInformation = 63 → 63 | OK |
| `REQUEST_MAKE_GUILD` | 4 (`TPacketGCBlank`) | TPacketGCBlank = 4 → 4 | OK |
| `SAFEBOX_DEL` | 7 (`TPacketGCItemDel`) | TPacketGCItemDel = 7 → 7 | OK |
| `SAFEBOX_MONEY_CHANGE` | 8 (`TPacketGCSafeboxMoneyChange`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `SAFEBOX_SET` | 54 (`TPacketGCItemSet`) | TPacketGCItemSet = 54 → 54 | OK |
| `SAFEBOX_SIZE` | 5 (`TPacketGCSafeboxSize`) | TPacketCGSafeboxSize = 5 → 5 | OK |
| `SAFEBOX_WRONG_PASSWORD` | 4 (`TPacketGCSafeboxWrongPassword`) | TPacketCGSafeboxWrongPassword = 4 → 4 | OK |
| `SCRIPT` | 7 (`TPacketGCScript`) | packet_script = 7 → >= 7 (variabel) | OK |
| `SEPCIAL_EFFECT` | 9 (`TPacketGCSpecialEffect`) | TPacketGCSpecialEffect = 9 → 9 | OK |
| `SHOP` | 5 (`TPacketGCShop`) | TPacketGCShop = 5 → >= 5 (variabel) | OK |
| `SHOP_SIGN` | 41 (`TPacketGCShopSign`) | TPacketGCShopSign = 41 → 41 | OK |
| `SKILL_COOLTIME_END` | 5 (`TPacketGCSkillCoolTimeEnd`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `SKILL_LEVEL` | 259 (`TPacketGCSkillLevel`) | — (Server sendet den Header nicht) | OK (ungenutzt) |
| `SKILL_LEVEL_NEW` | 2554 (`TPacketGCSkillLevelNew`) | TPacketGCSkillLevel = 2554 → 2554 | OK |
| `SPECIFIC_EFFECT` | 136 (`TPacketGCSpecificEffect`) | TPacketGCSpecificEffect = 136 → 136 | OK |
| `STUN` | 8 (`TPacketGCStun`) | TPacketGCStun = 8 → 8 | OK |
| `SYNC_POSITION` | 4 (`TPacketGCC2C`) | TPacketGCSyncPosition = 4 → >= 4 (variabel) | OK |
| `TARGET` | 9 (`TPacketGCTarget`) | TPacketGCTarget = 9 → 9 | OK |
| `TARGET_CREATE_NEW` | 46 (`TPacketGCTargetCreateNew`) | TPacketGCTargetCreate = 46 → 46 | OK |
| `TARGET_DELETE` | 8 (`TPacketGCTargetDelete`) | TPacketGCTargetDelete = 8 → 8 | OK |
| `TARGET_UPDATE` | 16 (`TPacketGCTargetUpdate`) | TPacketGCTargetUpdate = 16 → 16 | OK |
| `TIME` | 12 (`TPacketGCTime`) | TPacketGCTime = 12 → 12 | OK |
| `VIEW_EQUIP` | 426 (`TPacketGCViewEquip`) | TPacketViewEquip = 426 → 426 | OK |
| `WALK_MODE` | 9 (`TPacketGCWalkMode`) | TPacketGCWalkMode = 9 → 9 | OK |
| `WARP` | 18 (`TPacketGCWarp`) | TPacketGCWarp = 18 → 18 | OK |
| `WHISPER` | 70 (`TPacketGCWhisper`) | TPacketGCWhisper = 70 → >= 70 (variabel) | OK |

- **Verifikation:**
  - **CI:** Lauf `51434922947` (`workflow_dispatch` auf `ki`, Commit `c545279`) **grün**, 2 Warnungen wie vorher, beide fremd (C4005 FreeType `ftsystem.c`, LNK4075); keine Warnung in eigenem Code.
  - **Host-Testgerüst** (nur Arbeitsumgebung `/tmp/cl2b10/`, nicht im Repo): bindet die **echten** `PacketReadLimit.h`, `RingBuffer.h` und `PacketLengthGuard.h` ein; `Peek`/`Recv`/`Begin`/`EndPacketLimit`/`ClearRecvBuffer`/`DecryptPendingRecvData` und `DispatchPacket` alt/neu 1:1 aus dem Quelltext übernommen (ohne Socket/Python); Handler-Tabelle mit allen 104 registrierten Headern und den Größen aus der Tabelle oben; Schlüsselstrom als XOR nachgebildet. gcc 13 und clang 18, `-fsanitize=address,undefined`, `-Wall -Wextra` (neue Header auch mit `-Wconversion`) ohne Warnung. **Ergebnis beide Compiler: 321 Prüfungen bestanden, 0 Fehler, 0 Sanitizer-Meldungen.**
    - gültige Pakete aller Header (Server-Größe, variable mit Nutzdaten) → neu und alt identische Handler-Aufrufe, Kontrollpaket intakt, 0 Meldungen;
    - `length` = `minSize` − 1 (98 Header mit `minSize` ≥ 5) → neu 98/98 verworfen + 1 Meldung, Kontrollpaket intakt, Handler nicht aufgerufen; **alt** Kontrollpaket nur 1/98 intakt, Handler 90/98 mit fremden Daten aufgerufen; `length` 3 wie bisher Beenden;
    - zu viel lesen (NPC-Liste `count` 5 bei 2 Elementen, 31 Folgepakete) → neu 31/31 Folgepakete verarbeitet, 1 Meldung; **alt** 0/31 (als NPC-Daten gelesen);
    - zu wenig lesen (Gilde `WAR_SCORE` 21 Byte, Client liest 17; Duell `length` 10) → neu Rest verworfen, 1 Meldung, Kontrollpaket intakt; **alt** Kontrollpaket verloren;
    - geteilte Ankunft (alle Header byteweise) → bis zum letzten Byte nichts verbraucht, dann genau 1 Aufruf; 103 Pakete + 103 Kontrollpakete direkt hintereinander → Reihenfolge korrekt, 0 Meldungen;
    - Trennen im Handler → nichts übersprungen, Grenze aufgehoben, folgende Verbindung normal; `KEY_COMPLETE` mit 3 überzähligen Byte → neu Folgepaket nach Aktivierung korrekt entschlüsselt, **alt** unlesbar; `exitPhase` unverändert; `RunFramed` (geteilt/gültig/zu kurz/Rahmen < 4/zu lang).
  - Nicht möglich: Laufzeittest im echten Client (Windows, `[A-01]`).
- **Offene Punkte / Folgeeinträge:**
  - neu `[2d-c5]` (Server sendet Gilden-`WAR_SCORE` mit `sizeof(long)` = 8 statt 4 Byte – bisher Gleichlauf zerstört, jetzt verworfen + gemeldet; **Server-Gegenstück nötig**);
  - neu `[2b-15]` (`CServerStateChecker` liest die Kanalliste ohne Längen-/Vollständigkeitsprüfung, NIEDRIG);
  - `MARK_IDXLIST`/`MARK_BLOCK` ohne Lesegrenze (Protokoll: `length` = Kopf); der Block-Inhalt ist über `compSize`/`lzo1x_decompress_safe` begrenzt (`GuildMarkDownloader.cpp` Z. 365 ff.) – Änderung nur zusammen mit dem Server sinnvoll, kein eigener Eintrag;
  - `GC::MARK_DIFF_DATA` (Downloader) verbrauchte nichts und hätte die Verbindung blockiert; jetzt verworfen + gemeldet – der Server sendet den Header nicht (grep ohne Treffer);
  - weiterhin offen aus Punkt 3: `[2a-14]`, `[2d-c4]`.

## Audit-Punkt 5 — stb 2.34 und Gildensymbol-Prüfung

- **Zeit / Modell:** 23.12.2026, ca. 22:00–23:15 (Europe/Berlin; eine Unterbrechung durch Neustart der Arbeitsumgebung) · Claude Opus 5.5 (Unteragent)
- **Auftrag (Projektinhaber):** Abarbeitung der Audit-Liste der Reihe nach („Ja mach weiter … bis dahin erledigen wir die anderen dinge“) – Empfehlung 5 aus `audit_client_2026-12.md`: `[3b-09]` (⚠️ WICHTIG seit 14.12.2026) + `[2d-c2]`, **mit Server**. Nicht bearbeitet: `[2d-c4]`, `[2d-c5]`, `[2a-14]`, `[2b-15]`, libsodium/FreeType (Punkt 6), Schlüsseltausch (Punkt 7).
- **Branch-Prüfung:** nur Branch `ki` in `m2dev-client-src`, `m2dev-server-src` (+ Doku-Spiegel `m2dev-client`, `m2dev-server`) geändert; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`, lokal und `origin`).
- **Commits:** Client `src@eeabd1c` (stb), `src@d253566` (Code, 6 Dateien, +347/−2), `src@77981ca` (EOI-Regel, s. u.); Server `srv-src@81c8b80` (stb + Warnungsunterdrückung entfernt), `srv-src@d94f10f` (Code, 3 Dateien, +249/−5), `srv-src@def45c8` (EOI-Regel); Doku je Repo separat.

### `[3b-09]` stb
| Datei | vorher | nachher | Quelle |
|---|---|---|---|
| `stb_image.h` | v2.30 (2024-05-31) | **v2.34 (2026-11-19)** | `github.com/nothings/stb` HEAD `21866938dc8288aec83f31bb02e655a0d3847cd7` (11.12.2026), Versionszeile Z. 1 geprüft |
| `stb_image_write.h` | v1.16 | **v1.19** | dto. |

- **Lokale Änderungen?** Nein: alte Kopien in Client (`extern/include`) und Server (`include/`) waren byteweise gleich (MD5) mit Upstream `013ac3b` (2.30) bzw. `1ee679c` (1.16). Weitere Kopien in den vier Repos: keine. Neue Dateien unverändert übernommen.
- **Änderungen 2.30 → 2.34 / 1.16 → 1.19** (90 Upstream-Commits gelesen): u. a. JPEG „fail on bad markers“, Early-out bei progressivem JPEG, `offset < bytes_read` als Fehler, GIF-Codegröße 2–8 Bit, BMP-Abmessungs-/Höhenprüfung, uninitialisierte Paletten (PNG/BMP), TGA/HDR/PNM-Parserfehler, PIC-Format entfernt, „don't return success on empty image“, `stbi_load*` prüft `req_comp`; Writer: `stbi_write_jpg`-Absturz, int-Überlauf, Bildgrößen-Prüfung, Speicherleck bei PNG. **API:** neu `stbi_info2*`, `*_strided`; `stride` bei `stbi_write_png*` jetzt `ptrdiff_t` (projektseitig nur in auskommentiertem Code `GuildMarkUploader.cpp`). Projekt-Optionen: nur `STB_IMAGE_IMPLEMENTATION`/`STB_IMAGE_WRITE_IMPLEMENTATION` (`EterImageLib/STBImageImplementation.cpp`), keine weiteren `STBI_*`-Schalter; alle Aufrufe (`stbi_load`, `stbi_load_from_memory`, `stbi_info`, `stbi_write_tga`, `stbi_write_jpg_to_func`, `stbi_image_free`) unverändert passend.

### `[2d-c2]` Gildensymbole
- **Ist-Zustand:** Der Gildenleiter wählt im Dialog nur `upload/*.jpg` (`cl:assets/root/uiuploadmark.py` `SymbolSelectDialog`, 64 × 128 Pflicht), `CGuildMarkUploader::__LoadSymbol` sendet den **rohen Dateiinhalt**. Der Server speicherte bis 64 KB ohne Prüfung, jeder Client schreibt ihn nach `mark/<pfad>/<id>.jpg` und lädt ihn über `CActorInstance::ChangeMaterial` → `CGraphicImageTexture::CreateFromMemoryFile`: **DDS-Loader → stb_image → D3DX** – fremde Daten erreichten also drei Decoder (auch DDS/D3DX bei passender Kennung).
- **Regeln** (`src/UserInterface/GuildSymbolCheck.h`, gleich im Server; nur Markerstruktur, keine Tabellen/Entropiedaten): Beginn `FF D8 FF`; Segmente mit Längenfeld innerhalb der Daten; erster Bildkopf muss **SOF0/SOF1/SOF2** (Huffman baseline/extended/progressiv) sein – SOF3/5–7/9–11/13–15 abgelehnt; genau ein SOF; Präzision 8 Bit; 1 oder 3 Komponenten, Segmentlänge passend, Abtastfaktoren 1–4, Tabellen-Nr. ≤ 3; **Breite 64, Höhe 128**; danach SOS mit passender Länge und 1 ≤ Ns ≤ Komponenten, dahinter Daten; **letzte zwei Byte EOI `FF D9`** (nachgezogen in `src@77981ca`: abgeschnittene Bilddaten bestanden sonst die Strukturprüfung, stb 2.34 lehnte erst beim Dekodieren ab – „expected marker“ – und die Ladekette hätte sie an D3DX gegeben); ≤ 64 KB. Im Client zusätzlich `stbi_info_from_memory` (liest nur den Kopf) – muss 64 × 128 melden.
- **Stellen:** `GuildMarkDownloader.cpp` Z. 488–495 (ungültige `SYMBOL_DATA` nicht speichern, Paket verbraucht, Verbindung bleibt); `InstanceBase.cpp` Z. 819–821 (zwischengespeicherte Datei vor `ChangeMaterial` prüfen, ungültige wird gelöscht – auch Altbestände); `GuildMarkUploader.cpp` Z. 120–141 (gleiche Prüfung vor dem Senden → `ERROR_LOAD` statt Verbindungsabbruch; Paketlänge 16 Bit beachtet; `fread` geprüft); neu `GuildSymbolFile.h/.cpp` (`GuildSymbol_CheckData`, `GuildSymbol_CheckFile`, Meldungen max. 20/min wie `__ReportBadPacket`). Wire-Format unverändert.
- **Server-Gegenstück** (`srv-src@d94f10f`): `GuildSymbolUpload` lehnt ungültige Daten ab (`syserr` mit Grund/Größe/Abmessungen, keine Daten, Verbindung getrennt, nichts gespeichert); `LoadSymbol` verwirft gespeicherte ungültige Symbole beim Start. Gildenzeichen (`MARK_UPLOAD`) sind feste 16 × 12 RGBA-Pixel ohne Decoder – nicht betroffen. Server dekodiert sonst nur selbst geschriebene `mark/*.tga`.

### Verifikation
- **Client-CI** `51438909561` (Commit `d253566`) **grün**, 2 Warnungen wie vorher (C4005 FreeType, LNK4075), keine in `GuildSymbolFile.cpp`/stb; Lauf `51443907639` für `77981ca` ebenfalls **grün**, 2 Fremdwarnungen.
- **Host-Testgerüst** `/tmp/cl5/` (nicht im Repo; clang 18 und GCC, ASan+UBSan, `-fno-sanitize-recover`): bindet die echten `GuildSymbolFile.cpp`, `GuildSymbolCheck.h` und stb 2.34 ein (nur `StdAfx.h` ersetzt). **33/33 OK:** gültig + behalten und von stb 2.34 vollständig dekodiert: baseline, progressiv, Graustufen, 4:2:0, von `stbi_write_jpg` 1.19 erzeugt; abgelehnt + gelöscht: Bilddaten abgeschnitten (kein EOI), PNG, BMP, TGA, DDS mit `.jpg`, leer, > 64 KB, 128 × 64, 65 × 128, 65535 × 65535, CMYK (4 Komponenten), 12 Bit, SOF3 (verlustfrei), SOF9 (arithmetisch), zwei SOF, Segmentlänge über das Ende, abgeschnitten im Kopf/im SOS, nur SOI+EOI; fehlende Datei; Meldungsgrenze (30 Ablehnungen → 20 Meldungen, nach 60 s Sammelzeile). **Mutations-Fuzzing** 200.000 (clang) + 100.000 (GCC) Mutationen von 4 gültigen Symbolen: was die Prüfung besteht (60.457 bzw. 30.169), wird wie im Client mit stb 2.34 dekodiert (20.991 bzw. 10.461 ergeben ein Bild, der Rest wird von stb abgelehnt – z. B. kaputte Huffman-Daten) – **keine ASan-/UBSan-Meldung**.
- **Server** (Release + ASan/UBSan, Laufzeit mit Test-MariaDB, Einzelheiten Server-DONE): `t2d16.py` erweitert **26/26**, Ladeprüfung **6/6**, `tadmin` 38/38, `flow2b`, `actions` (65 Befehle), Fuzzer, `t2d.py all` 51/51; keine ASan-/UBSan-Meldung; Server-CI `51443953346` grün (clang 0 Warnungen, MSVC 399).
- Nicht möglich: Laufzeittest im echten Client unter Windows (`[A-01]`).

### Offene Punkte / Folgeeinträge
- neu `[2d-c6]` (NIEDRIG): D3DX-Rückfall in `CreateFromMemoryFile` für `mark/` abschalten; tote `ImageDecoder.*` und Client-`CGuildMarkManager::LoadSymbol/SaveSymbol/UploadSymbol` → Dead-Code-Schritt.
- Verhaltensänderung für Spieler: Symbole, die keine echten JPEGs sind (z. B. umbenannte PNG), werden jetzt beim Hochladen abgewiesen (`ERROR_LOAD`, bisher angenommen) und vorhandene beim Serverstart verworfen (`syserr` „stored symbol dropped“) – betroffene Gilden müssen neu hochladen (⚑ im Server-TODO).
- Weiterhin offen: `[2a-14]`, `[2d-c4]`, `[2d-c5]`, `[2b-15]`, Punkt 6/7 der Audit-Liste.

---

## Audit-Punkt 6 — libsodium 1.0.23, FreeType 2.15.0, `NATIVE_LITTLE_ENDIAN`

**Auftrag (Projektinhaber):** Client-Audit-Liste der Reihe nach, Punkt 6 (`[3b-10]` + `[3b-11]`), libsodium gemeinsam mit dem Server.

| Bibliothek | vorher | nachher | Commit |
|---|---|---|---|
| libsodium (`vendor/libsodium`) | 1.0.22 | **1.0.23** | `src@22683ed` (Server `srv-src@809be3f`) |
| FreeType | 2.14.3 (`vendor/freetype-2.14.3`) | **2.15.0** (`vendor/freetype-2.15.0`) | `src@a1c4542` |

### Quellen und Echtheitsprüfung
- **libsodium 1.0.23:** `github.com/jedisct1/libsodium`, Tag `1.0.23-RELEASE` (Commit `b31e16007ab367999aa20228e6e47bb069dd0693`). Release-Tarball `libsodium-1.0.23.tar.gz` (SHA-256 `7a43b975…7adf4`): Minisign-Signatur gültig (Schlüssel `RWQf6LRCGA9i53mlYecO4IzT51TGPpvWucNSCh1CBM0QTaLn73Y7GFO3`; dieser Schlüssel stammt aus dem Wissensstand des Bearbeiters, nicht aus einem heute abgerufenen Dokument – die Upstream-Seite nennt inzwischen einen Post-Quantum-Schlüssel, dessen Signaturdatei auf dem gesperrten `download.libsodium.org` liegt), `src/` des Tarballs deckt sich mit dem Tag (nur ggf. zusätzliche `Makefile.in`). GPG-Signaturen (Tag, `.sig`) nicht prüfbar (öffentlicher Schlüssel nicht beschaffbar).
- **FreeType 2.15.0:** offizielles GitLab (`gitlab.freedesktop.org`) und Savannah/SourceForge sind hier gesperrt; bezogen vom GitHub-Spiegel `github.com/freetype/freetype`, Tag `VER-2-15-0` (Commit `37515cf56ba3349656049edbed89ffc6f6466f2d`). Gegenprobe mit unabhängigem Weg: Ubuntu-Quellpaket `freetype_2.15.0+dfsg.orig.tar.xz` (SHA-256 `b4c815e7…14573`, SHA-512 aus `Sources.gz`, dessen Prüfsumme in der mit dem Ubuntu-Archivschlüssel gültig signierten `InRelease` steht) – alle gemeinsamen Dateien **byteweise gleich** mit dem Tag (Unterschiede nur Git-/Autotools-Dateien, Doku und `dlg`). Die GPG-Signatur des Tags selbst war nicht prüfbar (Schlüssel fehlt).
### Änderungen 1.0.22 → 1.0.23 (ChangeLog und Quell-Diff gelesen)
- Enthält 1.0.22-stable: AVX-512 für ChaCha20/Salsa20, schnellere Curve25519-/Ed25519-Inversion und `sodium_memcmp`, zusätzliche Schutzmaßnahmen gegen vom Compiler erzeugte bedingte Sprünge, `sodium_misuse()` ruft den Handler nicht mehr unter der Sperre. 1.0.23: ML-DSA-44 und SLH-DSA (neues Verzeichnis `crypto_pqsign`), SHA-256 mit SHA-NI/ARM-SHA. Keine Sicherheitsmeldung genannt.
- **API/ABI:** nur Ergänzungen (Bibliotheksversion 26.4 → 26.5, statisch gelinkt). `crypto_kx`, `crypto_auth`, `crypto_generichash`, XChaCha20(-Poly1305) unverändert – **keine Wire- und keine Pack-Formatänderung**.
- Lokale Patches: **keine** (alter Baum = Tag `1.0.22-RELEASE` plus erzeugtes `version.h`), `src/` in beiden Repos unverändert aus dem Tag, Client = Server byteweise.

### `[3b-10]` (`src@f5e6ae3`)
- `vendor/libsodium/CMakeLists.txt`: `NATIVE_LITTLE_ENDIAN` im Windows-Zweig, wie Upstream-`libsodium.props` und der Server. Nur Leistung, gleiche Ergebnisse.

### libsodium (`src@22683ed`)
- `src/` neu aus dem Tag; `CMakeLists.txt`: Version 1.0.23 / 26.5, `crypto_pqsign` in der Quellliste. Die SIMD-/SHA-NI-Makros setzt `private/common.h` unter MSVC selbst.

### FreeType (`src@a1c4542`)
- Baum unverändert aus dem Tag, dazu wie bisher `src/dlg/dlg.c` und `include/dlg/` (aus dem Release-Tarball; unverändert gegenüber dem alten Stand). Lokale Patches: **keine**. `tests/data/` (Testschriften, per `.gitignore` ausgeschlossen) nicht übernommen.
- Pfade: `CMakeLists.txt` Z. 75, `vendor/CMakeLists.txt` Z. 18.
- **Änderungen:** CVE-2026-95512 und weitere Fehlerkorrekturen; ISO-Open-Font-Format 5 (`VARC`, > 65536 Glyphen), neuer HVF-Treiber (nur Apple, hier wirkungslos, `hvf.c` wird leer übersetzt), Rasterizer mit Heap für große Glyphen, **ClearType-Verbesserungen im TrueType-Interpreter v40** (Hinting z. B. bei Segoe UI, Calibri, SimSun). **API/ABI:** nur Ergänzungen (cmap-Format 15, Optionen `VARC`/HVF); statisch gelinkt.

### Verifikation
- **Client-CI `51478024713`** (Commit `a1c4542`) **grün**, 2 Fremdwarnungen wie vorher: `C4005 WIN32_LEAN_AND_MEAN` (`freetype-2.15.0/builds/windows/ftsystem.c` Z. 29 – **bleibt**, Upstream-Datei definiert das Makro weiterhin) und `LNK4075`.
- Linux (clang 18): neue libsodium über den Client-Wrapper gebaut (Nicht-Windows-Zweig), `EterBase/SecureCipher.cpp` (mit Ersatz für `StdAfx.h`/`Debug.h`) übersetzt; Known-Answer-Ausgaben = Server 1.0.23 = 1.0.22.
- Server: Laufzeittests und CI `51479527102` grün (Server-DONE).
- Nicht möglich: Start/Sichtprüfung des Windows-Clients (`[A-01]`).

### Offene Punkte
- Beim Client-Bau prüfen: Login (Schlüsseltausch), Packs laden, **Schriftbild** (FreeType-Hinting, `GrpFontTexture.cpp` Z. 280 `FT_LOAD_TARGET_LCD`).
- Weiterhin offen: `[2a-14]`, `[2d-c4]`–`[2d-c6]`, `[2b-15]`, Punkt 7/8 der Audit-Liste.

## Nachtrag Client-Audit — `[2a-14]`, `[2b-15]`, `[2d-c6]`

- **Zeit / Modell:** 24.12.2026, ca. 02:00–03:30 (Europe/Berlin) · Claude Opus 5.5 (Unteragent, Nachtlauf)
- **Auftrag (Projektinhaber, 24.12.2026 01:46):** „Ich geh schlafen du hast volle Berechtigungen, prüfe und passe alles an was notwendig ist an Client und Server. Websites sind erlaubt. Notiere alles in einer Datei in Documents/ als .md wir sehen uns morgen“ – davon hier nur die drei kleinen Client-Härtungen `[2a-14]`, `[2b-15]`, `[2d-c6]`. **Nicht** bearbeitet: `[2d-c1]`, `[2b-12]`/`[2b-13]`/`[1b-14]`/`[1b-15]`, `[A-0x]`, `[2c-07]`, `[2c-08]`, `[3a-09]`.
- **Branch-Prüfung:** nur `m2dev-client-src` Branch `ki` geändert; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, lokal und `origin`). Server-Repos und `m2dev-client` nur gelesen.
- **Commits (je Punkt einer, Code und Doku getrennt):** `src@16484cc` (`[2a-14]`, 7 Dateien, +77), `src@ae6c15e` (`[2b-15]`, 2 Dateien, +139/−33), `src@2983b52` (`[2d-c6]`, 6 Dateien, +77/−185).

### `[2a-14]` Abschluss-Null in festen Textfeldern (`src@16484cc`)
- **Hilfe:** `PacketGuard::TerminateField` in `src/UserInterface/PacketLengthGuard.h` Z. 21–39 (Feld `char[N]` → letztes Byte `'\0'`; Überladung für Feldreihen `char[M][N]`). Gültige Pakete (Server schließt ab) bleiben unverändert, ein Feld ohne Null wird auf N − 1 Zeichen gekürzt. Wire-Format unverändert.
- **Durchsuchung:** alle `char`-Felder der `GC`-Strukturen in `Packet.h` (43 Zeilen) gegen alle Empfangsstellen (`PythonNetworkStream*.cpp`, `AccountConnector.cpp`, `GuildMark*.cpp`, `ServerStateChecker.cpp`) abgeglichen.
- **Angefasst – 19 Felder in 16 Handlern** (Zeile = `TerminateField`-Aufruf, Stand `src@16484cc`):

| Handler | Feld(er) | Weitergabe vorher | Stelle |
|---|---|---|---|
| `__RecvLoginSuccessPacket3` | `TPacketGCLoginSuccess3::guild_name[3][..]`, `akSimplePlayerInformation[].szName` | `std::string`, später Python | `PythonNetworkStreamPhaseLogin.cpp` Z. 76/78 |
| `__RecvLoginSuccessPacket4` | `TPacketGCLoginSuccess4::guild_name[4][..]`, `akSimplePlayerInformation[].szName` | wie oben | Z. 109/111 |
| `__RecvChangeName` | `TPacketGCChangeName::name` | `Py_BuildValue("s")` | `PythonNetworkStreamPhaseSelect.cpp` Z. 191 |
| `RecvMainCharacter` | `TPacketGCMainCharacter::szName`, `szBGMName` | `SetName`, Musikdatei | `PythonNetworkStreamPhaseLoading.cpp` Z. 117/118 |
| `RecvCharacterAdditionalInfo` | `TPacketGCCharacterAdditionalInfo::name` | `std::string`, `TraceError("%s")` | `PythonNetworkStreamPhaseGameActor.cpp` Z. 156 |
| `RecvCharacterAppendPacketNew` | `TPacketGCCharacterAdd2::name` (Server sendet den Header nicht, Handler registriert) | `std::string` | Z. 204 |
| `RecvItemGetPacket` | `TPacketGCItemGet::szFromName` | `Py_BuildValue("s")` | `PythonNetworkStreamPhaseGameItem.cpp` Z. 269 |
| `RecvItemOwnership` | `TPacketGCItemOwnership::szName` | `SetOwnership` | Z. 355 |
| `RecvSpecificEffect` | `TPacketGCSpecificEffect::effect_file` | `RegisterEffect` (Dateiname) | Z. 952 |
| `RecvQuestConfirmPacket` | `TPacketGCQuestConfirm::msg` | `Py_BuildValue("s")` | `PythonNetworkStreamPhaseGame.cpp` Z. 1799 |
| `RecvPartyAdd` | `TPacketGCPartyAdd::name` | `AppendPartyMember`, Python | Z. 2777 |
| `RecvShopSignPacket` | `TPacketGCShopSign::szSign` | `strlen`, Python | Z. 3861 |
| `RecvNPCList` | `TNPCPosition::name` | `RegisterAtlasMark` | Z. 4054 |
| `RecvTargetCreatePacket` | `TPacketGCTargetCreate::szTargetName` | `CreateTarget` | Z. 4220 |
| `RecvTargetCreatePacketNew` | `TPacketGCTargetCreateNew::szTargetName` | `CreateTarget` | Z. 4243 |
| `RecvLoverInfoPacket` | `TPacketGCLoverInfo::szName` | `Py_BuildValue("s")` | Z. 4316 |

- **Nicht angefasst (bereits sicher):** aus `[2a-13]` Flüstern, Shop-Reiter, Gilde List/Grade/GradeName/Comments, `LOGIN_FAILURE`; schon vorher abgeschlossen: `RecvGuildSub_Info` (`strncpy` + Null), `_Invite`, `_Name`, QuestInfo (Titel/Uhr/Zähler/Icon), Script (`str[size-1]`). Ohne Empfänger: `TPacketGCAutobanQuiz::szQuiz` (kein Handler). `GuildMarkDownloader`/`AccountConnector`/`ServerStateChecker`: keine weiteren Textfelder.
- **Hinweis:** In der Commit-Nachricht steht „16 Felder in 15 Handlern“ – richtig sind **19 Felder in 16 Handlern** (Tabelle oben); Commit war schon gepusht, daher nicht geändert.

### `[2b-15]` `CServerStateChecker` (`src@ae6c15e`)
- **Server-Aufbau (nur gelesen):** `srv-src:src/game/input_db.cpp` Z. 2295–2313 `CInputDB::RespondChannelStatus`: `[header:2][length:2][nSize:int32][TChannelStatus × nSize][bSuccess:1]`, `length = 9 + 3·nSize`; `TChannelStatus` = `int16 nPort` + `uint8 bStatus` (3 Byte, gepackt; `srv-src:src/common/tables.h` Z. 1052–1056 = Client `Packet.h` Z. 2623–2627).
- **Vorher:** Kopf wurde bei `header == RESPOND_CHANNELSTATUS` sofort verbraucht; kam der Rest getrennt an, schlug `Recv(nSize)` fehl und beim nächsten `Update` wurden `nSize`/Einträge als neuer Kopf gelesen (Kanalstatus nie angezeigt). `nSize` ungeprüft (Schleife über Paketende in Folgedaten, kein Speicherfehler). Fremdpaket mit `length` < 4 → `Update` hing dauerhaft.
- **Jetzt:** neue `src/UserInterface/ServerStateCheckerPacket.h` (ohne Windows-Abhängigkeit): fremde Pakete erst verwerfen, wenn sie vollständig da sind; Antwort erst lesen, wenn das ganze Paket im Puffer liegt, über `PacketGuard::RunFramed` (Lesegrenze aus `[2b-10]`, Rest-Byte `bSuccess` wird verworfen); **`0 ≤ nSize ≤ (length − 8) / sizeof(TChannelStatus)`** vor der ersten Meldung, sonst keine einzige Kanalmeldung. `CServerStateChecker::Update` (`ServerStateChecker.cpp` Z. 74–111): bei ungültiger Antwort bzw. kaputtem Rahmen eine `syserr`-Zeile und Verbindung trennen (`Initialize`), sonst wie bisher. `__RunFramedPacket` ist in `CNetworkStream` `protected` und `m_kStream` ein Member, daher direkt `PacketGuard::RunFramed`.
- Gültige Antworten: gleiche Meldungen wie vorher, Wire-Format unverändert.

### `[2d-c6]` Textur-Ladekette für Gildensymbole + toter Code (`src@2983b52`)
- **Weg der Datei:** `CInstanceBase` (Rasse 14200, `InstanceBase.cpp` Z. 815–822) → `GetGuildSymbolFileName` = `mark/<pfad>/<id>.jpg` (`GameType.cpp` Z. 87) → `CActorInstance::ChangeMaterial` → `CResourceManager::GetResourcePointer` (Name klein, `'/'` → `'\'`, `ResourceManager.cpp` `__GetFileCRC`) → `CGraphicImage::OnLoad` → `SetFileName` → `CGraphicImageTexture::CreateFromMemoryFile` (auch beim Neuaufbau über `CreateDeviceObjects`).
- **Änderung:** `src/EterLib/GuildSymbolImagePath.h` (neu): `IsGuildSymbolFile` (beginnt mit `mark/`, endet auf `.jpg`; `/` und `\`, Groß-/Kleinschreibung gleich) und `HasJpegStart` (FF D8 FF). `GrpImageTexture.cpp` Z. 179–190: für solche Dateien **nur** `CreateFromSTB` nach JPEG-Startmarker – **kein DDS-Lader, kein D3DX-Rückfall**; Fehlschlag → `TraceError`, Textur leer (Symbol wird nicht angezeigt). Gildenzeichen-Bilder `mark/<prefix>_<n>.tga` und `mark/<prefix>_index` fallen nicht darunter; alle anderen Texturen unverändert DDS → stb → D3DX.
- **Warum nur JPEG:** In `stbi__load_main` (`extern/include/stb_image.h` Z. 1212–1246) passen bei FF D8 die Kennungen von PNG/BMP/GIF/PSD/PIC/PNM/HDR nicht, der TGA-Test verlangt im 2. Byte 0/1 (Z. 5827 f.) – es läuft nur der JPEG-Decoder (im Test bestätigt, s. u.).
- **Entfernt nach Referenzprüfung** (grep in `src/`, CMake – `GLOB_RECURSE` ohne Einzelliste –, `m2dev-client:assets/root`, Python-Modultabellen; keine `.def`/eigenen `.vcxproj`): `src/EterLib/ImageDecoder.h/.cpp` (`CImageDecoder`, kein `#include`/Aufruf) und `CGuildMarkManager::LoadSymbol/SaveSymbol/UploadSymbol` (`MarkManager.cpp`/`.h`, kein Aufruf; `uiguild.py` ruft `net.UploadSymbol` = `CPythonNetworkStream::UploadSymbol`, bleibt). `DecodedImageData.h` bleibt (genutzt von `GrpImage`/`GrpImageTexture`/`ResourceManager`).

### Verifikation
- **Client-CI:** `51489209386` (Commit `ae6c15e`, `[2a-14]` + `[2b-15]`) **grün**; `51490333328` (Commit `2983b52`, alle drei) **grün**. Je 2 Warnungen wie vorher, beide fremd (`C4005 WIN32_LEAN_AND_MEAN` FreeType `ftsystem.c` Z. 29, `LNK4075`); **keine Warnung in eigenem Code**, 0 Fehler.
- **Host-Testgerüste** (nur Arbeitsumgebung `/tmp/n2/`, nicht im Repo; gcc 13 und clang, `-fsanitize=address,undefined`):
  - `[2a-14]` (`/tmp/n2/a14`): echte `Packet.h` (Shim aus `/tmp/cl2b10`) + echte `PacketLengthGuard.h`; jede der 16 Strukturen komplett mit `'A'` gefüllt. **Nachher:** 31 Prüfungen ok (jede Länge = Feldgröße − 1, gültiger und maximal langer Name unverändert). **Vorher:** `strlen` lief über die Felder (z. B. `guild_name` 21/34/47/60, `effect_file` 128, `msg` 73) bis zum **heap-buffer-overflow** (ASan).
  - `[2b-15]` (`/tmp/n2/b15`): echte `ServerStateCheckerPacket.h`, `PacketReadLimit.h`, `RingBuffer.h`, Strom-Attrappe mit `CNetworkStream`-Semantik. 21 Fälle, beide Compiler **0 Fehler, 0 Sanitizer-Meldungen**: gültig n = 0/3/40, byteweise / 6-Byte- / 7-Byte-Teile, Fremdpaket davor (byteweise und 76 Byte), ohne `bSuccess`, `length` + 20, Folgepaket bleibt unberührt → DONE mit richtigen Meldungen; `nSize` 100/4 (Platz für 3), −1, `INT_MAX`, `INT_MIN`, `length` 6 und 4 → BAD_PACKET ohne Meldung; `length` 2 bzw. Fremdpaket `length` 0 → BAD_FRAME; abgeschnittenes Paket → nichts verbraucht. **Alte Logik** im selben Gerüst: bei geteilter Ankunft (4 Fälle) **nie fertig, 0 Meldungen**; `nSize` 100 → 3 Meldungen aus dem Paket plus Lesen in Folgedaten.
  - `[2d-c6]` (`/tmp/n2/c6`): echte `GuildSymbolImagePath.h`: 15 Pfadfälle (`mark\10\001.jpg`, `MARK/10/12345.JPG` → ja; `mark\10_0.tga`, `mark\10_index`, `upload\…jpg`, `d:\ymir work\…\guild_symbol.dds`, `xmark/…`, `….jpeg` → nein) + 6 Startmarker-Fälle ok. stb (`extern/include/stb_image.h`) voll gegen `STBI_ONLY_JPEG`: 4 Saat-JPEGs 64×128 (Grau/Farbe/progressiv) + 19.996 Mutationen mit FF D8 FF → **20.000/20.000 Ergebnisse gleich** (2.423 dekodiert), 0 Sanitizer-Meldungen.
- Nicht möglich: Laufzeittest im echten Client (Windows, `[A-01]`).

### Offene Punkte / Befunde (nicht bearbeitet)
- **Weiterer toter Code** (Dead-Code-Schritt): `CGuildMarkManager::GetGuildSymbol`, `TGuildSymbol`, `m_mapSymbol` (nach dem Entfernen nie befüllt, keine Aufrufer), `#include "crc32.h"` in `MarkManager.cpp` jetzt ohne Nutzer; `CGraphicImage::OnLoadFromDecodedData` / `CGraphicImageTexture::CreateFromDecodedData` (keine Aufrufer).
- **`CServerStateChecker`:** `TChannelStatus::nPort` ist `int16_t` (Client und Server) und wird mit `UINT uPort` verglichen – Ports ≥ 32768 bekommen nie einen Status. Nur Befund (Wire-Format), unverändert.
- Beim Client-Bau prüfen: Kanalstatus in der Serverauswahl, Gildensymbole auf Gildenflaggen (Rasse 14200), Gruppen-/Händler-/Partner-Namen.

## Audit-Punkt 8 (Teil 1) — Aufräumen `[2b-12]`, `[2b-13]`, toter Code

Stand 24.12.2026, Nachtlauf. Commits: `cl@8bda1e5` (Python), `src@474f78e` (`[2b-12]` C++), `src@c3ec8c3` (`[2b-13]`), `src@06a164a` (toter Code). CI `51492645765` (Commit `06a164a`) **grün**. Nicht in diesem Lauf: `[1b-14]`, `[1b-15]`, `[A-0x]`, `[2c-07]`, `[2c-08]`, `[3a-09]`, `[2d-c1]`.

### `[2b-12]` Tote UI zu nicht vorhandenen Server-Funktionen (`cl@8bda1e5`, `src@474f78e`)
- **Server-Abgleich (nur gelesen, `srv-src@33a698f`):** `src/game/cmd.cpp` hat keinen `cmd_info`-Eintrag für `ignore`, `reportviolentwhisper` oder `pointreset`; `ACMD(do_point_reset)` ist in Z. 62 nur deklariert (keine Definition, kein Tabelleneintrag). `share/conf/CMD` und das ganze Server-Repo `m2dev-server` enthalten keinen dieser Befehle bzw. kein `pointreset`/`StartPointReset` (auch keine Quest).
- **Flüster-Knöpfe:** `ignorebutton`/`reportviolentwhisperbutton` wurden in `uiwhisper.py` nur gebunden und in `OpenWithTarget`/`OpenWithoutTarget`/`SetGameMasterLook` immer versteckt. Entfernt: beide Einträge im Layout `assets/uiscript/uiscript/whisperdialog.py` **und** alle Bindungen/`Hide`-Aufrufe sowie `IgnoreTarget`/`ReportViolentWhisper` in `uiwhisper.py` (Layout und `GetChild`-Liste gemeinsam, daher keine fehlenden Kinder). Grep: kein weiteres Layout/Skript (`assets/**/*.py`, `locale/*/ui`) nennt die Namen. Die Sprachtexte `WHISPER_BAN`/`WHISPER_REPORT` in `locale/*/locale_interface.txt` bleiben (ungenutzte Schlüssel, harmlos).
- **`uipointreset.py`:** einziger Auslöser war `CPythonNetworkStream::SendPointResetPacket` → `game.StartPointReset` → `interface.OpenPointResetDialog`; `SendPointResetPacket` hatte keinen Aufrufer (weder C++ noch Python-Modultabelle). Entfernt: Datei `assets/root/uipointreset.py`, `import uiPointReset` in `introloading.py` und `interfacemodule.py`, `dlgPointReset` (Anlegen/`Destroy`/`del`), `Open/ClosePointResetDialog`, `game.StartPointReset`, C++ `SendPointResetPacket` (`PythonNetworkStream.h`, `PythonNetworkStreamPhaseGame.cpp`). Das mitgenutzte Layout `uiscript/questiondialog2.py` bleibt (auch von `uirefine.py`, `uicommon.py` geladen).
- **`SameLogin_*`:** `networkmodule.MainStream.SameLogin_SetLoginPhase`, `introselect.SameLoginDisconnect` ohne Aufrufer (auch kein `PyCallClassMemberFunc`-Name in `src/`) – entfernt; dazu `intrologin.SameLogin_OpenUI`, deren einziger Aufrufer `SameLogin_SetLoginPhase` war. Text `LOGIN_FAILURE_SAMELOGIN` bleibt in den Sprachdateien.
- **Entwickler-Konsole `consolemodule.py`:** `ReloadDevel` nutzt `importlib.reload` (Z. 66–72; `importlib` ist im Client eingefroren, `src/PythonModules/M_importlib.c`; der Pack-Importer `system.custom_import_hook` hat `find_spec`/`exec_module`, damit funktioniert `reload`). `SetCharacterEmoticon` gab ein undefiniertes `isVisible` aus → nur noch die Emoticon-Nummer (Z. 94). `SetHitEffect` nutzte `EffectFileName` statt `effectFileName` (Z. 269).
- **Prüfung:** `py_compile` aller 9 geänderten Dateien ok; pyflakes vorher/nachher (zeilennummernbereinigt): verschwunden sind genau 4 × `undefined name` (`reload` ×2, `isVisible`, `EffectFileName`), `effectFileName assigned but never used` und `'uiPointReset' imported but unused`; **keine neue Meldung**. Zeilenenden (LF) und Kodierung unverändert. Grep nach `ignorebutton`, `reportviolent`, `IgnoreTarget`, `PointReset`, `SameLogin` in `assets/` und `src/`: keine Treffer mehr.

### `[2b-13]` Auth-Verbindung nach `LOGIN_FAILURE` schließen (`src@c3ec8c3`)
- `CAccountConnector::__AuthState_RecvAuthFailure` (`src/UserInterface/AccountConnector.cpp` Z. 189–192) ruft nach dem Lesen und Abschließen von `szStatus` sofort `Disconnect()` (Socket zu, Puffer leer, Zustand `OFFLINE`), **dann** wie bisher `OnLoginFailure(status)`. Reihenfolge bewusst vor dem Python-Aufruf: ein dort neu gestarteter Connect würde sonst sofort wieder getrennt.
- **Ablauf geprüft:** `CNetworkStream::Disconnect` → `Clear` ruft keinen Python-Rückruf (kein `OnRemoteDisconnect`/`OnExit`). Der Aufruf läuft innerhalb von `PacketGuard::RunHandler`; dort ist Leeren des Puffers im Handler vorgesehen (`bLimitLost`, wie schon bei `__AuthState_RecvAuthSuccess`, das ebenfalls im Handler trennt). Danach findet `__AuthState_Process` keine weiteren Daten (`Peek` schlägt fehl) und kehrt mit `true` zurück. `intrologin.OnLoginFailure` zeigt die Meldung (`PopupNotifyMessage`) und spielt den Ton – unabhängig von der Verbindung. Neuer Versuch: `__OnClickLoginButton` → `Connect` → `networkModule.MainStream.Connect` → `net.ConnectToAccountServer` → `CAccountConnector::Connect` → `CNetworkStream::Connect` (beginnt mit `Clear()`, neuer Socket) – unverändert wie vorher. `net.Disconnect` in `__DisconnectAndInputPassword` betrifft nur `CPythonNetworkStream`, nicht die Auth-Verbindung (`PythonNetworkStreamModule.cpp` `netDisconnect`).
- Nicht betroffen: Anmeldung ohne Auth-Server (`KEEP_ACCOUNT_CONNETION_ENABLE` aus, `net.ConnectTCP`) – eigene Login-Phase in `CPythonNetworkStream`.

### Toter Code (`src@06a164a`)
- **Referenzprüfung:** grep in `src/` (inkl. Header, `PyMethodDef`-Tabellen), CMake (`EterLib`/`UserInterface` per `GLOB_RECURSE`, keine Einzellisten), `m2dev-client/assets`: keine Aufrufer.
- Entfernt: `CGuildMarkManager::GetGuildSymbol`, `TGuildSymbol`, `m_mapSymbol` (`MarkManager.h`/`.cpp`; nie befüllt). In `MarkManager.cpp` der Zweig `#if _MSC_VER < 1200 / #include "crc32.h" / #else … #endif` – bei MSVC ≥ 1200 (VS 2022/2026) war immer nur der `#else`-Teil aktiv; die vier `#define`s (`sys_err`, `sys_log`, `thecore_memcpy`, `itertype`) stehen jetzt ohne Bedingung, die Datei nutzt keine CRC-Funktion. `CGraphicImage::OnLoadFromDecodedData` (`GrpImage.h`/`.cpp`), `CGraphicImageTexture::CreateFromDecodedData` (`GrpImageTexture.h`/`.cpp`) und damit `src/EterLib/DecodedImageData.h` (`TDecodedImageData` hatte keine anderen Nutzer; `#include` auch aus `ResourceManager.cpp` entfernt, dort ungenutzt). Die SSE-Includes in `GrpImageTexture.cpp` bleiben (`CreateFromSTB` nutzt sie).

### Verifikation
- **Client-CI `51492645765`** (Commit `06a164a`, alle C++-Änderungen) **grün**; Warnungen wie vorher nur die 2 fremden (`C4005 WIN32_LEAN_AND_MEAN` FreeType `ftsystem.c` Z. 29, `LNK4075`), **keine in eigenem Code**, 0 Fehler.
- `main` unverändert: `m2dev-client-src` `1fa22c8`, `m2dev-client` `565a4a0`; Server-Repos nur gelesen.
- Nicht möglich: Laufzeittest (Windows). **Beim ersten Start prüfen (`[A-01]`):** Pack-Archive `root` und `uiscript` neu bauen (Python-Änderungen); Flüsterfenster öffnen (mit Ziel, ohne Ziel/Namenseingabe, an GM) – keine `BindObject`-Fehler, Knöpfe Senden/Minimieren/Schließen/OK an gewohnter Stelle; Spiel betreten/verlassen (Interface ohne `dlgPointReset`); Login mit falschem Passwort → Meldung erscheint, Passwortfeld fokussiert, zweiter Versuch mit richtigem Passwort klappt; serverseitig verschwindet die Auth-Verbindung sofort (nicht erst nach 60 s); Gildenflaggen/-zeichen werden weiter angezeigt (Textur-Ladekette unverändert). Konsole (nur Debug-Build): `ReloadDevel` ohne `NameError`.

## Audit `[A-02]`–`[A-04]` — Versionierung, CI/Packen, STRUKTUR

### `[A-02]` Versionierung (`src@3764138`)
- `src/UserInterface/CMakeLists.txt` + neu `BuildInfo.h.in`: Build-Nummer (`-DM2_CLIENT_BUILD`, sonst `GITHUB_RUN_NUMBER`, sonst 0) und Kurz-Commit (`git rev-parse`, sonst `local`) werden bei der CMake-Konfiguration festgehalten. `Version.h` nutzt sie für `FILEVERSION` (4. Feld = Build mod 65536) und `FileVersion` (`1.0.28249.<Build> (<Commit>)`).
- `CG::CLIENT_VERSION` (`PythonNetworkStreamPhaseGame.cpp`): Text `1215955205-<Build>-<Commit>`; Paketstruktur unverändert (`char timestamp[33]`, `static_assert`).
- **Abweichung vom Vorschlag `ki-<Lauf>-<sha>`:** Der Server vergleicht `atoi(Text)` mit `1215955205` (`g_bCheckClientVersion = true`; `input_login.cpp` Z. 574 ff., `input_main.cpp` Z. 3247 ff., `config.cpp` `CheckClientVersion`) und trennt bei Abweichung. Ein Text ohne die führende Zahl hätte jeden Client ausgesperrt. `atoi` liest nur die führenden Ziffern.
- Lokal gilt der Stand der letzten CMake-Konfiguration (nach neuen Commits `cmake ..` erneut ausführen).
- Keine Mindestversion im Server (Entscheidung Projektinhaber).

### `[A-03]` CI und Packen (`src@17fdc7b`, `cl@2119ade`)
- **Fund:** Die CI hat bisher **kein Artefakt** hochgeladen (`cp build/bin/* _output` kopierte nicht die Dateien aus `build/bin/<Konfiguration>/`; Lauf `51492645765`: „No artifacts will be uploaded“, 0 Artefakte). Jetzt wird der Konfigurationsordner kopiert; fehlt das Client-Programm oder das Artefakt, schlägt der Lauf fehl.
- Artefakt enthält zusätzlich `VERSION.txt` und `SHA256SUMS.txt`.
- `cl:assets/pack.py`: Rückgabecode 1 bei fehlendem Ordner, PackMaker-Fehler, fehlender `PackMaker.exe` oder Aufruf ohne Argument; `--all` wertet jetzt alle Ergebnisse aus (vorher wurden Ausnahmen im Thread-Pool verschluckt) und nennt die fehlgeschlagenen Ordner.
- Nicht umgesetzt: Push-Läufe, Releases, pyflakes-/ASan-Job (Optionen im TODO).

### `[A-04]` STRUKTUR
- `utf8.h` als eigener Projekt-Header, DirectShow aus der Modultabelle, C-Standard (C23), CI-Auslöser, Version, `.py`-Anzahl (169 unter `assets/`).

### Verifikation
- Client-CI `51494583719` (`17fdc7b`) grün, nur die 2 fremden Warnungen (`C4005` FreeType, `LNK4075`). Log: `Client-Version: 1.0.28249.34 (17fdc7b)`, `CLIENT_VERSION=1215955205-34-17fdc7b`, `FileVersion` der EXE `1.0.28249.34 (17fdc7b)`; `output_win` hochgeladen (48.422.368 Bytes), `SHA256SUMS.txt` mit 7 Dateien im Log. Der Download des Artefakts ist in der Arbeitsumgebung gesperrt (Proxy) – Inhalt nicht lokal nachgeprüft.
- `pack.py` in einer Kopie unter Linux mit Ersatz-`PackMaker.exe`: Erfolg (einzeln, `--all`) 0; fehlender Ordner, PackMaker-Fehler, `--all` mit Fehler, ohne Argument, ohne PackMaker 1. Nicht unter Windows ausgeführt.
- `main` unverändert (`1fa22c8` / `565a4a0`), Server-Repos nur gelesen. Laufzeittest (Windows) offen (`[A-01]`): beim Login im Server-Log `VERSION: … 1215955205-<Build>-<Commit>` prüfen, keine Trennung nach 10 s.


## Einzelauftrag — Gildensymbol PNG/TGA mit Transparenz

- **Zeit / Modell:** 24.12.2026, ca. 10:00–11:30 (Europe/Berlin) · Claude Opus 5.5 (Unteragent)
- **Auftrag (Projektinhaber, 24.12.2026):** „Warum gildenlogo nurnoch jpg? Um transparente Logos zu nutzen bzw freistehende benötigt es png, bmp oder tga“ → Vorschlag angenommen („Ja umsetzen“): Gildensymbol (64 × 128, Gildenfahne Rasse 14200, roh über `CG::GUILD_SYMBOL_UPLOAD`) zusätzlich als **PNG und TGA mit Alphakanal**; **BMP nicht** (kein verlässlicher Alphakanal; BMP/GIF bitte als PNG speichern). Gildenzeichen (16 × 12) unverändert.
- **Branch-Prüfung:** nur `ki` in `m2dev-client-src` (Code), `m2dev-client` (Python + Doku-Spiegel) geändert, Server-Gegenstück in `m2dev-server-src`/`m2dev-server` (`ki`); `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`, lokal und `origin`).
- **Commits:** `src@e2fdba4` (Code, 12 Dateien, +607/−138; der größte Teil ist die eingerückte JPEG-Prüfung), `cl@5e1b73b` (Python, 1 Datei), Server `srv-src@504b151`; Doku je Repo separat.

### Warum bisher nur JPEG
`[2d-c2]` (Audit-Punkt 5) hatte nur das zugelassen, was der Dialog anbot (`upload/*.jpg`) – PNG/TGA wurden nicht geprüft und deshalb abgelehnt. Jetzt prüft dieselbe gemeinsame Datei auch PNG und TGA.

### Prüfregeln (`src/UserInterface/GuildSymbolCheck.h`, byteweise gleich mit `srv-src:src/game/GuildSymbolCheck.h`)
Format nach den ersten Bytes (`Check` Z. 551), für alle **64 × 128**, **≤ 64 KB**, nur Containerstruktur, keine Dekodierung:
- **JPEG** (`CheckJpeg` Z. 166): unverändert (SOF0/1/2, 8 Bit, 1/3 Komponenten, EOI am Ende).
- **PNG** (`CheckPng` Z. 286): Signatur; jeder Chunk mit Länge innerhalb der Daten, Buchstaben-Typ und **richtiger CRC-32**; IHDR zuerst (13 Byte); Tiefe/Farbtyp laut Spezifikation (Grau 1/2/4/8/16, RGB 8/16, Palette 1/2/4/8, Grau+Alpha 8/16, RGBA 8/16 – **16 Bit und Interlace zugelassen**, stb 2.34 lädt beides; im Test dekodiert); PLTE/tRNS-Regeln wie stb und Spezifikation; IDAT zusammenhängend, erster mit gültigem zlib-Kopf; IEND leer, **nichts danach**. Abgelehnt: **APNG** (`acTL`/`fcTL`/`fdAT`), `CgBI`, unbekannte kritische Chunks; unbekannte Hilfs-Chunks werden wie in stb übersprungen.
- **TGA** (`CheckTga` Z. 452): keine Farbtabelle, **Typ 2 oder 10**, **24/32 Bit**, Alpha-Bits 0 (32 Bit: 0 oder 8), kein Interleave; Typ 2 exakte Pixelgröße, Typ 10 RLE-Pakete einzeln geprüft (**genau 8192 Pixel**, kein Paket über das Ende); danach nichts oder TGA-2.0-Fuß. Typ 1/3/9/11 und 8/15/16 Bit abgelehnt.
- `SInfo.format`/`alpha`, `FormatText`; neue Ergebnisse „bad chunk CRC“, „data after the image end“.

### Client-Stellen
- **Dialog** `cl:assets/root/uiuploadmark.py` Z. 379–383 (`SymbolSelectDialog.__RefreshFileList`): listet `upload/*.jpg`, `*.png`, `*.tga`.
- **Hochladen** `GuildMarkUploader.cpp` Z. 86 ff. (`__LoadSymbol`): `stbi_load` (Abmessungsprüfung, Fehlertexte wie bisher) bleibt, danach Rohdatei + `GuildSymbolCheck::Check` (Z. 136–145, `TraceError` mit Grund und Format). Wire-Format unverändert (rohe Dateibytes).
- **Empfangen** `GuildMarkDownloader.cpp` Z. 488–495 und **vor dem Laden** `InstanceBase.cpp` Z. 819–825: `GuildSymbol_CheckData`/`GuildSymbol_CheckFile` (`GuildSymbolFile.cpp` Z. 49–82): Strukturprüfung, dann **`stbi_info2_from_memory`** (liest nur den Kopf) – stb muss **denselben Decoder-Typ** (JPEG/PNG/TGA) und 64 × 128 melden.
- **Zwischenspeicher-Name bleibt** `mark/<pfad>/<id>.jpg` (`GameType.cpp` Z. 87) für alle Formate: nur ein Name, das Format wird am Inhalt erkannt; alte `.jpg`-Dateien bleiben gültig, beim Wechsel des Formats wird dieselbe Datei überschrieben.
- **Textur-Ladekette** `[2d-c6]` erweitert: `GrpImageTexture.cpp` Z. 182–195: für `mark/…/*.jpg` nur stb, wenn die Daten mit JPEG-, PNG- oder TGA-2/10-Kennung beginnen (`GuildSymbolImagePath::HasSymbolStart`, `GuildSymbolImagePath.h` Z. 68–96); **kein DDS-Lader, kein D3DX-Rückfall**. stb wählt dabei nachweislich den passenden Decoder (Ladereihenfolge `stbi__load_main` PNG→BMP→GIF→PSD→JPEG→PNM→HDR→TGA; mit Byte 1 = 0 passt außer TGA keine Kennung).
- **Textur mit Alphakanal:** `CreateFromSTB(…, bAlphaFormat)` (`GrpImageTexture.cpp` Z. 113–123): für Symbole immer `D3DFMT_A8R8G8B8` (bisher nur bei 4 stb-Kanälen; Grau+Alpha-PNG hätte sonst `X8R8G8B8` ohne Alpha bekommen). Andere Texturen unverändert.

### Transparenz auf der Gildenfahne
- **Modell:** `cl:assets/guild/ymir work/guild/object/guild_symbol.msm` → `guild_symbol/guild_symbol.gr2`, Hautwechsel `guild_symbol01.dds` (`SourceSkin`/`TargetSkin`); `ChangeMaterial` (`GameLib/ActorInstanceData.cpp` Z. 271–293) ersetzt diese Textur über `SetMaterialImagePointer` durch das Symbol. Beide Original-DDS sind **DXT1 ohne transparente Texel** (`guild_symbol01.dds` 128 × 256, `guild_symbol.dds` 256 × 256; Blockanalyse).
- **Materialtyp nicht bestimmbar:** Die `.gr2` ist Oodle1-komprimiert (Sektionen Typ 2/4); ein Entpacker (`granny2.dll`/Fremdwerkzeug) ist hier nicht ausführbar – ob das Material eine Deckkraft-Karte hat (`TYPE_BLEND_PNT`), ließ sich nicht prüfen.
- **Darstellung ohne Änderung:** `CActorInstance::OnRender` → `BeginDiffuseRender` (`ActorInstanceRender.cpp`) zeichnet Diffuse-Material **ohne Alphatest und ohne Blending** (Standard `D3DRS_ALPHATESTENABLE` FALSE, `StateManager.cpp` Z. 254) → transparente Bereiche wären als Rechteck in der RGB-Farbe der transparenten Pixel (oft Schwarz) sichtbar gewesen. Nur ein Blend-Material (`BeginOpacityRender`, Alphatest > 0) hätte ausgeschnitten.
- **Umgesetzt (lokal, unabhängig vom Materialtyp):** `CActorInstance::SetDiffuseAlphaTest` (`ActorInstance.h` Z. 251–253, `ActorInstanceRender.cpp` Z. 137–176, Rücksetzen in `__InitializeStateData`, `ActorInstance.cpp` Z. 878): im Diffuse-Durchgang `ALPHATESTENABLE` TRUE, `ALPHAREF` 0x80, `ALPHAFUNC` GREATEREQUAL (über `Save/RestoreRenderState`, Stapel); nur gesetzt für die Gildenfahne nach erfolgreichem `ChangeMaterial` (`InstanceBase.cpp` Z. 819–825). Kein Blending → keine Tiefensortierung nötig.
- **Was der Projektinhaber sieht:** Pixel mit Alpha **< 128 unsichtbar** (Fahne „freistehend“ ausgeschnitten), Alpha **≥ 128 voll deckend** – **harte Kante, kein weicher Übergang** (halbtransparente Kantenpixel werden ganz oder gar nicht gezeichnet). Durch bilineare Filterung kann an der Kante ein dünner Saum in der Farbe der transparenten Pixel entstehen → Empfehlung: Logo mit klarer Kante speichern und transparente Pixel in der Randfarbe statt Schwarz (z. B. GIMP „Farbwerte transparenter Pixel speichern“ aus/Hintergrundfarbe angleichen). JPEG-Symbole und alle anderen Modelle unverändert. Der **Schatten** der Fahne bleibt rechteckig (Schattendurchgang ohne Textur). Falls das Material eine Deckkraft-Karte hat, gilt stattdessen der vorhandene Opacity-Durchgang (Alphatest > 0).

### Verifikation
- **Client-CI `51555695138`** (Commit `e2fdba4`) **grün**; nur die 2 Fremdwarnungen (`C4005 WIN32_LEAN_AND_MEAN` FreeType, `LNK4075`), 0 Fehler, keine Warnung in geänderten Dateien.
- **Host-Testgerüst** `/tmp/sym2/` (nicht im Repo; Kopie von `/tmp/cl5`, Bilder aus `/tmp/sym2/mkimg.py`; clang 18 und GCC 13, `-fsanitize=address,undefined -fno-sanitize-recover=all`; echte `GuildSymbolFile.cpp`, `GuildSymbolCheck.h`, `GuildSymbolImagePath.h`, stb 2.34, nur `StdAfx.h` ersetzt): **233/233 OK** mit beiden Compilern.
  - 31 gültige Beispiele angenommen, behalten, von stb als 64 × 128 dekodiert: PNG RGBA, **Palette+tRNS**, Grau+Alpha, RGB, RGB+tRNS, Grau, Grau 1 Bit, Adam7, RGBA 16 Bit, Hilfs-Chunks, geteiltes IDAT; TGA 32 Bit (oben/unten, gespiegelt, ID-Feld, Fuß, Erweiterungsbereich, PIL), **TGA 32 Bit RLE**, 24 Bit (+RLE, +Fuß); 4 JPEG; dazu von `stbi_write_*` 1.19 erzeugt (TGA RLE/unkomprimiert, PNG RGBA/Grau+Alpha, JPEG). Bei allen mit Alpha: transparente und deckende Pixel vorhanden; ohne Alpha: alles deckend.
  - 86 ungültige abgelehnt **und gelöscht**, u. a. 65 × 128/64 × 64, **APNG** (`acTL`, `fcTL`), **Chunklänge über das Ende**/≥ 2³¹, **falsche CRC** (IHDR, IEND), **Daten nach IEND**, ohne IEND/IDAT, abgeschnitten, IDAT unterbrochen, unbekannter kritischer Chunk, `CgBI`, tRNS bei RGBA/vor PLTE/zu lang, Palette ohne PLTE, PLTE bei Grau, unzulässige Tiefen, zlib-Kopf/Wörterbuch, **TGA Typ 1/3/9/11**, **8/15/16 Bit**, falsche Größe, **RLE-Überlauf** (Lauf- und Rohpaket), **RLE zu kurz**, abgeschnitten, Daten ohne Fuß, falsche Fuß-Versätze, Alpha-Bits, Interleave, > 64 KB, BMP, GIF, WebP; alte JPEG-Fälle wie bisher (die alten Proben `bad_png.png`/`bad_tga.tga` sind echte 64 × 128-Bilder und werden jetzt angenommen).
  - Startkennungen (`HasSymbolStart`): DDS, BMP, TGA 3, TGA mit Farbtabelle, < 18 Byte → nein; Meldungsgrenze 20/min unverändert.
  - **Mutations-Fuzzing** (Saaten: 8 PNG, 6 TGA; bei PNG wurden die CRCs in 3/4 der Fälle neu berechnet, damit die Chunk-Logik erreicht wird): clang **300.000 PNG** → 18.311 bestehen, 4.196 von stb dekodiert, 14.115 von `stbi_load` sauber abgelehnt (kaputte Deflate-/Filterdaten); **300.000 TGA** → 35.419 bestehen, **alle** 35.419 dekodiert; GCC je 100.000 (6.128 / 11.914 bestehen); JPEG 100.000 (clang) als Gegenprobe. **Bei keinem angenommenen Bild meldete stb eine andere Größe oder einen anderen Typ, keine ASan-/UBSan-Meldung.**
  - Bekannte Grenze: ein strukturell gültiges PNG mit „Deflate-Bombe“ (64.279 Byte → 63 MB) wird angenommen; stb packt beim Laden alles aus (≈ 64 MB kurzzeitig, 138 ms unter ASan) und liefert ein leeres/transparentes Bild – kein Absturz, Eintrag `[2d-c7]` im TODO.
- **Server** (Einzelheiten Server-DONE): `t2d16.py` 51/51, `tload.py` 11/11, Regression grün (Release und ASan/UBSan), Server-CI `51555818692` grün.
- Nicht möglich: Sichttest im echten Client (Windows, `[A-01]`).

### Offene Punkte
- ⚑ **Projektinhaber – Test unter Windows:** Pack `root` neu bauen (`uiuploadmark.py`); im Dialog „Gildenfahne anmelden“ erscheinen `upload/*.png`/`*.tga`; je ein transparentes PNG (RGBA) und TGA (32 Bit, auch RLE) mit 64 × 128 hochladen; Fahne (Gildengebäude „Gildensymbol“, Rasse 14200) bei einem zweiten Client prüfen: transparente Bereiche durchsichtig, Kante hart, kein schwarzes Rechteck; JPEG-Symbol einer anderen Gilde weiter normal; `syserr.txt` ohne „guild symbol is not a decodable …“. Falls trotz Alpha ein Rechteck erscheint: Rückmeldung (dann greift ein anderer Render-Pfad).
- Neu `[2d-c7]` (NIEDRIG): Deflate-Ausgabe beim Laden von Symbol-PNGs nicht begrenzt (s. o.).

## Feature `[2a-21]` — Grundbonus-/Event-Symbol (Client-Teil)

- **Zeit / Modell:** 24.12.2026, ca. 15:40–17:30 (Europe/Berlin) · Claude Opus 5.5 (Unteragent)
- **Auftrag (Projektinhaber, 24.12.2026):** „2a-21 Die Items soll es nicht im Shop geben, diese Werte sollen standardmäßig 50% erhöht sein und in der Taskbsr oben links angezeigt werden. Dafür soll es 1 Icon geben und beim hover über dieses Icon soll in Listenform aufgeführt sein, was betroffen ist (Yang, EXP, Drop)“; „Addieren, Events sollen gesondert angezeigt werden“. Hauptteil, Formeln und Messungen: `srv:Documents/DONE.md` „Feature `[2a-21]`“.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`, lokal und `origin`).
- **Commits:** `cl@7c43d255` (Python + Sprachdateien, 19 Dateien, +492); Server `srv-src@239b2a8`, `srv@706dda4`. **`m2dev-client-src`: kein Code** (Anzeige über den vorhandenen Server-Befehl-Weg).

### Umsetzung
- **Daten:** Server-Befehl `BonusInfo <exp> <gold> <drop> <events>` über das Chat-Paket (`CHAT_TYPE_COMMAND`), gesendet bei Entergame, priv-Änderung und Änderung der Raten-Event-Flags. Kein neues Paket, keine Änderung an `PacketReadLimit`/Längentabelle; Text ≤ 300 Zeichen (Chat-Puffer 1.024, Kürzung seit `[2a-13]`).
- **`cl:assets/root/game.py`** Z. 1930 (Eintrag in `__ServerCommand_Build`), Z. 1941 `__BonusInfo`: Grundwerte als Zahl (sonst `TraceError`, nichts geändert), höchstens 16 Event-Einträge `rate:quelle:wert:restsekunden`, fehlerhafte/Wert 0 verworfen, Ende = `app.GetGlobalTimeStamp()` + Restsekunden.
- **`cl:assets/root/uiaffectshower.py`** Z. 78–224 `BonusInfoImage` (Tooltip wie `LovePointImage`), Z. 1077 `AffectShower.SetBonusInfo`, Z. 1200–1216 Anordnung **ganz links** (vor Liebes-/Pferd-/Affekt-Symbolen; `AffectShower` bei (10, 10)), Z. 1232 sekündliche Restzeit beim Überfahren, Sprachwechsel über `RefreshLocale`.
- **Symbole** (vorhandene Bilder, Maßstab 0,7 wie die übrigen Affekte): Grundbonus `d:/ymir work/ui/skill/common/affect/exp_bonus_p_on.sub` (goldene Flamme aus `SkillCommon.dds`, bisher nur PC-Bang-EXP), Events `…/affect/critical.sub` (rot-goldener Stern; sonst nur der nicht verkaufte Mall-Krit-Punkt). Kein neues Bild.
- **Tooltip:** Grundbonus „Server-Bonus (dauerhaft)“ + „Yang +50 %“, „EXP +50 %“, „Drop +50 %“. Event-Symbol nur bei laufendem Event: je Event „Quelle: Rate ±n %“ (Quellen Event (alle Reiche) / Reichsbonus / Gildenbonus / Persönlicher Bonus / Server-Event; Raten zusätzlich Yang-Menge, Yang-Explosion), bei bekanntem Ende „noch …“, darunter „Gesamt mit Server-Bonus“ (Summe wie auf dem Server; Event-Flag 0 → −100 %). Der Reichsbonus (`/priv_empire`) ist ein Event.
- **Texte:** 15 Schlüssel `BONUS_*` am Ende aller 17 `cl:assets/locale/locale/<xx>/locale_game.txt` (de deutsch, übrige englisch); fehlt ein Schlüssel (alte Sprachdatei), englischer Ersatztext im Code.

### Verifikation
- `py_compile` beider Dateien; `pyflakes`: keine neue Meldung (`uiaffectshower.py` 3 → 0, `game.py` 13 → 13, keine undefinierten Namen).
- Host-Testgerüst `/tmp/r21/harness_py.py` (nicht im Repo): echtes `uiaffectshower.py` und `__BonusInfo` aus `game.py` mit Ersatzmodulen für `ui`/`app`/`uiToolTip`/`chr`/`player`, echte `locale_game.txt` en und de: Symbole/Positionen (Grundbonus x = 0, Event x = 25), Tooltip-Zeilen, Restzeit nach 30 min, Summen (+100 % bei Grundbonus + Reichsbonus), Abschaltung (Flag 0), Ausblenden ohne Event bzw. ohne Grundbonus, fehlerhafte Einträge verworfen.
- Gegenprobe mit dem echten Server (`srv`-DONE): empfangene `BonusInfo`-Zeilen bei Login, `/priv_empire`, `/eventflag mob_*`.
- **Client-CI `51621079688`** (Stand `ki@2538491`, ohne Code-Änderung in `cl-src`) **grün**; nur die 2 Fremdwarnungen (`C4005 WIN32_LEAN_AND_MEAN` FreeType, `LNK4075`), 0 Fehler. Python-Dateien werden im CI nicht geprüft (Packs baut der Projektinhaber).
- Nicht möglich: Sichttest im echten Client (Windows, `[A-01]`).

### Offene Punkte
- ⚑ **Projektinhaber – Test unter Windows:** Packs `root` und `locale` neu bauen (`python pack.py --all`), Server mit `[2a-21]`; Prüfschritte (Flamme oben links, Tooltip, `/priv_empire 0 4 50 1` → Stern mit Restzeit, `/eventflag mob_exp 150`, Entfernen → Stern weg, Kartenwechsel, Sprachwechsel, `syserr.txt` ohne `BonusInfo`): `srv:Documents/DONE.md` „Feature `[2a-21]`“ → Offene Punkte.

## Feature `[F-08]` — Wochenend-Event im Event-Symbol (Client-Teil)

- **Zeit / Modell:** 25.12.2026, ca. 07:20–09:40 (Europe/Berlin) · Claude Opus 5.5 (Unteragent) · Hauptteil Server: `srv`-DONE „Feature `[F-08]` — Wochenend-Events (doppelter Drop)“.
- **Auftrag (Projektinhaber, 25.12.2026 07:14):** „F-08 1. Passt für Uhrzeit 2. 18-20 Doppeltee Drop nur von Feldbossen, 20-22 doppelter Drop nur von Dungeon Endbossen, 22-24 doppelter Drop von Metinsteinen auf Farmmaps 3. ja 4. ja“ – (3) = Ankündigung + vorhandenes Event-Symbol (Stern aus `[2a-21]`) mit Restzeit.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`, lokal und `origin`).
- **Commits:** `cl@997eb0ef` (Python + 17 Sprachdateien, 18 Dateien, +124/−2). **`m2dev-client-src`: kein Code.**

### Umsetzung
- **Daten:** Der Server hängt während einer Wochenend-Phase an `BonusInfo` den Eintrag `wkdrop:<ziel>:<prozent>:<restsekunden>` an (`ziel` `fieldboss`, `dungeonboss`, `metin`; `prozent` = zusätzliche Drop-Würfe, doppelter Drop = 100). Gesendet bei Login/Kartenwechsel und bei jedem Phasenwechsel. Kein neues Paket, `game.py` unverändert (`__BonusInfo` nimmt den Eintrag schon an).
- **`cl:assets/root/uiaffectshower.py`** Z. 125 `BONUS_WEEKEND_TARGET_DICT`, Z. 131 `_BonusWeekendLine`, Z. 192 (`__BuildEventToolTip`: Rate `wkdrop` → eigene Zeile). Zeile „Wochenend-Event: Doppelter Drop - Feldbosse“ / „… - Dungeon-Endbosse“ / „… - Metinsteine (Farm-Maps)“, bei anderem Mehrfachwert „Drop x3“; darunter wie bisher „noch 1h 23m“. Der Eintrag zählt **nicht** zur Summe „Gesamt mit Server-Bonus“ (kein EXP/Yang/Drop-Prozent). Unbekanntes Ziel → Rohtext.
- **Texte:** 6 Schlüssel `BONUS_WEEKEND_LINE` (`SAA`), `BONUS_WEEKEND_DOUBLE`, `BONUS_WEEKEND_MULTI` (`SA`), `BONUS_WEEKEND_FIELDBOSS`, `BONUS_WEEKEND_DUNGEONBOSS`, `BONUS_WEEKEND_METIN` am Ende aller 17 `locale_game.txt` (de deutsch, übrige englisch); fehlt ein Schlüssel, englischer Ersatztext im Code. Bindestrich statt Gedankenstrich (Schriftart).
- **Alter Client** (Stand `[2a-21]`): zeigt „fieldboss: wkdrop +100%“ mit Restzeit, keine Fehlermeldung; ganz alter Client (vor `[2a-21]`): wie bisher `Unknown Server Command BonusInfo` in `syserr.txt`.

### Verifikation
- `py_compile` und `pyflakes` `uiaffectshower.py`: 0 Meldungen (vorher 0).
- Host-Testgerüst `/tmp/f08/cl/harness.py` (nicht im Repo; echtes `uiaffectshower.py`, `__BonusInfo` aus `game.py`, Ersatzmodule aus `[2a-21]`, echte `locale_game.txt` de/en): `wkdrop:fieldboss:100:5000` → de „Laufende Events | Wochenend-Event: Doppelter Drop - Feldbosse | noch 1h 23m“, en „Active events | Weekend event: Double drop - field bosses | remaining: 1h 23m“; `dungeonboss`/`metin` entsprechend; Wert 200 → „Drop x3“; zusammen mit Reichsbonus: Summe nur EXP +100 %; `-` → kein Stern. Gleiche Eingaben mit dem alten `uiaffectshower.py` (HEAD vor dem Commit): Rohzeilen, keine Ausnahme.
- Gegenprobe mit dem echten Server (`srv`-DONE): empfangene `BonusInfo`-Zeilen bei Phasenbeginn/-ende (`wkdrop:fieldboss:100:60` …, danach `-`).
- **Client-CI `51747730658`** (Stand `ki@e5c28ec`, ohne Code-Änderung in `cl-src`) **grün**; nur die 2 Fremdwarnungen (`C4005 WIN32_LEAN_AND_MEAN` FreeType, `LNK4075`), 0 Fehler. Python-Dateien werden im CI nicht geprüft.
- Nicht möglich: Sichttest im echten Client (Windows, `[A-01]`).

### Offene Punkte
- ⚑ **Projektinhaber – Test unter Windows:** Packs `root` und `locale` neu bauen (`python pack.py --all`), Server mit `[F-08]` (neue `game`-Programme, `game.txt`, `CMD`, `locale_string.txt`). Als GM `/weekend start fieldboss 10` → Notice „Weekend event: Double drop from field bosses until hh:mm!“, Stern oben links, Tooltip „Wochenend-Event: Doppelter Drop - Feldbosse / noch 9m“; `/weekend start dungeonboss 10`, `/weekend start metin 10` → Zeile wechselt; `/weekend stop` → Notice „… ended …“, Stern verschwindet (wenn kein anderes Event läuft); `/weekend auto` → Zeitplan. Am Freitag 18:00 ohne GM-Eingriff prüfen.

## `cl:[F-07b]` — EXP über 2³¹ und Maximalstufe 120 (Client-Teil: geprüft, keine Änderung)

- **Zeit / Modell:** 25.12.2026, ca. 10:30–12:30 (Europe/Berlin) · Claude Opus 5.5 (Unteragent) · Hauptteil Server: `srv`-DONE „`[F-07b]` — EXP über 2³¹ und Maximalstufe 120“.
- **Auftrag (Projektinhaber, 25.12.2026 10:29):** „F-09 das maximal Level soll 120 sein“ – Voraussetzung `[F-07b]`: EXP-Tabelle ab Stufe 100 > 2.147.483.647, Punkte gehen als `int32_t` an den Client.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`, lokal und `origin`).
- **Commits:** nur Doku. **`m2dev-client-src` und `m2dev-client`: kein Code.**

### Befund Client (gelesen)
- Pakete (`src/UserInterface/Packet.h`): `TPacketGCPoints` = `int32_t points[POINT_MAX_NUM]` (1.024 Byte), `TPacketGCPointChange` = `amount`/`value` `int32_t` (17 Byte) – gleich wie der Server, **unverändert**.
- Speicher: `CPythonPlayer::SetStatus(DWORD, long)` → `m_playerStatus.m_alPoint[]` (`long`, unter Windows 32 Bit); `GetStatus` → `int`; `playerGetStatus` → `Py_BuildValue("i", …)`, `playerGetEXP` → `Py_BuildValue("l", DWORD)` (`src/UserInterface/PythonPlayerModule.cpp` Z. 505–529). EXP ab 2.147.483.648 kommt damit als negative Python-Zahl an.
- Python liest EXP/NEXT_EXP **schon vorzeichenlos**: `unsigned32(n) = n & 0xFFFFFFFF` in `cl:assets/root/uitaskbar.py` Z. 43/664–665 (EXP-Leiste, Tooltip-Prozent), `uicharacter.py` Z. 33/499–500 (EXP, Rest-EXP), `uiguild.py` Z. 44/1706 (Gilden-EXP-Spende). Sonst nutzt kein Client-Code EXP-Werte (grep `POINT_EXP`/`NEXT_EXP`/`GetEXP` in C++ und Python).
- Stufe: `byLevel`/Textanzeige `BYTE`/`int` – 120 problemlos; keine Stufengrenze 99 im Client (grep).
- **Ergebnis:** Da der Server EXP als uint32 führt (Tabellenmaximum 2.500.000.000 < 2³²) und das Bitmuster überträgt, zeigen alte und neue Clients EXP und Leiste für Stufe 100–120 richtig. **Kein Protokollwechsel, kein Client-Update nötig.**

### Verifikation
- `/tmp/f07b/ut/ut_client.py` (nicht im Repo): echter Code `unsigned32` und `SetExperience` aus `uitaskbar.py` (per `ast` geladen), Werte der echten EXP-Tabelle Stufe 99–120 als `int32` wie von `playerGetStatus` geliefert, je Stufe EXP 0, ¼, ½, NEXT−1: Leistenviertel, Tooltip-Prozent und Rest-EXP (`uicharacter.py`-Formel) stimmen – 88/88 OK.
- `/tmp/f07b/ut/ut_pkt.cpp` (Server-Header, clang + ASan/UBSan): Paketgrößen 1.024/17, Feldpositionen `amount` 9 / `value` 13; Rückwandlung uint32 → `int32` → `long` → `int` → `& 0xFFFFFFFF` für alle 22 Tabellenwerte verlustfrei.
- Laufzeit gegen den echten Server (Test-Client): `PLAYER_POINTS`/`PLAYER_POINT_CHANGE` mit EXP 2.149.000.000 (roh −2.145.967.296) und NEXT_EXP 2.150.000.000…2.500.000.000 → vorzeichenlos gelesen = erwartete Werte (srv-DONE).
- **Client-CI `51769065724`** (Stand `ki@446f63b`, ohne Code-Änderung) **grün**; nur die 2 Fremdwarnungen (`C4005 WIN32_LEAN_AND_MEAN` FreeType, `LNK4075`), 0 Fehler.
- Nicht möglich: Sichttest im echten Client (Windows, `[A-01]`).

### Offene Punkte
- ⚑ **Projektinhaber – Sichttest unter Windows** (mit Server `[F-07b]`): als GM `/level 100`, dann `/set <name> exp 2149000000` → EXP-Leiste fast voll (3 Viertel voll, das vierte fast voll), Tooltip „EXP : 99.95%“, Charakterfenster EXP 2149000000 / Rest 1000000; `/level 120` → Stufe 120 im Charakterfenster und über dem Kopf.

## `cl:[F-04a]` — Sprachwahl im Login mit Neustart, Sprache im Login-Paket

- **Zeit / Modell:** 25.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent) · Hauptteil Server: `srv`-DONE „`[F-04a]` — Mehrsprachigkeit je Spieler (Grundlage)“, Bestandsaufnahme/Entwurf `srv:Documents/uebersetzung/f04a_mehrsprachigkeit.md`.
- **Auftrag (Projektinhaber, 25.12.2026):** „F-04 der Server soll auf mehreren sprechen verfügbar sein, wobei deutsch und Englisch primär genutzt werden“ und „Clientsprache in Login Interface wählbar (bei Änderung Client Neustart)“. Client-Änderungen ausdrücklich erlaubt.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `src@2991960` (C++, 6 Dateien, +105/−6), `cl@dc8ddc74` (Python + 17 Sprachdateien, 19 Dateien, +76/−114).

### Bestand vorher
- Sprache aus `cl:config/locale.cfg` (`en`), `LoadConfig` in `WinMain`; 17 Sätze `ae br cz de dk en es fr gr hu it nl pl pt ro ru tr`.
- Sprachwahl im Login-Fenster gab es schon (Ausgangsstand `main`): Flaggen-Leiste `cl:assets/root/uilocaleselector.py`, Live-Wechsel ohne Neustart über `app.ReloadLocale` + `intrologin.py` `__RefreshLocaleUI`. Kein `app`-Befehl für einen Neustart.
- `CG::LOGIN2` (39 Byte: `name[31]`, `login_key`) ohne Sprachangabe.

### Umsetzung
- **Login-Paket:** `src/UserInterface/Packet.h` Z. 619 ff. `TPacketCGLogin2Language` (`language[8]`) und `TPacketCGLogin2WithLanguage`; `PythonNetworkStreamPhaseLogin.cpp` Z. 158 sendet 47 Byte mit `GetLocaleName()` (bei jeder Kernverbindung). Server ab `[F-04a]` liest den Anhang, ältere Server ignorieren ihn (registrierte Mindestlänge 39). Kein `GC`-Paket geändert → `PacketReadLimit.h`/`PacketLengthGuard.h` unberührt.
- **Neustart:** `app.RestartClient([failMessage])` (`PythonApplicationModule.cpp` Z. 875/1086): merkt die Anfrage (`Locale.cpp` Z. 125 ff. `RequestClientRestart`) und beendet wie `app.Exit`; nach dem vollständigen Beenden startet `WinMain` (`UserInterface.cpp` Z. 301) über `RestartClientIfRequested` dieselbe Programmdatei (`GetModuleFileNameW`) mit derselben Befehlszeile und demselben Arbeitsordner (`CreateProcessW`); bei Fehler Hinweisfenster mit `failMessage`.
- **Login-Fenster:** `intrologin.py` `__OnLocaleChanged` (Z. 589 ff.): gleiche Sprache → nichts; sonst `config/locale.cfg` schreiben (Fehler → `LOCALE_CHANGE_SAVE_FAILED`) und `app.RestartClient(localeInfo.LOCALE_CHANGE_RESTART_FAILED)`; ohne `app.RestartClient` (alte Programmdatei mit neuen Packs) Hinweis und `app.Exit`. Live-Wechsel und `__RefreshLocaleUI` im Login entfernt (`app.ReloadLocale`, Konsole `reload_locale` bleiben). `uilocaleselector.py` Z. 162: Rückfrage `LOCALE_CHANGE_CONFIRM_RESTART`.
- **Texte:** in allen 17 `locale_game.txt` nach `LOCALE_CHANGE_CONFIRM`: `LOCALE_CHANGE_CONFIRM_RESTART` (de „Sprache auf %s ändern? Der Client wird neu gestartet.“, en „Change language to %s? The client will restart.“), `LOCALE_CHANGE_RESTART_FAILED` (de „Die Sprache wurde gespeichert. Bitte starte den Client neu.“), `LOCALE_CHANGE_SAVE_FAILED` (de „Die Sprache konnte nicht gespeichert werden (config/locale.cfg).“); übrige Sprachen Englisch.

### Verifikation
- Paketgrößen (`/tmp/f04a/cl/`, nicht im Repo): echte `Packet.h` im Linux-Shim aus `/tmp/cl2b10/sizes` + Server-`packet_structs.h`: 39/39, Anhang 8/8, gesamt 47 (Anhang ab Byte 39); Nachbildung `SendLoginPacketNew` unter ASan/UBSan, zu langer Code auf 7 Zeichen gekürzt und NUL-terminiert.
- Gegen den echten Server (Test-Client mit 47-Byte-`LOGIN2`): Sprache `de`/`en` je Spieler, alter 39-Byte-`LOGIN2` und unbekannte Sprache → Standardsprache (srv-DONE, 16/16).
- `py_compile` + `pyflakes` `intrologin.py`, `uilocaleselector.py`: dieselben 11 Meldungen wie vorher, keine neue. Schlüsselprüfung mit dem echten `LoadLocaleFile` (`localeinfo.py`) für alle 17 Sätze: 3 neue Schlüssel vorhanden, `%s` formatierbar.
- **Client-CI `51808836795`** (`ki@2991960`) **grün**; nur die 2 Fremdwarnungen (`C4005 WIN32_LEAN_AND_MEAN` FreeType, `LNK4075`), 0 Fehler.
- Nicht möglich: Sichttest/Neustart im echten Client (Windows, `[A-01]`).

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** neue `Metin2.exe` (CI-Artefakt) + Packs `root` und `locale` (`python pack.py --all`), Server mit `[F-04a]`. Login-Fenster → Flagge Deutsch → Rückfrage → Client beendet sich und startet selbst neu (Sprache Deutsch, `config/locale.cfg` = `de`); nach dem Einloggen z. B. `/dice` → „Du hast gewürfelt: …“; zurück auf Englisch; gleiche Flagge → Rückfrage bestätigen, es passiert nichts. Falls der Neustart nicht startet: Hinweisfenster „Die Sprache wurde gespeichert …“ → melden.
- Folgeschritte `cl:[F-04b]` (TODO).

## `cl:[F-05b]` — Registrierung im Login-Fenster

- **Zeit / Modell:** 26.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent) · Hauptteil Server: `srv`-DONE „`[F-05b]` — Registrierung im Client“, Protokoll/Ablauf `srv:Documents/STRUKTUR.md` Kap. 4.15, Vertrag mit der Website `srv:Documents/db.md` Abschnitt 4a.
- **Auftrag (Projektinhaber, 26.12.2026 20:04):** „Füge die Registrierung im Client hinzu.“ Client-Änderungen ausdrücklich erlaubt. Nicht Teil: Website/Mailer (`srv:[W-01]`), Lager-Passwort.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `src@2bb7df9` (C++, 4 Dateien, +174), `cl@fb14328d` (Python, uiscript, 17 Sprachdateien, 22 Dateien, +929).

### Bestand vorher
- Login nur über `CAccountConnector` (Auth): Verbindung → `GC::PHASE(HANDSHAKE)` → Schlüsseltausch (`KEY_CHALLENGE`/`KEY_COMPLETE`, `CNetworkStream`) → `GC::PHASE(AUTH)` → `CG::LOGIN3` (`AccountConnector.cpp` `__AuthState_RecvPhase`). Kein Paket und kein Fenster für neue Konten. Login-Fehler-Texte `intrologin.py` `loginFailureMsgDict`, unbekannte Codes → „unbekannter Fehler“ + Code.

### Umsetzung
- **Pakete** (`src/UserInterface/Packet.h`): `CG::ACCOUNT_REGISTER = 0x010D` (Z. 56), `GC::ACCOUNT_REGISTER_RESULT = 0x010E` (Z. 157), `EMAIL_MAX_NUM = 64` (Z. 445), `TPacketCGAccountRegister` (Z. 648 ff., 125 Byte: `login[31]`, `passwd[17]`, `email[65]`, `language[8]`), `TPacketGCAccountRegisterResult` (Z. 1245 ff., 9 Byte). Größen per `static_assert` in `AccountConnector.cpp` Z. 7–8 (Server gleich in `account_register.cpp`).
- **`AccountConnector.cpp`:** `ConnectForRegister` (Z. 39) merkt Login/Passwort/E-Mail/Sprache (`GetLocaleName()`) und verbindet zur Auth; in `__AuthState_RecvPhase` (Z. 206) bei `PHASE_AUTH` – also erst **nach** dem Schlüsseltausch – `__AuthState_SendRegister` (Z. 68: Felder NUL-terminiert gekürzt, Passwort-Puffer und -String danach überschrieben) statt `LOGIN3`. `__AuthState_RecvRegisterResult` (Z. 92, Registrierung in `__AuthState_Process` Z. 174) trennt und ruft Python `OnRegisterResult(result, deleteCode)`. Trennt der Server ohne Antwort (z. B. altes Paket/Verbindung zu): `OnRemoteDisconnect` (Z. 348) → `OnRegisterResult(-1, 0)`. Ein normaler `Connect` löscht übrig gebliebene Registrierungsdaten.
- **Python-Schnittstelle:** `net.ConnectToAccountServerForRegister(account_addr, account_port, login, password, email)` (`PythonNetworkStreamModule.cpp` Z. 310, Tabelle Z. 1493).
- **Login-Fenster** (`cl:assets/root/intrologin.py`): Knopf `RegisterButton` (über `GetChild2`, Z. 492 – fehlt er in einer alten uiscript-Datei, kein Fehler), `__OnClickRegisterButton` (Z. 435) öffnet `uiregister.RegisterWindow`, `OnRegisterResult` (Z. 431) leitet weiter, `OnConnectFailure` (Z. 381) meldet Verbindungsfehler der Registrierung an das Fenster; nach Erfolg steht der Kontoname im Login-Feld. Neuer Login-Fehler `"UNCONF"` → `LOGIN_FAILURE_UNCONFIRMED` (Z. 192, „Bitte bestätige zuerst deine E-Mail-Adresse.“).
- **Fenster** `cl:assets/root/uiregister.py` (neu) + `cl:assets/uiscript/uiscript/registerwindow.py` (neu, 300×236, Felder Kontoname, Passwort, Wiederholung, E-Mail, zwei Hinweiszeilen, Erstellen/Abbrechen): Vorprüfung mit denselben Regeln wie der Server (`srv:src/common/account_rules.h`: Name 4–16 `a-z0-9` (klein gemacht), Passwort 8–16 druckbares ASCII mit Buchstabe + Ziffer ohne Kontonamen, E-Mail-Syntax, 6–64) plus gleiche Wiederholung; Auth-Adresse aus der Serverwahl (`stream.account_addr/port`), ohne Serverwahl Hinweis; neue Pack-Dateien mit alter `Metin2.exe` (ohne `net.ConnectToAccountServerForRegister`) → Fehlermeldung statt Absturz; Zeitgrenze 30 s. Ergebnistexte je Code, Erfolg zeigt den 7-stelligen Löschcode für Charaktere einmal.
- **Knopf** in `uiscript/loginwindow.py` Z. 644 (und `locale/ae/ui/loginwindow.py` Z. 645, RTL): `large_button` bei `x` 60, `y` 104 unter Anmelden/Beenden – Lage nur rechnerisch gewählt (⚑ Sichttest).
- **Texte:** 26 neue Schlüssel (`REGISTER_*`, `LOGIN_FAILURE_UNCONFIRMED`) am Ende aller 17 `locale_game.txt`; de und en echt, die anderen 15 Sätze englisch. Zeilenumbrüche im Popup über `\n` (MR-15-Mehrzeilen-Popup).

### Verifikation
- **Paketgrößen** (Linux, `/tmp/f05b/cl/` mit der echten `Packet.h`/`ControlPackets.h` im Shim aus `/tmp/cl2b10`/`/tmp/f04a/cl`, Server-Gegenstück mit echter `packet_structs.h`): Client und Server je `0x010D`/`0x010E`, 125 Byte (Offsets login 4, passwd 35, email 52, language 117) und 9 Byte (bResult 4, dwDeleteCode 5) – identisch; zu lange Eingaben werden auf 30/16/64/7 Zeichen gekürzt und bleiben NUL-terminiert; keine Überschneidung der Header im Bereich `0x01xx`.
- **Gegen den echten Server** (Test-Client mit demselben Paket, srv-DONE): Registrierung, Fehlerfälle, Rate-Limits, `UNCONF` beim Login, Bestätigung, Login OK.
- **Python:** `py_compile` aller geänderten Dateien; `pyflakes`: `intrologin.py`, `loginwindow.py` (beide) unverändert dieselben Meldungen wie vorher, `uiregister.py` und `registerwindow.py` 0. Prüfregeln in Python gegen dieselben 39 Testfälle wie die C++-Regeln des Servers: 0 Abweichungen. Schlüsselprüfung mit dem echten `LoadLocaleFile` (`localeinfo.py`): alle 28 in `uiregister.py`/`intrologin.py` verwendeten Schlüssel in allen 17 Sätzen vorhanden.
- **Client-CI `51997413349`** (`ki@2bb7df9`) **grün**; nur die 2 Fremdwarnungen (`C4005 WIN32_LEAN_AND_MEAN` FreeType, `LNK4075`).
- Nicht möglich: Sichttest im echten Client (Windows).

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** neue `Metin2.exe` (CI-Artefakt) + Packs `root`, `uiscript`, `locale` (`python pack.py --all`), Server mit `[F-05b]` (Migration!). Ablauf und Prüfschritte: srv-TODO ⚑ „`[F-05b]` Registrierung im Client einspielen und testen“. Lage des Knopfs und Aussehen des Fensters prüfen, ggf. `y`/Größen in den uiscript-Dateien anpassen.
- Mail-Versand und Bestätigungsseite: Website `srv:[W-01]`.

## `cl:[C-DESIGN-a]` — Client-Look wie die Homepage (Phase 1)

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent).
- **Auftrag (Projektinhaber, 27.12.2026 01:02):** „Ich möchte das Design des Clients an die homepage anpassen, bitte bereite dies vor/setzte um wenn du kannst“. Nur Design, keine Spiel-/Server-Änderung.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@2664f2fb` (Login, Laden, Fenstertitel, 103 Dateien), `cl@67b3b76e` (Bildschirmtastatur, Tafel-Lage, Ladebild 1), `src@947fa8e` (Symbol/Versionsinfo, 5 Dateien), `src@110bb95` (Werkzeuge `tools/design/`), Doku (dieser Eintrag, `Documents/client_design.md`).

### Bestand vorher
- Login: Metin2-Bild `intro/login/login.jpg` (1024×768 im 1024er-Atlas) zweimal übereinander, **verzerrt** auf den Bildschirm gestreckt; Login-Tafel `loginwindow.sub` (208×107, Gameforge-Atlas `login.dds`); Knöpfe aus `public.dds`; helle Bildschirmtastatur mit schwarzer Schrift; „Registrieren“ ([F-05b]) ragte über die Tafel in die Tastatur.
- Laden: 23 Metin2-Ladebilder (800×600/1024×768), verzerrt skaliert, Zahnrad-Animation und Bronze-Balken (`introloading.dds`).
- Fenstertitel `METIN2` (`localeinfo.py`), Symbol `metin2.ico` (16/32 px, 8 Bit), Versionsinfo „Metin2Client“.
- Volle Bestandsaufnahme (Pack-Kette, `.sub`, Bildlader, Layouts, Schrift, Titel/Symbol): `Documents/client_design.md` Kap. 1.

### Umsetzung
- **Login** (`cl:assets/uiscript/uiscript/loginwindow.py`, gleich in `cl:assets/locale/locale/ae/ui/loginwindow.py`): Kopf `SW2_*` (Z. 18–42) rechnet Hintergrund seitentreu bildschirmfüllend (`max(W/1920, H/1080)`, mittig beschnitten) und Logo-Größe/Lage (zwischen Sprachleiste und Serverliste, ≤ 40 % Höhe, ab 900 px Höhe 1024er-, sonst 512er-Textur). Neue Bilder in `cl:assets/ETC/ymir work/ui/intro/login/`: `sw2_login_bg.jpg`, `sw2_logo_l/s.tga`, `sw2_loginboard.tga` (208×132), `sw2_panel_{server,connect,vkey}.tga` (als `not_pick`-Kind über der `ThinBoard`-Fläche), Knöpfe `sw2_btn_{red,dark}_0{1,2,3}.tga` (88×21), `sw2_btn_small_0{1,2,3}.tga` (43×21); 18 Tastaturtasten `vkey/key_*.tga` in gleicher Größe dunkel ersetzt, Tastenbeschriftung Silber (`cl:assets/root/intrologin.py` Z. 553). Texte Silber über `r/g/b` (nicht gepackt, s. TODO-Prüfpunkt), Trennlinien `#4a443e`. Login-/Verbindungstafel 24 px höher (`SCREEN_HEIGHT - 434`). Namen und Ereignisse aller Elemente, Sprachwahl [F-04a] und Registrieren [F-05b] unverändert.
- **Laden:** `cl:assets/root/introloading.py` Z. 79 ff. – 3 eigene Bilder `cl:assets/uiloading/ymir work/uiloading/starworld2/loading0..2.jpg` (1920×1080), seitentreue Skalierung + Zentrierung, Schutz gegen Breite 0; `cl:assets/uiscript/uiscript/loadingwindow.py`: Glutring `intro/loading/sw2_spin_00..23.tga` (70×74), Balken `sw2_gauge_empty/full.tga` (336×30, rot → gold).
- **Titel/Symbol:** `cl:assets/root/localeinfo.py` Z. 7 `APP_TITLE = 'StarWorld 2'`; `src:src/UserInterface/starworld2.ico` (aus dem Website-Symbol, 16–256 px) statt `metin2.ico`, `UserInterface.rc` (`IDI_METIN2`, `FileDescription`/`ProductName`, `IDS_APP_NAME`), `StdAfx.h` `APP_NAME`, `Locale.cpp` Z. 175 Titel des Neustart-Hinweises.
- **Entfernt** (unbenutzt geworden): 23 Metin2-Ladebilder samt `.sub` (≈ 11 MB), `intro/login/login.jpg/.sub/.dds`, `loginwindow.sub`.
- **Bildquellen:** nur Projektmaterial – Original-Logo des Inhabers und daraus freigestellte Teile (Website-Build), Website-Symbol und -Körnung; Rauch, Glut, Rahmen, Knöpfe, Tasten, Ladeanzeige prozedural (`src:tools/design/gen_assets.py`, deterministisch, nachgeprüft: erneuter Lauf = byte-gleich). Keine Fremdgrafik, keine Spielgrafik Dritter.
- **Pack-Liste:** keine Änderung nötig – alle Dateien liegen in bestehenden Packs (`ETC`, `uiloading`, `root`, `uiscript`, `locale`).

### Verifikation
- **Simulation** (kein echter Client; Pillow setzt die echten Dateien an den aus den uiscript-Dateien gelesenen Positionen zusammen, Schrift DejaVu statt Tahoma): `/tmp/cdesign/preview/` (nicht im Repo) – Login (Serverwahl/Anmelden) 1920×1080 und 1280×720, Anmelden 2560×1440 und 1024×768, „vorher“ 1920×1080, 3 Ladebilder. Dabei gefunden und behoben: Überlappung Registrieren/Tastatur, harte Unterkante des Drachenkopfs im Ladebild 1.
- `tools/design/check_assets.py`: 64 Bildpfade (6 Auflösungen, beide `loginwindow.py`, `loadingwindow.py`, `introloading.py`) alle in Pack-Ordnern vorhanden; alle TGA Typ 2/32 Bit/8 Bit Alpha, JPG baseline 1920×1080, ICO 7 Größen; 0 Fehler.
- `py_compile` aller geänderten Python-Dateien; `pyflakes` gegen den Stand davor: `intrologin.py`, `introloading.py`, `loadingwindow.py`, `localeinfo.py` gleiche Meldungen, `loginwindow.py` (beide) nur noch 11 statt 13 Falschmeldungen `SCREEN_WIDTH/HEIGHT` (vom Loader gesetzt), keine neue Meldungsart.
- **Client-CI `52030005603`** (`ki@947fa8e`) **grün**; nur die 2 Fremdwarnungen (`C4005 WIN32_LEAN_AND_MEAN` FreeType, `LNK4075`).
- Nicht möglich: Start/Sichttest im echten Client (Windows/DirectX).

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** neue `Metin2.exe` (CI-Artefakt) + Packs `root`, `uiscript`, `locale`, `ETC`, `uiloading` (`python pack.py --all`); Sichtprüfung nach `client_design.md` Kap. 3 (Auflösungen, Knopfzustände, Tastatur, `ae`, Ladebildschirm, Fenstertitel/Symbol, `syserr.txt`).
- Phase 2+ (`[C-DESIGN-b]`…`[C-DESIGN-g]`, Plan mit Asset-Liste, Palette, Schrift/Lizenz, Aufwand): `client_design.md` Kap. 4, TODO `[C-DESIGN]`.

---

## `cl:[G-06]` — Texte beim Einsetzen von Steinen (Gesamtaudit 27.12.2026)

Stand 27.12.2026 · Claude Opus 5.5 (Unteragent) · Teil des Auftrags „erst die Sicherheitsfixes“ (Projektinhaber 27.12.2026 03:40); Server-Teile `[G-01]`, `[G-03]`, `[G-04]`, `[G-05]` siehe `src:Documents/DONE.md` (Server-Repo).

- **Ursache:** `assets/root/localeinfo.py` Z. 361–369 definiert die Funktionen `REFINE_FAILURE_CAN_NOT_ATTACH(name)` und `REFINE_FAILURE_NO_GOLD_SOCKET(name)`, die die Texte `REFINE_FAILURE_CAN_NOT_ATTACH0` bzw. `REFINE_FAILURE_NO_GOLD_SOCKET0` formatieren (Muster wie `REFINE_FAILURE_NO_SOCKET` → `…NO_SOCKET0`). In den Sprachdateien hießen die Texte ohne `0`, also genauso wie die Funktionen: beim Start `NameError` (Aufrufer `uiinventory.py` Z. 910/916, Stein auf unpassenden Gegenstand bzw. ohne Goldfassung ziehen), nach `LoadLocaleData` (Sprachwechsel) überschrieb der Text die Funktion → `TypeError: 'str' object is not callable`.
- **Lösung (`cl@03144f7e`):** in allen 17 `assets/locale/locale/*/locale_game.txt` die beiden Schlüssel in `…0` umbenannt (33 Zeilen; `ae` hatte `…_CAN_NOT_ATTACH0` schon). Die vorhandenen Übersetzungen bleiben (de „%s kann diesem Gegenstand nicht beigefügt werden.“ / „Es gibt keine Goldfassung, um %s beizufügen.“, en „%s cannot be included in that Item.“ / „There is no Gold socket to include %s .“). Kein Python, kein C++ geändert → kein Client-CI nötig.
- **Prüfung:** Schlüsselprüfung (alle `localeInfo.X` in `root/*.py` und `uiscript/uiscript/*.py` sowie Großnamen in `localeinfo.py`-Funktionen gegen jede Sprache, dazu Schlüssel = Funktionsname): vorher je Sprache 2 fehlend + 2 Kollisionen, nachher keine Kollision, `REFINE_*` nirgends fehlend. Funktionstest: `localeinfo.py` ausführen, jede `locale_game.txt` wie beim Sprachwechsel in die Modul-Globalen laden, die drei Funktionen aufrufen → 17/17 Sprachen liefern den Text (vorher 17/17 `TypeError`). Übrige Treffer der Prüfung: `LOGIN_FAILURE_TIMEOUT`, `TOOLTIP_NEXT_SKILL_LEVEL_3` (bekannt), `MONETARY_UNIT_JUN` (neu `[G-17]`), `ae`-Lücken (`[G-07]`).
- ⚑ **Projektinhaber:** Pack `locale` neu bauen (`python pack.py --all` oder einzeln). Test unter Windows: Metinstein auf einen Gegenstand ohne passende Fassung ziehen → Chat-Meldung, keine Zeile in `syserr.txt`.

---

## `cl:[C-DESIGN-b]` — Fensterrahmen, Titelleiste, ThinBoard, Leisten, Tooltip-Farben (Phase 2, Schritt b)

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent).
- **Auftrag:** Projektinhaber 27.12.2026 03:40 „erst die Sicherheitfixes, anschließend Phase 2 des Designs starten“ (Sicherheitsfixes erledigt). Nur dieser Unterschritt; keine Spiel-/Server-Änderung.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@a96cf76f` (36 Bilder + `ui.py` + `uitooltip.py`), `src@faeb0d6` (Werkzeuge), Doku. Daneben getrennt `cl@cdf9b6e4` `[G-17]` (eigener Eintrag unten).

### Umsetzung
- **Bilder** (alle in **gleicher Größe** wie vorher, TGA 32 Bit, erzeugt von `src:tools/design/gen_assets.py` Schritt `b`, deterministisch – erneuter Lauf byte-gleich), Ordner `cl:assets/ETC/ymir work/ui/pattern/`:
  - `board_corner_*`, `board_line_*`, `board_base` (32/128 px, alle `ui.Board`-Fenster): fast schwarze Fläche `#13110f` mit kachelbarem Rauch (FFT-Noise, Periode 128) und Körnung, Rand dunkel → `--rule #34302d` → Lichtkante, rote Eckmarken links oben / rechts unten (wie die Phase-1-Tafeln). Die Teile werden aus **einem** 192×192-Bild geschnitten → Ecken, Linien und Fläche passen nahtlos.
  - `titlebar_left/center/right` (32 px, genutzt 23 px; `ui.TitleBar`): dunkle Leiste mit Haarlinien, roter Pinselstrich unten (Anfang links, Mitte kachelbar mit Periode 32, Ende vor dem Knopf), Vertiefung unter dem Schließen-Knopf (15×15 bei `x = B − 18`, `y = 3`). RTL: `cl:assets/locale/locale/ae/ui/pattern/titlebar_*.tga` gespiegelt (Knopf links, wie der Bestand).
  - `thinboard_corner_*`, `thinboard_line_*` (16 px; Tooltips, Dialoge, Sprachleiste): Fläche exakt `ui.ThinBoard.BOARD_COLOR` (11,10,9,219), Rand `--rule`, kurze rote Eckmarken.
  - `horizontalbar_*` (17 px): dunkles Band, Haarlinien, links roter Randstrich (wie `.flash`/`.notice` der Website).
  - `gauge_slot_*`, `gauge_red/pink/purple/blue` (7 px; `ui.Gauge`, z. B. Ziel-HP, Status-Balken der Charakterwahl): dunkle Rinne, Füllung als senkrechter Verlauf (waagrecht kachelbar), Rot `#e8473a→#8a1a13` (wie `progress.exp`), Blau `#3d7fd0`-Ton, Rosa/Violett gedämpft.
  - `scrollbar_top/middle/bottom` (Griff 10 px breit): grau-silberner Griff mit Lichtkante.
- **`cl:assets/root/ui.py`:** neuer Helfer `HexColor(rgb, alpha)` (Z. 16 ff.) – baut Farben aus 24-Bit-Hex über `grp.GenerateColor` (vorzeichenbehaftet, sicher für `PyLong_AsLong` unter Win32; siehe TODO-Prüfpunkt). `BACKGROUND/DARK/BRIGHT_COLOR` (ComboBox) dunkel/`#4a443e`, `SELECT_COLOR` (ListBox-Auswahl) rot 35 % statt blau, `ThinBoard.BOARD_COLOR` `--ink` 86 % statt Schwarz 51 % (bessere Lesbarkeit der Tooltips), `SlotBar`/`Bar3D` setzen beim Anlegen eingelassene Farben (`#0a0908`/`#4a443e`/Fläche `#0f0d0c` wie die Website-Eingabefelder; vorher C++-Standard 0.2/0.7/Schwarz). Spätere `SetColor`-Aufrufe überschreiben wie bisher.
- **`cl:assets/root/uitooltip.py`:** Farbkonstanten auf die Website-Palette (`TITLE` `#f4f2ee`, `SPECIAL_TITLE`/`PRICE`/`HIGH_PRICE` `#f0c46a`, Text/`ENABLE` `#d8d0c4`, `MIDDLE/LOW_PRICE` `#e4ddd2`/`#a39a8c`, `NEGATIVE`/`DISABLE` `#ff9b8e`, `POSITIVE` `#9ccaf0` + Abstufungen – Boni wie die Ausrüstungsliste der Website –, `CONDITION` `#e2c478` wie Steinplätze, `CAN_LEVEL_UP` `#8fe0b6`, `NEED_SKILL_POINT` `#8dbbf0`); Trennlinie `#34302d`/`#050404`. Die vier gepackten Literale `0xff…` (`PRICE_COLOR`, `CONDITION_COLOR`, `CAN_LEVEL_UP_COLOR`, `NEED_SKILL_POINT_COLOR`) und die zwei Trennlinien-Literale sind damit weg (Win32-Überlauf). `import grp` (danach unbenutzt, auch im `__main__`-Testblock) entfernt.
- **Unverändert:** alle Klassen, Namen, Größen, Klickflächen, Kachel-Logik (`SetRenderingRect`), Layout-Dateien. Schließen-Knopf, Bildlauf-Pfeile und alle Knöpfe kommen aus `public.dds` → Schritt `[C-DESIGN-c]`.

### Verifikation
- **Simulation** (kein echter Client; Pillow, Positionen aus `uiscript/inventorywindow.py`/`characterwindow.py`, Kachelung wie `root/ui.py`, Farben aus `ui.py`/`uitooltip.py` gelesen, Spielwelt = neutraler Platzhalter, DejaVu statt Tahoma): `/tmp/cdesign2/preview/b_fenster_vorher_1280x720.png`, `b_fenster_neu_1280x720.png`, `b_fenster_neu_1920x1080.png`, `b_fenster_neu_zoom.png` (3×), `b_titlebar_rtl_neu.png` (LTR/RTL).
- `tools/design/check_assets.py <cl/assets> --base 7922dc45`: Phase-1-Pfade 64/64; **alle 98 Layouts** (+ `ae`) und `root/*.py`: 590 Bildpfade, 60 fehlen – **alle schon vor dem Schritt** (0 neu); 1596 `.sub` geprüft, 0 Fehler (7 Bestandsfehler unverändert: `game/guild/tab_1..6.sub` Rechteck 376×37 im 256×32-Atlas `guild.dds`, `locale/br/ui/empire/title.sub` 346×136 in 512×128); 36 geänderte Bilder gleiche Größe, TGA Typ 2/32 Bit/8 Bit Alpha.
- `py_compile` `ui.py`, `uitooltip.py`; `pyflakes` gegen den Stand davor: `ui.py` gleiche 5 Meldungen, `uitooltip.py` gleiche 11 (nur Zeilennummern verschoben). Keine neuen Texte → keine Locale-Schlüssel nötig. Kein C++ geändert → kein CI-Lauf nötig.
- Nicht möglich: Sichttest im echten Client (Windows/DirectX).

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Packs `ETC`, `locale`, `root` neu bauen; Sichtprüfung nach `client_design.md` Kap. 3.2 (Fensterrahmen ohne Nähte bei beliebiger Breite, Titelleisten LTR/`ae`, Tooltip lesbar, Bildlauf, Eingabefelder, `syserr.txt`).
- Knöpfe/Slots/Schließen-Knopf: `[C-DESIGN-c]`.

## `cl:[G-17]` — Preis in Zweitwährung ohne `NameError` (Teil, Gesamtaudit)

- 27.12.2026 · Claude Opus 5.5 (Unteragent) · beim Schritt `[C-DESIGN-b]` (Tooltips) mit erledigt, eigener Commit `cl@cdf9b6e4`.
- **Ursache:** `cl:assets/root/localeinfo.py` `NumberToSecondaryCoinString` nutzt `MONETARY_UNIT_JUN`; der Schlüssel steht in keiner der 17 `locale_game.txt` → `NameError` beim Preis in Zweitwährung (`uitooltip.py` `AppendPriceBySecondaryCoin`).
- **Lösung:** `unit = globals().get('MONETARY_UNIT_JUN', '')` – ohne Schlüssel Zahl ohne Einheit (`'1.234.567'`), mit Schlüssel wie vorher (`'1.234.567 Jun'`); Funktion mit beiden Fällen getestet, `pyflakes` eine Meldung weniger (`undefined name 'MONETARY_UNIT_JUN'`).
- **Offen (Projektinhaber):** Name der Zweitwährung festlegen → Schlüssel `MONETARY_UNIT_JUN` in alle 17 `locale_game.txt` (kein Name erfunden). Pack `root` neu bauen.

---

## `cl:[C-DESIGN-c]` — Knöpfe und Slots in `public.dds` (Phase 2, Schritt c)

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent). Auftrag wie `[C-DESIGN-b]` (Projektinhaber 27.12.2026 03:40).
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@e7db0ce2` (`public.dds`), `src@e900182` (Werkzeuge), Doku.

### Umsetzung
- **`cl:assets/ETC/ymir work/ui/public.dds`** (256×512, DXT3, keine Mipmaps – wie vorher): **66 der 118** `.sub`-Rechtecke neu gezeichnet, **alle Rechtecke/Größen unverändert** (die `.sub`-Dateien sind nicht angefasst):
  - alle Textknöpfe `large/middle/small/xsmall/xlarge/big/xlarge_thin/small_thin_button_01..03`: dunkler Verlauf mit `--rule`-Rand wie die dunklen Phase-1-Login-Knöpfe; Über-Zustand hellerer Rand (`--muted`) + roter Strich unten (wie die Website-Navigation), gedrückt dunkler.
  - `close_button_*`, `minimize_button_*` (15×15): dunkel mit silbernem ×/–, Über rot `#c8231b` mit weißem Zeichen, gedrückt dunkelrot.
  - Bildlauf: `scrollbar(_thin|_small_thin)_up/down_button_*` dunkle Quadrate mit Silber-Dreieck (Über: roter Strich), `scrollbar(_thin|_small_thin)_middle_button_*` grau-silberne Griffe.
  - `parameter_slot_00..06` (Wertefelder im Charakterfenster u. a.) wie die Website-Eingabefelder (`#0f0d0c`, Unterkante `#4a4440`); `slot_base` (alle Inventar-/Lager-/Schnellleisten-Slots) wie `.slot` (`#141110`, Rand `#2c2725`, Ecken abgeschrägt); `slot_cover_button_01..04` (Mitte durchsichtig; Über goldener Rand wie `.slot.filled`, gedrückt rot, gesperrt abgedunkelt); `check_image` goldener Haken.
  - **Unverändert (byte-gleiche 4×4-Blöcke):** Ziffern `number/`, `number2/`, Slot-Effekte `slotactiveeffect/`, `slotfinishcooltimeeffect/`, IME-Kandidatentafel, `slot_toggle` – insgesamt 3843 von 8192 Blöcken unverändert.
- **Werkzeug:** `src:tools/design/gen_assets.py` Schritt `c` liest die Vorlage `public.dds` aus `cl@7922dc45` (vor Phase 2) und die Rechtecke aus den `.sub`-Dateien. **Eigener DXT3-Kodierer:** Pillow 13 schreibt DXT3 fehlerhaft (getestet: in jeder 4er-Gruppe bekommt Pixel 2 den Alpha-Wert von Pixel 3; Linear-Size im Kopf falsch) – der eigene Kodierer schreibt Alpha exakt (4 Bit), Farben per Hauptachsen-Anpassung, Kopf wie die Gameforge-Dateien (Flags `0x81007`, Linear-Size = Datenlänge, `DXT3`); Gegenprobe: eigener Dekodierer = Pillow-Dekodierer (±1), Pillow liest die neue Datei. Unveränderte Blöcke werden aus der Vorlage übernommen. Erneuter Lauf byte-gleich.

### Verifikation
- **Simulation** (kein echter Client): `/tmp/cdesign2/preview/c_knoepfe_vorher_1280x720.png`, `c_knoepfe_neu_1280x720.png`, `c_knoepfe_neu_zoom.png` – Spieloptionen (`gameoptiondialog.py`), Systemmenü (`systemdialog.py`), Frage-Dialog (`questiondialog.py`), Inventar, Zustandstafel aller Knopfgrößen normal/über/gedrückt, Slots/Deckel/Haken/Wertefeld.
- `check_assets.py --base b9e8c603`: 0 neu fehlende Pfade, 1596 `.sub` im Atlas (0 Fehler, 7 Bestand), `public.dds` 256×512 DXT3 → 256×512 DXT3. DDS-Kopf gegen `src/EterImageLib/DDSTextureLoader9.cpp` geprüft (Größe 124, Pixelformat 32, kein Cubemap/Volume, Mipmaps 0 → 1 Ebene).
- Kein Python/C++ geändert → kein `pyflakes`/CI nötig; keine neuen Texte.
- Nicht möglich: Sichttest im echten Client.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Pack `ETC` neu bauen; Sichtprüfung `client_design.md` Kap. 3.2 (`[C-DESIGN-c]`).
- Knöpfe außerhalb von `public.dds` (Taskleiste, Charakterwahl, Fenster-Reiter in `windows.dds`/`game/windows/*`) folgen in `[C-DESIGN-d]`, `[C-DESIGN-e]`, `[C-DESIGN-g]`.

---

## `cl:[C-DESIGN-d]` — Charakterwahl, Charaktererstellung, Reichswahl (Phase 2, Schritt d)

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent). Auftrag wie `[C-DESIGN-b]`.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@b7f29369` (5 Bilder, 6 Layouts), `src@b50cc98` (Werkzeuge), Doku.

### Bestand vorher
- Charakterwahl und -erstellung: Metin2-Hof `intro/select/select.jpg` (1024×768 im 1024er-Atlas) mit `x_scale = W/1024`, `y_scale = H/768` → bei 16:9 **verzerrt**. Die 3D-Figuren zeichnet `root/introselect.py`/`introcreate.py` (`CharacterRenderer`) in einen Viewport `x 270..W`, volle Höhe – unabhängig vom Hintergrundbild.
- Reichswahl: rotes Wolkenmuster (`intro/pattern/background_pattern.tga`), Mäander-Leisten (`line_pattern.tga`), Titel (Sprachbild) mit `W/800` × `H/600` → bei 16:9 breitgezogen; Karte/Reichsflächen in Braun/Rot/Ocker/Türkis (`introempire.dds`); Pfeile als Gameforge-Schwerter (`introselect.dds`).

### Umsetzung
- **Hintergrund** `cl:assets/ETC/ymir work/ui/intro/select/sw2_select_bg.jpg` (1920×1080, eigen: Rauch, Pagode und Bergketten aus dem Original-Logo des Inhabers, dunkler Steinboden in Perspektive mit leicht unregelmäßigen Fugen, warmer Lichtkreis unter den Figuren bei x = 57 % – Mitte des Figuren-Viewports bei 1920 px –, Glut). In `cl:assets/uiscript/uiscript/selectcharacterwindow.py` und `createcharacterwindow.py` (+ `cl:assets/locale/locale/ae/ui/…`) Kopf `SW2_BG_*`: einheitlicher Faktor `max(W/1920, H/1080)`, mittig, überstehende Ränder abgeschnitten (wie Login). Element `BackGround` bleibt (Elternfenster des `CharacterRenderer`; der Renderer nutzt einen festen Viewport, die neue Lage des Bildes ändert die Figuren nicht).
- **Reichswahl** (`selectempirewindow.py` + `ae`): Titel mit **einem** Faktor `SW2_TITLE_SCALE = min(W/800, H/600)` um denselben Mittelpunkt wie vorher. `intro/pattern/background_pattern.tga` (128², kachelbarer dunkler Rauch mit leichtem Rot), `line_pattern.tga` (64², Zeilen 0–45 wie vorher deckend: fast schwarz, `--rule`-Linien, goldene Haarlinie). `introempire.dds` (512×1024 DXT3): Karte (`atlas`) in Erdton `#6a5a45`, Reichsflächen in den Website-Farben – Shinsoo `#c8231b`, Chunjo `#d9a62a`, Jinno `#3d7fd0` – mit erhaltener Struktur und silbernem Umriss; **Fahnen unverändert**.
- **Pfeilknöpfe** in `introselect.dds` (Rechtecke aus den `.sub`-Dateien, Größen 160×36 bzw. 82×28 unverändert): roter Pinselstrich (Website/Logo `brush-stroke.png`) mit silbernem Winkel, Über heller, gedrückt dunkler und 1 px tiefer. `background_alpha` (Abdunklung) unverändert.
- **Unverändert:** alle Namen, Positionen der Tafeln/Knöpfe, Klickflächen, Python-Logik, Klassennamen-Bilder (`locale/<xx>/ui/select/name_*`), Titelbild der Reichswahl (Sprachbild).
- Nicht mehr benutzt (Aufräumen in `[C-DESIGN-g]`): `intro/select/select.jpg`, `select.sub`.

### Verifikation
- **Simulation** (kein echter Client; 3D-Figur nur als gelber Platzhalter, Lage geschätzt): `/tmp/cdesign2/preview/d_charakterwahl_{vorher_1920x1080,neu_1920x1080,neu_1280x720,neu_1024x768,neu_2560x1080}.png`, `d_erstellung_neu_1280x720.png`, `d_reichswahl_{vorher_1920x1080,neu_1920x1080,neu_1280x720}.png`.
- `check_assets.py --base 606b9f77`: 0 neu fehlende Pfade (neuer Hintergrund in allen 4 Layouts gefunden), `.sub` 0 Fehler, 4 geänderte Bilder gleiche Größe/Format (TGA 32 Bit, DDS DXT3); JPG baseline 1920×1080.
- `py_compile` der 6 Layouts; `pyflakes`: nur die bekannten Falschmeldungen `SCREEN_WIDTH/HEIGHT` (vom Loader gesetzt), je eine mehr durch den neuen Kopf, keine neue Meldungsart. Kein C++ geändert, keine neuen Texte.
- `gen_assets.py d` zweimal: byte-gleich.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Packs `ETC`, `uiscript`, `locale`; Sichtprüfung `client_design.md` Kap. 3.2 (`[C-DESIGN-d]`) – vor allem: stehen die Figuren im Lichtkreis? Falls nicht: `SELECT_STAGE_X` und die Lichtkreis-Höhe (`H * 0.80`) in `src:tools/design/gen_assets.py` anpassen und neu erzeugen.

---

## `cl:[C-DESIGN-e]` — Taskleiste, Chat, HUD-Leisten (Phase 2, Schritt e)

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent). Auftrag wie `[C-DESIGN-b]`.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@8b005220` (29 Bilder + `uichat.py`), `src@3643502` (Werkzeuge), Doku.

### Umsetzung (alle Größen, Rechtecke und Klickflächen unverändert)
- `cl:assets/ETC/ymir work/ui/pattern/taskbar_base.tga` (256×37, waagrecht gekachelt): fast schwarz mit Rauch/Körnung, oben `--rule` + goldene Haarlinie (wie die Website-Kopfzeile).
- **HP/SP/Ausdauer** `pattern/hpgauge|spgauge|stgauge/01..07.tga` (95×11 bzw. 95×6, Animation `delay 6` in `uiscript/taskbar.py`): senkrechter Verlauf Rot `#f05a4a→#c8231b→#6e1410`, Blau `#7ab0f0→#3d7fd0→#1c3c70`, Gold `#f6d486→#d7a64a→#7a561c` (Plan 4.4), ein Glanzband wandert über die 7 Bilder.
- `cl:assets/ETC/ymir work/ui/taskbar.tga` (512×256, TGA 32 Bit; Rechtecke aus `game/taskbar/*.sub`, 55 von 89 neu): `gauge` (158×47) Tafel mit runder Fassung für die Kugel (`RampageGauge` 40×40) und Rinnen genau unter HP (59,14), SP (59,24), Ausdauer (59,38), roter Strich unter der Kugel; `exp_gauge` (105×37) Tafel mit 4 runden Fassungen; `exp_gauge_point` (19×19) Glut-Kugel Dunkelrot → Rot mit goldenem Kern (wie `progress.exp`); alle Knöpfe (Charakter, Gemeinschaft, Inventar, System, 6 Maus-Belegungen, Chat-/Flüster-/Senden-/Protokoll-/Ignorieren-Knöpfe, Schnellleisten-Pfeile) **silbern auf dunkel** – Form und Normal/Über/Gedrückt-Unterschiede aus der Helligkeit des Bestands erhalten, Über-Zustand etwas heller. **Unverändert:** Ziffern/F-Tasten-Zeichen (`0..9`, `f1..f4`, `g`, `m`, `p`) und die Itemshop-Kugel-Animation (`game/mall/*`).
- **Chat:** `pattern/chat_bar_left/middle/right.tga` (Ziehleiste über dem Chat, 64×32): dunkle Schiene mit Lichtkante, Endkappen mit rotem Rautenknopf; `pattern/chatlogwindow_titlebar_*.tga` (Chatprotokoll, 32×64, genutzt 45 px): Fensterfläche wie `[C-DESIGN-b]` mit Titelstreifen, rotem Pinselstrich und Vertiefung für den Schließen-Knopf (RTL nutzt weiter `locale/ae/ui/pattern/titlebar_*` aus `[C-DESIGN-b]`). `cl:assets/root/uichat.py` `ChatWindow.BOARD_*_COLOR`: `--ink`-Ton statt Schwarz (Deckkraft 0 → 0,8 bzw. Mitte 0,55 statt 0,5).
- Die 3 Saison-Layouts `taskbar_easter/haloween/valentine.py` nutzen dieselben Bilder (und werden von keinem Skript geladen) – keine Änderung nötig.

### Verifikation
- **Simulation** (kein echter Client): `/tmp/cdesign2/preview/e_hud_{vorher,neu}_1280x720.png`, `e_hud_neu_1920x1080.png`, Vergrößerungen `e_hud_{neu,vorher}_zoom_{links,rechts}.png` (Taskleiste aus `uiscript/taskbar.py`, Chat-Ziehleiste und -Hintergrund nach `uichat.py`, Chatprotokoll-Kopf).
- `check_assets.py --base a6063827`: 0 neu fehlende Pfade, `.sub` 0 Fehler, 29 geänderte Bilder gleiche Größe, TGA Typ 2/32 Bit/8 Bit Alpha. `py_compile`/`pyflakes` `uichat.py`: gleiche Meldungen wie vorher. `gen_assets.py e` zweimal byte-gleich. Kein C++, keine neuen Texte.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Packs `ETC`, `root`; Sichtprüfung `client_design.md` Kap. 3.2 (`[C-DESIGN-e]`).

---

## `cl:[C-DESIGN-f]` — Titelschrift Cinzel (Phase 2, Schritt f)

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent). Auftrag wie `[C-DESIGN-b]`.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@d3a2c9f8` (Schrift, Lizenz, `ui.py`, 17 `locale_game.txt`), `src@29af574` (Werkzeuge), Doku.

### Schrift und Lizenz
- **Quelle:** offizielles Google-Fonts-Repo, `github.com/google/fonts` → `ofl/cinzel/Cinzel[wght].ttf` (variable Schrift, Achse `wght` 400–900, 367 Zeichen, Teilmengen `latin`, `latin-ext`; SHA-256 `f4d83d34…0f34`) und `ofl/cinzel/OFL.txt` (SHA-256 `f2b3029a…5e83`). Laut `METADATA.pb` Gestalter Natanael Gama, Upstream `github.com/googlefonts/Cinzel`.
- **Lizenz:** SIL Open Font License 1.1, „Copyright 2020 The Cinzel Project Authors“; **keine „Reserved Font Name“** in `OFL.txt` → eine abgeleitete feste Stärke darf den Namen behalten. Weitergabe mit der Software erlaubt, Lizenztext liegt bei (`fonts/OFL.txt`), die Schrift wird nicht allein verkauft.
- **Datei im Client:** `cl:fonts/cinzel.ttf` = feste Stärke **700** (`fontTools.varLib.instancer`, Name „Cinzel Bold“, 77 KB, erzeugt von `src:tools/design/gen_assets.py` Schritt `f`, prüft die SHA-256 der Quelle, byte-gleich wiederholbar) + `cl:fonts/OFL.txt` (unverändert). Ordner `fonts/` liegt **neben der `Metin2.exe`, nicht im Pack**.
- **Zeichenvorrat** (gegen alle Texte der `locale_interface.txt`/`locale_game.txt` geprüft): alle Buchstaben von `br cz de dk en es fr hu it nl pl pt ro tr` vorhanden (ß wird als SS gesetzt – Kapitälchen-Schrift); `ae` (37 fehlend), `gr` (59), `ru` (62) **nicht** → dort Tahoma. Satzzeichen/Ziffern vollständig.

### Einbindung (keine C++-Änderung)
- `src:src/EterLib/FontManager.cpp` `ResolveFontPath` (Z. 98 ff.): Name klein + `.ttf`, zuerst `fonts/<name>.ttf` relativ zum Arbeitsordner, dann `C:\Windows\Fonts` → `Cinzel:13` lädt `fonts/cinzel.ttf` (FreeType `FT_New_Face`, Größe über `FT_Set_Pixel_Sizes`). Fehlt die Datei, liefert `CreateFace` nichts und der Text würde **gar nicht** gezeichnet – deshalb prüft das Python vorher.
- **Neuer Schlüssel** `UI_TITLE_FONT` in **allen 17** `cl:assets/locale/locale/<xx>/locale_game.txt` (direkt nach `UI_DEF_FONT_SMALL`): `Cinzel:13`, für `ru`, `gr`, `ae` `Tahoma:12`.
- `cl:assets/root/ui.py`: `GetTitleFontName()` (Schlüssel fehlt oder `fonts/<name>.ttf` fehlt → `UI_DEF_FONT`), `FitTitleFont()` (Titel breiter als Leiste − 38 px → nur dieser Titel in der normalen Schrift; Text wird dafür leer und neu gesetzt, weil `CGraphicTextInstance::SetValue` gleichen Text sonst nicht neu setzt), `TITLE_TEXT_RGB` Silber `#f4f2ee`. Angewendet auf: Texte, die im Layout Kind eines `titlebar` sind und keine eigene Schrift/Farbe haben (`PythonScriptLoader.LoadElementText`), und `BoardWithTitleBar` (Titel im Konstruktor, `SetTitleName`, bei `SetSize` neu geprüft). Alle anderen Texte bleiben Tahoma.
- Breitenprüfung (Layouts mit fester Titelleisten-Breite, 14 lateinische Sprachen, 266 Titel): 10 Titel waren schon mit Tahoma zu breit, mit Cinzel 13 wären es weitere – diese fallen über `FitTitleFont` auf Tahoma zurück.

### Verifikation
- **Simulation** (kein echter Client; Pillow nutzt `fonts/cinzel.ttf` wie `GetTitleFontName`): `/tmp/cdesign2/preview/b_fenster_{vorher_f,neu_f}_1280x720.png`, `c_knoepfe_neu_f_1280x720.png`, Vergrößerungen `f_titel_zoom_{vorher,neu}.png`.
- `src:tools/design/smoke_title_font.py` (Attrappen für `wndMgr`/`app`/`grp`, echtes `ui.py`): Cinzel bei passender Breite, Rückfall vor `SetSize` (Leiste 64 px) und bei zu langem Titel, nach `SetSize` wieder Cinzel; ohne Schlüssel, mit `Tahoma:12` und ohne `fonts/cinzel.ttf` → `Tahoma:12`.
- `py_compile`/`pyflakes` `ui.py`: gleiche Meldungen wie vorher. Schlüssel in 17/17 Sprachen. Kein C++ → kein CI nötig.
- Nicht möglich: Darstellung mit der echten FreeType-Einbindung unter Windows.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Ordner **`fonts/`** (mit `cinzel.ttf` **und** `OFL.txt`) neben die `Metin2.exe` legen und in Installer/Patcher aufnehmen; Packs `root`, `locale`; Sichtprüfung `client_design.md` Kap. 3.2 (`[C-DESIGN-f]`).
- Charakterwahl/Ladebildschirm-Texte bleiben Tahoma (Plan nannte sie als Möglichkeit) – bei Wunsch eigener Unterschritt.

---

## `cl:[C-DESIGN-g]` — Inventar/Charakterfenster-Details und Aufräumen (Phase 2, Schritt g)

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent). Auftrag wie `[C-DESIGN-b]`.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@ecb9c9ae` (Details, 3 Bilder), `cl@26508b5d` (Aufräumen, 35 Dateien entfernt), `src@3439b0f` (Werkzeuge), Doku.

### Umsetzung
- **Ausrüstungs-Puppe** des Inventars: `cl:assets/metin2_patch_w21_etc/ymir work/ui/equipment_bg_without_ring.tga` (benutzt, 155×187, TGA Typ 10 RLE 24 Bit) und `cl:assets/metin2_patch_dss_box/ymir work/ui/equipment_bg_with_ring.tga` (auskommentierte Variante, Typ 2 32 Bit) – Helligkeit auf dunkles Warmgrau, Umriss/Linien Silber; **gleiches Dateiformat** wie vorher.
- `cl:assets/ETC/ymir work/ui/windows.dds` (512×512 DXT3, 26 von 133 Rechtecken aus `game/windows/*.sub`): Reiter `tab_button_small/middle/large_01..03`, `skill_tab_button_01/02` silbern, **aktiver Reiter** (`_03` bzw. Fertigkeits-Reiter `_02`) mit rotem Strich unten (wie der Pinselstrich unter dem aktiven Website-Reiter); `box_face` (Gesichtsrahmen), `sliderbar(_cursor)`, `btn_minus_*` silbern; `btn_plus_*`, `btn_bigplus_*` (Statuspunkte verteilen) rot; `equipment_base` (Ausrüstungsansicht anderer Spieler) wie die Puppe. Übrige Blöcke (Gesichter, Gruppen-/Emotions-Symbole, Messenger) byte-gleich.
- **Aufräumen** (eigener Commit): 35 Dateien, die durch `[C-DESIGN-a]`/`[C-DESIGN-d]` unbenutzt wurden, entfernt (1,29 MB): `intro/login/{background_alpha,copyright,metin2_logo_1,metin2_logo_2}.sub` + `intrologin.dds`, `intro/loading/{00..23,gauge_empty,gauge_full,loading}.sub` + `introloading.dds`, `intro/select/select.jpg` + `select.sub`. **Geprüft vorher:** kein Verweis (auch nicht über Dateinamen allein, `ROOT_PATH`-Verkettungen oder `%`-Muster) in `cl:assets` (Python, Layouts, `.sub`, Texte) und im C++-Quelltext; `check_assets.py` danach: 0 neu fehlende Pfade, Login-/Lade-/Charakterwahl-Simulation läuft.
- **Nicht entfernt (nur Befund):** `intro/pattern/intro_background.dds` (1024², 512 KB) hat ebenfalls keinen Verweis, war aber schon vor dem Design unbenutzt – Entscheidung Projektinhaber.
- **Nicht geändert:** Sprachbilder in `locale/<xx>/ui/windows/` (Reiter „Status/Fertigk./Emotion/Auftrag“, Beschriftungen wie „Charakter-Status“, „verfügbar“ – je Sprache eigener Atlas `windows.dds`, 17 Sprachen) und `locale/<xx>/ui/select/name_*` – das wären Textbilder je Sprache; besser später durch Text (`TextLine`) ersetzen als 17 Atlanten neu zu zeichnen (eigener Schritt, s. TODO).

### Verifikation
- **Simulation** (kein echter Client): `/tmp/cdesign2/preview/b_fenster_{vorher_g,neu_g}_1280x720.png`, `g_inventar_zoom_{vorher,neu}.png`, `g_charakter_zoom_neu.png`.
- `check_assets.py --base d039575c` bzw. nach dem Aufräumen gegen `ecb9c9ae`: 0 neu fehlende Pfade, `.sub` 0 Fehler (1564 nach dem Aufräumen), 3 geänderte Bilder gleiche Größe **und** gleiches TGA-Format (Prüfung neu: Typ/Bittiefe/Alpha wie vorher). `gen_assets.py g` zweimal byte-gleich. Kein Python/C++ geändert.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Packs `ETC`, `metin2_patch_w21_etc`, `metin2_patch_dss_box` (bzw. `--all`); Sichtprüfung `client_design.md` Kap. 3.2 (`[C-DESIGN-g]`).

---

## `cl:[G-17]` — Zweitwährung „Won“

- **Zeit / Modell:** 27.12.2026 · Claude Sonnet 5.6 (Unteragent). Entscheidung Projektinhaber 27.12.2026 11:58: „G-17 Won“. Schließt den Teilstand aus `cl@cdf9b6e4` ab.
- **Umsetzung (`cl@4433309e`):** Schlüssel `MONETARY_UNIT_JUN` = `Won` in allen 17 `cl:assets/locale/locale/*/locale_game.txt`, direkt nach `MONETARY_UNIT0` (UTF-8, Tabulator, LF). `cl:assets/root/localeinfo.py` `NumberToSecondaryCoinString` zeigt die Einheit wie bei Yang (Punkt als Tausendertrennzeichen, Leerzeichen, Einheit); fehlt der Schlüssel (alter Pack `locale`), Rückfall `Won` statt `NameError`.
- **Schreibweise:** auch in `ru`, `gr` und `ae` lateinisch `Won` – vom Projektinhaber so benannt, keine gesicherte Transliteration erfunden (Yang steht dort als `янг`, `Yang`, `يانغ`).
- **Anzeige:** `de` „Preis: 120.000 Won“, `en` „Price: 120.000 Won“, `ru` „Цена: 120.000 Won“.
- **Prüfung:** Test mit den echten Funktionen `LoadLocaleFile`/`NumberToSecondaryCoinString`/`NumberToMoneyString` aus `localeinfo.py` je Sprache (17/17, 9 Beträge, mit und ohne Schlüssel); Schlüsselprüfung: je Sprache dieselben bekannten Lücken wie vorher, keine Kollision; `py_compile` ok, `pyflakes` unverändert. Kein Sichttest im echten Client (Windows/DirectX).
- ⚑ **Projektinhaber:** Packs `locale` und `root` neu bauen.

---

## `cl:[C-DESIGN-h]` — Stern und Drachen-Münze aus dem Logo

- **Zeit / Modell:** 27.12.2026 (Europe/Berlin) · Claude Opus 5.5 (Unteragent). Auftrag Projektinhaber 27.12.2026 12:55: „Kannst du im Client im zu noch den Stern aus dem StarWorld Logo an passenden Stellen einarbeiten und den goldenen Drachen aus dem Logo für die Itemshop Münze unten links nutzen?“
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`).
- **Commits:** `cl@f3071ec8` (Bilder, Layouts, `introloading.py`), `src@74add4b` (Werkzeuge), Doku.

### Stern
- **Quelle:** der orange-goldene Lichtstern im „A“ des Inhaber-Logos (`starworld2_logo_original.png`, Mitte ≈ x 462 / y 470). Er liegt **auf** den silbernen Strichen des „A“ und lässt sich nicht sauber freistellen (Buchstabe scheint durch) → **nachgezeichnet** (`src:tools/design/gen_assets.py` `logo_star`): 4-Punkt-Stern, lange waagrechte Flare-Arme, kürzere senkrechte, weiß-gelber Kern, Gold → Orange-Schein; Farben im Original gemessen (Kern `#fff8de`/`#ffde66`, Arme `#ffd66e`, Schein `#f08610`). Auf dunklem und mittelgrauem Grund geprüft; unter ca. 13×9 px wird er zum Punkt – deshalb überall ≥ 17×9 px.
- **Eingesetzt (sparsam, 4 Stellen):**
  1. **Titelleiste** aller `BoardWithTitleBar`-Fenster: Stern am **Anfang des roten Pinselstrichs** (der Strich „zündet“ am Stern wie die Flare-Linie unter dem Schriftzug) – `ETC/ymir work/ui/pattern/titlebar_left.tga`; RTL `locale/ae/ui/pattern/titlebar_right.tga` (gespiegelt, Stern rechts). Mitte/rechts unverändert (kein Konflikt mit dem Titeltext, nicht gekachelt).
  2. **Login: roter Knopf, Maus darüber** (Verbinden, Server-OK): kleiner Glanzstern auf der oberen Kante rechts – `intro/login/sw2_btn_red_02.tga` (88×21, gleiche Größe). Normal/gedrückt unverändert.
  3. **Ladebalken-Kopf:** neues Bild `intro/loading/sw2_gauge_star.tga` (31×21) als Kind `GageHead` in `uiscript/loadingwindow.py`; `root/introloading.py` setzt es in `__SetGage` an das Ende der Füllung (`70 + 336·p − 15`), `GetChild2` → fehlt das Kind (alter Pack), läuft alles wie vorher.
  4. **Itemshop-Münze:** Stern blitzt auf dem Goldring auf (s. u.).
- **Bewusst nicht** (geprüft, verworfen): Eckmarken der Fenster/ThinBoards (rote Marken sind schon das Motiv, Stern an jeder Ecke wirkt aufgesetzt; ThinBoard = jeder Tooltip), aktiver Reiter (`windows.dds` DXT3 – ein 4-px-Stern wird dort zu Blockrauschen), Charakter-/Reichswahl-Marker (es gibt dort keinen eigenen Auswahl-Marker; Lichtkreis/Reichsfarben aus `[C-DESIGN-d]` reichen), Inventar/Handel/Shop/Tooltip (Dateien des parallelen `[F-15]`, gesperrt).

### Itemshop-Münze (Taskleiste unten links)
- **Element:** `uiscript/taskbar.py` → `Gauge_Board` → `RampageGauge` (normal) und `RampageGauge2` (Maus darüber, `uitaskbar.py` `__RampageGauge_OverIn/OverOut`, Klick = `OnMouseLeftButtonUp` → `/in_game_mall`), je `ani_image` 40×40 bei x 8 / y 4, `delay 6`. Bilder `game/mall/00..16.sub` → Atlas `game/mall/mall.tga` (256×320, TGA Typ 2, 32 Bit); `10.sub` wird nicht benutzt. **Vorher** zeigten beide Zustände dieselbe drehende Metin2-Münze; einen Gedrückt-Zustand gibt es im Layout nicht (nicht hinzuerfunden).
- **Neu** (`gen_assets.py` `dragon_coin`/`mall_coin`): dunkle Scheibe mit Goldring (Licht von links oben, innere Fase), darauf der **goldene Drache aus dem Logo** (`_dragon_src.png`, Kopf + Mähne), dunkle Kontur unter dem Drachen und dunkler Außenrand für Lesbarkeit, glühendes Auge.
  - **Normal** (16 Bilder in den bestehenden Rechtecken `00..16`, Geometrie unverändert): Glanzband läuft einmal schräg über die Münze, danach blitzt der Stern auf dem Ring rechts oben auf, Rest ruhig.
  - **Maus darüber:** 8 **neue** Bilder im freien Bereich von `mall.tga` (Zeilen 160–239, vorher leer) + neue `game/mall/sw2_over_0..7.sub`; Ring in `--gold-hi`, Drache heller, warmer Schein innen, Stern pulsiert. `RampageGauge2` in `uiscript/taskbar.py` **und** `locale/ae/ui/taskbar.py` zeigt jetzt diese 8 Bilder. Größe, Lage, Klickfläche unverändert.
  - Übrige Pixel von `mall.tga` byte-gleich. **Nicht geändert:** Saison-Layouts `taskbar_easter/haloween/valentine.py` (eigene Saison-Bilder `easter_2012_*`, `shop_button_kuerbis*`, `herz*`).

### Verifikation
- `gen_assets.py <out> h`: deterministisch; gegen den Repo-Stand geprüft – außer den 5 beabsichtigten Bildern alle mit erzeugten Dateien (Knöpfe, Titelleiste Mitte/rechts, `ae` links/Mitte) byte-gleich.
- `check_assets.py … --base e1ed9251`: Formatfehler 0, 0 **neu** fehlende Pfade (neue `.sub`/TGA werden über die Layouts gefunden), `.sub` 1572 geprüft, 0 Rechtecke außerhalb; geänderte Bilder gleiche Größe und gleiches TGA-Format. `py_compile` der 4 geänderten Python-Dateien.
- **Simulation** (Pillow-Nachbau, **kein echter Client**): `/tmp/cdesign3/preview/` – `h_titel_{vorher,neu}_zoom.png`, `h_taskbar_{vorher,neu,neu_over}_zoom.png`, `h_taskbar_{vorher,neu}_1280x720.png`, `h_zustaende.png` (Titelleiste/Knopf vorher-neu, alle Münzbilder, Ladebalken-Kopf), `loading0_1920x1080.png`, `loading2_1280x720.png` (vorher: `vorher_loading*.png`), `login_neu_login_1280x720.png`.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Packs `ETC`, `uiscript`, `locale`, `root` neu bauen; Sichtprüfung `client_design.md` Kap. 3.2 (`[C-DESIGN-h]`).
- Folgeschritt möglich (nicht gemacht, Dateien von `[F-15]`): Stern als Akzent im Itemshop-/Won-Bereich von Inventar/Handel – erst nach Abschluss von `[F-15]` und nur auf Wunsch.

---

## `cl:[F-15]` — Won als zweite Geldbörse (Client)

- **Zeit / Modell:** 27.12.2026 · Claude (Unteragent), Teil e von `[F-15]` (Server a–d: `src:Documents/DONE.md` „`[F-15]` — Won als zweite Geldboerse“). Entscheidungen Projektinhaber 27.12.2026: „Als eigene Geldbörse“, Umtausch 100.000.000 Yang ↔ 1 Won beim Lagerverwalter (beide Richtungen), „Won Preise auch möglich als Angabe bei Spielerläden bspw 10 won 5000000 Yang etc, und auch im handelfenster“.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`). Aufgesetzt auf den Stand nach `cl:[C-DESIGN-h]` (`cl@b917b858`, `src@afd6a8d`), nichts davon überschrieben.
- **Commits:** `src@50ec5b0` (C++), `src@71b699b` (Werkzeuge), `cl@aaf80883` (Python, Layouts, Bild, Texte), Doku.
- **Abgrenzung:** `MONETARY_UNIT_JUN` („Won“, `[G-17]`) ist die Einheit; die alte ShopEx-„Zweitwährung“ (Gegenstand) bleibt unverändert und unbenutzt.

### C++ (`src:src/UserInterface/`)
- `Packet.h`: `POINT_WON = 138`; `ExchangeSub::CG::WON_ADD` (6), `GC::WON_ADD` (8), `GC::LESS_WON` (9); `ShopSub::GC::NOT_ENOUGH_WON` (12); `TShopItemTable.won_price` (17 Byte). `GameType.h`: `TShopItemData.won_price` (47 Byte). Größen und Nummern mit dem Server verglichen: identisch (Prüfprogramm mit den echten Headern).
- Python-Module: `player.GetWon()`, `player.WON`, `player.WON_MAX` (999999) · `exchange.GetWonFromSelf/GetWonFromTarget()`, `net.SendExchangeWonAddPacket(won)` · `shop.GetItemWonPrice(slot)`, `shop.AddPrivateShopItemStock(win, slot, disp, yang[, won])` (5. Argument optional), `shop.GetPrivateShopItemWonPrice(win, slot)`.
- Empfang: `GC::WON_ADD` → Handelsfenster aktualisieren; `GC::LESS_WON` → nur `Tracef` (wie Yang, die Oberfläche prüft vorher selbst); `NOT_ENOUGH_WON` → `OnShopError("NOT_ENOUGH_WON")`. Won-Änderungen (`PLAYER_POINT_CHANGE` 138) laufen über den vorhandenen `__RefreshStatus` → Inventar.

### Oberfläche (`cl:assets/`, Phase-2-Stil: dunkle Tafeln, Silbertext, Gold für Geld)
- **Symbol** `ETC/ymir work/ui/game/windows/sw2_won_icon.tga` (16×16, 32 Bit, eigene Zeichnung: Goldrand `#d7a64a`/`#f0c46a`, roter Kern `#c8231b`, fünfzackiger Goldstern; Erzeuger `src:tools/design/gen_won_icon.py`, deterministisch). Klar unterscheidbar von der Yang-Münze.
- **Inventar** (`uiscript/inventorywindow.py` und RTL `locale/ae/ui/inventorywindow.py`): Fenster 565 → **587 px** (y = `SCREEN_HEIGHT - 37 - 587`), Yang-Zeile eine Zeile höher, darunter **Won-Zeile** (`Won_Slot`, `Won_Icon`, `Won`) im selben Feld `parameter_slot_05`; Tooltip `INVENTORY_WON_TOOLTIP`. `uiinventory.py` (`GetChild2`, alte Layouts laufen weiter) zeigt `1.234 Won`. Kein Fallenlassen/Ziehen von Won.
- **Handel** (`uiscript/exchangedialog.py`, 167 → **188 px**): je Seite unter dem Yang-Feld ein Won-Feld mit Symbol (`Owner_Won`/`Target_Won`, `parameter_slot_02`); Klick auf das eigene Feld öffnet einen zweiten `PickMoneyDialog` (Titel `EXCHANGE_WON`, höchstens 6 Stellen und der eigene Bestand; ohne Won Hinweis `EXCHANGE_NO_WON`; wie Yang nur einmal je Handel → `EXCHANGE_CANT_EDIT_MONEY`). `uiexchange.py`.
- **Privatladen-Preis** (neu `uiscript/priceinputdialog.py`, `uiCommon.PriceInputDialog`): zwei Felder Won (6 Stellen) und Yang (9 Stellen) mit Symbolen, Tab wechselt, Zeile „Verkaufspreis: 10 Won 5.000.000 Yang“; `uiprivateshopbuilder.py` nimmt beide Teile (mindestens einer > 0 → sonst `PRIVATE_SHOP_PRICE_EMPTY`; Won ≤ 999.999 → sonst `PRIVATE_SHOP_WON_TOO_HIGH`), letzter Won-Preis je Gegenstand nur für die Sitzung (die Server-Preisliste kennt nur Yang).
- **Preise anzeigen:** `localeInfo.NumberToWonYangString(won, yang)` – „10 Won 5.000.000 Yang“, Teile mit 0 entfallen („3 Won“, „5.000.000 Yang“). Tooltip im Laden (`uitooltip.SetShopItem`, Farbe `HIGH_PRICE_COLOR` gold), Vorschau im Laden-Aufbau (`SetPrivateShopBuilderItem`), Kauffrage (`uishop.AskBuyItem`).
- **Texte** (alle 17 `locale_game.txt`, de/en echt, übrige Englisch, `ae` LTR-Text wie die übrigen Schlüssel dort): `EXCHANGE_WON`, `EXCHANGE_NO_WON`, `SHOP_NOT_ENOUGH_WON` (+ `SHOP_ERROR_DICT`), `PRIVATE_SHOP_WON_TOO_HIGH`, `PRIVATE_SHOP_PRICE_EMPTY`, `INVENTORY_WON_TOOLTIP`.

### Prüfung (Linux)
- `py_compile` aller 11 geänderten/neuen Python-Dateien ok; `pyflakes` (root, uiscript, ae/ui): 844 Meldungen vorher wie nachher, **keine neue** (Vergleich ohne Zeilennummern).
- Schlüsselprüfung (`keycheck_all.py`, 17 Sprachen): je Sprache +6 Schlüssel, Referenzen 759 → 765, Befunde unverändert 41 (bekannte Lücken `LOGIN_FAILURE_TIMEOUT`, `TOOLTIP_NEXT_SKILL_LEVEL_3`, `ae`-Tiling), keine Kollision.
- `check_assets.py … --base HEAD`: Formatfehler 0, 99 uiscript-Dateien (neu `priceinputdialog.py`), **0 neu fehlende** Bildpfade, `.sub` 1.572 geprüft; neues TGA Typ 2, 32 Bit, 8 Bit Alpha.
- **Paketgrößen** Client ↔ Server (Prüfprogramm mit den echten Headern, gcc/clang): `TShopItemTable` 17 (`won_price` @13), `TShopItemData` 47 (@43), `TPacketGCShopUpdateItem` 48, ShopEx-Reiter 1.913, `TPacketCGMyShop` 38, Handel 13/50, Punkte 1.024, `PLAYER_POINT_CHANGE` 17, `POINT_WON` 138, Unterbefehle 6/8/9/12 – identisch (`TPacketGCShopStart` 1.880 im Client = Server 1.884 ohne `owner_vid`, Bestand).
- Die Server-Tests (Testclient: Umtausch, Handel, Privatladen) prüfen dieselben Pakete, die dieser Client sendet/liest (`src:Documents/DONE.md` „`[F-15]`“).
- **Simulation** (Pillow-Nachbau, **kein echter Client**, `src:tools/design/preview.py won`): `/tmp/f15/preview/won_{vorher,neu}_1280x720.png`, `won_neu_1920x1080.png`, `won_inventar_{vorher,neu}_zoom.png`, `won_dialoge_neu_zoom.png` (Handel mit Won je Seite, Preisdialog, Tooltip „Kaufpreis: 10 Won 5.000.000 Yang“). Eingabefelder zeigt die Simulation leer (Editline-Text nicht nachgebaut).
- **CI** `ki` (Lauf `52111688090`, `src@71b699b`): grün; nur die 2 bekannten fremden Warnungen (FreeType C4005, CMake-Hinweis `vendor/mio`).

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** neue `Metin2.exe` (CI-Artefakt) **zusammen mit** dem neuen Server; Packs `root`, `uiscript`, `locale`, `ETC` neu bauen; Sichtprüfung `client_design.md` Kap. 3.2 (`[F-15]`).
- Nicht im Umfang: Won im Lager, NPC-Läden mit Won, Website-Anzeige (Server-TODO `[F-15-1]`…`[F-15-5]`).

---

## `cl:[F-17]` — Yang-Eingabe mit k, kk, kkk

- **Zeit / Modell:** 27.12.2026 · Claude (Unteragent). Auftrag Projektinhaber 27.12.2026 15:53: „füge Funktion hinzu um Yang auch anderweitig einzugeben, bspw statt 1000 = 1k, 10000 = 10k, 100000 = 100k, 1000000 = 1kk, …, 1000000000 = 1kkk, usw“
- **Branch:** nur `ki`, `main` unberührt. Nur Client, **kein C++** (keine neue `Metin2.exe` nötig, kein CI-Lauf).
- **Commits:** `cl@d8c128e3` (Python, Layout, Texte), `src@cbcc3b8` (Tests), Doku.

### Stellen mit Yang-Eingabe
| Stelle | Dialog | Stand |
|---|---|---|
| Yang fallen lassen (Inventar) | `uipickmoney.PickMoneyDialog` | k-Eingabe (`uiinventory.py` unverändert) |
| Handel: Yang anbieten | `PickMoneyDialog` | k-Eingabe (`uiexchange.py` unverändert) |
| Privatladen: Preis | `uiCommon.PriceInputDialog`, Feld Yang | k-Eingabe |
| Gildenkasse einzahlen/abheben | `PickMoneyDialog` | k-Eingabe; Server lehnt beides weiterhin ab (früher Ausstieg in `GuildSub_DepositMoney`/`WithdrawMoney`) |
| Lager-Yang | `PickMoneyDialog` in `uisafebox.py` | vorbereitet (Titel gesetzt); Feld ist in der Oberfläche nicht angeschlossen |
| Itemshop-Lager (Mall) | – | keine Yang-Eingabe |
| `uiCommon.MoneyInputDialog` | – | seit `[F-15]` ohne Aufrufer, unverändert |

Nicht geändert (kein Yang-Betrag oder nicht vom Client auszuwerten): Won-Felder (Handel, Preisdialog; höchstens 999.999, nur Ziffern), Stapel teilen, Gildenerfahrung, Drachengeist, Quest-Eingaben (`input()`, z. B. Won-Umtausch beim Lagerverwalter = Anzahl Won; Feilschen in `new_quest_lv75.quest` liest die Zahl im Server mit `tonumber`, dort also weiter nur Ziffern).

### Regeln (`assets/root/moneyinput.py`, `ParseMoney`)
- Ohne k: Ziffern (`1000000`) oder Dreiergruppen mit einheitlichem Trennzeichen `.` `,` Leerzeichen (`1.000.000`); `1.5` ist ungültig.
- Mit k (`k`, `kk`, `kkk` …, Groß/klein egal, je k ×1.000): einzelnes `.`/`,` ist Dezimalzeichen (`1.5k` = 1.500, `2,5kk` = 2.500.000). Das Ergebnis muss ganzzahlig sein. **Mehrdeutig = ungültig:** genau drei Nachkommastellen nach 1–3 Ziffern ohne führende 0 (`1.000k`, `1,500kk`).
- Leerzeichen außen und vor dem k erlaubt; Vorzeichen, andere Buchstaben, leere Eingabe werden abgewiesen.
- Höchstwert **1.999.999.999** (`GOLD_MAX` 2.000.000.000 wie Server `length.h`; der Client hatte bisher keine Konstante).

### Oberfläche
- Geld-Dialog: Ob Yang eingegeben wird, entscheidet der Fenstertitel (`PICK_MONEY_TITLE`, `EXCHANGE_MONEY`, `GUILD_DEPOSIT`, `GUILD_WITHDRAW`). Dann 200×119, Textmodus, 16 Zeichen, Bestand mit Tausenderpunkten, Vorschau „= 1.000.000 Yang“ (bei mehr als vorhanden „(max.)“ – wird wie bisher auf den Bestand gekürzt; ungültig „= ?“). Sonst unverändert 170×90, nur Ziffern. Das Eingabefeld ist jetzt eine `slotbar` statt `Parameter_Slot_02` (`uiscript/pickmoneydialog.py`).
- Die frühere Zeichengrenze (7 Stellen beim Fallenlassen/Handel = höchstens 9.999.999) entfällt für Yang; Grenze ist der eigene Bestand.
- Preisdialog: Yang-Feld im Textmodus, Zeile zeigt den ausgewerteten Preis; Preise jetzt bis 1.999.999.999 (vorher 9 Stellen). Die Server-Grenze „Bestand + alle Ladenpreise < 2.000.000.000“ gilt unverändert.
- Ungültig oder zu groß: Chat-Meldung `MONEY_INPUT_INVALID` / `MONEY_INPUT_TOO_LARGE`, Dialog bleibt offen (alle 17 `locale_game.txt`, de/en echt, sonst Englisch).

### Prüfung (Linux, kein echter Client)
- `tools/python/test_moneyinput.py`: 89 Fälle, alle grün.
- Ablaufprobe beider Dialoge mit Attrappen für die Client-Module (`/tmp/f17/smoke.py`): Modus, Größe, Vorschau, Ergebnis wie oben.
- `py_compile` ok, `pyflakes` keine neue Meldung; `keycheck_all.py` unverändert 41 Befunde; `check_assets.py … --base HEAD`: Formatfehler 0, 0 neu fehlende Bildpfade.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** Packs `root`, `uiscript`, `locale` neu bauen; Sichtprüfung: Fallenlassen, Handel, Privatladen-Preis (Tastatur inkl. `.`/`,`, Layout des breiteren Dialogs), Stapel teilen unverändert.

---

## `cl:[F-16]` — Inventar mit 4 Seiten (Client)

- **Zeit / Modell:** 27./28.12.2026 · Claude (Unteragent). Auftrag Projektinhaber 27.12.2026 15:53: „Erweiterte auf 4 Inventarseiten …“. Server-Teil und Feldaufteilung: `src:Documents/DONE.md` „`[F-16]` — Inventar mit 4 Seiten“ (m2dev-server-src).
- **Branch:** nur `ki`, `main` unberührt (cl-src `1fa22c8`, cl `565a4a0`). `[F-15]` (Won-Zeile), `[C-DESIGN-h]` (Stern, Münze) und `[F-17]` (k-Eingabe, `root/uicommon.py` nicht angefasst) bleiben unverändert.
- **Commits:** `src@003bd3c` (C++), `src@910ad20` (Werkzeuge), `cl@ad34f9a1` (Python, Layouts, Texte), Doku.

### C++ (`src:src/UserInterface/`)
- `GameType.h` Z. 41: `c_Inventory_Page_Count` 2 → **4** (`c_ItemSlot_Count` 180); Z. 121/122: `c_DragonSoul_Equip_Reserved_Count` = 0 (wie Server `DRAGON_SOUL_DECK_RESERVED_MAX_NUM` 0). Daraus: Ausrüstung 180..211, Drachenstein 212..223, Gürtel 224..239, `c_Inventory_Count` 240. `static_assert` Z. 139–143 (gleiche Werte wie Server, alles < 255).
- `PythonPlayerModule.cpp` Z. 2080: neue Konstante `player.INVENTORY_PAGE_COUNT` (4). `player.EQUIPMENT_SLOT_START`, `item.EQUIPMENT_BELT`, `item.BELT_INVENTORY_SLOT_START`, `player.DRAGON_SOUL_EQUIPMENT_SLOT_START` leiten sich ab.
- Paketformate unverändert (Feldnummern als `TItemPos.cell` WORD bzw. Schnellleiste BYTE < 255).

### Oberfläche (`cl:assets/`)
- `uiscript/inventorywindow.py` und `locale/ae/ui/inventorywindow.py`: zwei große Reiter (78 px) → **vier kleine Reiter I, II, III, IV** (`tab_button_small_0x.sub`, 32×19 – dieselben Phase-2-Bilder wie die Ausrüstungs-Reiter I/II: dunkel, silberne Ziffern, aktiv mit rotem Strich) bei x = 10/51/93/134, y wie vorher (33 + 191); Fensterhöhe unverändert 587 (Won-Zeile `[F-15]` und Titelstern `[C-DESIGN-h]` bleiben). `EQUIPMENT_START_INDEX` = `player.EQUIPMENT_SLOT_START` statt fest 90 (auch `beltinventorywindow.py`, dort ungenutzt).
- `root/uiinventory.py` Z. 313 ff.: Reiter per Schleife über `player.INVENTORY_PAGE_COUNT`, `SetInventoryPage` löst alle anderen Reiter (vorher `1-page`). Seitenrechnung (`inventoryPageIndex * INVENTORY_PAGE_SIZE`) war schon allgemein; Ziehen/Ablegen zwischen Seiten, Schnellleiste, Handel, Laden, Lager arbeiten mit der globalen Feldnummer.
- `root/uiselectitem.py` Z. 83: Auswahl „Stein einsetzen“ über alle 4 Seiten (vorher `INVENTORY_PAGE_SIZE*2`).
- Texte `INVENTORY_PAGE_BUTTON_TOOLTIP_3/_4` in allen 17 `locale_interface.txt` (Muster der vorhandenen 1/2: „3. Inventar“, „4. Inventory“, `fr` „3e inventaire“, `it` „3° Inventario“, `br` „Inventário III/IV“).
- Keine Tastenkürzel für Seiten vorhanden (unverändert). `game.py` Strg+J sucht Reittier-Gegenstände weiter nur auf Seite 1 (wie vorher).

### Prüfung (Linux, kein echter Client)
- `py_compile` ok; `pyflakes` (root, uiscript, locale): 844 Meldungen vorher wie nachher, **keine neue**; `keycheck_all.py` unverändert 41 Befunde; Tooltips 3/4 in 17/17 Sprachen; `check_assets.py … --base HEAD`: Formatfehler 0, 0 neu fehlende Bildpfade, `.sub` 1.572 geprüft (keine neuen Bilder).
- Server-Tests mit dem Testclient prüfen dieselben Felder, die dieser Client sendet (Seiten 3/4, Ausrüstung 180 ff., Gürtel 224 ff., Schnellleiste).
- **Simulation** (Pillow-Nachbau, `src:tools/design/preview.py inv4`) → `/tmp/f16/preview/`: `inv4_vorher_1280x720_seite1.png`, `inv4_neu_{1280x720,1024x768,1920x1080}_seite{1,3,4}.png`, `inv4_reiter_{vorher,neu_*}_zoom.png`, `inv4_neu_1280x720_fenster.png`; Fenster passt bei 1024×768 (x 848, y 144) und 1280×720 (x 1104, y 96).
- **CI** `ki` (Lauf `52131255154`, `src@910ad20`): grün; nur die 2 bekannten fremden Warnungen.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** neue `Metin2.exe` (CI-Artefakt) und Packs `root`, `uiscript`, `locale` **nur zusammen mit dem neuen Server** (`[F-16]`, Migration vorher); Sichtprüfung `client_design.md` Kap. 3.2 (`[F-16]`).

---

## `cl:[C-DESIGN-i]` — Knöpfe wachsen mit ihrem Text

- **Zeit / Modell:** 28.12.2026 · Claude (Unteragent). Auftrag Projektinhaber 28.12.2026 13:31: „füge zur arbeit hinzu: in Feldern die geklickt werden können, bspw. bestätigen, etc. das Feld soweit dynamisch erweitern, dass der Text da drinne nicht übersteht, um ein sauberes Design beizubehalten“. Bekanntes Beispiel: „Annehmen“ im Handelsfenster (`[F-15]`-Vorschau).
- **Branch:** nur `ki`, `main` unberührt (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`). `[F-15]`, `[F-16]` (`uiinventory.py`/Inventar-Layouts nicht angefasst), `[F-17]` und `[C-DESIGN-a…h]` bleiben unverändert.
- **Commits:** `src@79373b9` (C++, Werkzeuge), `cl@492cedbc` (Python, Layouts), Doku.

### Mechanismus
- **C++** (`src:src/EterPythonLib/PythonWindow.cpp`, `.h`, `PythonWindowManagerModule.cpp`, `src:src/EterLib/GrpImageInstance.cpp`, `.h`): `CButton::SetStretchWidth(width)` – der Knopf ist mindestens so breit (auch nach `SetUp/Over/Down/DisableVisual`, `ApplyVisualSize`); `CButton::OnRender` zeichnet dann `RenderStretched`: **linke und rechte Bildhälfte unverändert** (Ecken, Rand, Glanzstern des roten Login-Knopfs), dazwischen wird ein Streifen aus der Bildmitte (höchstens 8 px, ¼ der Bildbreite) wiederholt – für **alle Zustände** (normal/über/gedrückt/gesperrt, Radio-/Umschaltknöpfe), ohne neue Bilder. Die Phase-2-Knöpfe (`[C-DESIGN-c]`, `gen_assets.button`) sind waagerecht gleichförmig (senkrechter Verlauf, Rand, Haarlinie, roter Strich), daher keine sichtbare Naht. Neu `CGraphicImageInstance::RenderHorizontalPart` (Teilstreifen, gleiche Vertex-Art wie `OnRender`). Python: `wndMgr.SetButtonStretchWidth(hWnd, width)` (0 = aus), `wndMgr.GetButtonVisualWidth(hWnd)`. Passt der Text, wird nichts gestreckt (Zeichnen wie vorher).
- **Python** (`cl:assets/root/ui.py`): `Button.SetText` → `FitToText`: misst die Beschriftung (`TextLine.GetTextSize`, also die echte Schrift des Knopftextes – Tahoma 12 aus `UI_DEF_FONT`), braucht der Text + je Seite `BUTTON_TEXT_PAD` (3 px) mehr als das Bild, wächst der Knopf um die fehlenden Pixel (gerade Zahl, Text bleibt mittig). **Wachstumsrichtung:** mittig um die alte Mitte (`SetPosition` merkt die Lage, `GetLocalPosition` liefert sie unverändert zurück; links-, rechts- und mittig ausgerichtete Knöpfe), innerhalb des Elternfensters (Randabstand höchstens `BUTTON_EDGE_MARGIN` 6 px = Board-Rahmen 4 px + Luft). **Zeilen:** nach jedem geladenen Layout `FitButtonRows(parent)` – Knöpfe einer Zeile werden gegen Nachbarn (andere Knöpfe, Bilder, Felder, Beschriftungen) verteilt: erst jeder mittig, sonst die Gruppe zwischen zwei Hindernissen um ihre gemeinsame Mitte (Abstände wie vorher, notfalls 2 px). Sich vorher schon überdeckende Knöpfe gelten als Alternativen (z. B. Shop Kaufen/Verkaufen ↔ Laden schließen) und werden getrennt verteilt; eine Beschriftung, die schon vorher in den ersten Knopf ragt, ist die linke Grenze. **Notfall** (Platz reicht auch so nicht): `SetMaxWidth` – die gewachsenen Knöpfe teilen sich den Rest, Text mit „...“ gekürzt, voller Text im Tooltip (nur wenn der Knopf keinen eigenen Tooltip hat). `GetButtonShortfall(parent)` meldet fehlende Pixel für Dialoge, die sich verbreitern. **Spätere Texte:** jedes `SetText` (Sprachwechsel, `QuestionDialog.SetAcceptText`, Fertigkeitsgruppen) misst neu und verteilt die Zeile neu; kürzerer Text → Knopf wieder in Bildgröße. **RTL (`ae`):** `LoadDefaultData` spiegelt gewachsene Knöpfe mit der Bildbreite, das Wachsen ist symmetrisch. **Ohne neue `Metin2.exe`** (`wndMgr` ohne `SetButtonStretchWidth`) bleibt alles wie vorher.
- Code-Knöpfe, die selbst nebeneinander gelegt werden: `Button.SetGrowRight()` (wächst nur nach rechts).

### Sonderfälle
| Stelle | Datei(en) | Änderung |
|---|---|---|
| Handel „Annehmen“ | `uiscript/exchangedialog.py` | Knopf von x 85/y 101 (1 px neben dem Annahme-Licht, Rand 2 px) in die Won-Zeile: x 79, y 122 (mittig im freien Bereich rechts vom Won-Feld); unsichtbarer Container `Owner` 130 → 138 px (bis 8 px vor den Tafelrand). Licht bleibt in der Yang-Zeile |
| Gildenzeichen-/Musikliste | `uiscript/marklistwindow.py`, `musiclistwindow.py` | 170 → 200 px wie schon `locale/ae/ui/musiclistwindow.py` (3 Knöpfe „OK/Abbruch/Aktualisieren“) |
| Spieloptionen | `root/uigameoption.py` | reicht der Platz nicht (ru, gr: PvP-Modus-Zeile), wird der Dialog um die fehlenden Pixel breiter (Fenster, Board, Titelleiste) |
| Zielfenster | `root/uitarget.py` `__ArrangeButtonPosition` | Abstand nach dem breitesten Knopf (vorher fest 68 px), Fensterbreite entsprechend |
| Chatprotokoll-Filter | `root/uichat.py` | Knöpfe wachsen nach rechts, Abstand nach echter Breite (vorher fest 48 px) |
| Gruppe Erfahrungsverteilung | `root/uiparty.py` | Menü mindestens breitester Knopf + 18 px (vorher fest 106) |
| Verbindungstafel (Login) | `root/intrologin.py` | nach dem Setzen des Servernamens „Wählen“ neu verteilen |

### Überläufe (statisch, `src:tools/design/button_fit.py`, alle 99 Layouts + `ae`-Layouts + Code-Knöpfe, 17 Sprachen)
| Sprache | Knöpfe mit Überlauf vorher | nachher: wächst, Text ganz | nachher: gekürzt + Tooltip | nur im seltenen Fall* |
|---|---|---|---|---|
| ae | 45 | 39 | 4 | 2 |
| br | 40 | 37 | 0 | 3 |
| cz | 38 | 36 | 0 | 2 |
| de | 72 | 69 | 0 | 3 |
| dk | 38 | 36 | 0 | 2 |
| en | 25 | 24 | 0 | 1 |
| es | 60 | 57 | 0 | 3 |
| fr | 69 | 66 | 1 | 2 |
| gr | 80 | 75 | 2 | 3 |
| hu | 58 | 55 | 0 | 3 |
| it | 69 | 67 | 0 | 2 |
| nl | 67 | 62 | 2 | 3 |
| pl | 30 | 29 | 0 | 1 |
| pt | 58 | 56 | 1 | 1 |
| ro | 50 | 49 | 0 | 1 |
| ru | 89 | 84 | 2 | 3 |
| tr | 31 | 29 | 0 | 2 |
| **Summe** | **919** | **870** | **12** | **37** |

Nachher steht **kein Text mehr über**; Konflikte (Überdeckung von Nachbarn, aus dem Fenster ragend) nach dem Wachsen: **0**. \* Fertigkeitsseite mit drei Gruppen-Reitern (noch keine Gruppe gewählt **und** Reiten verfügbar): 3 × 43 px vor der Punkteanzeige, die Reiter teilen sich 138 px.

Gekürzt (Platz reicht trotz Wachsen nicht, voller Text im Tooltip): Gilden-Fertigkeiten Knopf `Heal_GSP_Button` (`GUILD_SKIlL_HEAL_GSP`, de „Aufladen“ passt; `guildwindow_guildskillpage.py`, zwischen Kraftanzeige und Seitenrand höchstens 107 px: ae, fr „Récupérer un Esprit de Dragon“ 174 px, gr, nl, pt); Fertigkeitsseite Reiten-Reiter (ae, gr, nl, ru) bzw. ru „Умственный“ neben „Исскуство наездника“; Gildenkrieg-Typ `NormalButton` (`GUILD_WAR_NORMAL`) nur `ae` (84 statt 95 px, `declareguildwardialog.py`/`acceptguildwardialog.py`).

Metrik: **Wine-Tahoma** (`fonts-wine`, metrisch kompatibel zu MS Tahoma) 12 px über FreeType (Pillow, gehintete Vorschübe wie `GrpFontTexture` mit `FT_Set_Pixel_Sizes(…, 12)`); Griechisch fehlt in Wine-Tahoma → DejaVu Sans × 0,912 (Breitenverhältnis lateinisches Alphabet). Erwartete Abweichung zum Client ±1 px – der Rand von 3 px je Seite fängt das ab. Texte, die der Code ersetzt (Registrieren, Fertigkeitsgruppen je Klasse als Szenarien, Gruppenanfrage „Annehmen/Ablehnen“, Popup, Servername), sind in `button_fit.py` (`DYN`, `SCENARIOS`, `DYN_TEXT`) mit Quelle vermerkt.

Nebenbefund (nicht geändert, keine Knöpfe): zu lange **Beschriftungen** links neben Knopfzeilen (z. B. Spieloptionen ru „Цвет имен…“, „блокирова…“; gr „Εφαρμογή PvP“) und lange Fenstertitel (Gildenzeichen-Liste „Gildenzeichen registrieren“ in Cinzel) ragen schon vorher über – eigener Schritt, falls gewünscht. → umgesetzt in `[C-DESIGN-j]`.

### Prüfung (Linux, kein echter Client)
- `button_fit.py` (oben); Rauchtest `root/ui.py` mit nachgebautem `wndMgr` (Geometrie wie `CWindow::UpdateRect`, `/tmp/cdesign4/smoke_ui.py`): Laden von Handel, Listen, Spieloptionen, Frage-Dialog, Shop in de/ru/nl – Breiten/Verschiebungen gleich der statischen Rechnung; spätes `SetAcceptText` wächst und schrumpft wieder; Kürzen + Tooltip und Zurücksetzen.
- `py_compile` ok; `pyflakes` je geänderter Datei gleiche Meldungen wie vorher (keine neue); `keycheck_all.py` unverändert 41 Befunde (gleiche Ausgabe wie `HEAD`); `check_assets.py … --base HEAD`: Formatfehler 0, 0 neu fehlende Bildpfade, keine neuen/geänderten Bilder.
- **Simulation** (Pillow-Nachbau, `src:tools/design/preview.py i`, `SW2_PREVIEW_OUT=/tmp/cdesign4/preview`, Knopftext Wine-Tahoma, Streckung wie `RenderStretched`) → `/tmp/cdesign4/preview/`: `i_handel_{de,ru,nl}_{vorher,neu}.png` (Handel, Gruppenanfrage, Eingabe-/Geld-Dialog), `i_login_{de,ru,fr}_*`, `i_shop_lager_{de,ru}_*` (NPC-/Privatladen, Lager, Gildenzeichen-Liste), `i_optionen_{ru,de}_*`, `i_gilde_{ru,de}_*`, `i_auswahl_{ru,de}_*` (Charaktererstellung, Reichswahl), `i_fertigkeiten_{ru,de,nl}_*`, `i_ziel_{de,ru}_*`, `i_zustaende_zoom.png` (normal/über/gedrückt 1:1 und gestreckt).
- **CI** `ki` (Lauf `52300106961`, `src@79373b9`): grün; nur die bekannten fremden Warnungen (FreeType `C4005 WIN32_LEAN_AND_MEAN`, Node-Hinweise beim Hochladen) – wie Lauf `52131255154`.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** neue `Metin2.exe` (CI-Artefakt, Pflicht – ohne sie wächst nichts) und Packs `root`, `uiscript` neu bauen; Sichtprüfung nach `client_design.md` Kap. 3.2 (`[C-DESIGN-i]`).

## `cl:[C-DESIGN-j]` — Beschriftungen und Fenstertitel passen

- **Zeit / Modell:** 28.12.2026 · Claude (Unteragent). Auftrag Projektinhaber 28.12.2026 14:42 auf den Nebenbefund aus `[C-DESIGN-i]` („Ein paar Beschriftungen neben Knopfreihen und manche Fenstertitel stehen schon länger über, zum Beispiel die Spieloptionen in Russisch. Das sind keine Knöpfe. …“): „setzte um und korrigiere.“
- **Branch:** nur `ki`, `main` unberührt (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`). `[F-18]` (`root/uiexchange.py`, `exchangedialog*.py`, `tools/design/preview.py`) nicht angefasst; kein C++ geändert (keine neue `Metin2.exe` nötig für diesen Schritt).
- **Commits:** `cl@8c81f6e8` (Python), `src@7f7ebd3` (Werkzeuge), Doku.

### Mechanismus (`cl:assets/root/ui.py`, reine Rechnung auch von `src:tools/design/label_fit.py` genutzt)
- **1. Einfache Dialoge werden breiter** (bevorzugt): `PythonScriptLoader.LoadScriptFile` ruft für die Layouts in `LABEL_WIDEN_LAYOUTS` vor dem Erzeugen der Fenster `WidenScriptForLabels(Body)` → `WidenLayoutForLabels`: misst jede Beschriftung (unsichtbare `TextLine`, Schrift wie im Layout) gegen ihren Nachbarn in Leserichtung (Knopf, Feld, Schieber …, mit Bildgrößen aus einer unsichtbaren `ImageBox`), gegen ihr Feld (Beschriftung vor dem Passwortfeld) und gegen den Board-Rand (4 px); Titel (`board_with_titlebar`, Text in `titlebar`) gegen Titelleiste − 38 px in der **Titelschrift** (Cinzel bleibt). Fehlen Pixel, rückt alles rechts der Trennlinie (linke Kante des ersten Nachbarn) um sie nach rechts; Behälter, die die Linie kreuzen (Fenster, Board, Titelleiste, Halter-Fenster), werden breiter; mittige Elemente bleiben mittig; bei Titeln/mittigen Zeilen liegt die Linie in der Fenstermitte. In LTR gerechnet – `LoadDefaultData` spiegelt das Ergebnis für `ae`.
- **Danach** verteilen die Knöpfe ihre Zeilen wie in `[C-DESIGN-i]` (Beschriftung = linke Grenze); die Spieloptionen verbreitern sich weiter, wenn den Knöpfen noch Platz fehlt.
- **2. Notfall „...“ + Tooltip:** `FitLabels(parent)` nach jedem Layout (nach `FitButtonRows`): ragt eine Beschriftung in einen sichtbaren Nachbarn (auch Inhalt unsichtbarer Halter-Fenster) oder über ihr sichtbares Elternfenster (Board/ThinBoard −4 px, Bild/Feld/Knopf/Leiste ≥ 24 px, nur wenn der Text darin steht), kürzt `TextLine.SetMaxWidth` mit „...“ (Binärsuche, Luft 3 px) und legt eine unsichtbare Fläche `_TextHover` (Flag `attach`: Ziehen bewegt das Fenster wie vorher) mit dem vollen Text als Tooltip darüber. Späteres `SetText` hebt die Kürzung auf (Platzhalter wie „999“ werden ohnehin vom Code ersetzt und nicht gemessen). RTL: Wachsrichtung gespiegelt wie `GrpTextInstance` (links ausgerichtet → nach links).
- **Hilfe-Overlay:** `FitLabelsInTree(root)` – gleiche Regel gegen alle sichtbaren Fenster des Overlays (die Beschriftungen hängen an eigenen Hilfslinien und kreuzten fremde); `root/uihelp.py` ruft es nach dem Laden (mehrseitig: je Seite).
- **Titel:** `FitTitleFont` (seit `[C-DESIGN-f]`): Titelschrift → zu breit → Tahoma → immer noch zu breit → „...“ + Tooltip. Neu: wird die Titelleiste breiter (`TitleBar.SetWidth`, z. B. Veredeln/Metin einsetzen nach dem Tooltip, `BoardWithTitleBar.SetSize`), wird neu geprüft und – wenn wieder Platz ist – die Titelschrift zurückgesetzt (vorher blieb ein beim Laden mit Breite 0 auf Tahoma gefallener Titel immer Tahoma). `BoardWithTitleBar.GetTitleShortfall()` meldet fehlende Pixel.
- **Titel aus dem Code:** `root/uicommon.py` `InputDialog.SetTitle` (auch `InputDialogWithDescription`): Dialog breiter (`SetBoardWidth`, Inhalt mittig, `SetMaxLength` macht ihn nicht wieder schmaler); `root/uipickmoney.py` `__ApplyLayout`: breiter, Eingabefeld um die halbe Zusatzbreite nach rechts (Knöpfe sind schon mittig), `ae`: Board neu rechts angelegt.

### Fenster und Vorgehen
| Fenster | Datei(en) | Vorgehen |
|---|---|---|
| Spieloptionen | `uiscript/gameoptiondialog.py` | breiter, Knopfspalte rückt (ru +48 px, gr +66, it bis „Trefferanzeige“) – alle 55 Fälle |
| Systemoptionen | `systemoptiondialog.py` | breiter (dk/ro „Grafik…“, ru „Звуковые эффекты“ vor dem Schieber) |
| Passwort ändern / Lager-Passwort | `changepassworddialog.py`, `passworddialog.py` | breiter (Felder rücken; Beschreibungszeilen mittig) |
| Gildenkrieg erklären/annehmen, Rangname | `declareguildwardialog.py`, `acceptguildwardialog.py`, `changegradenamedialog.py` | breiter (Kampfart-Zeile, Titel) |
| Gildenzeichen-Liste, Privatladen, Steinauswahl, Item-Shop-Lager | `marklistwindow.py`, `privateshopbuilder.py`, `selectitemwindow.py`, `mallwindow.py` | breiter für den Titel (Cinzel bleibt) |
| Eingabe-/Namensdialoge, Yang-/Mengen-Dialog | `root/uicommon.py`, `root/uipickmoney.py` | breiter für Titel aus dem Code („Name des privaten Ladens“, „Charakternamen ändern“, „Drachengeist aufladen“ …) |
| Drachenstein-Fenster (Reiter), -Verfeinerung, Gildenfenster Ränge/Mitglieder/Fertigkeit, Gildenbau, Fertigkeitsseite (pl) | `dragonsoulwindow.py`, `dragonsoulrefinewindow.py`, `guildwindow_gradepage.py`, `guildwindow_memberpage.py`, `guildwindow_guildskillpage.py`, `buildguildbuildingwindow.py`, `characterwindow.py` | feste Fenster/Spalten → „...“ + Tooltip |
| Hilfe-Overlay | `helpwindow.py`, `helpwindow2.py` | „...“ + Tooltip (HP/MP-Beschriftung zwischen zwei Hilfslinien) |
| Gildenfenster „Basis“ | `guildwindow_baseinfopage.py` | nicht geändert: Reiter ist im Code gesperrt (`uiguild.py` `tabButtonDict["BASE_INFO"].Disable()`), 118 Funde getrennt gezählt |

### Überläufe (statisch, `src:tools/design/label_fit.py`, alle Layouts + `ae`-Layouts + 26 Titel aus dem Code, 17 Sprachen, Knöpfe schon mit `[C-DESIGN-i]`-Breite)
| Sprache | Beschriftungen vorher | Titel vorher | verbreitert | passt (Nachbar gekürzt) | gekürzt + Tooltip | bleibt |
|---|---|---|---|---|---|---|
| ae | 21 | 5 | 14 | 0 | 12 | 0 |
| br | 10 | 2 | 8 | 0 | 4 | 0 |
| cz | 12 | 4 | 9 | 0 | 7 | 0 |
| de | 9 | 4 | 8 | 0 | 5 | 0 |
| dk | 7 | 0 | 3 | 0 | 4 | 0 |
| en | 9 | 3 | 7 | 0 | 5 | 0 |
| es | 18 | 7 | 14 | 2 | 9 | 0 |
| fr | 19 | 9 | 18 | 1 | 9 | 0 |
| gr | 18 | 10 | 17 | 0 | 11 | 0 |
| hu | 5 | 3 | 4 | 0 | 4 | 0 |
| it | 17 | 8 | 16 | 1 | 8 | 0 |
| nl | 14 | 3 | 9 | 0 | 8 | 0 |
| pl | 14 | 3 | 7 | 0 | 10 | 0 |
| pt | 14 | 6 | 15 | 0 | 5 | 0 |
| ro | 16 | 7 | 16 | 0 | 7 | 0 |
| ru | 19 | 6 | 12 | 1 | 12 | 0 |
| tr | 11 | 2 | 6 | 0 | 7 | 0 |
| **Summe** | **233** | **82** | **183** | **5** | **127** | **0** |

„Vorher“ = Stand nach `[C-DESIGN-i]` (Titel mit dem Tahoma-Rückfall aus `[C-DESIGN-f]` gerechnet). Gekürzte Titel: nur 1 (gr „Καταχώρηση σημαίας Συντεχνίας“ der Gildenzeichen-Liste, vom Code gesetzt). Nachprüfung mit den gekürzten Nachbarn, auch über Halter-Fenster hinweg: **0 Überdeckungen, 0 überstehende Texte**; an keiner vorher passenden Stelle wird zusätzlich gekürzt (0). Gemessen werden nur Texte aus den Sprachdateien; Platzhalter („999“, Hangul-Mustertexte) und Namen, die der Code anspricht (Werte wie Spieler-/Gildennamen), nicht.

Metrik wie `[C-DESIGN-i]`: Wine-Tahoma 12/14 px (Griechisch DejaVu × 0,912), Cinzel 13 aus `fonts/cinzel.ttf`; Erwartete Abweichung ±1 px, Luft 3 px.

### Prüfung (Linux, kein echter Client)
- `label_fit.py` (oben); Rauchtest `root/ui.py` mit nachgebautem `wndMgr` (`/tmp/cdesign5/smoke_j.py`, Grundlage `/tmp/cdesign4/smoke_ui.py`): 16 Layouts × 17 Sprachen – Fensterbreite und gekürzte Beschriftungen gleich der statischen Rechnung (0 Abweichungen); `InputDialog.SetTitle` (de „Name des privaten Ladens“ 170 → 236 px, Cinzel) und `PickMoneyDialog` („Drachengeist aufladen“ 170 → 224 px, Feld 20 → 47); Titel 170 px → „...“ + Tooltip, 400 px → wieder Cinzel, Tooltip aus; `SetText` hebt Kürzung auf. RTL nur rechnerisch (Spiegelung), der Rauchtest läuft LTR.
- `py_compile` ok; `pyflakes` je geänderter Datei keine neue Meldung; `keycheck_all.py` gleiche Ausgabe wie `HEAD` (41 Befunde); `check_assets.py … --base HEAD`: Formatfehler 0, 0 neu fehlende Pfade, keine geänderten Bilder; `button_fit.py` unverändert 0 Konflikte.
- **Simulation** (Pillow-Nachbau, `src:tools/design/preview_labels.py`, `SW2_PREVIEW_OUT=/tmp/cdesign5/preview`) → `/tmp/cdesign5/preview/j_<szene>_<sprache>_{vorher,neu}.png`: `optionen` (ru, gr, de, it), `gilde` (ru, gr, fr, de), `gilde_mitglieder` (ru, gr, es), `charakter` (ru, gr, pl, de), `dialoge` (fr, ru, gr, de, es), `titel_code` (de, ru, fr), `hilfe` (ru, de, fr); gelb gepunktet = gekürzt, ein Tooltip je Bild beispielhaft.

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** nur Pack `root` neu bauen (kein Layout und kein C++ geändert, keine neue `Metin2.exe` nötig; mit der `[C-DESIGN-i]`-exe wachsen die Knöpfe zusätzlich); Sichtprüfung nach `client_design.md` Kap. 3.2 (`[C-DESIGN-j]`).

---

## `cl:[F-18]` — Größeres Handelsfenster (Client)

- **Zeit / Modell:** 28.12.2026 · Claude (Unteragent). Auftrag Projektinhaber 28.12.2026 14:42 (wörtlich): „Ebenfalls die Handelsfenstergröße anpassne, dass mehr Slots zur Verfügung stehen“. Keine Zahl vorgegeben → gewählt **24 Felder je Seite (4 Spalten × 6 Reihen, vorher 4 × 3 = 12)**. Server-Teil, Begründung und Tests: `src:Documents/DONE.md` „`[F-18]` — Größeres Handelsfenster“ (m2dev-server-src).
- **Branch:** nur `ki`, `main` unberührt (cl-src `1fa22c8`, cl `565a4a0`, srv-src `ff37302`, srv `baece27`). Nur die Handels-Dateien angefasst (`[C-DESIGN-j]` lief parallel, `root/ui.py` nicht berührt).
- **Commits:** `src@695c6ea` (C++), `src@643baf8` (Werkzeuge), `cl@908db2c2` (Layout), Doku.

### Änderungen
- `src:src/UserInterface/PythonExchange.h` Z. 11–19: `EXCHANGE_GRID_WIDTH` 4, `EXCHANGE_GRID_HEIGHT` 6, `EXCHANGE_ITEM_MAX_NUM` = Breite × Höhe = **24** (vorher fest 12). Die Felder liegen nach der Rasternummer, die der Server im `ITEM_ADD` schickt (`arg2.cell`); die Bereichsprüfungen in `PythonExchange.cpp` (`pos >= EXCHANGE_ITEM_MAX_NUM`) und `exchange.EXCHANGE_ITEM_MAX_NUM` (Python) folgen automatisch. **Paketformate unverändert** (Paket-Prüfgerüst `/tmp/cl2b10`: 321 bestanden, 0 Fehler, gcc und clang).
- `cl:assets/uiscript/uiscript/exchangedialog.py` Z. 5–12: `GRID_X_COUNT` 4 / `GRID_Y_COUNT` 6, daraus `GRID_EXTRA` (96 px). Beide Raster `grid_table` 4 × 6 (Z. 95/220); Yang-Zeile, Won-Zeile, Annahme-Licht und „Annehmen“ (`[C-DESIGN-i]`: in der Won-Zeile, Owner-Fenster 138 px) rücken um `GRID_EXTRA` nach unten (Abstände untereinander unverändert); Fenster/Board 282 × 188 → **282 × 284**, Seitenfenster 151 → 247 px hoch. Trennbalken: `windows/middlebar.sub` (4 × 129, über die ganze Höhe gleich) zweimal **ungestreckt** übereinander (Z. 58–71, `Middle_Bar`, `Middle_Bar2`), zusammen 240 px bis unter die Won-Zeile (vorher 129 px, endete über der Won-Zeile). Keine neuen Bilder.
- `cl:assets/root/uiexchange.py`: **unverändert** – Schleifen laufen schon über `exchange.EXCHANGE_ITEM_MAX_NUM`, Tooltips über die Feldnummer.
- Kein `ae`-Sonderlayout für den Handel vorhanden (gespiegelt wird wie bisher von `ui.py`).

### Größe ändern (für später)
Server `src/game/exchange.h` `EXCHANGE_GRID_WIDTH/HEIGHT`, Client `PythonExchange.h` gleiche Werte, `exchangedialog.py` `GRID_X_COUNT/GRID_Y_COUNT` – alles Weitere rechnet sich. Breite ≠ 4 braucht zusätzlich eine breitere Fensteraufteilung (Owner/Target-Fenster, Trennbalken x).

### Prüfung (Linux, kein echter Client)
- `py_compile` ok; `pyflakes` `exchangedialog.py`/`uiexchange.py` 0 Meldungen (vorher 0); `keycheck_all.py` gleiche Ausgabe wie vorher (41 Befunde); `check_assets.py … --base 492cedbc`: Formatfehler 0, 0 neu fehlende Pfade, `.sub` 1.572 geprüft; `button_fit.py` (mit `[C-DESIGN-j]`-`ui.py`): 0 Konflikte, „Annehmen“ in allen 17 Sprachen ohne Konflikt; `label_fit.py`: keine Meldung zum Handel.
- **Simulation** (Pillow-Nachbau, `src:tools/design/preview.py f18`, `SW2_PREVIEW_OUT=/tmp/f18/preview`): `f18_{vorher,neu}_{1024x768,1280x720,1920x1080}.png`, `f18_{vorher,neu}_zoom.png` – beide Seiten voll belegt (zwei 3-hohe Speere, 2-hohe Rüstungen/Schwerter, Einzelfelder). Handel mittig (`SetCenterPosition`): 1024×768 bei (371, 242), 1280×720 bei (499, 218), 1920×1080 bei (819, 398) – passt überall und überdeckt das Inventar (rechts, x 848 / 1104 / 1744) nicht.
- **CI** `ki` (Lauf `52379769222`, `src@643baf8`): grün; Warnungsliste gleich wie vor `[F-18]` (Lauf `52300106961`).

### Offene Punkte
- ⚑ **Projektinhaber – Windows:** neue `Metin2.exe` (CI-Artefakt) und Pack `uiscript` **nur zusammen mit dem neuen Server** (`[F-18]`): eine alte exe kennt nur 12 Felder und zeigt Gegenstände an Feld 12–23 nicht an (der Handel ginge trotzdem durch!) – deshalb nie neuen Server mit alter exe. Neue exe + altes `uiscript` zeigt nur 4 × 3 Felder. Sichtprüfung `client_design.md` Kap. 3.2 (`[F-18]`).

## `cl:[R2-15]`/`[G-13]` — Werkzeuge und CI (Run2 B3)

Stand 29.12.2026 · Claude (Unteragent B3). Auftrag Projektinhaber 29.12.2026 17:17 (wörtlich): „Ja starte parallel“.
- **Branch-Prüfung:** nur `ki`; `main` unverändert (cl-src `1fa22c8`, cl `565a4a0`).
- **`cl-src@7c586f6`:** `tools/python/keycheck_all.py` ([G-06]-Schlüsselprüfung, vorher nur in der Arbeitsumgebung) – Pfad aus Argument, `M2DEV_CLIENT` oder `../m2dev-client`; Vergleich mit `tools/python/keycheck_baseline.txt` (41 bekannte Befunde: 17 × `LOGIN_FAILURE_TIMEOUT`, 17 × `TOOLTIP_NEXT_SKILL_LEVEL_3`, 7 × ae-Tiling `[G-07]`), Exit 1 nur bei neuem Befund. Lokal: 17 Sprachen, 765 Referenzen, 41 bekannt / 0 neu.
- **`cl-src@c0c5184`:** `.github/workflows/main.yml` neuer Job **`python-tools`** (ubuntu-24.04): Checkout `m2dev-client` vom gleichen Branch nur `assets/root`, `assets/uiscript/uiscript`, `assets/locale/locale/*/locale_game.txt` (sparse, ohne Blobs), dann `test_moneyinput.py -v` und `keycheck_all.py`. Alle Actions per Commit-SHA mit Versionskommentar (`actions/checkout` v4.4.0, `actions/upload-artifact` v4.6.2, `microsoft/setup-msbuild` v2.0.0 – jeweils der Stand des bisherigen Major-Tags).
- **CI:** Lauf `52572161454` (`cl-src@c0c5184`) grün – `python-tools` 15 s, Windows-Build 8:50 min. Push startet keinen Lauf (Start per `gh workflow run main.yml --ref ki`).
- **Server-Seite:** Paketgrößen Server ↔ Client (`src:tests/packets/compare_sizes.py`, 142 Typen, 4 bekannte Unterschiede) und das `[2b-10]`-Rahmengerüst (321/321) laufen im Server-Job `linux-asan` gegen die Header dieses Repos (gleicher Branch) – Lauf `52600967748` grün. Einzelheiten `src:Documents/DONE.md` „`[R2-15]`/`[G-13]`“.
