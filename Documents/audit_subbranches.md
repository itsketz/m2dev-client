# Audit: Unterschiede der übrigen Branches zu `ki` (Client-Quellcode)

> Erstellt am 15.12.2026 auf Wunsch des Projektinhabers. **Nur Bericht** – es wurde nichts übernommen, gemergt oder an anderen Branches verändert.
> Repo: `itsketz/m2dev-client-src`. Vergleichsbasis ist ausschließlich der aktuelle Stand von `ki` (**`af16018`**). Gleicher Bericht für die Server-Repos: `m2dev-server-src/Documents/audit_subbranches.md`.
> Inhaltsgleiche Kopie in `m2dev-client/Documents/audit_subbranches.md`.

## 1. Welche Branches gibt es?

| Branch | Stand | Herkunft |
|---|---|---|
| `main` | `1fa22c8` (24.07.2026) | Ausgangsstand des Projekts (9 Commits, Momentaufnahme des Upstream-Projekts bis März 2026) |
| `rtw1x1-patch-1` | `d5c659d` (05.01.2026) | Upstream-Verlauf des Open-Source-Projekts (212 Commits, Aug. 2025 – Jan. 2026) |
| `revert-64-main` | `b7aa651` (02.01.2026) | wie `rtw1x1-patch-1` bis 02.01.2026 **plus** die Rücknahme eines Minimap-Fixes |
| `particle-batching` | `35c183b` (27.08.2025) | sehr früher Upstream-Stand mit zwei unfertigen Versuchs-Commits („Partikel-Batching“) |

**Wichtigste Erkenntnis vorab:** Alle drei Branches sind **ältere Stände** desselben Projekts. `main` ist eine spätere Momentaufnahme, auf der `ki` aufbaut. Die Branches haben keinen gemeinsamen Git-Vorgänger mit `main`/`ki`, deshalb sieht ein direkter Vergleich sehr groß aus, obwohl fast alles in `ki` in neuerer Form vorhanden ist.

## 2. Vorgehen

1. Alle 158 inhaltlichen Commits von `rtw1x1-patch-1` einzeln geprüft: Sind die hinzugefügten Zeilen in `ki` vorhanden und die entfernten weg? (Zeilenvergleich ohne Leerzeichen, ohne `vendor/`, `extern/` und Doku.)
2. Dieselbe Prüfung gegen `main`, um zu unterscheiden: *von uns in `ki` bewusst entfernt* oder *upstream später umgebaut*.
3. Commits mit nur teilweiser Übereinstimmung von Hand nachgesehen.
4. Eigene Commits der anderen Branches einzeln: `revert-64-main` hat 1 eigenen Commit, `particle-batching` 2. Alle übrigen Commits sind in `rtw1x1-patch-1` enthalten.
5. Dateien, die es nur im Branch gibt, gegen `main` und die Client-Doku (`DONE.md`/`TODO.md`) abgeglichen.

## 3. `rtw1x1-patch-1` (und gemeinsamer Teil von `revert-64-main`)

### 3.1 Fehlerbehebungen und Verbesserungen – in `ki` vorhanden

| Branch | Unterschied | Verständliche Erklärung | Möglicher Nutzen | Bewertung |
|---|---|---|---|---|
| patch-1 | Ladezeit-Optimierungen Jan. 2026 (`33ac4b6` … `074a05b`: Puffer-Pool, Bild-Decoder im Hintergrund, SIMD-Farbkonvertierung, Pack-Laden, Terrain-Texturen, Terrain-Optimierung) | Dateien und Texturen werden schneller und teils parallel geladen | Kürzere Ladezeiten, weniger Ruckler | **BEREITS VORHANDEN** |
| patch-1 | Paralleles Laden/Vorladen von Charakter-Daten (`d5624a8`, `2550008`, `6fcf2c5`, `6984fef`) | Charaktermodelle und Animationen werden im Hintergrund geladen, damit es beim Begegnen anderer Spieler nicht hakt | Weniger Einfrieren | **BEREITS VORHANDEN in überarbeiteter Form** – `ki` (wie `main`) lädt asynchron mit Rückfall auf direktes Laden (`RaceManager.cpp`); die Branch-Fassung ist **VERALTET** |
| patch-1 | Minimap: Radius und Wegpunkte (`5fce64f`), Quest-Markierung (`2372599`) | Symbole auf der Minimap/Atlas an der richtigen Stelle | Bessere Orientierung | **BEREITS VORHANDEN** |
| patch-1 | Unicode, Arabisch, Rechts-nach-links-Schrift (BiDi) (`a955c50`, `5d73d79`, `e7a1138`, `73958b4`, `308511b`, `85763c9`, `a4112cd`) | Mischtexte aus lateinischer und arabischer Schrift, Cursor und Links werden korrekt dargestellt | Mehrsprachigkeit | **BEREITS VORHANDEN** – teils später upstream weiter überarbeitet, `ki` = neuere Fassung |
| patch-1 | Netzwerk: TCP_NODELAY, größere Socket-Puffer (`25601d4`, `f9e1f8b`) | Pakete werden sofort gesendet | Flüssigeres Spiel | **BEREITS VORHANDEN** |
| patch-1 | Quest-Dialog-Abbruch (`4b6cdc8`) | Client meldet dem Server einen abgebrochenen Dialog | Keine hängenden Quests | **BEREITS VORHANDEN** (Server-Gegenstück ebenfalls in `ki`) |
| patch-1 | Kollision/Abstände, Rendering, Fenster-Einfrieren beim Ziehen, Mesh-Grenzen, Vollbild-Absturz durch Audio (`9ac8e3e`, `9907feb`, `2a8d881`, `846fab0`, `6227fed`) | Diverse Leistungs- und Absturz-Fixes | Stabilität | **BEREITS VORHANDEN** |
| patch-1 | Messenger/Skills, Echtzeit-Levelanzeige, FlyTarget, „Bunch of fixes“ (MRMJ-1, MR-2, MR-3, MR-5) | Freundesliste, Skill-Effekte und Zielanzeige korrigiert | Weniger Fehler im Alltag | **BEREITS VORHANDEN** – in `main`/`ki` in später umgebauter Form (Makros entfernt); Branch-Fassung **VERALTET** |
| patch-1 | Bravery-Cape-Effekt (`117f123`) | Neuer Effekt beim Tapferkeitsumhang | Optik | **BEREITS VORHANDEN** |
| patch-1 | PONG mit Sequenznummer (`fff15de`) | Behebt einen Zählerfehler im alten Paketformat | – | **VERALTET** – `ki` nutzt das neue Paketformat ohne Sequenz |
| patch-1 | Pferd dreht schneller (`9687642`) | – | – | **VERALTET** – im Branch selbst wieder zurückgenommen (`d5c659d`) |
| patch-1 | „Nicht bei fehlerhaften Meshes abstürzen“ (`b201fd6`) | – | – | **VERALTET** – im Branch selbst wieder zurückgenommen (`999a092`) |

### 3.2 Einziger echter Unterschied mit möglichem Mehrwert

| Branch | Unterschied | Verständliche Erklärung | Möglicher Nutzen | Bewertung |
|---|---|---|---|---|
| patch-1 (auch `revert-64-main`) | **PK-Modus-Fix im Client** (`54a5dde`, 31.12.2025) in `CInstanceBase::IsAttackableInstance` (`src/UserInterface/InstanceBase.cpp`) | Im eigenen Reich gilt ein Spieler im Schutzmodus (`PK_MODE_PROTECT`) für den Client nicht mehr als angreifbar; im Rache-Modus entfällt die Prüfung `IsConflictAlignmentInstance`, und alle übrigen Fälle im eigenen Reich liefern „nicht angreifbar“. Laut Branch-README: Konflikt im Feindmodus, wenn beide Spieler negative Gesinnung haben | Client zeigt/erlaubt keine Angriffe auf geschützte Spieler, passend zur Server-Regel | **MITTEL** – fehlt in `ki` **und** `main` (upstream später offenbar nicht übernommen oder verloren). Nur 3 Zeilen, aber Kampfregeln: vor einer Übernahme gegen die Server-Logik (`pvp.cpp`, `char_battle.cpp`) und im Spiel testen |

### 3.3 Dateien nur im Branch

| Branch | Unterschied | Verständliche Erklärung | Möglicher Nutzen | Bewertung |
|---|---|---|---|---|
| patch-1 | Discord-Rich-Presence (`src/Discord/*`, `Discord.h`) | Zeigt den Spielstatus in Discord | – | **VERALTET** – in `ki` auf Wunsch des Projektinhabers entfernt (`[1a-05]`, `[1c-04]`) |
| patch-1 | `ProcessScanner.*`, `PythonExceptionSender.*`, `Version.py`, `PythonGraphicThingModule.cpp`, `GrpPixelShader.*`, `GrpVertexShader.*`, `Thread.*`, `MovieMan.*`, `PythonApplicationLogo.cpp`, `JpegFile.*`, `TextureCache.*` | Prozess-Scanner, Absturz-Versand, ungenutztes Grafikmodul, alte Shader-Klassen, Video-Intro, alte JPEG-Speicherung, ungenutzter Textur-Cache | – | **VERALTET** – in `ki` als tot/ungenutzt entfernt oder ersetzt (`[1c-01]` ff., `[1d-01]`, `[3b-03]`, `[2b-05]` Screenshots über stb, `[4b-02]` Textur-Cache nie benutzt) |
| patch-1 | `FileLoaderThreadPool.*` | Thread-Pool zum parallelen Laden von Dateien | – | **VERALTET** – schon in `main` nicht mehr enthalten; asynchrones Laden läuft in `ki` über den umgebauten Weg (`CFileLoaderThread`, `RaceManager`) |
| patch-1 | `EterBase/cipher.*`, `NetDatagram*`, `PythonNetworkDatagram*`, `PythonMarshal.*`, `SpeedTreeForestDirectX8.*` | Alte Verschlüsselung, UDP-Netzwerk, Python-2-Marshal, DirectX-8-Bäume | – | **VERALTET** – ersetzt durch libsodium-Verschlüsselung, TCP-Protokoll, Python 3, DirectX 9 |

## 4. `revert-64-main`

| Branch | Unterschied | Verständliche Erklärung | Möglicher Nutzen | Bewertung |
|---|---|---|---|---|
| revert-64-main | Rücknahme „Fix quest marker alignment on minimap“ (`b7aa651`) | Macht die Korrektur der Quest-Markierungen auf der Minimap rückgängig | keiner – würde einen behobenen Anzeigefehler zurückbringen | **VERALTET** (der Fix ist in `ki` vorhanden) |
| revert-64-main | alles andere | identisch mit `rtw1x1-patch-1` bis 02.01.2026 | siehe Abschnitt 3 | wie Abschnitt 3 |

## 5. `particle-batching`

| Branch | Unterschied | Verständliche Erklärung | Möglicher Nutzen | Bewertung |
|---|---|---|---|---|
| particle-batching | **Partikel-Batching** (`5db6e9c` „almost good“, `35c183b`) in `EffectLib` (`ParticleSystemInstance`, `ParticleInstance`, `EffectManager`, `EffectInstance`) | Partikel (Feuer, Magie, Rauch …) mit derselben Textur und denselben Mischmodi werden gesammelt und in **einem** Zeichenaufruf statt einzeln an die Grafikkarte geschickt | Spürbar mehr Bilder pro Sekunde bei vielen Effekten (Massenkämpfe, Events) | **MITTEL** als Idee für die Leistungsschritte – laut Commit-Text unfertig, nie upstream übernommen, auf einem Stand von Aug. 2025; müsste auf den aktuellen Code neu umgesetzt und optisch geprüft werden (Reihenfolge/Transparenz) |
| particle-batching | übrige Dateien (`EterPack`, `MilesLib`, `CPostIt`, alte Bildformate, `StringCodec` …) | Sehr alter Upstream-Stand vor vielen Umbauten | – | **VERALTET** (ersetzt durch PackLib, miniaudio-Soundsystem, stb usw.) |

## 6. `main`

| Branch | Unterschied | Verständliche Erklärung | Möglicher Nutzen | Bewertung |
|---|---|---|---|---|
| `main` | Ausgangsstand ohne die Arbeit der Client-Schritte | Alle Fixes, Aufräumarbeiten und Aktualisierungen aus `ki` fehlen | keiner – bleibt unveränderte Referenz | **VERALTET** |

## 7. Zusammenfassung

| Branch | Fehlt in `ki` etwas Nützliches? | Empfehlung |
|---|---|---|
| `rtw1x1-patch-1` | **Ja, ein kleiner PK-Modus-Fix** (3.2) | prüfen und bei Bedarf gezielt nachbauen – Entscheidung Projektinhaber |
| `revert-64-main` | Nein (enthält nur eine verschlechternde Rücknahme) | nichts übernehmen |
| `particle-batching` | Nur eine **Leistungs-Idee** | als Idee für später notieren, nicht übernehmen |
| `main` | Nein | bleibt Referenz |

**Ideen/Kandidaten für später (keine Übernahme ohne Entscheidung):**
- **MITTEL – PK-Schutzmodus im Client** (`54a5dde`): 3 Zeilen; vorher mit Server-Regeln abgleichen und testen.
- **MITTEL – Partikel-Batching** (`particle-batching`): mehr FPS bei vielen Effekten; Neuumsetzung nötig.

Die Branches `rtw1x1-patch-1`, `revert-64-main` und `particle-batching` könnten auf GitHub gelöscht werden, wenn sie nicht mehr als Upstream-Referenz gebraucht werden – **Entscheidung des Projektinhabers**; hier wurde nichts verändert.
