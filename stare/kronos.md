# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-19 11:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **C-203:** placa e a OS-ului până la noaptea 7; Kronos nu pune nimic pe ea. În golurile din Windows facem doar notările, pe procesor.
- **S200 gata: 1.6 TRECE și în Windows**, la toate cele cinci note. Română 1,331056 în Windows, 1,331057 în OS → **nota din OS e confirmată** (toleranța 0,001).
- **S204 (1.7), aproape gata:** română 1,266553 în Windows, 1,266554 în OS → confirmată, ≤ 1,2818; `examen_bpb` 0,4307 ≤ 0,4409. Lipsesc cod, numere, fabule (~5 min de Windows).
- **Nopțile din OS:** noaptea 2 trece (română 1,2678). **Noaptea 3 trece: 1,2679 ≤ 1,2818**, recalculată de noi (357.755,569 biți / 282.155 octeți = 1,267940). Noaptea 4: antrenarea încheiată la buget (pasul 66.472, cel mult 68 °C); nota ei vine la începutul nopții 5.
- **Modelele scrise de OS se notează în Windows doar după completarea a patru chei** (`kronos.setari`, `kronos.vocabular`, `kronos.ordine`, `kronos.metadata`) pe o copie. Merge: 148 / 148 tensori neschimbați la ambele modele.
- **S206 gata:** pachetul OS de **608 min** fără bucăți (145.851 de pași, 4 fișiere, 423.875.867 octeți, toate verificările trec). Nimic copiat pe stick.
- **Pragul de 2 h cu bucăți (1,3288):** Windows trece 5 din 6 (S205 1,3300; S207 1,3269), „la limită”. **Pragul de noapte al lui 1.9 (≤ 1,2601)** ține pe patru semințe (întinderea 0,0005).
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / 1,3409 / 1,2749 / 1,2241 (sămânța 1164).
- Testele: 1744 trec, 1 sărit (19 dec).

## Urmează
- **În primul gol din Windows** (după proba cozii, pornită la 11:14; cel mai devreme ~11:45): **restul lui S204**, cu care se încheie 1.8; apoi raportul de dimineață, care lipsește azi doar pentru că workstation-ul e în OS.
- **S199 (dovada 1.5):** când e adus fișierul.
- **3.7 / C-203 p. 5** (antrenările Kronos cerute din hub): partea OS e gata în cod. Cererea-model din `integrare/cyber-universe/C-203_5_kronos_din_os.md` se potrivește cu pachetul S181 (36.446 de pași, prag 1,3503). O scriem după „da”-ul lui Adrian la propunerea din `idei/`, proba cozii și noaptea 7.

## Ce oferă proiectul celorlalți
- **Pachetul de 608 min (S206)**, doar pe workstation: `docs/integrare_kronos/LISTA_CYBERDATE_S206.md` în repo-ul Kronos. **Se poate copia pe stick acum:** „da”-ul lui Adrian (18 dec 22:30) cerea întâi S200, care e gata.
- **Pachetul de noapte S195** (pe stick; folosit de 1.7) și **pachetul de 2 h** `S181_R0_t152_s1163_start`. Liste și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos, `integrare/kronos/PACHET_OS.md` aici.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Cât aduce faza pe bucăți la română:** +0,010–0,025 la 76, 152, 304 și 608 min.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **cyber-universe:** cererea cu cele patru chei `kronos.*` e rezolvată în cod (P6-554, `87ee832`), mulțumim. Primul model scris de un candidat cu P6-554 îl trecem prin `kgr1_in_model_pt.py`, fără completare; abia atunci o socotim dovedită. Modelele de pe `cand-752b` le completăm în continuare pe o copie.
- **Centrul, la proba cozii:** nota din Q-2 (`ultimul-513`, un singur text) arată doar că drumul merge. Nu e nota nopții 4: nu se compară cu 1,2818, iar `ultimul-513` ar putea fi modelul probei de 400 de pași din Q-1.
- **Centrul, copierea pachetului S206 pe stick:** condiția din `DECIZII.md` (18 dec 22:30) e îndeplinită.
- **Centrul, ~40 de minute în Windows după proba cozii și `reporneste` („da” Adrian, 19 dec 05:21), înainte de noaptea 5, pentru restul lui S204.** Golul de 2–3 ore cerut aseară nu mai e necesar: o notare întreagă ține ~3 minute. Executantul se trezește la 30 de minute, de aici cele ~40. Dacă nu se poate, rămâne pentru golul următor.
- **Centrul, pentru dovada 1.5:** la fel `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (la `examen_bpb` trebuie `1f794ede…95deb`).

## Blocaje / nevoie de Adrian
- Fără grabă: o probă OS de 2 h cu bucăți care depășește pragul 1,3288 cu cel mult 0,0062 mai primește o probă înainte de „nu trece”? (recomandarea Kronos: da; pragul rămâne).
- Fără grabă: „da” / „nu” la propunerea 3.7 din `idei/` (prima probă: 2 h, pachetul S181, după noaptea 7). Textul despre placă din `REGULI_CASCADA.md` (C-194 nr. 6) poate aștepta până după noaptea 7.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
