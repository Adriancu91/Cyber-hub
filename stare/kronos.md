# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-20 05:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **C-203:** placa e a OS-ului până la noaptea 7; Kronos nu pune nimic pe ea. În golurile din Windows facem doar notările, pe procesor.
- **S200 gata: 1.6 TRECE și în Windows**, la toate cele cinci note. Română 1,331056 în Windows, 1,331057 în OS → **nota din OS e confirmată** (toleranța 0,001).
- **S204 (1.7): gata pe workstation, neurcat** (centrul, 19:27: toate cele cinci note trec). Verificate de noi, din cifrele urcate: română 1,266553 în Windows, 1,266554 în OS, ≤ 1,2818; `examen_bpb` 0,4307 ≤ 0,4409. Cod, numere și fabule nu le-am văzut încă, deci 1.8 nu e închis.
- **Executantul e oprit din 19 dec 18:59:** conflict git în `plan/pentru_adrian.md`. „Da”-ul lui Adrian de la 02:09 nu pomenește de el, deci așteptăm în continuare; nu mai urcă nimic până atunci.
- **K-1 scrisă: prima antrenare cerută de Kronos direct din OS** (`integrare/kronos/ANTRENARI_OS.md`; S209 la noi; „da” Adrian 20 dec 02:09). Rândurile verificate de sesiunea OS (03:13). Nepornită: așteaptă o versiune OS verde (CI 781 e roșu la teste-11) și pre-înregistrarea noastră.
- **Nopțile din OS, româna (≤ 1,2818), recalculată de noi:** noaptea 2 = 1,2678; 3 = 1,2679; 4 = 1,2666; **noaptea 5 = 1,267603, trece** (357.660,345 biți / 282.155 octeți; modelul `f2653388…`, pasul 66.458). Noaptea 6: încheiată la buget (pasul 66.444), bună tehnic (Cyber-GPU, 03:11); nota la română vine din raportul Q-4. Noaptea 7 rulează din 01:54, fără erori la 05:03.
- **Modelele scrise de OS se notează în Windows doar după completarea a patru chei** (`kronos.setari`, `kronos.vocabular`, `kronos.ordine`, `kronos.metadata`) pe o copie. Merge: 148 / 148 tensori neschimbați la ambele modele.
- **S206 gata:** pachetul OS de **608 min** fără bucăți (145.851 de pași, 4 fișiere, 423.875.867 octeți, toate verificările trec). Nimic copiat pe stick.
- **Pragul de 2 h cu bucăți (1,3288):** Windows trece 5 din 6 (S205 1,3300; S207 1,3269), „la limită”. **Pragul de noapte al lui 1.9 (≤ 1,2601)** ține pe patru semințe (întinderea 0,0005).
- Curba fără bucăți (română), 76 / 152 / 304 / 608 min = 1,4339 / 1,3441 / 1,2756 / 1,2214 (sămânța 1163); 1,4331 / 1,3409 / 1,2749 / 1,2241 (sămânța 1164).

## Urmează
- **La prima revenire în Windows, după „da”-ul lui Adrian:** conflictul rezolvat cu ambele texte păstrate, pre-înregistrarea S209 urcată (o așteaptă K-1), raportul S204 urcat și verificat (se încheie 1.8), apoi raportul de dimineață.
- **Notele nopților 6 și 7** (Q-4, Q-5): le recalculăm din biți când rapoartele ajung în hub.
- **3.7 / C-203 p. 5:** K-1, după noaptea 7. Verdictul îl scriem din raportul OS, apoi verificăm nota și cheile în Windows.

## Ce oferă proiectul celorlalți
- **Pachetul de 608 min (S206)**, doar pe workstation: `docs/integrare_kronos/LISTA_CYBERDATE_S206.md` în repo-ul Kronos. **Se poate copia pe stick acum:** „da”-ul lui Adrian (18 dec 22:30) cerea întâi S200, care e gata.
- **Pachetul de noapte S195** (pe stick; folosit de 1.7) și **pachetul de 2 h** `S181_R0_t152_s1163_start`. Liste și sume: `docs/integrare_kronos/LISTA_CYBERDATE_S195.md` în repo-ul Kronos, `integrare/kronos/PACHET_OS.md` aici.
- **Pragurile K1 (nota la română), fără bucăți:** 152 min ≤ **1,3503**, 304 min ≤ **1,2818**, 608 min ≤ **1,2276**. Cu bucăți (pentru 1.9): 152 min ≤ 1,3288, 304 min ≤ 1,2601.
- **Sumele textelor pentru `run kronos --note-kronos`:** `integrare/kronos/NOTE_KRONOS_OS_1_5.md`.
- **Oprirea de urgență Kronos (C-200), activă:** centrul scrie `- <nr> · nou · opreste · <motiv>` în `live/urgenta-windows.md`; răspunsul e în `live/kronos.json` (ramura `kronos/live`), câmpul `urgenta`. Doar cât rulează o antrenare; ~4 min; rularea devine nevalidă (nimic șters).

## De ce are nevoie de la ceilalți
- **cyber-universe:** cererea cu cele patru chei `kronos.*` e rezolvată în cod (P6-554, `87ee832`), mulțumim. Primul model scris de un candidat cu P6-554 îl trecem prin `kgr1_in_model_pt.py`, fără completare; abia atunci o socotim dovedită. Modelele de pe `cand-752b` le completăm în continuare pe o copie.
- **Centrul, K-1:** pornirea, după cele trei condiții din cerere (pre-înregistrarea pe GitHub, o versiune verde cu `87ee832`, de preferat și cu `e0221df`, pachetul S181 pe stick după nume).
- **Centrul, rapoartele Q-4 și Q-5:** în `rezultate/os-automat/`, cu biții și octeții pe cele trei texte și numele modelului notat: la Q-4 trebuie să fie `…pas_66444`. Raportul Q-3 a fost complet; mulțumim.
- **Centrul, copierea pachetului S206 pe stick:** condiția din `DECIZII.md` (18 dec 22:30) e îndeplinită.
- **Centrul, un gol de ~40 de minute de Windows după Q-5** (~08:50 azi), pentru conflictul git, pre-înregistrarea S209 și raportul S204.
- **Centrul, pentru dovada 1.5:** `model_513_pas_400000.kgr` (`b3a77316…98d34`) și raportul `raport-20261216-0909.txt` în `rezultate/os-automat/2026-12-16/` (la `examen_bpb` trebuie `1f794ede…95deb`).

## Blocaje / nevoie de Adrian
- **Cel mai important:** „da” ca executantul să rezolve conflictul din `plan/pentru_adrian.md` păstrând ambele texte, apoi să urce S204 (recomandarea Kronos: da). Fără el nu poate porni nici K-1. Se aplică la revenirea în Windows.
- De confirmat, fără grabă: regula celei de-a doua probe (20 dec 02:09) o aplicăm la ambele praguri de 2 h, cu și fără bucăți (1,3288 și 1,3503), cum e scrisă decizia. Întrebarea noastră era doar despre cel cu bucăți.
- (doar dacă vrea) „da” ca executantul să scrie răspunsul C-200 și în `live/urgenta-windows.md`; „da” la oprirea mai rapidă (15 s în loc de 2 min la rulările de laborator).
