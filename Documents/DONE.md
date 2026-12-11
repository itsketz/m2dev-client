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
