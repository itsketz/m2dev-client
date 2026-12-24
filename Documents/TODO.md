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
- [x] `[1a-01]` `__PERFORMANCE_CHECK__` (13×) entfernt – `src@1dfcf81`. Echte Messpunkte folgen in Schritt 5a (`[5a-01]`).
- [x] `[1a-02]` `__VTUNE__` (4×) entfernt – `src@1dfcf81`.
- [x] `[1a-03]` `NANOBEGIN`/`NANOEND` (leere Makros, Rest der Armadillo-Nanomite-Schutzsoftware): Definitionen in `EterBase/StdAfx.h`, `EterGrnLib/StdAfx.h` und 26 Verwendungen in 12 Dateien entfernt – `src@1dfcf81`.
- [x] `[1a-04]` CMake-Defines `USE_LOD`, `DUNGEON_WORK` entfernt (kein Treffer in `src/`, `extern/`, `vendor/`) – `src@1dfcf81`.
- [x] `[1a-05]` `ENABLE_DISCORD_RPC` samt `#if`-Blöcken entfernt – **Entscheidung Projektinhaber 11.12.2026: entfernen**, umgesetzt in `src@9cba0f6` (siehe DONE „Einzelauftrag Discord“).
- [x] `[1a-06]` Auskommentierte Altlogik entfernt: zweiter Frame-Skip-Block + Specular-Animation in `PythonApplication::Process()`, `m_pyNetworkDatagram`-Reste, `wndText`/`wndSlot`-Kommentarblock in `PythonWindowManagerModule.cpp` – `src@1dfcf81`. `EterLib/JpegFile.cpp` ist komplett auskommentiert → verschoben nach `[1c-12]`.
- [x] `[1a-07]` Weitere nie definierte Debug-/Altschalter (bei 1a systematisch gefunden) entfernt – `src@1dfcf81`: `__PERFORMANCE_CHECKER__` (54×, `EterGrnLib`, `GameLib`), `__WINDOW_LEAK_CHECK__` (20×), `__MOVIE_MODE__`/`__MOVIE_MODE` (11×), `__HEIGHT_CACHE_TRACE__` (5×), `_TEST` (4×, `EterGrnLib`), `__RENDER_SLOT_AREA__`, `__DEBUG`, `__ATTACK_SPEED_CHECK__`, `__20040725_CAMERA_WORK__`, `ATTACK_TIME_LOG`, `CHECK_LOD`, `COUNT_SHOWING_SPHERE` (jeweils inkl. auskommentiertem `//#define`).
- [-] `[1a-08]` **Bewusst behalten** (nie definiert, aber Konfigurations-/Algorithmus-Alternativen eingebetteter Bibliotheken oder Feature-Gates mit Bedeutung):
  - SpeedTree-Wrapper `WRAPPER_USE_GPU_WIND`, `WRAPPER_USE_CPU_WIND`, `WRAPPER_USE_DYNAMIC_LIGHTING`, `WRAPPER_USE_CPU_LEAF_PLACEMENT`, `WRAPPER_NO_BILLBOARD_MODE`, `WRAPPER_RENDER_HORIZONTAL_BILLBOARD`, `WRAPPER_FOREST_FROM_STF`, `WRAPPER_UP_POS_Y`, `SPEEDTREE_LIGHTING_DYNAMIC` (`src/SpeedTreeLib/SpeedTreeConfig.h`) → bei Schritt 3d entscheiden (GPU-Wind/Lighting könnte relevant werden).
  - SphereLib `SPHERELIB_STRICT`, `__STATIC_RANGE__`; `EterLib/lineintersect_utils.cpp` `USE_CRAMERS_RULE`, `CHECK_ANSWERS` → Drittcode, beim Bereinigen der Libs mitbetrachten.
  - `_USE_CPP_RTL_FLIP` (`EterPythonLib/PythonWindow.cpp`) – alternative RTL-Ausrichtung, relevant für die arabische Locale (`ae`).
  - `_LIVE` (`UserInterface/PythonApplicationWebPage.cpp`) – enthält die **WebView-Härtung** (DevTools, Kontextmenü, Zoom aus). Wird nie aktiviert → siehe `[2c-06]`.
  - SDK-/Systemmakros (`D3D_DISABLE_9EX`, `VC_EXTRALEAN`, `APSTUDIO_*`, `LZO1X_999_MEM_COMPRESS`, `BYTE`, `__BORLANDC__`) – keine Projektschalter.

### Schritt 1b
*Ungenutzte Funktionen, Klassen, Variablen & Includes*
- [x] `[1b-01]` `sc_apszPythonLibraryFilenames` entfernt – `src@7cda687`.
- [x] `[1b-02]` `GrannyError()` entfernt (war nie registriert). Falls das Granny-Logging später aktiviert werden soll: Funktion neu anlegen (Vorlage in `src@82d13c0`, `UserInterface.cpp`) und in `Setup()` statt `nullptr` eintragen → Kandidat für Schritt 2c.
- [x] `[1b-03]` Label `Clean:` entfernt – `src@7cda687`.
- [x] `[1b-04]` `#include "ProcessScanner.h"` in `UserInterface.cpp` und `PythonApplication.cpp` entfernt – `src@7cda687`. `ProcessScanner.*` sind jetzt vollständig unreferenziert → `[1c-01]`.
- [x] `[1b-05]` `CPythonLauncher::RunMemoryTextFile`, `RunCompiledFile` und die nur dort genutzte Hilfsfunktion `ReadCompiledFileHeader` entfernt – `src@7cda687`.
- [x] `[1b-06]` Bestätigt: `CVertexShader`/`CPixelShader` werden außerhalb von `GrpVertexShader.*`/`GrpPixelShader.*` weder verwendet noch inkludiert → als ganze Dateien nach `[1c-13]` verschoben.
- [x] `[1b-07]` `m_pyNetworkDatagram` – Kommentarreste mit `[1a-06]` entfernt.
- [x] `[1b-08]` `if (this)` im `CTimer`-Konstruktor entfernt (Rumpf unverändert) – `src@7cda687`. **Nicht geändert:** `if (0 != dwServerTime)` in `ELTimer_SetServerMSec` – die Bedingung wirkt (bei 0 werden `gs_dwServerTime`/`gs_dwClientTime` nicht gesetzt); nur der Kommentar „für Nanomite“ ist veraltet.
- [x] `[1b-09]` Zusätzlich entfernt (je 1 Vorkommen = nur Definition) – `src@7cda687`: `s_wBoxIndicies` (`EterPythonLib/PythonGraphic.cpp`), `s_lpStencil` (`EterLib/GrpDevice.cpp`), `c_fNearLodScale`, `c_fFarLodScale`, `LOD_APPLY_MAX` (`EterGrnLib/LODController.cpp`), Deklaration `CInstanceBase::ChangeEffectTexture` (nie definiert, `UserInterface/InstanceBase.h`).
- [x] `[1b-11]` Toter Python-Exception-Sender entfernt (`IPythonExceptionSender`, `g_pkExceptionSender`, `SetExceptionSender`, Binding `dbg.RegisterExceptionString`) – `src@01666ed`; Aufruf in `system.py` entfernt – `cl@3c23f90`.
- [x] `[1b-12]` 40 ungenutzte C++-Funktionen entfernt (nur Deklaration + Definition, keine Aufrufe/Basisklassen/Funktionszeiger; `IsSelectedSlot` war schon weg) – `src@1477cf6`, nur Löschungen.
- [x] `[1b-13]` `initscriptWindow()`-Deklaration entfernt – `src@97851a8`.
- [ ] `[1b-14]` **Audit 23.12.2026**: 14 `GC`-Handler ohne Sendestelle im Server (`CHANGE_SPEED`, `CHARACTER_ADD2`, `CHARACTER_UPDATE2`, `ITEM_USE`, `LOGIN_KEY`, `LOGIN_SUCCESS3`, `MOUNT`, `OBSERVER_ADD/MOVE/REMOVE`, `REFINE_INFORMATION`, `SAFEBOX_MONEY_CHANGE`, `SKILL_COOLTIME_END`, `SKILL_LEVEL`; Abgleich `src:src/UserInterface/PythonNetworkStream.cpp` Handler-Tabellen gegen alle `GC::`-Verwendungen in `srv-src:src/game`/`src/db`). Harmlos; Entfernen nur zusammen mit dem Server-Stand (Header bleiben in `Packet.h`). Kann.
- [ ] `[1b-15]` **Audit 23.12.2026**: Python-Pflege – pyflakes 4.1.0 über `cl:assets/root` + `uiscript`: 134 ungenutzte Importe, 68 ungenutzte lokale Variablen, 13× unnötiges `global`. Mechanisch entfernbar (nach `[A-01]`, damit ein Starttest folgt). Kann.
- [-] `[1b-10]` **Bewusst nicht entfernt / unsicher:**
  - Statische Objekte mit Konstruktor-Seiteneffekt, nur einmal erwähnt: `gs_kActorInstBG` (`UserInterface/InstanceBase.cpp`), `gameThreadPool` (`UserInterface/UserInterface.cpp`, muss vor `CPythonApplication` existieren), `gs_logfile` (`EterBase/Debug.cpp`) – werden gebraucht.
  - `szArgv = CommandLineToArgv(...)` in `WinMain` wird nur angelegt und wieder freigegeben, nie gelesen – zusammen mit `nArgc` entfernbar, sobald sicher ist, dass keine Kommandozeilen-Auswertung geplant ist.
  - `#include <utf8.h>` in `ScriptLib/PythonLauncher.cpp` – nach `[1b-05]` vermutlich unbenutzt (`Utf8ToWide` kommt dort nicht mehr vor).
  - `SecureCipher::TAG_SIZE`, `HMAC_SIZE` (`EterBase/SecureCipher.h`) – unbenutzt, aber Teil der Protokoll-API.
  - `_strtoul` (`EterLib/IME.cpp`), `g_achSimpleVertexProgram` (`SpeedTreeLib/VertexShaders.h`), `GetUnitBillboard` (`SpeedTreeLib/SpeedGrassRT.h`) – Drittcode-nah, nicht tiefer geprüft.
  - Nicht systematisch untersucht: nicht-statische Memberfunktionen und freie Funktionen in Headern (hohes Fehlrisiko ohne Compiler). Empfehlung: nach einem Windows-Build mit Linker-Option `/OPT:REF` + Map-Datei oder einem Analyse-Tool gezielt nachziehen.
### Schritt 1c
*Verwaiste Dateien & tote Module*
- [x] `[1c-01]` `src/UserInterface/ProcessScanner.cpp/.h` gelöscht – `src@7a7a375`.
- [x] `[1c-02]` `src/UserInterface/PythonExceptionSender.cpp/.h` gelöscht, `#include` in `UserInterface.cpp` entfernt – `src@7a7a375`. Rest: Interface `IPythonExceptionSender`/`g_pkExceptionSender` → `[1b-11]`.
- [x] `[1c-03]` `vendor/DirectXMath` gelöscht (4 Dateien) – `src@7a7a375`.
- [x] `[1c-04]` Modul `src/Discord`, `UserInterface/Discord.h`, `extern/include/discord_rpc.h`, `discord_register.h` entfernt – `src@9cba0f6`.
- [x] `[1c-05]` `src/UserInterface/Version.py` gelöscht (`Version.h` bleibt) – `src@7a7a375`.
- [x] `[1c-06]` `assets/root/rootlibcythonizer.py`, `makepackscript_onlyrootnopython.txt`, `test_affect.py` gelöscht – `cl@1d778b0`.
- [x] `[1c-07]` 47 `vssver.scc`/`thumbs.db` (674 KB) unter `assets/` gelöscht (u. a. `Terrain`, `Zone`, `icon`, `season3_eu`) – `cl@1d778b0`.
- [x] `[1c-08]` `assets/Outdoor` gelöscht (203 Dateien, 9,2 MB; Karte `metin2_map`, `MapType "Invalid"`) – `cl@1d778b0`.
  - `cl:assets/outdoorempirebattle1` wird **nicht** gelöscht: enthält die zum Server passende `metin2_map_t1` → siehe `[2b-03]`.
- [x] `[1c-09]` **Entscheidung Projektinhaber 11.12.2026: löschen.** 26 Kartenkopien ohne aktive Server-Karte gelöscht (`season1` 14, `season2` 10, `season3_eu` 2) und 22 Atlas-Einträge ohne aktive Server-Karte aus `assets/root/atlasinfo.txt` entfernt (13 ohne Client-Daten, 9 zu den gelöschten Kopien) – `cl@d16d0d6`. **Behalten:** `season1/metin2_map_skipia_dungeon_02` (100 % Übereinstimmung mit dem Server → Kandidat für `[2b-04]`). Atlas-Duplikate aktiver Karten an anderen Positionen bleiben unangetastet. Anzeige-Namen gelöschter Karten in `uimapnameshower.py`/`locale_game.txt` bleiben (harmlos).
- [x] `[1c-10]` **Entscheidung Projektinhaber 11.12.2026: löschen.** Neu berechnet mit korrekter `npclist`-Auswertung (Alias-Zeilen `0 alias ordner`, die `mob_proto`-Spalte `FOLDER` verweist auf Aliase) – die Liste aus Schritt 0 war zu groß. Gelöscht: `metin2_patch_pet2` komplett (Vnums 20228–20232, 34021–34024 nicht im Server) + Eintrag in der Pack-Liste (`src@f278c59`), `Monster/…/metinstonebig`, `NPC/…/goldstatue`, `NPC/…/mirinae_brother`, `NPC/…/sinseon` (der Server nutzt 20095/20356, geladen werden aber die Kopien unter `season1/season1/npc/` über `#`-Pfade), `donkey` in `metin2_patch_dragon_rock` und `_texcache`; 16 zugehörige `npclist`-Zeilen – `cl@d16d0d6`.
- [x] `[1c-12]` `JpegFile.*` in `[2b-05]` entfernt (Stubs durch echte JPEG-Ausgabe ersetzt).
- [x] `[1c-13]` `src/EterLib/GrpVertexShader.cpp/.h`, `GrpPixelShader.cpp/.h` gelöscht – `src@7a7a375`.
- [x] `[1c-14]` 5 Python-2-Hilfsskripte aus `assets/` entfernt – `cl@97ca190`; danach parst jede `.py` unter `assets/` mit Python 3.
- [x] `[1c-11]` `extern/include/rapidjson` gelöscht (37 Dateien) – `src@7a7a375`.

### Schritt 1d
*Obsoletes Python <-> C++-Glue*
- [x] `[1d-01]` Modul `grpThing` entfernt: `src/EterPythonLib/PythonGraphicThingModule.cpp` gelöscht, Deklaration `initgrpThing` aus `StdAfx.h` – `src@113672c`.
- [x] `[1d-02]` `psyco`-Block (39 Zeilen, auskommentierter String) aus `assets/root/system.py` entfernt – `cl@669ebfb`.
- [x] `[1d-03]` 9 Bezeichner `TRUE`/`FALSE` in `ui.py`, `interfacemodule.py`, `intrologin.py`, `consolemodule.py` durch `True`/`False` ersetzt (per `tokenize`, nur NAME-Token) und die Builtin-Konstanten aus `CPythonLauncher::Create` entfernt – `src@113672c`, `cl@669ebfb`. `Fixed TRUE` in `textureset/*.txt` sind C++-Daten, unverändert.
- [x] `[1d-04]` **150 ungenutzte Python-Bindings** entfernt (Tabelleneintrag + Wrapper), Name kommt in keiner Datei unter `assets/` vor (Text und Binär geprüft): `grp` 21, `chr` 19, `background` 16, `net` 14, `player` 14, `wndMgr` 13, `ime` 7, `miniMap` 6, `item` 5, `exchange` 4, `chrmgr` 4, je 3 `grpImage`, `grpText`, `chat`, `nonplayer`, `skill`, `textTail`, je 2 `dbg`, `effect`, `guild`, je 1 `event`, `safebox`, `snd` – `src@113672c`. Vollständige Namensliste im Commit.
- [x] `[1d-05]` **103 ungenutzte Bindings** entfernt (Tabelleneintrag + Wrapper, 1.384 Zeilen) – `src@1cc65fd`. Kriterium: `modul.name` in keinem Skript; kein Alias/`getattr`/`__import__` auf C++-Module; keine `.py` außerhalb `assets/`. Gegenprobe: jeder von Skripten genutzte `modul.name` existiert weiter. CI `48963120132` ok.
- [x] `[1d-06]` **221 ungenutzte Modul-Konstanten** entfernt – `src@f4471b3`, CI `48964022069` ok. Bewusst behalten: vollständige Tastentabelle `app.DIK_*`.

---

## Schritt 2 — Bekannte Bugs fixen

### Schritt 2a
*Crashs & Instabilitäten / Lebenszyklus*
- [x] `[2a-01]` `CFileLoaderThread::m_bShutdowned` jetzt `std::atomic<bool>`; nach `Shutdown()` fertig gewordene Ladeaufträge werden freigegeben statt in die bereits geleerte Queue gelegt (Leck) – `src@2750905`.
- [-] `[2a-02]` `CPackManager::GetFileWithPool`/`IsExist` lesen `m_entries` ohne Lock, `AddPack` sperrt – **bewusst unverändert**: Packs werden nur beim Start (vor dem Thread-Pool) geladen. Relevant erst, falls Packs zur Laufzeit nachgeladen werden – `src:src/PackLib/PackManager.cpp`.
- [x] `[2a-03]` **Use-after-free beim Beenden behoben:** `CGameThreadPool` wurde in `CPythonApplication::Destroy()` erst nach `m_pyBackground`, `m_RaceManager`, `m_kChrMgr` usw. beendet; laufende Datei-/Karten-Ladeaufträge konnten auf zerstörte Objekte zugreifen. Pool wird jetzt als Erstes beendet (`Destroy()` ist idempotent; spätere `Enqueue`-Aufrufe laufen synchron) – `src@2750905`.
- [x] `[2a-06]` → **verschoben nach `[2b-06]`** (Logikfehler, kein Absturz).
- [x] `[2a-07]` → **verschoben nach `[3a-07]`**: `(DWORD)mc_pcurEnvironmentData` dient nur als Änderungszähler (`m_kSTPD.m_dwLightVersion`), kein Absturz; Warnung C4311 bei der Toolset-Bereinigung beheben.
- [x] `[2a-08]` → **verschoben nach `[2b-07]`**: HKL-Konstanten wie `_CHT_HKL_DAYI` werden auf x64 als 32-Bit-Werte verglichen; echte HKL-Werte sind vorzeichenerweitert → Erkennung traditionell-chinesischer IMEs schlägt fehl (`src:src/EterLib/IME.cpp` Z. 952, 1478, 1487, 1558, 1737). Kein Absturz.
- [x] `[2a-09]` `DumpProto`: `%s` erhielt `0` (Absturz beim Ausgeben der Mob-Tabelle) – Platzhalter entfernt; `size_t` mit `%zu` – `src@2750905`.
- [x] `[2a-10]` → **verschoben nach `[3a-08]`**: verworfene `[[nodiscard]]`-Rückgabewerte in `sys_log`-Aufrufen (`src:src/UserInterface/MarkManager.cpp`), kein Absturz.
- [x] `[2a-05]` → **verschoben nach `[2b-05]`** (Logikfehler, kein Absturz).
- [x] `[2a-11]` `TEMP_CAreaLoaderThread::m_bShutdowned` (Karten-Lader) ebenfalls `std::atomic<bool>` – gleiches Muster wie `[2a-01]` – `src@2750905`.
- [ ] `[2a-12]` Keine reproduzierbaren Absturzberichte vorhanden. Für weitere 2a-Arbeit: `syserr.txt`/Crash-Dumps vom Projektinhaber sammeln; zusätzlich ASan-Build (`-DENABLE_ASAN=ON`) per CI prüfen.
- [x] `[2a-13]` **Audit 23.12.2026**: **Empfangs-Handler ohne Längenprüfung (Stapelüberlauf bei übergroßem Paket)** – `src:src/UserInterface/PythonNetworkStreamPhaseGame.cpp` Z. 928–940 `RecvChatPacket` (`char buf[1024+1]`, Länge aus dem Paket bis 65.000; `length < sizeof(kChat)` nicht abgefangen), Z. 1052–1062 `RecvWhisperPacket` (`char buf[512+1]`, nur `assert`), Z. 2455/2467/2488/2501/2515 `RecvMessenger` (`char char_name[24+1]`, Länge als Byte bis 255). Der Server sendet heute keine so langen Daten; Risiko über fehlerhaften Server bzw. Mittelsmann (`[2d-c1]`). Länge prüfen, Überschuss verwerfen oder trennen. MITTEL, sollte vor Live. **Erledigt 23.12.2026 (`src@4ac31d7`):** neue `src:src/UserInterface/PacketLengthGuard.h`; Chat (Text > 1024 Byte gekürzt, `length` < Kopf verworfen), Flüstern (> 512 gekürzt, `szNameFrom` abgeschlossen, `line` 256 → 582 Byte), Messenger (Puffer für jede Byte-Länge, Lesen nur innerhalb des Pakets), im Durchgang zusätzlich Shop (`shop_tab_count` > 3 schrieb hinter `m_aShoptabs`), Gilde/`LOGIN_FAILURE` (Abschluss-Null), Gildensymbol (Unterlauf). Immer genau `length` Byte verbraucht, `TraceError` max. 20/min. Host-Test mit ASan/UBSan, CI grün – Einzelheiten `DONE.md` „Audit-Punkt 3“.
- [ ] `[2a-14]` **Audit-Folge 23.12.2026** (aus `[2a-13]`): **Feste Namensfelder in Paketstrukturen ohne erzwungene Abschluss-Null** – viele Handler geben `char[...]`-Felder aus Server-Paketen direkt als C-Text weiter, z. B. `TNPCPosition.name` in `RecvNPCList` (`src:src/UserInterface/PythonNetworkStreamPhaseGame.cpp` Z. 4051 → `RegisterAtlasMark`). Der Server schließt die Felder heute ab; ein fehlerhafter Server/Mittelsmann (`[2d-c1]`) könnte ein Überlesen bis zur nächsten Null auslösen (nur lesend, kein Schreiben). In `[2a-13]` behoben nur in den dort bearbeiteten Handlern (Flüstern, Shop-Reiter, Gilde, `LOGIN_FAILURE`). Vorschlag: bei Gelegenheit je Handler `feld[sizeof(feld) - 1] = '\0'` bzw. zentral beim Empfang. NIEDRIG, Kann.

### Schritt 2b
*Gameplay-, Netzwerk- & UI-Logik*
- [x] `[2b-05]` **Screenshots repariert:** `CPythonGraphic::SaveJPEG` nutzt jetzt `stbi_write_jpg_to_func` (Qualität 100, Unicode-Pfad via `_wfopen`, Fehlerprüfung) statt des immer fehlschlagenden Stubs; `EterLib/JpegFile.h/.cpp` entfernt – `src@bd06688`. **Re-Check:** 16-Bit-Formate lasen 4 statt 2 Byte je Pixel (Überlesen am Surface-Ende) → behoben `src@1c7128f`.
- [x] `[2b-06]` 8 Aufrufe auf nicht existierende Bindings beseitigt: Konsolenbefehle `disconnect`, `regchre`, `snds`, `asnds` (lösten AttributeError aus) samt Methoden entfernt; nie aufgerufene Wrapper `ui.SetHorizontalAlignArabic`, `ui.ClearSlotCoolTime`, `uiminimap.__RegisterMiniMapColor`, `uishop.ShopDialog.SetItemData` entfernt – `cl@006637d`.
- [x] `[2b-07]` IME: HKL-Konstanten als DWORD, Vergleich über `HKLToDWORD()` (untere 32 Bit) – Erkennung chinesischer IMEs auf x64 funktioniert wieder; C4311/C4312 in `IME.cpp` beseitigt – `src@4dbb4f1`.
- [x] `[2b-03]` `metin2_map_t1`: Bereichsdaten (Terrain, `attr.atr`, Höhen, Wasser, Objekte, Schatten, Minimap) aus der server-passenden Fassung übernommen (89,5 % → **100 %**), `setting.txt` behält `t1.msenv` (das Original-`map_b_fielddungeon2.msenv` fehlt im Client); Duplikat `assets/outdoorempirebattle1` entfernt – `cl@5586a17`.
- [x] `[2b-04]` `season2/metin2_map_skipia_dungeon_01` (94,8 % → **100 %**, exakte season3_eu-Fassung, Duplikat entfernt) und `metin2_map_skipia_dungeon_02` (96,9 % → **100 %**, Bereichsdaten aus season1, `setting.txt` mit `TerrainVisible 0` behalten) – `cl@5aed968`. **Ohne bessere Fassung im Repo, daher unverändert:** `deviltower1` 92,6 %, `milgyo`, `t2–t4`, `guild_01–03`, `wl_01`, `sungzi` 97–99,6 %, `trent02` (Größe 4×4 vs. 3×3), `sungzi_*_hill_*`/`sungzi_snow_pass*` 2,5–6,4 % (Messmethode für diese Karten unklar).
- [-] `[2b-01]` Pack-Priorität (zuletzt geladener Pack gewinnt, Patch-Packs stehen vor den Basis-Packs; 889 abweichende Überlagerungen) – **bewusst global unverändert**: Ein Umdrehen der Reihenfolge würde alle 889 Fälle auf einmal umkehren, ohne dass je Fall belegt ist, welche Fassung richtig ist. Die nachweisbar falschen Fälle (Karten mit Server-Abgleich) wurden einzeln korrigiert: `[2b-03]`, `[2b-04]`.
- [-] `[2b-02]` SQL-Escaping – betrifft nur den Server (`m2dev-server-src`), im Client nicht anwendbar.
- [x] `[2b-10]` **Audit 23.12.2026**: **`DispatchPacket` prüft die registrierte Mindestgröße nicht** – `PacketHandlerEntry::minSize` (`src:src/UserInterface/PythonNetworkStream.h` Z. 24) wird nirgends gelesen; `DispatchPacket` (`PythonNetworkStream.cpp` Z. 325–380) prüft nur 4…65.000 Byte und nicht, ob der Handler genau `length` Byte verbraucht hat. Größenfehler (wie früher `VIEW_EQUIP`/`PLAYER_CREATE_FAILURE`/`QUEST_INFO`) zerlegen so den Empfangsstrom statt klar gemeldet zu werden. Vorschlag: `length >= minSize`, nach dem Handler Rest bis `length` verwerfen + `TraceError`. MITTEL. **Audit-Folge 23.12.2026 (aus `[2a-13]`):** Nach `[2a-13]` gibt es keinen Speicherfehler mehr durch falsche Längen in den geprüften Handlern; offen bleibt das **Überlesen in das nächste Paket** (nur Gleichlauf, kein Speicherfehler) in Schleifen, deren Anzahl nicht gegen `length` geprüft wird: `RecvDuelStartPacket`, `RecvSyncPositionPacket` (`PhaseGameActor.cpp`), `RecvGuildSub_List`/`_Name`/`_WarList`/`_WarEndList`, `RecvLandPacket`, `RecvNPCList`, `RecvQuestInfoPacket`, `RecvScriptPacket` (Fehler nach bereits gelesenem Kopf), sowie `RecvGuild` und alle Handler fester Größe bei `length` < Struktur. Empfehlung für `[2b-10]`: Lesegrenze je Paket in `CNetworkStream` (Recv über `length` hinaus schlägt fehl) + Rest bis `length` verwerfen; die Hilfen aus `PacketLengthGuard.h` lassen sich dafür nutzen. Wechselwirkung: die `[2a-13]`-Handler verbrauchen bereits genau `length` Byte, eine Prüfung in `DispatchPacket` meldet für sie also nichts. **Erledigt 23.12.2026 (`src@c545279`):** neue `src:src/EterLib/PacketReadLimit.h`; Lesegrenze je Paket in `CNetworkStream` (Peek/Recv über das Paketende schlagen fehl), `DispatchPacket` verwirft `length` < `minSize`, verwirft ungelesenen Rest und meldet Über-/Unterlesen (max. 20/min). Gleiches in `CAccountConnector`/`CGuildMarkUploader`/`CGuildMarkDownloader` (ohne `MARK_IDXLIST`/`MARK_BLOCK`). Alle 104 registrierten `minSize` gegen die Server-Strukturen geprüft: keine Abweichung (90 gesendet, 14 vom Server nicht gesendet); korrigiert nur die Wartegröße `LOGIN_FAILURE` in `AccountConnector.cpp`. CI `51434922947` grün, Host-Test ASan/UBSan – Einzelheiten `DONE.md` „Audit-Punkt 4“.
- [x] `[2b-11]` **Audit 23.12.2026**: **`NameError` in der Charaktererstellung** – `cl:assets/root/introcreate.py` Z. 555/557 rufen `__SelectGender(MAN_PAGE)`/`(WOMAN_PAGE)`; definiert sind nur `MAN`/`WOMAN` (vgl. Z. 262). Auslöser: F1/F2 (DIK 59/60) im Erstellungsfenster. Fix: `MAN`/`WOMAN`. Muss (klein). **Erledigt 23.12.2026 (`cl@ac64e81`).**
- [ ] `[2b-15]` **Audit-Folge 23.12.2026** (aus `[2b-10]`; Nummer 14 übersprungen, um Verwechslung mit `srv:[2b-14]` zu vermeiden): **`CServerStateChecker::Update` liest die Kanalliste ohne Längen- und Vollständigkeitsprüfung** – `src:src/UserInterface/ServerStateChecker.cpp` Z. 73–113 verbraucht den Kopf von `RESPOND_CHANNELSTATUS` schon, bevor das ganze Paket da ist (bei geteilter Ankunft wird der Rest später falsch gelesen), `nSize` (`int` aus dem Paket) wird nicht gegen `length` geprüft. Kein Speicherfehler (nur `Recv` in feste Strukturen), Verbindung wird danach ohnehin getrennt. Vorschlag: auf `length` warten, `nSize` gegen `(length - 9) / sizeof(TChannelStatus)` prüfen bzw. `__RunFramedPacket` nutzen. NIEDRIG, Kann.
- [ ] `[2b-12]` **Audit 23.12.2026**: **Tote UI zu nicht vorhandenen Server-Funktionen** – Flüster-Knöpfe „Ignorieren"/„Melden" (`cl:assets/root/uiwhisper.py` Z. 85–111, 219/232 immer `Hide`, Befehle `/ignore`, `/reportviolentwhisper` gibt es im Server nicht); `uipointreset.py` (`/pointreset` fehlt im Server, Auslöser `CPythonNetworkStream::SendPointResetPacket` wird nie aufgerufen); `SameLogin_SetLoginPhase` (`networkmodule.py` Z. 193) und `SameLoginDisconnect` (`introselect.py` Z. 350) ohne Aufrufer; Entwickler-Konsole `consolemodule.py` Z. 69/71 (`reload` fehlt in Py3), Z. 93 (`isVisible`), Z. 268 (`EffectFileName`). Entfernen oder reparieren. Kann.
- [ ] `[2b-13]` **Audit 23.12.2026**: Nach `LOGIN_FAILURE` bleibt die Auth-Verbindung offen (`src:src/UserInterface/AccountConnector.cpp` `__AuthState_RecvAuthFailure`); der Server schließt sie seit `srv:[2d-14]` nach 60 s still. Client sollte nach der Meldung selbst trennen (spart Server-Verbindungen, die Grenze je IP ist 32). Kann.

### Schritt 2c
*Konfiguration, Pfade & Runtime*
- [-] `[2c-01]` Feste Server-IP in `assets/root/serverinfo.py` – **bewusst unverändert**: ist die Adresse des eigenen Servers; ein Auslagern in eine Konfigurationsdatei ist eine Produktentscheidung, kein Fehler.
- [x] `[2c-02]` `PackInitialize` meldet fehlende/defekte `.pck` jetzt in `syserr.txt` (Rückgabewert von `AddPack` wurde ignoriert); `%zu` für `size_t` – `src@5a88002`. Die feste Pack-Liste selbst bleibt bewusst (Reihenfolge bestimmt die Priorität, s. `[2b-01]`).
- [x] `[2c-03]` `LoadLocaleData`: Fehlermeldungen nennen jetzt `SkillDesc.txt`/`SkillTable.txt` statt der `mob_proto` – `src@95b1815`.
- [x] `[2c-05]` Atlas-Eintrag `map_b_fielddungeon 3200000 0 2 2` für Server-Karte 100 ergänzt – `cl@0e08554`. **[!] BLOCKIERT:** Server-Karte 101 `metin2_map_resources_zon` – im Client existieren keine Kartendaten; ohne Quelldaten (Terrain, Objekte) nicht herstellbar. Empfehlung: Karte im Server aus `MAP_ALLOW_SPECIAL` nehmen oder Kartendaten beschaffen.
- [x] `[2c-06]` WebView-Härtung (DevTools, Kontextmenü, Browser-Kürzel, Zoom aus) jetzt bei `_LIVE || _DISTRIBUTE` aktiv, d. h. in Release/RelWithDebInfo – `src@280db87`.
- [x] `[2c-04]` README: Konfiguration `MinSizeRel` entfernt (existiert nicht) – `src@efd4ad6`; C17 wird mit `[3a-01]` in CMake gesetzt.
- [ ] `[2c-07]` **Audit 23.12.2026**: **Item-Mall/WebView ohne Ziel** – `/in_game_mall` (`cl:assets/root/uitaskbar.py` Z. 567, `uisystem.py` Z. 127) → Server sendet `mall http://<WEB_MALL_URL>/ishop?…` (`srv-src:src/game/cmd_general.cpp` Z. 1971, **HTTP**), Homepage existiert noch nicht; fest eingetragene Alt-URLs `uishop.py` Z. 478 (`metin2.co.kr`) und `consolemodule.py` Z. 441. Bis zur Homepage Knöpfe ausblenden, danach HTTPS. **Server-Gegenstück nötig** (URL-Schema). Kann.
- [ ] `[2c-08]` **Audit 23.12.2026**: Manifest `requireAdministrator` (`src:src/UserInterface/CMakeLists.txt` Z. 4) → `asInvoker`, Schreibpfade (`syserr.txt`, `mark/`, `upload/`, Screenshots) unter `%LOCALAPPDATA%`. Kann.

### Schritt 2d (Gegenstücke zu Server-Einträgen)
- [x] `[2b-09]` **Zielmenü-Knopf „Chat sperren (Abstimmung)“ ohne Wirkung** – Gegenstück zu `srv:[2b-09]` (Server F-12a, 22.12.2026): Der Server-Befehl `/vote_block_chat` ist bewusst abgeschaltet (wäre für jeden Spieler nutzbar und würde andere 10 s stumm schalten) und bleibt nur als leerer Befehl registriert. Der Client zeigt den Knopf weiter: `cl:assets/root/uitarget.py` Z. 34/55 (`BTN_VOTE_BLOCK_CHAT`), Z. 146 (Ereignis), Z. 210 (`__ShowButton` in `Open` ohne VID, also für ein Ziel nur mit Namen), Z. 411–413 (`__OnVoteBlockChat`). Vorschlag: Z. 210 entfernen (Knopf nie zeigen) oder Knopf samt Methode streichen. Kein Paket- oder Protokollwechsel. **Audit 23.12.2026**: weiterhin offen, Zeilen bestätigt (Befehl jetzt Z. 412); **Muss** vor Testbetrieb (zusammen mit `[2d-16]`, `[2b-11]`, danach `[A-01]`). **Erledigt 23.12.2026 (`cl@ac64e81`).**
- [x] `[2d-16]` **Gildenzeichen ohne Mindest-Gildenstufe** – Gegenstück zu `srv:[2d-16]` (Server erledigt 15.12.2026: Upload nur noch durch den Gildenleiter mit gültigem `handle`/`random_key`, **keine Mindeststufe mehr**). Der Client prüft selbst noch Stufe 3: `cl:assets/root/uiguild.py` Z. 1674 `if guild.GetGuildLevel() < int(localeInfo.GUILD_MARK_MIN_LEVEL)` mit `cl:assets/root/localeinfo.py` Z. 16 `GUILD_MARK_MIN_LEVEL = '3'` → auf `'0'` setzen oder die Prüfung (Z. 1674–1675) entfernen; der Text `GUILD_MARK_NOT_ENOUGH_LEVEL` (`locale/*/locale_game.txt`, fr nennt sogar Stufe 4) wird dann nicht mehr gebraucht. Sonst **keine** Client-Änderung nötig: Paketformat unverändert, `GuildMarkUploader` sendet `handle`/`random_key` bereits nach dem Schlüsseltausch (`src:src/UserInterface/GuildMarkUploader.cpp` `__LoginState_RecvKeyCompleteAndLogin`); die Knöpfe sieht nur der Gildenleiter (`uiguild.py` Z. 1437), das entspricht der Server-Regel. Hinweis: Lehnt der Server ab (kein Leiter, Schlüssel ungültig), trennt er nur die Zeichen-Verbindung – der Client zeigt dazu keine Meldung (optional, kein Fehler). **Audit 23.12.2026**: weiterhin offen, Zeilen bestätigt; der Server-TODO (⚑ Projektinhaber) verweist auf diese Anpassung. **Muss** vor Testbetrieb. **Erledigt 23.12.2026 (`cl@ac64e81`).**
- [ ] `[2d-c1]` **Audit 23.12.2026** (*c = Client-eigener Eintrag*): **Schlüsseltausch ohne Server-Authentisierung** – `CNetworkStream::RecvKeyChallenge` (`src:src/EterLib/NetStream.cpp` Z. 637–675) übernimmt `server_pk` ungeprüft (`crypto_kx`); `crypto_sign` kommt weder im Client noch im Server vor. Schutz nur gegen passives Mitlesen, ein aktiver Mittelsmann kann Passwörter (`LOGIN3`) lesen. Vorschlag: Ed25519-Serverschlüssel signiert `server_pk‖challenge`, öffentlicher Schlüssel fest im Client. **Server-Gegenstück nötig**, Protokolländerung gleichzeitig. MITTEL, sollte vor Live.
- [x] `[2d-c2]` **Erledigt (Audit-Punkt 5, 23.12.2026, `src@d253566` + `src@77981ca`, Server-Gegenstück `srv-src@d94f10f` + `srv-src@def45c8`):** Gildensymbole werden vor dem Speichern (`GuildMarkDownloader.cpp` Z. 488 ff.) und vor dem Laden als Textur (`InstanceBase.cpp` Z. 819 ff., ungültige Datei wird gelöscht) geprüft: JPEG-Markerstruktur, nur SOF0/1/2, 8 Bit, 1 oder 3 Komponenten, genau **64 × 128**, Ende EOI, ≤ 64 KB (`src/UserInterface/GuildSymbolCheck.h`, gleich im Server) und zusätzlich `stbi_info_from_memory` (`GuildSymbolFile.cpp`); Meldungen max. 20/min. Uploader prüft dasselbe vor dem Senden. Server lehnt ungültige Uploads ab und verwirft gespeicherte ungültige Symbole beim Start. Wire-Format unverändert. Restpunkt → `[2d-c6]`.
- [x] `[2d-c4]` **Erledigt (Server-Gegenstück, 24.12.2026, `srv-src@e36346d`):** `CShopEx::AddGuest` nullt das Feld und kopiert höchstens 31 Zeichen (`srv-src:src/game/shopEx.cpp` Z. 80–83), Leitungsgröße unverändert 32 Byte; ASan vorher `heap-buffer-overflow` READ 32 bei einem 19-Zeichen-Reiternamen, nachher alle Bytes nach dem Namen Null; keine weitere Stelle mit dem Muster im Server (Einzelheiten `srv-src:Documents/DONE.md` „Nachtrag Client-Audit“). Ursprünglicher Befund: **Audit-Folge 23.12.2026** (aus `[2a-13]`, nur Server): `srv-src:src/game/shopEx.cpp` Z. 80 `memcpy(pack_tab.name, shop_tab.name.c_str(), SHOP_TAB_NAME_MAX)` kopiert immer 32 Byte aus einem `std::string` (`shopEx.h` Z. 9) – bei kürzeren Reiternamen liest der Server über das Ende des Strings hinaus und sendet fremden Speicherinhalt; bei genau 32 Zeichen fehlt die Abschluss-Null. Der Client schließt den Namen seit `[2a-13]` selbst ab. **Server-Gegenstück nötig:** `strlcpy`/`memset` + Kopie mit `min(size, 32)`. NIEDRIG.
- [x] `[2d-c5]` **Erledigt (Server-Gegenstück, 24.12.2026, `srv-src@98b6994`):** Punktestand als `int32_t` (`srv-src:src/game/guild_war.cpp` Z. 82–111, 209–217, `war_map.cpp` Z. 641–648, `static_assert` 12 Byte Nutzlast); im Testsystem Gildenkrieg ausgelöst: `WAR_SCORE` jetzt `length=17`, Nutzlast 12 Byte. Windows-Server (MSVC, `long` = 4 Byte) war nie betroffen. Der Client-Schutz aus `[2b-10]` bleibt (ältere Server). Ursprünglicher Befund: **Audit-Folge 23.12.2026** (aus `[2b-10]`, nur Server): **Gilden-Unterpaket `WAR_SCORE` 4 Byte zu lang** – `srv-src:src/game/guild_war.cpp` Z. 77/99/106 und Z. 204/211 sowie `war_map.cpp` Z. 641/647 senden den Punktestand mit `sizeof(long)` = 8 Byte (Linux x64); der Client liest `TPacketGuildWarPoint` mit `int32_t lPoint` (`src:src/UserInterface/Packet.h` Z. 2229, `RecvGuildSub_WarPoint` in `PythonNetworkStreamPhaseGame.cpp` Z. 3624; Client-Name `WAR_POINT` = Server-`WAR_SCORE`, gleicher Wert). Vorher blieben 4 Byte im Puffer und zerlegten den Empfangsstrom („Unknown packet header“, Puffer geleert); seit `[2b-10]` werden sie verworfen und je Paket einmal gemeldet (max. 20/min). `war_map.cpp` Z. 647 liest zudem 8 Byte aus `int iScore`. **Server-Gegenstück nötig:** `int32_t`/`sizeof(int32_t)`. NIEDRIG.
- [ ] `[2d-c6]` **Neu (Audit-Punkt 5, nur Befund):** Ladekette `CGraphicImageTexture::CreateFromMemoryFile` (`src/EterLib/GrpImageTexture.cpp` Z. 171 ff.) versucht DDS → stb → **D3DX** (`D3DXCreateTextureFromFileInMemoryEx`, alle D3DX-Formate). Für Gildensymbole ist das durch `[2d-c2]` auf geprüfte 64×128-JPEGs beschränkt; schlägt stb bei einer kaputten Entropie-Kodierung fehl (im Fuzzing ca. zwei Drittel der Mutationen, die die Strukturprüfung bestehen), bekommt aber noch D3DX die Daten. Vorschlag: für Dateien unter `mark/` den D3DX-Rückfall abschalten. Außerdem toter Code: `src/EterLib/ImageDecoder.*` (keine Aufrufer; `DecodeDDS` übernimmt Breite/Höhe ungeprüft) und Client-`CGuildMarkManager::LoadSymbol/SaveSymbol/UploadSymbol` (`MarkManager.cpp` Z. 357–425, keine Aufrufer) → Dead-Code-Schritt. NIEDRIG.
- [-] `[2d-c3]` **Audit 23.12.2026** – nur Hinweis Anti-Cheat: Festplatten-Rückfall in `CPackManager` (`src:src/PackLib/PackManager.cpp` Z. 53–70, 85–95) + Import-Hook (`cl:assets/root/system.py` Z. 163–193) → jede nicht gepackte `<name>.py` im Spielordner wird importiert; Pack-Schlüssel Platzhalter (`[3b-02]`); keine Integritätsprüfung. Erst zusammen mit `[F-01]` angehen.

---

## Schritt 3 — Dependencies & C++ anheben

### Schritt 3a
*Toolset & C++-Standard*
- [x] `[3a-01]` `CMAKE_C_STANDARD 17` (+ REQUIRED) gesetzt – `src@a3b54c2`.
- [-] `[3a-02]` Pauschale `/wd4828 /wd4996 /wd5033` – **bewusst behalten**: 4828 betrifft hunderte CP949-Kommentare (Umkodierung aller Dateien wäre ein eigenes, großes Vorhaben), 4996 = veraltete CRT-Funktionen (`sprintf` usw.) projektweit, 5033 = `register` in Drittcode.
- [x] `[3a-03]` CI-Workflow um Branch `ki` und `workflow_dispatch` erweitert – `src@40e55a9`. Hinweis: Pushes aus dieser Umgebung lösen den Lauf nicht automatisch aus; Start per API/„Run workflow“. Erster Lauf `48867633712`: **Erfolg**.
- [x] `[3a-07]` `MapManager.cpp`: Cast über `UINT_PTR` explizit (C4311 weg, Verhalten gleich) – `src@684615d`.
- [x] `[3a-08]` `sys_log` in `MarkManager.cpp`/`MarkImage.cpp` als `((void)0)` (C4834 weg) – `src@b6ad667`.
- [x] `[3a-05]` zstd nur als Bibliothek (`ZSTD_BUILD_PROGRAMS/TESTS OFF`) – `src@0b2fcb6`; Build-Schritt in CI ~8,2 → ~5,4 min.
- [x] `[3a-06]` `/ignore:4099` für MSVC-Linker – `src@63fa0e4`; 236 → 0 Meldungen.
- [x] `[3a-04]` **C++-Standard 20 → 23** (`CMAKE_CXX_STANDARD 23`, REQUIRED) – `src@a3b54c2`; Windows-CI ohne Fehler.
- [ ] `[3a-09]` **Audit 23.12.2026**: Warnstufe nur /W3 (CI `48964022069`: 2 Meldungen, beide fremd: `C4005` FreeType `ftsystem.c` Z. 29, `LNK4075`). Vorschlag: einmal `/W4` messen (wie Server F-12b), `/guard:cf` ergänzen, `WINDOWS_IGNORE_PACKING_MISMATCH` testweise entfernen. Kann.

### Schritt 3b
*Hilfs- & Systembibliotheken*
- [x] `[3b-01]` Aktualisiert: **miniaudio 0.11.22 → 0.11.26** (`src@0cbe7e4`), **libsodium 1.0.20 → 1.0.22** (`src@fb8880c`), **zstd 1.5.7 → 1.6.0** und **FreeType 2.13.3 → 2.14.3** (`src@ce89ef8`, CMake-Nachbesserung `src@e618643`); Windows-CI `48877339529` ohne Fehler. Bereits aktuell: LZO 2.10, stb_image 2.30, stb_image_write 1.16. Nicht angefasst [-]: mio, rapidjson, utf8-cpp, argparse, WIL (Header ohne Versionskennung, keine bekannten Sicherheitsprobleme; Aktualisierung nur bei Bedarf), WebView2-Loader (proprietär, NuGet hier nicht erreichbar).
- [!] `[3b-02]` **BLOCKIERT** – Pack-Verschlüsselung (Platzhalter-Schlüssel, gleiche Nonce für den Index): Behebung ändert das Pack-Format, erfordert neues Packen aller 88 `.pck` mit PackMaker unter Windows und einen Starttest; ohne lokale Laufzeitprüfung zu riskant. Empfehlung: zufälliger Schlüssel außerhalb des Repos, Nonce je Eintrag (z. B. aus Eintragsindex + Pack-Salt), danach alle Packs neu bauen.
- [x] `[3b-03]` DirectShow/DirectDraw-Video-System **entfernt** statt umgebaut (war tot: keine Aufrufer, keine Videodateien) – `src@b2742b0`; CI `48878871473` ohne Fehler.

- [x] `[3b-09]` **Erledigt (Audit-Punkt 5, 23.12.2026, `src@eeabd1c`, Server `srv-src@81c8b80`):** stb_image **2.30 → 2.34**, stb_image_write **1.16 → 1.19** in `extern/include` – unverändert aus `nothings/stb` Commit `21866938dc82` (HEAD vom 11.12.2026, Versionszeilen geprüft). Die alten Kopien waren byteweise gleich Upstream `013ac3b`/`1ee679c` (keine lokalen Änderungen). API: nur `stride` bei `stbi_write_png*` jetzt `ptrdiff_t` (Aufruf in `GuildMarkUploader.cpp` auskommentiert), sonst kompatibel. CI `51438909561` grün, nur die 2 bekannten Fremdwarnungen. Einzelheiten DONE „Audit-Punkt 5“. ~~WICHTIG (Projektinhaber 14.12.2026)~~
- [x] `[3b-10]` **Audit 23.12.2026** – Gegenstück zu `srv:[3b-10]` (bisher nicht im Client-TODO): `src:vendor/libsodium/CMakeLists.txt` setzt unter MSVC kein `NATIVE_LITTLE_ENDIAN` (Upstream-`libsodium.props` tut es). Nur Leistung, kein Formatunterschied. Kann. **→ Erledigt 24.12.2026** (`src@f5e6ae3`, DONE „Audit-Punkt 6“).
- [x] `[3b-11]` **Audit 23.12.2026**: neue Upstream-Stände – **libsodium 1.0.23** (Tag `1.0.23-RELEASE`; ChangeLog: PQ-Signaturen, SHA-256 mit CPU-Befehlen, keine Sicherheitsmeldung) und **FreeType 2.15.0** (2026-10-12; ChangeLog nennt Fehler mit möglicher Sicherheitswirkung, z. B. CVE-2026-95512). Client lädt nur Windows-Systemschriften → NIEDRIG. libsodium gemeinsam mit dem Server. Kann. **→ Erledigt 24.12.2026**: libsodium 1.0.23 (`src@22683ed`, Server `srv-src@809be3f`), FreeType 2.15.0 (`src@a1c4542`); CI `51478024713` grün. ⚑ Beim nächsten Client-Bau Schriftbild prüfen.
### Schritt 3c
*Python-Runtime & Bindings*
- [-] `[3c-01]` Py2-Shims (`Py_InitModule`, `PyString_*`, `PyInt_*`) **bewusst behalten**: Der Shim erzeugt korrekte Py3-Module (`PyModuleDef` + `PyModule_Create`, Eintrag in `sys.modules`); eine Umstellung der 34 Module auf `PyImport_AppendInittab` ändert die Initialisierungsreihenfolge und ist ohne Laufzeittest nicht absicherbar. Kein funktionaler Nutzen.
- [x] `[3c-02]` `Py_FrozenFlag` → `PyConfig` (`pathconfig_warnings=0`, sonst Verhalten wie `Py_Initialize()`) – `src@75fbd3c`; Sequenz lokal gegen Python 3.13 getestet.
- [x] `[3c-03]` Debug-Build per CI geprüft (neue Eingabe `config` im Workflow, `src@506fe92`): Konflikt LNK4098 (LIBCMT neben LIBCMTD durch die /MT-Python-Lib) gefunden und mit `/NODEFAULTLIB:LIBCMT` nur für Debug behoben – `src@7c74a11`; Debug-CI `48881637657` ohne Fehler/Konflikt. Verbleibend: LNK4075 (/INCREMENTAL wird wegen LTCG der Python-Lib ignoriert, harmlos).
- [-] `[3c-04]` `python314_static.lib` (99,7 MiB, knapp unter GitHub-Grenze 100 MiB) bleibt ohne LFS: Umstellung brächte ohne Umschreiben der Historie keinen Platzgewinn; bei einem späteren Python-Update, das die Grenze überschreitet, LFS einrichten. **Audit 23.12.2026**: **überholt** durch `[U-01]` – Lib in 2 Teile geteilt (39,3 + 63,6 MiB).

### Schritt 3d
*Granny & Grafik/DirectX*
- [!] `[3d-01]` **BLOCKIERT** – Wechsel von D3D9Ex/D3DX9 auf D3D11 o. ä. bedeutet eine Neuschreibung von EterLib/EterGrnLib/SpeedTreeLib (Device, Texturen, Fixed-Function-States, D3DX-Mathe, Effekte); nicht ohne GPU-/Laufzeittest machbar. Der Build nutzt bereits D3D9**Ex**; D3DX9 bleibt als statische Legacy-Abhängigkeit.
- [!] `[3d-02]` **BLOCKIERT** – Shader-Modernisierung (vs.1.1 → HLSL) hängt an [3d-01]/[3d-04] und ist ohne Sichtprüfung nicht verifizierbar.
- [!] `[3d-03]` **BLOCKIERT** – Granny ist proprietär (nur Binär-Lib 2.11.8, kein Update verfügbar); GPU-Skinning erfordert neue Shader-Pipeline ([3d-02]).
- [!] `[3d-04]` **BLOCKIERT** – SpeedTreeRT 1.6.0 proprietär, keine neuere Lib/Quellen im Projekt.
- [x] `[3d-05]` Debug-Build mit der einzigen Granny-Lib per CI geprüft (`48881637657`): kein CRT-Konflikt durch Granny (Konflikt kam von der Python-Lib, behoben in [3c-03]).

---

## Schritt 4 — Memory Leaks entfernen

### Schritt 4a
*CPU-/Heap-Allokationen & Lebensdauern*
- [x] `[4a-01]` Referenz-Leck beim Vorladen: `std::map` → `std::multimap`, Warteliste wird beim Zerstören geleert – `src@fd97fa5`.
- [x] `[4a-02]` RAII: `CFileLoaderThread::TData` (Queue mit `std::unique_ptr`), `CPackManager::m_pBufferPool`, `CPythonApplication` in WinMain – `src@0c94bf5`; CI `48883180475` ok.

### Schritt 4b
*VRAM, Texturen, Meshes, Granny*
- [x] `[4b-01]` Ursache (4a-01) behoben. **Messung offen** (nur lokal möglich): VRAM/Arbeitsspeicher nach mehrfachem Kartenwechsel vorher/nachher vergleichen.
- [x] `[4b-02]` Analysiert: `CTextureCache` war nie benutzt → entfernt (`src@550133b`). Device-Lost: Device ist D3D9**Ex**, dort überleben `D3DPOOL_DEFAULT`-Ressourcen ein Device-Lost; `RestoreDevice()` setzt nur States zurück – kein Leck erkennbar. Granny-Freigabe beim Kartenwechsel läuft über die Referenzzählung des ResourceManagers (jetzt mit Fix 4a-01); weiteres nur per Laufzeitprofil prüfbar.

### Schritt 4c
*Handles, Sockets, Threads, COM*
- [x] `[4c-01]` `timeBeginPeriod`/`timeEndPeriod` gepaart (gleicher Wert, auch bei vorzeitigem Ende) und ungepaartes `CoUninitialize` in WinMain entfernt (`src@1342fb4`); ungenutzte `CThread` mit Handle-Leck entfernt (`src@3ecbd28`). Geprüft ohne Befund: Sockets (`Clear()` schließt vor jedem Connect und im Destruktor), WSAStartup/WSACleanup, Datei-/Mapping-Handles in `CRC32.cpp`, Thread-Pool (idempotentes `Destroy`, siehe 2a). WebView2: COM-Objekte über WIL/ComPtr. CI `48884738186` ok.

---

## Schritt 5 — Ladezeiten verbessern

### Schritt 5a
*Messpunkte & Engpass-Analyse*
- [x] `[5a-01]` Messpunkte über neuen Helfer `EterBase/LoadTimer.h` (`[LoadTime] … ms`, nur Debug-Log): App-Initialize, Python-Start, Modul-Registrierung, `LoadLocaleData`, `CMapManager::LoadMap` – `src@ccb614a`. Werte nur lokal messbar.

### Schritt 5b
*I/O, Parsing & Asset-Ladeketten*
- [x] `[5b-01]` `cl:config/metin2.cfg` 20 → 1 ms (`cl@7c57ec4`), Wert aus Konfigurationen im Code auf 0..5 ms begrenzt (`src@304ffaa`).
- [x] `[5b-02]` Index-Keystream einmal pro Pack statt HChaCha20 je Eintrag (bitgleich), überlaufsichere Prüfungen, `file_name` terminiert, `reserve` – `src@a54f06d`. Parallelisierung des Pack-Starts nicht umgesetzt (Reihenfolge der Überlagerung muss erhalten bleiben).
- [-] `[5b-03]` Ergebnis-Vektor je Datei bleibt: er gehört dem Aufrufer (Ressource), ein Pool brächte nur Kopien. Der Pool wird für den verschlüsselten Zwischenpuffer bereits genutzt.
- [x] `[5b-04]` PackMaker speichert inhaltsgleiche Dateien je Pack nur einmal (5.171 Dateien / 88,5 MB roh) – `src@82410db`; Roundtrip unter Linux (locale, sound_m) byte-genau. Duplikate **über** Pack-Grenzen hinweg bleiben (würde Pack-Struktur ändern).

### Schritt 5c
*Caching & Vorab-/Bedarfsladen*
- [x] `[5c-01]` Kollisionen werden jetzt gemeldet statt stillschweigend falsche Ressource; dabei Pufferüberlauf in `__GetFileCRC` (static char[MAX_PATH] ohne Längenprüfung) behoben – `src@8ab39e5`. Wechsel auf 64-Bit-Schlüssel [-]: CRC32 wird auch in Map-Daten (Objekt-CRCs) verwendet.
- [-] `[5c-02]` 30-s-Fenster unverändert: nach Fix 4a-01 wirksam; Feinabstimmung erst mit lokalen Messwerten aus 5a sinnvoll.

## Nachtrag — Updates (12.12.2026)

- [x] `[U-01]` **Python 3.14.3 → 3.14.11**: Lib + Header per CI-Job `target=python-static` aus dem offiziellen Tag gebaut (`src@fc4644a`, Aufbau wie das Original: pythoncore statisch, /MT, LTCG, ohne `Py_ENABLE_SHARED`, mit zlib-ng; geteilt in 2 Libs < 100 MiB, `src@e0b2363`); eingefrorene Stdlib neu erzeugt (`src@43856f2`). CI RelWithDebInfo `48943585876` + Debug `48944167855` ohne Fehler. **Lokal testen:** Client-Start, Login, Python-Konsole.
- [x] `[U-02]` Beim Neuerzeugen gefunden und behoben: `encodings.utf_8_sig` zeigte auf den `utf_8`-Code (BOM wurde beim Dekodieren nicht entfernt).
- [x] `[U-03]` **WIL v1.0.250325.1 → v1.0.260126.7** (`src@89049bd`).
- [-] `[U-04]` argparse: Kopie ist bereits neuer als das letzte Release v3.2 – nichts zu tun.
- [ ] `[U-05]` Python 3.15 (seit 09.10.2026): Bytecode-Magic und C-API ändern sich – Ablauf: CI-Job mit `python_version=v3.15.x`, Lib-Namen `python315_*` in `extern/library/Python/CMakeLists.txt`, Stdlib mit 3.15-Interpreter neu erzeugen, Stubs `__main__`/`_tokenize` neu kompilieren, Py2-Shims prüfen, Starttest.
- [x] `[U-06]` **C17 → C23** (`src@07006e6`): MSVC kennt für C keinen Schalter `/std:c23`; CMake 4.5 setzt `/std:clatest`, laut CI-Ausgabe in allen 15 C-Projekten `LanguageStandard_C=stdclatest` (C++: 51× `stdcpp23`). CI `48959796793` ohne Fehler, keine neue Warnung. Sobald MSVC `/std:c23` anbietet, wechselt CMake automatisch – nichts zu tun.

## Audit 23.12.2026 — Laufzeittest, Release, Doku

*Bericht: `Documents/audit_client_2026-12.md`.*

- [ ] `[A-01]` **Audit 23.12.2026**: **Der `ki`-Client wurde noch nie gestartet** (nur CI-Builds). `cl:Metin2.exe`, `cl:config.exe`, `cl:assets/PackMaker.exe` sind unverändert seit `main`, Python-Änderungen wirken erst nach Neupacken. Ablauf: CI-Build (RelWithDebInfo) → `Metin2.exe`/`PackMaker.exe` ersetzen → `python pack.py --all` → Starttest gegen den `ki`-Server (Login, Charakter anlegen/wählen, Kartenwechsel, Gildenzeichen + Symbol hochladen, Screenshot, Beenden) → `syserr.txt` auswerten; dabei `[4b-01]`-Messung und `[U-01]`-Test. **Muss** (Projektinhaber, Windows).
- [ ] `[A-02]` **Audit 23.12.2026**: Versionierung – `src:src/UserInterface/Version.h` seit `main` `1.0.28249.1`; `CG::CLIENT_VERSION` sendet festen Zeitstempel `1215955205` (`PythonNetworkStreamPhaseGame.cpp` Z. 3962), Server protokolliert nur. Vorschlag: Build-Nummer aus CI, optional Mindestversion im Server (**Server-Gegenstück nötig**). Kann.
- [ ] `[A-03]` **Audit 23.12.2026**: CI/Release/Packen – Pushes lösen keinen Lauf aus (wie `srv:[3a-07]`); Artefakt ohne Version/Prüfsumme, keine Releases; `cl:assets/pack.py` meldet Fehler nur per `print` (Rückgabecode immer 0); pyflakes-Prüfung und optional ASan (`[2a-12]`) als CI-Job. Kann.
- [ ] `[A-04]` **Audit 23.12.2026**: Doku-Korrekturen STRUKTUR – `extern/include/utf8.h` ist ein eigener Projekt-Header (keine utf8-cpp-Kopie); Modultabelle nennt bei `UserInterface` noch „Videos (DirectShow)" (entfernt in `[3b-03]`); Kap. 5.4 „C-Standard nicht gesetzt"/„CI nur auf main" sind überholt. Kann.

## Neue Features (nach Abschluss der Schritte 1–5)

*Die Einträge `[F-01]` (HWID-Bann) und `[F-02]` (GM-Gruppen) stehen im Server-TODO.*

- [ ] `[F-03]` **Duplicate-Bug-Fix (Item-Duplizierung)** – vom Projektinhaber am 14.12.2026 notiert, Hauptteil im Server-TODO (`srv:[F-03]`). Client-Anteil: prüfen, ob der Client Aktionen doppelt senden kann (Doppelklick/Drag&Drop bei Handel, Shop, Lager, Inventar-Verschieben, Teilen), ob Fenster nach Warp/Logout/Kanalwechsel offene Vorgänge zurücklassen, und clientseitige Sperren nur als Ergänzung – die eigentliche Absicherung muss im Server liegen.
- [ ] `[F-04]` **Item- und Mob-Namen vollständig übersetzen** – vom Projektinhaber am 14.12.2026 notiert, Bestand und Zahlen im Server-TODO (`srv:[F-04]`). Client-Anteil: die im Client-Paket hinterlegten Item-/Mob-Namen und Beschreibungen je Sprache mit den Server-Dateien abgleichen, damit Anzeige und Server-Meldungen übereinstimmen.
- [ ] `[F-05]` **Registrierung im Client + aktuelles Passwort-Verfahren** (Projektinhaber 14.12.2026; Hauptteil `srv:[F-05]`, Details `srv:Documents/db.md`): Registrierungsfenster im Login-Bildschirm (Name, Passwort, E-Mail), neues Paket über die bestehende verschlüsselte Verbindung; das Passwort wird nur im Server gehasht (Argon2id), der Client sendet es wie beim Login verschlüsselt. Gleiches Verfahren wie Website und Datenbank.
- [ ] `[F-08]` **Automatische Wochenend-Events** (Projektinhaber 15.12.2026; Hauptteil `srv:[F-08]`): Client-Anteil optional – Anzeige laufender Events/Boni (z. B. Symbol oder Hinweis im Spielfenster).
- [ ] `[F-09]` **Veredelung über +9 – Ausrüstung Stufe 75 → 90 → 110** (Projektinhaber 15.12.2026; Hauptteil `srv:[F-09]`): Client-Anteil – neue Items im Client-`item_proto` mit Namen/Beschreibungen (`[F-04]`), Icons/Modelle der Stufen 90 und 110, ggf. Fenster oder Hinweise für den Aufstieg.
- [ ] `[F-11]` **Neue Discord-Integration (Rich Presence)** – Projektinhaber 15.12.2026 (Server-Eintrag `srv:[F-11]`). Im Discord-Profil sichtbar: **welcher Server** gespielt wird, **aktuelle Karte**, **Reich**, **Level**, **Gilde** und **Spielzeit der aktuellen Sitzung** (Startzeit ab Betreten des Spiels). Die alte Discord-RPC wurde auf Wunsch entfernt (`[1a-05]`, `[1c-04]`); neu und schlank aufbauen (offizielles Discord Social SDK oder schlanke RPC-Anbindung über die lokale Discord-IPC, ohne Absturzrisiko wenn Discord nicht läuft), abschaltbar in den Optionen, Aktualisierung nur bei Wechsel von Karte/Level/Gilde (nicht jedes Bild). Daten liegen im Client bereits vor (Hauptfigur, Karte, Reich, Gilde); Servername aus der Serverliste.
- [ ] `[F-13]` **Partikel-Batching** (Leistungs-Idee aus `Documents/audit_subbranches.md`, Branch `particle-batching`, Commits `5db6e9c`/`35c183b`, MITTEL): Partikel mit gleicher Textur und gleichen Mischmodi (Feuer, Magie, Rauch …) werden gesammelt und in **einem** Zeichenaufruf an die Grafikkarte geschickt statt einzeln → mehr Bilder pro Sekunde bei vielen Effekten (Massenkämpfe, Events). Upstream-Stand war unfertig („almost good“, Aug. 2025) und nie übernommen – bei den Leistungsschritten **neu umsetzen** und optisch prüfen (Zeichenreihenfolge, Transparenz, Mischmodi), vorher/nachher FPS messen.
- [ ] `[F-14]` **Vorgemerkt – PK-Schutzmodus im Client** (aus dem Branch-Audit, Commit `54a5dde` in `rtw1x1-patch-1`, fehlt in `ki` und `main`; Projektinhaber prüft noch, ob umgesetzt wird). **Was er genau macht:** Die Funktion `CInstanceBase::IsAttackableInstance` (`src/UserInterface/InstanceBase.cpp`) entscheidet im Client, ob ein anderer Spieler als angreifbar gilt (Zielauswahl, Angriff per Klick/Taste, rote Markierung). Der Fix ändert drei Dinge für Spieler **im eigenen Reich**: (1) Steht das Ziel im **Schutzmodus** (`PK_MODE_PROTECT`, „Friedlich“), gilt es nie als angreifbar. (2) Im **Rache-Modus** entfällt die zusätzliche Prüfung `IsConflictAlignmentInstance` – ein Spieler mit negativer Gesinnung ist dann angreifbar, auch wenn beide Spieler negative Gesinnung haben (laut Upstream-README war das der „Konflikt im Feindmodus“). (3) Alle übrigen Fälle im eigenen Reich ergeben ausdrücklich „nicht angreifbar“, statt in spätere Prüfungen weiterzulaufen. **Wirkung:** Der Client bietet Angriffe auf geschützte Spieler gar nicht erst an und passt sich der Server-Regel an; der Server prüft Angriffe ohnehin selbst. **Vor einer Umsetzung:** mit der Server-Logik (`pvp.cpp`, `char_battle.cpp`, `[2b]`-Stand) abgleichen und alle PK-Modi (Friedlich, Rache, Gilde, Frei) mit zwei Testfiguren durchspielen.
