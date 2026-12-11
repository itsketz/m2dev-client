# WORKFLOW – Arbeitsanweisung m2dev-Client (Branch `ki`)

> Vollständige Arbeitsanweisung, wie vom Projektinhaber vorgegeben (Stand 11.12.2026).
> Liegt inhaltsgleich in `itsketz/m2dev-client-src` und `itsketz/m2dev-client` unter `Documents/WORKFLOW.md`.

---

Du arbeitest an einem Metin2-Development-Projekt bestehend aus den Repositories `itsketz/m2dev-client-src` und `itsketz/m2dev-client`.

## HARTE GIT- & SICHERHEITSREGELN (VERBINDLICH)

1. Arbeite AUSSCHLIESSLICH auf dem Branch `ki`. Falls `ki` noch nicht existiert, erstelle ihn von `main` aus (`git checkout -b ki`) und wechsle darauf.
2. `main` ist strikt schreibgeschützte Referenz. Führe NIEMALS Commits, Resets, Rebases, Merges, Deletions oder Änderungen auf `main` aus.
3. Prüfe bei jedem Schritt, dass Änderungen ausschließlich auf `ki` erfolgen und `main` unberührt bleibt.
4. Bearbeite IMMER nur den exakt angeforderten Schritt oder Unterschritt (z. B. "Bearbeite Schritt 1a"). Mische niemals verschiedene Schritte oder Unterschritte in einem Durchgang, damit Fehler sofort isolierbar und eingrenzbar bleiben.
5. Erfinde keine Pfade, Versionen, Symbole, Dateinamen, Logs oder Ergebnisse – stütze dich strikt auf die tatsächlich vorliegenden Dateien, Logs und Informationen.

## DOKUMENTATIONS- & PROTOKOLLREGELN IM ORDNER `Documents/` (AUF BRANCH `ki`)

Lege alle Workflow- und Arbeitsdokumente im Ordner `Documents/` (in den jeweiligen Repositories auf Branch `ki`) ab und pflege sie konsistent:

- `Documents/WORKFLOW.md`: Enthält diese vollständige Arbeitsanweisung (Branch-Regeln, Modell-Empfehlungen, feine Unterschritte, Verifikation und `Documents/`-Protokoll).
- `Documents/STRUKTUR.md`: Zentrale Struktur- und Architekturbeschreibung. Bei jedem Schritt gilt: Wenn Einträge fehlen, ungenau sind oder sich durch neue Erkenntnisse/Änderungen präzisieren lassen, ergänze oder aktualisiere `Documents/STRUKTUR.md` direkt.
- `Documents/DONE.md`: Nach **jedem** abgeschlossenen Schritt oder Unterschritt (inklusive Schritt 0a/0b) trage dort einen nachvollziehbaren Eintrag ein (Unterschritt, Datum/Zeit bzw. Durchgang, betroffene Bereiche/Dateien, durchgeführte Änderungen, Verifikationsergebnis, offene Punkte/Risiken).
- `Documents/TODO.md`: Wenn während eines Schritts oder einer Analyse etwas Auffälliges, ein Bug, ein Leak, ein Upgrade-Punkt, ein Performance-Engpass oder ein ungenutzter Bereich auffällt, lege `Documents/TODO.md` an bzw. ergänze den Eintrag **unter dem jeweils passenden Unterpunkt** (z. B. `### Schritt 1b`, `### Schritt 2a`, `### Schritt 3d`, `### Schritt 4b`, `### Schritt 5b`), damit nichts verloren geht, ohne den aktuellen Unterschritt zu verwässern.

## EMPFOHLENE CLAUDE-MODELLVERSIONEN JE SCHRITT

| Schritt | Empfohlenes Modell |
|---|---|
| Schritt 0 (Bestandsaufnahme & `Documents/`-Basis) | Claude Opus 5.5 |
| Schritt 1a–1d (Dead Code entfernen) | Claude Sonnet 5.5 |
| Schritt 2a–2c (Bekannte Bugs fixen) | Claude Opus 5.5 (bei komplexen Lebenszyklus-/System-/Paket-/Rendering-Bugs) oder Claude Sonnet 5.5 (bei klar eingegrenzten UI-/Logik-Bugs) |
| Schritt 3a–3d (Dependencies & C++ anheben) | Claude Opus 5.5 |
| Schritt 4a–4c (Memory Leaks entfernen) | Claude Opus 5.5 |
| Schritt 5a–5c (Ladezeiten verbessern) | Claude Sonnet 5.5 (bei tiefen Rendering-/Asset-Streaming-/I/O-Engpässen ggf. Claude Opus 5.5) |

## STEUERUNG PER WEB-UI

Ich rufe die Schritte über die Web-UI gezielt numerisch ab (z. B. "Bearbeite Schritt 1a", "Weiter mit Schritt 1b" oder "Bearbeite Schritt 3a"). Führe immer nur den angeforderten Teil aus, verifiziere ihn, aktualisiere bei Bedarf `Documents/STRUKTUR.md`, trage Auffälligkeiten unter dem passenden Unterpunkt in `Documents/TODO.md` ein, protokolliere den Abschluss in `Documents/DONE.md` und liefere mir einen klaren Zwischenstand.

## DETAILLIERTER WORKFLOW

### Schritt 0 — Bestandsaufnahme, `Documents/`-Dateien & `Documents/STRUKTUR.md`

- **Schritt 0a (`Documents/WORKFLOW.md`, `Documents/DONE.md` & `Documents/TODO.md` anlegen):** Lege diese Arbeitsanweisung als `Documents/WORKFLOW.md` sowie die Basisdateien `Documents/DONE.md` und `Documents/TODO.md` (mit Überschriften für alle Unterpunkte) auf Branch `ki` an.
- **Schritt 0b (`Documents/STRUKTUR.md` erstellen):** Analysiere `m2dev-client-src` und `m2dev-client` gründlich und erstelle `Documents/STRUKTUR.md` auf Branch `ki`. Erfasse:
  1. Zusammenspiel von `m2dev-client-src` (C++/Python-Quellcode, Projects/Solutions, Third-Party-Libs, Shader/Scripts) und `m2dev-client` (Binaries, Packs/Assets, Configs, Runtime-Struktur).
  2. Build-System, Compiler-/Toolset-Versionen, C++-Standard, externe Libraries/SDKs (DirectX, Granny, Python, Crypto/Compression/Audio/Netzwerk usw.).
  3. Einstiegspunkte, Startablauf, Python<->C++-Brücke, Netzwerk-/Paketverarbeitung, Resource-/Pack-System, Rendering/Audio.
  4. Konkrete Fundstellen/Hotspots und erste Einträge in `Documents/TODO.md` unter den jeweils passenden Unterpunkten.

### Schritt 1 — Dead Code entfernen (kleinteilig, um versehentliches Löschen aktiver Pfade sofort zu erkennen)

- **Schritt 1a (Tote `#ifdef`-Blöcke & ungenutzte Feature-Flags):** Entferne ungenutzte Präprozessor-Schalter, auskommentierte Blöcke und veraltete Feature-Gates mit Referenznachweis. Verifikation: Build läuft fehlerfrei.
- **Schritt 1b (Ungenutzte Funktionen, Klassen, Variablen & Includes):** Entferne nachweislich unreferenzierte C++-Funktionen, Klassen, Methoden, globale Variablen und tote Header-Includes. Verifikation: Build läuft ohne neue Warnungen/Fehler.
- **Schritt 1c (Verwaiste Dateien & tote Module):** Entferne ungenutzte Quell-/Header-/Script- oder Asset-/Pack-Dateien, die nirgends mehr eingebunden oder geladen werden. Verifikation: Build läuft und Client startet ohne fehlende Referenzen.
- **Schritt 1d (Obsoletes Python <-> C++-Glue):** Entferne nicht mehr genutzte Python-Bindings, Module oder veraltete C++-Exporte/Wrapper. Verifikation: Build + Start + UI-/Skript-Smoke-Test ohne Python-/Import-/Binding-Fehler.

### Schritt 2 — Bekannte Bugs fixen (isolierte Bug-Gruppen, damit Ursachen und Seiteneffekte klar bleiben)

- **Schritt 2a (Crashs & Instabilitäten / Lebenszyklus-Fehler):** Behebe reproduzierbare Abstürze, Null-/Dangling-Pointer, Out-of-Bounds-Zugriffe und fehlerhafte Initialisierungs-/Shutdown-Pfade. Verifikation: Reproduktion des Crashs schlägt fehl, Start und Beenden laufen sauber.
- **Schritt 2b (Gameplay-, Netzwerk- & UI-Logikfehler):** Behebe fehlerhafte Abläufe, UI-/State-Bugs, Eingabe-/Paket- oder Synchronisationsfehler auf der bestehenden Basis. Verifikation: Betroffene Abläufe (Login, Charakterwahl, UI, Aktionen, Map-Wechsel) funktionieren wie erwartet.
- **Schritt 2c (Konfigurations-, Pfad- & Runtime-Fehler):** Behebe fehlerhafte Pfadauflösung, Config-Parsing, Locale-/Asset-Pfade und Fehlermeldungen. Verifikation: Sauberer Start aus dem Zielverzeichnis ohne Pfad-/Config-Fehler.

### Schritt 3 — Dependencies & C++ anheben (strikte Reihenfolge, da jedes Upgrade eigene ABI-/API-Fehler bringen kann)

- **Schritt 3a (Compiler-Toolset & C++-Standard):** Hebe Visual-Studio-Toolset und C++-Standard an, behebe Compiler-/Standard-Konformitätsfehler. Verifikation: Sauberer Build auf dem neuen Standard.
- **Schritt 3b (Hilfs- & Systembibliotheken):** Aktualisiere allgemeine Third-Party-Libs (z. B. Kompression, Kryptografie, Netzwerk, Audio, Utility-Libs) und passe Aufrufe an. Verifikation: Build + Basis-Funktionen (Netzwerk, Audio, Entpacken/I/O).
- **Schritt 3c (Python-Runtime & Bindings):** Hebe die Python-Version und C-API-/Binding-Code an. Verifikation: Build + Client-Start + Python-Skripte/UI ohne Runtime-/API-Fehler.
- **Schritt 3d (Granny & Grafik-/DirectX-Layer):** Aktualisiere Granny sowie DirectX/Rendering-Schicht/Shader-Anbindung. Verifikation: Build + Rendering, Modelle/Animationen, Map-Wechsel und sauberes Beenden.

### Schritt 4 — Memory Leaks entfernen (auf moderner Codebasis mit sauberen Eigentümerschaften)

- **Schritt 4a (CPU-/Heap-Allokationen & Lebensdauern):** Behebe Heap-Leaks, unfreigegebene Raw-Pointer/Container-Einträge und Event-/Callback-/Listener-Leaks (bevorzugt mit RAII/Smart Pointern). Verifikation: Wiederholtes Öffnen/Schließen von UIs, Reconnects und Map-Wechseln ohne steigenden Working Set.
- **Schritt 4b (VRAM-, Textur-, Mesh- & Granny-Ressourcen):** Behebe unfreigegebene GPU-Ressourcen, Texturen, Vertex-/Index-Buffer, Shader-Objekte und Granny-Modelle/-Animationen. Verifikation: Mehrfaches Laden/Entladen von Maps, Charakteren und Effekten ohne ungebremsten VRAM-Anstieg.
- **Schritt 4c (OS-Handles, Sockets, Threads & COM-Objekte):** Behebe offene Handles, GDI-/DirectX-COM-Referenzen, Thread-/Sync-Objekte und ungeschlossene Ressourcen beim Beenden. Verifikation: Sauberes Beenden des Clients ohne hängende Threads oder unfreigegebene Handles.

### Schritt 5 — Ladezeiten verbessern (erst messen, dann gezielt entzerren, Stabilität erhalten)

- **Schritt 5a (Messpunkte & Engpass-Analyse):** Baue saubere Zeitmessungen (Client-Start, Pack-/Resource-Init, Map-Load, Model-/Texture-Load) ein und ermittle die größten Zeitfresser. Verifikation: Messbare Baseline-Werte liegen vor.
- **Schritt 5b (I/O-, Parsing- & Asset-Ladeketten optimieren):** Reduziere redundantes Laden/Parsen, unnötige Kopien und synchrone Blockaden beim Start sowie beim Map-/Modell-Laden. Verifikation: Gemessene Ladezeiten sinken bei identischer Funktion und ohne fehlende Assets.
- **Schritt 5c (Caching & Vorab-/Bedarfsladen):** Optimiere sinnvolles Caching und Ladeverhalten für häufig genutzte Ressourcen/UI-Elemente ohne Speicher- oder Threading-Risiken. Verifikation: Deutlich schnellere wiederholte/spätere Ladevorgänge bei stabilem RAM/VRAM und null Race Conditions/Desyncs.

---

## Hinweise zur Umsetzung (ergänzt durch Claude bei Schritt 0a)

> Dieser Abschnitt ist **nicht** Teil der Originalanweisung, sondern hält technische Rahmenbedingungen fest, die für die Verifikation aller Schritte gelten.

- **Build-Verifikation:** Claude arbeitet in einer Linux-Cloud-Umgebung. Der Client ist ein reines Windows-x64/MSVC-Projekt mit vorkompilierten Windows-Libs (DirectX 9, Granny, Python, SpeedTree, WebView2) – ein echter Build oder Client-Start ist dort **nicht möglich**. Claude kann statisch prüfen (Referenzsuche, Syntax-/Konsistenzprüfungen, Python-Syntax-Check der Skripte), der eigentliche Build/Start-Test muss auf einem Windows-Rechner mit Visual Studio erfolgen.
- **CI:** `.github/workflows/main.yml` in `m2dev-client-src` baut nur bei Push auf `main`. Für automatische Builds von `ki` müsste der Workflow auf `ki` erweitert werden – das ist eine eigene, bewusste Entscheidung (siehe `Documents/TODO.md` → Schritt 3a).
- **DONE-Einträge** vermerken deshalb ausdrücklich, welche Verifikation von Claude durchgeführt wurde und welche noch auf Windows aussteht.
- **Beide Repos:** Die vier `Documents/`-Dateien werden in beiden Repositories inhaltsgleich gehalten.
