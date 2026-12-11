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
