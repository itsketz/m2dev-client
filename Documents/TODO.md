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
- [ ] `[1a-08]` **Bewusst behalten** (nie definiert, aber Konfigurations-/Algorithmus-Alternativen eingebetteter Bibliotheken oder Feature-Gates mit Bedeutung):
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
- [ ] `[1b-11]` `IPythonExceptionSender` + `g_pkExceptionSender` (`src/ScriptLib/StdAfx.h`, `PythonUtils.cpp`, `PythonDebugModule.cpp`) – seit `[1c-02]` registriert niemand mehr einen Sender; alle Aufrufe laufen über `if (g_pkExceptionSender)` ins Leere.
- [ ] `[1b-12]` Nach `[1d-04]` vermutlich ungenutzte C++-Methoden (Name nur noch in Deklaration/Definition): `CPythonMiniMap::CanShowAtlas`, `SetAtlasScale`; `CPythonSlotWindow::ClearSelected`, `GetSelectedSlotCount`, `GetSelectedSlotNumber`, `IsDisableCoverButton`, `IsSelectedSlot`, `SetSlotType`; `EXPORT_GetBettingGuildWarValue`; `CPythonGraphic::GetAvailableMemory`, `RenderDownButton`, `RenderUpButton`; `GrpBase::PushMatrix`, `PopMatrix`, `SetAroundCamera`, `SetEyeCamera`, `SetOrtho3D`; `CPythonSafeBox::GetCurrentSafeBoxSize`; `CPythonExchange::GetElkMode`, `SetElkMode`, `GetNameFromSelf`; `GetFieldMusicVolume`, `SendCharacterPositionPacket`; `CPythonGuild::GetGuildMemberLevelSummary`; `CItemData::GetIBuyItemPrice`, `GetSocket`; `CIME::GetInputMode`, `SetInputMode`, `IsSecretMode`; `CPythonChat::IgnoreCharacter`, `IsIgnoreCharacter`, `SetStep`; `CPythonPlayer::NEW_GetMouseFunc`, `RemoveQuickSlotByValue`; `CPythonCharacterManager::PickAll`, `RegisterPointEffect`; `CActorInstance::SetSpecularInfoForce`; `CSoundEngine::SetMasterVolume`; `TempTrace`/`TempTracen`; `SetLimitBias` (`PythonWindow.h`). Heuristik – mit Linker-Map bestätigen.
- [ ] `[1b-13]` `void initscriptWindow();` in `src/EterPythonLib/StdAfx.h` deklariert, nirgends definiert oder aufgerufen.
- [ ] `[1b-10]` **Bewusst nicht entfernt / unsicher:**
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
- [x] `[1c-12]` **Nicht gelöscht – kein toter Code:** `JpegFile.h` enthält Inline-Stubs (`jpeg_save` u. a., geben immer 0 zurück), die `CPythonGraphic::SaveJPEG` (`EterPythonLib/PythonGraphic.cpp`) aufruft; `JpegFile.cpp` ist nur auskommentierter libjpeg-Code. → Fehler `[2a-05]`.
- [x] `[1c-13]` `src/EterLib/GrpVertexShader.cpp/.h`, `GrpPixelShader.cpp/.h` gelöscht – `src@7a7a375`.
- [ ] `[1c-14]` Python-2-Hilfsskripte im Asset-Baum, die unter Python 3 nicht parsen und mitgepackt werden: `PC/…/analyze_speed.py`, `pc2/…/changemsa.py`, `pc2/…/findfilesbyext.py`, `sound2/…/copy_prefect.py`, `icon/icon/hair/conv.py`.
- [x] `[1c-11]` `extern/include/rapidjson` gelöscht (37 Dateien) – `src@7a7a375`.

### Schritt 1d
*Obsoletes Python <-> C++-Glue*
- [x] `[1d-01]` Modul `grpThing` entfernt: `src/EterPythonLib/PythonGraphicThingModule.cpp` gelöscht, Deklaration `initgrpThing` aus `StdAfx.h` – `src@113672c`.
- [x] `[1d-02]` `psyco`-Block (39 Zeilen, auskommentierter String) aus `assets/root/system.py` entfernt – `cl@669ebfb`.
- [x] `[1d-03]` 9 Bezeichner `TRUE`/`FALSE` in `ui.py`, `interfacemodule.py`, `intrologin.py`, `consolemodule.py` durch `True`/`False` ersetzt (per `tokenize`, nur NAME-Token) und die Builtin-Konstanten aus `CPythonLauncher::Create` entfernt – `src@113672c`, `cl@669ebfb`. `Fixed TRUE` in `textureset/*.txt` sind C++-Daten, unverändert.
- [x] `[1d-04]` **150 ungenutzte Python-Bindings** entfernt (Tabelleneintrag + Wrapper), Name kommt in keiner Datei unter `assets/` vor (Text und Binär geprüft): `grp` 21, `chr` 19, `background` 16, `net` 14, `player` 14, `wndMgr` 13, `ime` 7, `miniMap` 6, `item` 5, `exchange` 4, `chrmgr` 4, je 3 `grpImage`, `grpText`, `chat`, `nonplayer`, `skill`, `textTail`, je 2 `dbg`, `effect`, `guild`, je 1 `event`, `safebox`, `snd` – `src@113672c`. Vollständige Namensliste im Commit.
- [ ] `[1d-05]` **58 weitere ungenutzte Bindings** (wegen 150er-Grenze zurückgestellt): 21 in `app` (u. a. `SetFPS`, `RunPythonFile`, `SetConnectData`, `OnLogo*`), 16 in `systemSetting` (u. a. `GetResolution*`, `SaveConfig`, `*SaveID`), 2 Assert-Stubs (`wndMgr.SetToggleSlot`, `guild.GetGuildSkillLevel`), 19 mit Teiltreffern in Assets (z. B. `grp.Translate`, `chr.SetWeapon`, `net.IsConnect`) → vor Entfernen einzeln prüfen.
- [ ] `[1d-06]` 250 von 988 Modul-Konstanten (`PyModule_Add*Constant`) werden von keinem Skript genutzt (u. a. `item` 81, `app` 56, `player` 36, `systemSetting` 10/10, `miniMap` 9/9).

---

## Schritt 2 — Bekannte Bugs fixen

### Schritt 2a
*Crashs & Instabilitäten / Lebenszyklus*
- [x] `[2a-01]` `CFileLoaderThread::m_bShutdowned` jetzt `std::atomic<bool>`; nach `Shutdown()` fertig gewordene Ladeaufträge werden freigegeben statt in die bereits geleerte Queue gelegt (Leck) – `src@2750905`.
- [ ] `[2a-02]` `CPackManager::GetFileWithPool`/`IsExist` lesen `m_entries` ohne Lock, `AddPack` sperrt – **bewusst unverändert**: Packs werden nur beim Start (vor dem Thread-Pool) geladen. Relevant erst, falls Packs zur Laufzeit nachgeladen werden – `src:src/PackLib/PackManager.cpp`.
- [x] `[2a-03]` **Use-after-free beim Beenden behoben:** `CGameThreadPool` wurde in `CPythonApplication::Destroy()` erst nach `m_pyBackground`, `m_RaceManager`, `m_kChrMgr` usw. beendet; laufende Datei-/Karten-Ladeaufträge konnten auf zerstörte Objekte zugreifen. Pool wird jetzt als Erstes beendet (`Destroy()` ist idempotent; spätere `Enqueue`-Aufrufe laufen synchron) – `src@2750905`.
- [x] `[2a-06]` → **verschoben nach `[2b-06]`** (Logikfehler, kein Absturz).
- [x] `[2a-07]` → **verschoben nach `[3a-07]`**: `(DWORD)mc_pcurEnvironmentData` dient nur als Änderungszähler (`m_kSTPD.m_dwLightVersion`), kein Absturz; Warnung C4311 bei der Toolset-Bereinigung beheben.
- [x] `[2a-08]` → **verschoben nach `[2b-07]`**: HKL-Konstanten wie `_CHT_HKL_DAYI` werden auf x64 als 32-Bit-Werte verglichen; echte HKL-Werte sind vorzeichenerweitert → Erkennung traditionell-chinesischer IMEs schlägt fehl (`src:src/EterLib/IME.cpp` Z. 952, 1478, 1487, 1558, 1737). Kein Absturz.
- [x] `[2a-09]` `DumpProto`: `%s` erhielt `0` (Absturz beim Ausgeben der Mob-Tabelle) – Platzhalter entfernt; `size_t` mit `%zu` – `src@2750905`.
- [x] `[2a-10]` → **verschoben nach `[3a-08]`**: verworfene `[[nodiscard]]`-Rückgabewerte in `sys_log`-Aufrufen (`src:src/UserInterface/MarkManager.cpp`), kein Absturz.
- [x] `[2a-05]` → **verschoben nach `[2b-05]`** (Logikfehler, kein Absturz).
- [x] `[2a-11]` `TEMP_CAreaLoaderThread::m_bShutdowned` (Karten-Lader) ebenfalls `std::atomic<bool>` – gleiches Muster wie `[2a-01]` – `src@2750905`.
- [ ] `[2a-12]` Keine reproduzierbaren Absturzberichte vorhanden. Für weitere 2a-Arbeit: `syserr.txt`/Crash-Dumps vom Projektinhaber sammeln; zusätzlich ASan-Build (`-DENABLE_ASAN=ON`) per CI prüfen.

### Schritt 2b
*Gameplay-, Netzwerk- & UI-Logik*
- [ ] `[2b-05]` (aus `[2a-05]`) JPEG-Speichern schlägt immer fehl – `jpeg_save`-Stub in `src:src/EterLib/JpegFile.h`, Aufruf in `CPythonGraphic::SaveJPEG`.
- [ ] `[2b-06]` (aus `[2a-06]`) 8 Skriptaufrufe auf nicht existierende Bindings (`consolemodule.py`, `ui.py`, `uiminimap.py`, `uishop.py`) – Liste in DONE Schritt 1d.
- [ ] `[2b-07]` (aus `[2a-08]`) IME-HKL-Vergleiche auf x64 falsch.
- [ ] `[2b-03]` **Falsche Fassung von `metin2_map_t1` geladen** (Server-Index 103): `cl:assets/outdoort1` stimmt nur zu 89,5 % mit `m2dev-server/share/locale/english/map/metin2_map_t1/server_attr` überein, `cl:assets/outdoorempirebattle1` zu 100 % (auch `Environment` passt). Fix-Optionen: Inhalt von `outdoort1/metin2_map_t1` durch die `outdoorempirebattle1`-Fassung ersetzen **oder** `outdoorempirebattle1` in die Pack-Liste nach `outdoort1` aufnehmen. Danach Ordner bereinigen.
- [ ] `[2b-04]` **Weitere Kartenfassungen weichen vom Server ab** (geladene Fassung < 100 %): `season2/metin2_map_skipia_dungeon_01` (94,8 %, `season3_eu`-Fassung = 100 %, wird wegen Ladereihenfolge überschrieben → hängt mit `[2b-01]` zusammen), `metin2_map_skipia_dungeon_02` (96,9 %), `deviltower1` (92,6 %), `milgyo`, `t2–t4`, `guild_01–03`, `wl_01`, `sungzi` (97–99,6 %), `trent02` (Größe 4×4 vs. 3×3). `sungzi_*_hill_*`/`sungzi_snow_pass*` nur 2,5–6,4 % → zuerst Messmethode für diese Karten prüfen. Tabelle: STRUKTUR Kap. 6.3.
- [ ] `[2b-01]` **Pack-Priorität:** `AddPack` überschreibt → der zuletzt geladene Pack gewinnt; die Patch-/Season-Packs stehen in der Liste **vor** den Basis-Packs. 889 Pfade, bei denen eine Basis-Version eine abweichende Patch-Version verdrängt (z. B. `ymir work/effect/background/*.mse`: `metin2_patch_eu3` ← `Effect`) – `src:src/UserInterface/UserInterface.cpp` (`PackInitialize`), `src:src/PackLib/PackManager.cpp`. Zu prüfen, welche Version korrekt ist. **Bestätigter Fall aus dem Server-Abgleich:** `season2/metin2_map_skipia_dungeon_01` – die `season3_eu`-Fassung passt zu 100 % zum Server, wird aber vom später geladenen `season2` (94,8 %) überschrieben.
- [x] `[2b-02]` ~~`Discord.h`: `case JOB_WOLFMAN` ohne `break`~~ – entfällt, Datei mit `[1c-04]` entfernt.

### Schritt 2c
*Konfiguration, Pfade & Runtime*
- [ ] `[2c-01]` Fest eingetragene öffentliche Server-IP `SERVER_IP = "178.18.255.214"` – `cl:assets/root/serverinfo.py` (landet in `root.pck`).
- [ ] `[2c-02]` Pack-Liste (88 Einträge + `root`) fest im Code – `src:src/UserInterface/UserInterface.cpp`. Neue Asset-Ordner erfordern eine Code-Änderung; Option: Liste aus Datei/Ordner-Scan.
- [ ] `[2c-03]` Fehlermeldungen in `LoadLocaleData` geben bei SkillDesc/SkillTable den falschen Dateinamen aus (`szMobProto` statt des jeweiligen Pfads) – `src:src/UserInterface/PythonApplication.cpp`.
- [ ] `[2c-05]` **Server-Karten ohne Client-Zugang** (Kanal 99): Index 100 `metin2_map_fielddungeon` – Client-Daten vorhanden (`cl:assets/outdoorfielddungeon1/map_b_fielddungeon`, 95,8 %), aber **kein Eintrag in `root/atlasinfo.txt`** für Position (3200000, 0) → Warp scheitert. Index 101 `metin2_map_resources_zon` – weder Client-Daten noch Atlas-Eintrag.
- [ ] `[2c-06]` WebView-Härtung nie aktiv: Block `#ifdef _LIVE` in `src:src/UserInterface/PythonApplicationWebPage.cpp` (DevTools, Kontextmenü, Browser-Tastenkürzel, Zoom deaktivieren) wird nie kompiliert, da `_LIVE` nirgends gesetzt ist. Vorschlag: an `_DISTRIBUTE` (Release/RelWithDebInfo) koppeln.
- [ ] `[2c-04]` README `m2dev-client-src`: nennt C17 „wie in CMakeLists“ (nicht gesetzt) und `MinSizeRel` (nicht in `CMAKE_CONFIGURATION_TYPES`); empfiehlt `Metin2_<Config>.exe`, das Repo enthält aber eine vorgebaute `Metin2.exe`.

---

## Schritt 3 — Dependencies & C++ anheben

### Schritt 3a
*Toolset & C++-Standard*
- [ ] `[3a-01]` `CMAKE_C_STANDARD` nicht gesetzt (README fordert C17) – `src:CMakeLists.txt`.
- [ ] `[3a-02]` Pauschal unterdrückte Warnungen `/wd4828 /wd4996 /wd5033` – `src:CMakeLists.txt`; 4828 betrifft koreanische CP949-Kommentare (Umkodierung nach UTF-8 prüfen).
- [x] `[3a-03]` CI-Workflow um Branch `ki` und `workflow_dispatch` erweitert – `src@40e55a9`. Hinweis: Pushes aus dieser Umgebung lösen den Lauf nicht automatisch aus; Start per API/„Run workflow“. Erster Lauf `48867633712`: **Erfolg**.
- [ ] `[3a-07]` (aus `[2a-07]`) C4311 `GameLib/MapManager.cpp:257` – Licht-Version als `uintptr_t`/Zähler statt Zeiger-Cast.
- [ ] `[3a-08]` (aus `[2a-10]`) C4834 `UserInterface/MarkManager.cpp` (Z. 102, 333, 340).
- [ ] `[3a-05]` CI baut unnötig zstd-Tests und -Programme mit (`datagen`, `fullbench`, `fuzzer`, `paramgrill`, `zstd`, `zstreamtest`) – `src:vendor/CMakeLists.txt` (zstd-Optionen `ZSTD_BUILD_PROGRAMS`/`ZSTD_BUILD_TESTS` aus) → kürzere Build-Zeit.
- [ ] `[3a-06]` 236 × `LNK4099` (PDB zu vorkompilierten Libs fehlt, u. a. Granny/Python) – kosmetisch, ggf. `/ignore:4099`.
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
