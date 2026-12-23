# Audit Client (Quelltext + Daten) – Stand 23.12.2026

> Reiner Prüfbericht, **keine** Code-, Asset- oder Konfigurationsänderung.
> Grundlage: `m2dev-client-src@0e9b044` und `m2dev-client@ad21a877` (Branch `ki`); Server zum Abgleich `m2dev-server-src@ee898e9`, `m2dev-server@1a85b3d` (Branch `ki`, nur gelesen).
> `main` unverändert: cl-src `1fa22c8`, cl `565a4a0`.
> Liegt inhaltsgleich in `m2dev-client-src/Documents/` und `m2dev-client/Documents/`. Neue Funde sind in `Documents/TODO.md` mit „Audit 23.12.2026" eingetragen.
> Modell: Claude Opus 5.5. Prüfwerkzeuge (nur Arbeitsumgebung, nicht im Repo): `/tmp/claudit/` (`hdr.py` Paket-Header-Vergleich, `cmds.py` Slash-Befehle gegen Server-Rechte, `lockeys.py`/`loc.py` Locale-Schlüssel, `pyc.py` Python-Kompilierung, pyflakes 4.1.0 in eigener venv, CI-Log `ci_48964022069.log`).

---

## 1. Kurzfazit (Ampel)

**Gesamt: 🟡 GELB – baut fehlerfrei und ist protokollkompatibel mit dem aktuellen Server; es fehlen kleine Python-Anpassungen, ein echter Laufzeittest unter Windows und einige Härtungen.**

| Bereich | Ampel | Kurz |
|---|---|---|
| Build / CI | 🟢 | Letzter Lauf `48964022069` (12.12.2026, = aktueller Code-Stand `f4471b3`, seitdem nur Doku) grün; MSVC 19.52 / VS 2026 / CMake 4.5; **2 Warnungen** (beide nicht im eigenen Code). |
| Protokoll ↔ Server | 🟢 | Alle 183 `CG`/`GC`-Header identisch; Server-Änderungen seit 0a haben das Drahtformat nur an den Client angeglichen (`VIEW_EQUIP`, `PLAYER_CREATE_FAILURE`, `QUEST_INFO`); Ratenlimits, Phasen-Zeitlimits, Admin-Port, `CMD`-Rechte betreffen den normalen Client nicht. |
| Python-Schicht | 🟡 | 2 offene Gegenstücke (`[2d-16]` Gildenzeichen-Stufe, `[2b-09]` Knopf „Chat sperren"), 1 echter Fehler (`introcreate.py` F1/F2 → `NameError`), tote UI zu nicht existierenden Server-Befehlen. |
| Sicherheit Netzwerk-Parser | 🟡 | Mehrere Empfangs-Handler ohne Längenprüfung (Stapelüberlauf bei übergroßem Paket); Schlüsseltausch ohne Server-Authentisierung (aktiver Mittelsmann möglich). Server ist heute die einzige Gegenstelle – daher MITTEL, nicht HOCH. |
| Abhängigkeiten | 🟡 | stb 2.30/1.16 (neu 2.34/1.19, **Bilder anderer Spieler** = Gildensymbole laufen durch stb), libsodium 1.0.22 (neu 1.0.23), FreeType 2.14.3 (neu 2.15.0 mit Sicherheitsfixes), Python 3.14.11 aktuell. |
| Laufzeit | 🔴 offen | Der `ki`-Client wurde **noch nie gestartet** (nur CI-Builds); `m2dev-client/Metin2.exe` und `assets/PackMaker.exe` sind noch die alten Binärdateien von `main`, die Python-Änderungen wirken erst nach Neupacken von `root.pck`. |

**Muss vor einem Testbetrieb mit Spielern:** `[A-01]` Laufzeittest/Neupacken, `[2d-16]`, `[2b-09]`, `[2b-11]`; **sollte vor dem Live-Betrieb:** `[2a-13]`, `[2b-10]`, `[3b-09]` (+ `[2d-c2]`), `[2d-c1]` (Server-Gegenstück).

---

## 2. Stand der Client-Schritte 1–5 und offener TODO-Punkte

**Abgeschlossen (laut `DONE.md`, CI-belegt):** 0a/0b, 1a–1d (inkl. Aufräumrunde 1b-11…1d-06), 2a, 2b, 2c, 3a, 3b (außer blockiert), 3c, 3d (nur Prüfung, Rest blockiert), 4a–4c, 5a–5c, Nachträge U-01…U-06. 78 Commits `main..ki` im Quelltext-Repo.

| ID | Status laut TODO | Bewertung 23.12.2026 |
|---|---|---|
| `[2a-12]` Absturzberichte/ASan-CI | offen | **gültig** – weiterhin kein `syserr.txt`/Dump vom Projektinhaber, kein ASan-Lauf in der CI. Hängt an `[A-01]`. |
| `[2b-09]` Knopf „Chat sperren (Abstimmung)" | offen | **gültig** – `cl:assets/root/uitarget.py` Z. 34, 55, 146, **210** (`__ShowButton`), 411–413 (`/vote_block_chat`); Server-Befehl ist bewusst wirkungslos (F-12a). |
| `[2d-16]` Gildenzeichen-Mindeststufe | offen | **gültig** – `cl:assets/root/localeinfo.py` Z. 16 `GUILD_MARK_MIN_LEVEL = '3'`, `uiguild.py` Z. 1674. Der Server prüft seit 15.12. nur noch „Gildenleiter + gültiger Schlüssel"; der Client blockt Gilden unter Stufe 3 weiterhin selbst. Server-TODO „⚑ Projektinhaber" verweist ausdrücklich auf diese Anpassung. |
| `[3b-02]` Pack-Verschlüsselung | [!] blockiert | **gültig** – Platzhalter-Schlüssel in `src/PackLib/config.h` (`PACK_KEY`, Wert hier nicht wiedergegeben), eine Nonce für den Index. Nur Asset-Schutz, kein Spielerschutz. |
| `[3b-09]` stb 2.30/1.16 → 2.34/1.19 | offen ⚠️ | **gültig, Priorität höher als bisher eingeschätzt**: Gildensymbole anderer Spieler (bis 64 KB, vom Server ungeprüft weitergereicht) werden im Client mit stb dekodiert (→ `[2d-c2]`). Upstream verifiziert: `stb_image.h` v2.34 (2026-11-19), `stb_image_write.h` v1.19. |
| `[3b-10]` (Server-Eintrag) `NATIVE_LITTLE_ENDIAN` | im Client-TODO **nicht** vorhanden | **gültig** – `cl-src:vendor/libsodium/CMakeLists.txt` setzt das Makro nicht (grep ohne Treffer). Nur Leistung. Jetzt als `[3b-10]` eingetragen. |
| `[3c-04]` Python-Lib ohne LFS | [-] | **überholt** durch `[U-01]`: Lib ist in 2 Teile geteilt (39,3 MiB + 63,6 MiB), Grenze kein Thema mehr. |
| `[3d-01]`–`[3d-04]` D3D11/Shader/Granny/SpeedTree | [!] blockiert | unverändert gültig (proprietär bzw. ohne GPU-Test nicht machbar). |
| `[4b-01]` VRAM-Messung | Messung offen | gültig, hängt an `[A-01]`. |
| `[U-05]` Python 3.15 | offen | gültig; Upstream inzwischen **v3.15.3** (git-Tags geprüft). Keine Eile – 3.14.11 ist die neueste 3.14-Version. |
| `[2c-05]` Teil Karte 101 | [!] blockiert | **gültig** – Server `channels.py` `MAP_ALLOW_SPECIAL` enthält weiterhin `101`. |
| `[F-03]`, `[F-04]`, `[F-05]`, `[F-08]`, `[F-09]`, `[F-11]` | offen (Features) | gültig, nicht Teil dieses Audits. `[F-04]` umfasst seit 23.12. auch die 79 Server-Texte aus `srv:[2b-14]` (keine Client-Änderung nötig, der Client zeigt Server-Text nur an). |
| `[F-13]` Partikel-Batching | offen | gültig, `EffectLib` unverändert (kein Batching). |
| `[F-14]` PK-Schutzmodus | vorgemerkt | gültig, `CInstanceBase::IsAttackableInstance` (`src/UserInterface/InstanceBase.cpp` Z. 2186 ff.) unverändert (Rache-Modus prüft weiter `IsConflictAlignmentInstance`). |

Keine 4x/5x-Einträge sind veraltet; `[5c-02]` bleibt eine Messfrage.

---

## 3. Kompatibilität mit dem aktuellen Server

| Bereich | Befund | Muss/Kann | Aufwand |
|---|---|---|---|
| Paket-Header | `CG`/`GC` in `src/UserInterface/Packet.h` + `src/EterLib/ControlPackets.h` gegen `srv-src:src/common/packet_headers.h`: **183 = 183, alle Werte gleich** (`/tmp/claudit/hdr.py`). | – | – |
| Paket-Strukturen | Server-Änderungen seit `main` (`git diff main..ki`): nur `GG::LOGIN` (+8 Byte, rein P2P), `TPacketViewEquip` auf 426 Byte (= Client, mit `static_assert`), `TPacketCGWarp` entfernt (Client sendet `CG::WARP` nicht – nur Namenstabelle `NetStream.cpp` Z. 335). Client-Netzwerkcode `main..ki`: nur Löschungen (6 Dateien, −397 Zeilen). | – | – |
| Vom Client gesendete Pakete | Alle von Spielcode gesendeten Hauptheader sind beim Server registriert; `LOGIN_SECURE`, `WARP`, `DUNGEON`, `SAFEBOX_MONEY` stehen nur in der Namenstabelle bzw. auskommentiert. | – | – |
| GC-Handler ohne Server-Sendestelle | 14 Handler: `CHANGE_SPEED`, `CHARACTER_ADD2`, `CHARACTER_UPDATE2`, `ITEM_USE`, `LOGIN_KEY`, `LOGIN_SUCCESS3`, `MOUNT`, `OBSERVER_ADD/MOVE/REMOVE`, `REFINE_INFORMATION`, `SAFEBOX_MONEY_CHANGE`, `SKILL_COOLTIME_END`, `SKILL_LEVEL` (Server-Doku 1b nannte 22). Harmlos, toter Code → `[1b-14]`. | Kann | 1–2 h |
| `[2d-01]`–`[2d-04]` Raten/Null-Header | Client sendet keine Null-Header, vor dem Login nur kleine Pakete; Spielverkehr weit unter 300 Pakete/s. Gildensymbol (bis 64 KB) geht erst nach dem Schlüsseltausch in `PHASE_LOGIN` – die 1.024-Byte-Grenze gilt nur in Handshake/Auth (`srv-src:src/game/input.cpp` Z. 126–128). | – | – |
| `[2d-14]` Phasen-Zeitlimits | Auth/Login 60 s greifen bei normaler Anmeldung nicht. Nach `LOGIN_FAILURE` lässt der Client die Auth-Verbindung offen, der Server schließt sie nach 60 s still (`AccountConnector::OnRemoteDisconnect` → nur `__OfflineState_Set`). → `[2b-13]`. | Kann | 15 min |
| `[2d-16]` Gildenzeichen | Upload-Weg passt (`GuildMarkUploader` sendet `handle`/`random_key` nach `KEY_COMPLETE`; Mark-Server `PORT_MARK 11011` = Kanal 1 Kern 1, Server findet den Spieler über P2P auf jedem Kern). **Offen:** Client-Mindeststufe `[2d-16]`. | **Muss** | 15 min |
| `[2b-09]` `/vote_block_chat` | Server registriert den Befehl leer; Client zeigt den Knopf. | **Muss** (UX) | 15 min |
| `[2d-17]` `CMD`-Rechte | Alle Slash-Befehle aus `assets/**/*.py` gegen `cmd_info` + `srv:share/conf/CMD` geprüft (`/tmp/claudit/cmds.py`): **kein** Spieler-UI-Befehl braucht einen GM-Rang. Nicht auf dem Server vorhanden: `/ignore`, `/reportviolentwhisper` (Knöpfe in `uiwhisper.py` immer versteckt), `/pointreset` (Dialog nur über `SendPointResetPacket`, das nie aufgerufen wird) → `[2b-12]`. `/PKMode` (`game.py` Z. 615) passt, der Server schreibt Befehle klein (`first_cmd`, `utils.cpp` Z. 126). Eine GM-Oberfläche gibt es im Client nicht. | Kann | 1 h |
| `[2d-12]` Admin-Port | Client nutzt nur 11000 (Auth) und 11011/11021/11031/11041 (`serverinfo.py` Z. 9–14); Admin-Ports 13xxx und `CG::TEXT` kommen im Client nicht vor. Kanalstatus nutzt `CG::STATE_CHECKER`, nicht `IS_SERVER_UP`. | – | – |
| `[5c-05]`/`[5c-13]` Timing | Server sendet jetzt sofort statt pro Puls (mehr, kleinere Pakete); Client verarbeitet in der Spielphase max. 32 Pakete je Bild – unkritisch, bei sehr vollen Karten beobachten (`[8]` Idee). | – | – |
| Entfernte Server-Teile (1a–1e, F-12) | Keine vom Client genutzte Funktion entfernt; `item_proto`/`mob_proto`/`*_names*` auf dem Server seit `main` **unverändert** → Client-Protos müssen nicht neu erzeugt werden. Ein inhaltlicher Abgleich Client-Proto ↔ Server-Proto wurde hier nicht durchgeführt (`[F-04]`). | – | – |
| `[2a-17]` Text Mall-Bonus | Client parst den Chattext nicht; `uiaffectshower.py` rechnet `1 + Wert/100` wie der Server. | – | – |
| Item-Mall / WebView | `/in_game_mall` (`uitaskbar.py` Z. 567, `uisystem.py` Z. 127) → Server antwortet mit `mall http://<WEB_MALL_URL>/ishop?…` (`srv-src:src/game/cmd_general.cpp` Z. 1971, **HTTP**, Homepage existiert noch nicht); `uishop.py` Z. 478 und `consolemodule.py` Z. 441 haben fest eingetragene Alt-URLs (`metin2.co.kr`, `wiki.metin.co.kr`). → `[2c-07]`, Server-Gegenstück nötig. | Kann (vor Live: Knopf ausblenden) | 1 h |
| Client-Version | `CG::CLIENT_VERSION` sendet Dateiname + **festen** Zeitstempel `1215955205` (`PythonNetworkStreamPhaseGame.cpp` Z. 3962); Server protokolliert nur. Kein Schutz gegen veraltete Clients. → `[A-02]` | Kann | 2–4 h |
| Hosting VPS → Root | Server-IP fest in `serverinfo.py` Z. 3 (in `root.pck`), Mark-Adresse Z. 56–58 → bei jedem Umzug `root.pck` neu packen und verteilen (bewusst, `[2c-01]`). Optional DNS-Name statt IP: `CNetworkAddress::Set` löst Nicht-IP-Adressen per `gethostbyname` auf (`src/EterLib/NetAddress.cpp` Z. 40–76; blockierend, nur IPv4, nicht getestet). Mit DNS wiegt `[2d-c1]` schwerer (DNS-Fälschung ersetzt den Mittelsmann). | Kann | – |

---

## 4. Code-Qualität und Sicherheit (C++)

**Warnungen:** CI `48964022069` (RelWithDebInfo, MSVC 19.52.37029, Standard-Warnstufe /W3 + `/wd4828 /wd4996 /wd5033`): **2 Meldungen**, keine im eigenen Code – `C4005 WIN32_LEAN_AND_MEAN` (`vendor/freetype-2.14.3/builds/windows/ftsystem.c` Z. 29) und `LNK4075` (`/INCREMENTAL` wegen LTCG der Python-Lib). Ein Lauf mit `/W4` wurde nie gemacht (→ `[3a-09]`). Zum Vergleich: Server MSVC 399 Stellen (andere Warnstufe/Codebasis).

| # | Schwere | Befund | Fundstelle | Empfehlung |
|---|---|---|---|---|
| S1 `[2a-13]` | **MITTEL** | Empfangs-Handler schreiben Server-Daten ohne Größenprüfung in feste Stapelpuffer: Chat (`char buf[1024+1]`, Länge aus dem Paket, bis 65.000), Flüstern (`char buf[512+1]`, Prüfung nur per `assert`, im Release wirkungslos), Messenger (`char char_name[24+1]`, Länge als Byte bis 255, 4 Stellen). Heute sendet der Server nie so lange Daten; ein fehlerhafter Server oder ein Mittelsmann (S3) könnte den Client aber zum Absturz bringen bzw. Code ausführen. | `src/UserInterface/PythonNetworkStreamPhaseGame.cpp` Z. 928–940 (Chat), Z. 1052–1062 (Flüstern), Z. 2455/2467/2488/2501/2515 (Messenger) | Länge gegen Puffergröße prüfen, Rest verwerfen/trennen; `kChat.length < sizeof(kChat)` abfangen. |
| S2 `[2b-10]` | **MITTEL** | `DispatchPacket` prüft nur 4…65.000 Byte. Die je Handler eingetragene `minSize` (`PythonNetworkStream.h` Z. 24) wird **nirgends** geprüft, und es wird nicht kontrolliert, ob der Handler genau `length` Byte gelesen hat. Ein Größenfehler (wie früher `VIEW_EQUIP`, `PLAYER_CREATE_FAILURE`, `QUEST_INFO`) bringt dadurch den ganzen Empfangsstrom aus dem Tritt statt einer klaren Fehlermeldung. | `src/UserInterface/PythonNetworkStream.cpp` Z. 325–380 | `length >= minSize` prüfen; nach dem Handler Restbytes bis `length` verwerfen und `TraceError` (Header, erwartete/gelesene Länge). |
| S3 `[2d-c1]` | **MITTEL** (Server-Gegenstück nötig) | Schlüsseltausch `crypto_kx` mit **unauthentisiertem** Server-Schlüssel: `RecvKeyChallenge` übernimmt `server_pk` ohne Prüfung; `crypto_sign` kommt in beiden Quelltexten nicht vor. Ein aktiver Mittelsmann (fremdes WLAN, manipulierte Route) kann die Verbindung übernehmen und Passwörter (`LOGIN3`) lesen – Schutz besteht nur gegen passives Mitlesen. | `src/EterLib/NetStream.cpp` Z. 637–675, `src/EterBase/SecureCipher.cpp` | Langlebiger Ed25519-Serverschlüssel signiert `server_pk‖challenge`, öffentlicher Schlüssel fest im Client. Protokolländerung Client + Server gleichzeitig. |
| S4 `[2d-c2]` | **MITTEL** (Server-Gegenstück nötig) | Gildensymbole (`*.jpg`, ≤ 64 KB) lädt der Gildenleiter hoch, der Server speichert die Bytes **ohne Formatprüfung** (`srv-src:src/game/input_login.cpp` Z. 779–803) und verteilt sie an alle Clients; der Client schreibt sie nach `mark/<pfad>/<id>.jpg` und lädt sie als Textur des Gildensymbol-Gebäudes (`InstanceBase.cpp` Z. 814–817 → stb_image 2.30). Damit verarbeitet jeder Client fremde, von Spielern erzeugte Bilddaten. | s. links; `src/UserInterface/GuildMarkDownloader.cpp` Z. 446–466 | stb auf 2.34 (`[3b-09]`); Server: Magic-Bytes/Abmessungen prüfen (z. B. `stbi_info_from_memory`), Client: vor dem Laden `stbi_info` mit Größenobergrenze. |
| S5 | NIEDRIG | Unsichere C-APIs im eigenen Code: `strcpy` 3, `strcat` 2, `sprintf` 42 (überwiegend Debug-Infotexte und Pfade mit lokalen Daten, kein Netzwerkpfad gefunden), `strncpy` 46, `_snprintf` 57. Netzwerk-Mark-Blöcke sind geprüft (`GuildMarkDownloader.cpp` Z. 353, `lzo1x_decompress_safe`). `/wd4996` blendet die Warnungen projektweit aus (`[3a-02]`). | `src/EterBase/Utils.cpp` Z. 186/189/288, `src/EterBase/Filename.h` Z. 235, `src/GameLib/Area.cpp` Z. 715 | Bei Gelegenheit `std::string`/`snprintf`; kein eigener Schritt nötig. |
| S6 | NIEDRIG | `WINDOWS_IGNORE_PACKING_MISMATCH` (Root-`CMakeLists.txt`) schaltet die Packing-Prüfung der Windows-SDK-Header ab. `#pragma pack`-Paare im Code geprüft: ausgeglichen. | `CMakeLists.txt` | Behalten, aber bei `[3a-09]` testweise entfernen. |
| S7 | NIEDRIG | Härtungs-Schalter: `/guard:cf` (Control Flow Guard) nicht gesetzt; ASLR/DEP/`/GS` sind MSVC-Standard. Manifest verlangt Administratorrechte (`src/UserInterface/CMakeLists.txt` Z. 4 `requireAdministrator`). | – | `[3a-09]` bzw. `[2c-08]`. |
| S8 | Hinweis | `[2a-02]` `CPackManager` liest `m_entries` ohne Lock – weiter unkritisch (Packs nur beim Start). | `src/PackLib/PackManager.cpp` Z. 39 ff. | unverändert lassen. |

**Anti-Cheat (nur Hinweise, kein Fehler):** (a) `CPackManager::GetFileWithPool`/`IsExist` fallen für **jede** nicht gepackte Datei auf die Festplatte zurück (`PackManager.cpp` Z. 53–70, 85–95); der Import-Hook in `system.py` (Z. 163–193) fragt `pack.Exist` → jede `<name>.py` im Spielordner, deren Name nicht in einem Pack liegt, wird importiert. (b) Pack-Schlüssel ist Platzhalter (`[3b-02]`). (c) Keine Client-Integritätsprüfung; Kampf-/Bewegungsprüfungen liegen im Server. → Sinnvoll erst zusammen mit `[F-01]` HWID-Bann.

**Speicher/Threads:** keine neuen Lecks gefunden; Stand 4a–4c gilt. Laufzeitmessung `[4b-01]` steht aus.

---

## 5. Abhängigkeiten

Upstream-Stände am 23.12.2026 per `git ls-remote` der offiziellen Repos bzw. Kopfzeile der Upstream-Datei geprüft; „nicht prüfbar" = keine Versionskennung.

| Bibliothek | Version im Repo (Nachweis) | aktuelle Version | Risiko | Empfehlung |
|---|---|---|---|---|
| stb_image / stb_image_write | 2.30 / 1.16 (`extern/include/stb_image*.h` Z. 1) | **2.34** (2026-11-19) / **1.19** | MITTEL – 2.31 „many bugfixes", 2.32–2.34 Folgekorrekturen; fremde Gildensymbole laufen hindurch (S4) | `[3b-09]` jetzt umsetzen, gemeinsam mit dem Server |
| libsodium | 1.0.22 (`vendor/libsodium/CMakeLists.txt` Z. 22) | **1.0.23** (Tag `1.0.23-RELEASE`) | NIEDRIG – laut ChangeLog neue PQ-Signaturen, SHA-256 mit CPU-Befehlen, keine Sicherheitsmeldung | bei nächster Gelegenheit, gemeinsam mit dem Server (`[3b-11]`); `NATIVE_LITTLE_ENDIAN` `[3b-10]` |
| FreeType | 2.14.3 (`freetype.h` Z. 5170–5172) | **2.15.0** (2026-10-12) | NIEDRIG – ChangeLog nennt Fehler „with potential security implications (e.g., CVE-2026-95512)"; der Client lädt nur Windows-Systemschriften (lokal, vertrauenswürdig) | `[3b-11]` |
| zstd | 1.6.0 (`zstd.h` Z. 112–114) | 1.6.0 | – | aktuell |
| LZO | 2.10 (`lzoconf.h` Z. 33) | 2.10 (letzte Version) | – | aktuell |
| miniaudio | 0.11.26 (`miniaudio.h` Z. 3748–3750) | 0.11.26 | – | aktuell |
| Python (eingebettet, statisch) | 3.14.11 (`extern/include/python/patchlevel.h` Z. 27) | 3.14.11; 3.15.3 | – | aktuell; 3.15 = `[U-05]` |
| WIL | v1.0.260126.7 (laut `[U-03]`; Header ohne Versionsmakro) | v1.0.260126.7 | – | aktuell |
| argparse | neuer als v3.2 (`[U-04]`) | v3.2 | – | – |
| mio | ohne Versionskennung (`vendor/mio`) | Upstream ohne Tags | NIEDRIG | nur bei Bedarf |
| `utf8.h` | **eigener Projekt-Header** (keine utf8-cpp-Kopie, nutzt `MultiByteToWideChar`) | – | – | Doku-Korrektur: STRUKTUR nennt „utf8-cpp" (`[A-04]`) |
| PCG-Random | ohne Versionskennung | nicht geprüft | – | – |
| DirectX 9 / D3DX9 | D3DX `D3DX_SDK_VERSION 43` (= DirectX SDK Juni 2010, `d3dx9core.h` Z. 28), Laufzeit D3D9Ex | kein Nachfolger | MITTEL (Wartung), kein Sicherheitsthema | `[3d-01]` blockiert |
| Granny | 2.11.8.0 (`granny.h` Z. 1254) | proprietär | – | `[3d-03]` blockiert |
| SpeedTreeRT | 1.6.0 (2003, `SpeedTreeRT.h` Z. 21) | proprietär | – | `[3d-04]` blockiert |
| WebView2-Loader | statisch, **Version nicht prüfbar** (MIDL-Header ohne SDK-Nummer) | – | NIEDRIG | bei `[2c-07]` mitprüfen |
| Toolchain | MSVC 19.52.37029 (VS 2026), CMake 4.5.0, C++23 (51×), C `stdclatest` (15×) – CI-Log | – | – | gleich wie Server-CI |
| `config.exe` | 32-Bit, **ohne Quellcode** (`m2dev-client/config.exe`) | – | NIEDRIG | langfristig durch eigenes Optionsfenster ersetzen (`[8]`) |

---

## 6. Python-Schicht (`m2dev-client/assets`)

- **Version:** eingebettet 3.14.11; alle **170** `.py` kompilieren mit Python 3.13 **ohne Fehler und ohne Warnung** (`/tmp/claudit/pyc.py`).
- **pyflakes 4.1.0** (`root`, `uiscript`): 750 Meldungen – 423 „undefined name", davon **fast alle Fehlalarme** (`SCREEN_WIDTH/HEIGHT` werden in `uiscript` zur Laufzeit gesetzt, `localeinfo.py` lädt Namen aus `locale_game.txt`), 134 ungenutzte Importe, 68 ungenutzte lokale Variablen. **Echte Fehler:**
  - `[2b-11]` **`introcreate.py` Z. 555/557**: `MAN_PAGE`/`WOMAN_PAGE` existieren nicht (definiert sind `MAN`/`WOMAN`, vgl. Z. 262) → `NameError`, wenn in der Charaktererstellung **F1/F2** gedrückt wird (DIK 59/60).
  - `consolemodule.py` Z. 69/71 (`reload` ist in Python 3 kein Builtin), Z. 93 (`isVisible`), Z. 268 (`EffectFileName` statt `effectFileName`) – nur Entwickler-Konsole (`ConsoleEnable`), → `[2b-12]`.
- **Tote UI zu entfernten/nicht vorhandenen Server-Funktionen** (`[2b-12]`): Flüster-Knöpfe „Ignorieren"/„Melden" (immer versteckt, Server kennt `/ignore`, `/reportviolentwhisper` nicht), Dialog `uipointreset.py` (`/pointreset` fehlt im Server; Auslöser `SendPointResetPacket` wird nie aufgerufen), `SameLogin_*` (`networkmodule.py` Z. 193, `introselect.py` Z. 350 – kein Aufrufer), `uishop.py` Mall-Seite mit Alt-URL. Dazu `[2b-09]`.
- **Gildenzeichen-Stufe** `[2d-16]`: unverändert offen (s. Kap. 2).
- **Fest eingetragene Adressen:** `serverinfo.py` Z. 3 `SERVER_IP` (öffentliche Server-Adresse, bewusst `[2c-01]`), Z. 4 `127.0.0.1` als Test-Server, Ports Z. 9–14, `MARKADDR_DICT` Z. 56–58 (Mark = 11011). Passt zu `srv:install.py` (Port `11000 + Kanal·10 + Kern`, Auth 11000). Keine Zugangsdaten in den Skripten; `loginInfo.py`-Autologin nur bei `__DEBUG__ = 1` (Release setzt `0`, `UserInterface.cpp` Z. 196–200).
- **Locale:** Alle im Python genutzten `localeInfo.*`/`uiScriptLocale.*`-Namen gegen alle 17 Sprachen geprüft. Fehlend sind nur `LOGIN_FAILURE_TIMEOUT` (überall; Zweig nie erreichbar, `timeOutMsg` wird nie `True`), `LOGIN_FAILURE_SAMELOGIN` (en/de/fr/hu; Aufrufer tot) und `TOOLTIP_NEXT_SKILL_LEVEL_3` (überall; nur für Skills 141/142, die es im Client nicht gibt). → keine sichtbare Lücke. `GUILD_MARK_NOT_ENOUGH_LEVEL` in 17 Sprachen entfällt mit `[2d-16]`. Die 79 fehlenden **Server**-Texte (`srv:[2b-14]`) brauchen keine Client-Änderung.
- **Deprecated APIs:** keine `imp`/`asyncore`/`distutils`-Importe gefunden (Compile-Lauf ohne `DeprecationWarning`); Py2-Shims im C++ bleiben bewusst (`[3c-01]`).

---

## 7. Build, CI, Release

| Punkt | Befund |
|---|---|
| CI-Gesundheit | 12 letzte Läufe grün (`gh run list`), letzter `48964022069` am 12.12.2026 auf `f4471b3` = aktueller Code (danach nur Doku). Pushes lösen weiter keinen Lauf aus (nur `workflow_dispatch`, wie `srv:[3a-07]`). |
| Konfigurationen | RelWithDebInfo/Release/Debug per Eingabe; Python-Lib per Job `target=python-static` reproduzierbar aus dem offiziellen Tag. |
| Reproduzierbarkeit | CMake + MSVC aus `windows-latest`; Fremd-Libs teils als Binär-Lib im Repo (DirectX, Granny, SpeedTree, WebView2, Python). Ohne festgelegte Runner-/Toolset-Version kann ein Runner-Wechsel das Ergebnis ändern. |
| Artefakte | Nur Artefakt `output_win` (`build/bin/*`, Aufbewahrung GitHub-Standard); keine Releases, keine Versionsnummer im Namen, keine Prüfsummen. |
| **Binärdateien im Daten-Repo** | `m2dev-client/Metin2.exe`, `config.exe`, `assets/PackMaker.exe` sind **unverändert seit `main`** – sie enthalten keinen einzigen Fix aus 1a–5c. Wer `m2dev-client` startet, testet den alten Client. |
| Packen | `assets/pack.py` packt parallel, meldet Fehler aber nur per `print` (kein Rückgabecode ≠ 0) → fehlgeschlagene Packs fallen nicht auf. `.pck` sind per `.gitignore` ausgeschlossen. Python-Änderungen (`[1d]`, `[2b-06]`, `[2c-05]` …) wirken erst nach Neupacken von `root.pck`/`locale`. |
| Versionierung | `src/UserInterface/Version.h` seit `main` `1.0.28249.1`; Client-Version im Paket fester Wert (`[A-02]`). |

→ `[A-01]` (Laufzeittest + Neupacken), `[A-02]` (Version), `[A-03]` (CI/Release/Packen).

---

## 8. Verbesserungsideen (kein Muss)

Bestehende Feature-Einträge werden nur referenziert: `[F-11]` Discord, `[F-13]` Partikel-Batching, `[F-14]` PK-Schutz, `[F-05]` Registrierung im Client, `[F-01]` HWID.

1. **Fehler sichtbar machen** – bei abgelehntem Gildenzeichen-Upload (Server trennt nur, `[2d-16]`-Hinweis) eine Meldung zeigen; bei unbekanntem Paket statt stillem Puffer-Leeren Meldung + sauberer Rückweg zum Login.
2. **Paketverarbeitung je Bild** (max. 32 in der Spielphase) an Zeit statt Anzahl koppeln (z. B. 4 ms Budget) – bei 250 Spielern auf einer Karte (Server-Lasttest F-12d) sonst Rückstau möglich; vorher mit `[5a-01]`-Messpunkten messen.
3. **`/W4`-Bestandsaufnahme** + `/guard:cf` (`[3a-09]`), danach Warnungen im eigenen Code abbauen wie Server F-12b.
4. **`asInvoker` statt `requireAdministrator`** und Schreibpfade (`syserr.txt`, `mark/`, `upload/`, Screenshots) unter `%LOCALAPPDATA%` (`[2c-08]`) – Installation unter „Programme" ohne Adminrechte.
5. **Python-Pflege**: 134 ungenutzte Importe/68 ungenutzte Variablen entfernen, pyflakes in die CI (`[1b-15]`, `[A-03]`).
6. **Eigenes Optionsfenster** statt `config.exe` ohne Quellcode.
7. **Adresse als DNS-Name** in `serverinfo.py` (Umzug VPS → Root ohne neues `root.pck`), vorher Namensauflösung testen.
8. **Item-Mall** über HTTPS und erst mit der geplanten Homepage einblenden (`[2c-07]`).

---

## 9. Empfohlene Reihenfolge mit Modell

| # | ID | Inhalt | Muss/Kann | Aufwand | Modell |
|---|---|---|---|---|---|
| 1 | `[2d-16]`, `[2b-09]`, `[2b-11]` | drei kleine Python-Korrekturen (`localeinfo.py`/`uiguild.py`, `uitarget.py`, `introcreate.py`) | **Muss** | zusammen ~30 min | Sonnet 5.5 |
| 2 | `[A-01]` | Client aus CI bauen, `Metin2.exe`/`PackMaker.exe` ersetzen, alle Packs neu packen, Starttest unter Windows mit dem `ki`-Server (Login, Charakterwahl, Kartenwechsel, Gildenzeichen, Screenshot) | **Muss** | ½–1 Tag (Projektinhaber, lokal) | Opus 5.5 (Begleitung/Auswertung `syserr.txt`) |
| 3 | `[2a-13]` | Längenprüfungen Chat/Flüstern/Messenger | Sollte vor Live | 1–2 h | Opus 5.5 |
| 4 | `[2b-10]` | `minSize`- und Verbrauchsprüfung in `DispatchPacket` | Sollte vor Live | 2–4 h | Opus 5.5 |
| 5 | `[3b-09]` + `[2d-c2]` | stb 2.34/1.19 Client+Server; Symbol-Prüfung (Server-Gegenstück) | Sollte vor Live | 2–3 h | Opus 5.5 |
| 6 | `[3b-10]`, `[3b-11]` | libsodium 1.0.23 + `NATIVE_LITTLE_ENDIAN`, FreeType 2.15.0 | Kann | 1–2 h | Sonnet 5.5 (Libs-Tausch), Opus 5.5 bei Build-Problemen |
| 7 | `[2d-c1]` | Server-Authentisierung im Schlüsseltausch (Client + Server) | Sollte vor Live | ~1 Tag | Opus 5.5 |
| 8 | `[2b-12]`, `[2b-13]`, `[1b-14]`, `[1b-15]` | tote UI/Handler, Auth-Verbindung nach Fehlschlag schließen, Python-Aufräumen | Kann | 2–3 h | Sonnet 5.5 |
| 9 | `[A-02]`, `[A-03]`, `[A-04]` | Versionierung, CI/Release/`pack.py`, Doku-Korrekturen | Kann | ½ Tag | Sonnet 5.5 |
| 10 | `[3a-09]`, `[2c-08]`, `[2c-07]` | `/W4`, `/guard:cf`, `asInvoker`, Item-Mall | Kann | 1–2 Tage | Sonnet 5.5 (`/W4`-Abbau), Opus 5.5 (Pfade/Rechte) |

Die Schritte 1 und 2 gehören zusammen: erst die Python-Korrekturen, dann einmal neu packen und testen. `[2d-c1]` und `[2d-c2]` brauchen jeweils einen abgestimmten Server-Schritt (Server-Repos wurden in diesem Audit nicht geändert).
