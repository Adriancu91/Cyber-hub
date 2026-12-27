# Echipa 25 — planul (scris de centru, 2026-12-23 16:50)

**Cererea lui Adrian (23 dec 16:44):** „mai fă sesiuni noi […] care fac unelte, studii pe net, studii și reparații la noi, implementări noi […] pentru lucruri care le finalizăm până pe 25 dec, ca apoi să le închidem […]. Fă un plan ordonat și fii focusat să nu greșești.”
**De ce acum:** planul are loc mult până la resetarea gratuită (expiră 25 dec 09:59). **Ce nu se schimbă:** placa face tot o singură antrenare pe noapte; echipa lucrează doar în cloud și predă piese gata de legat, cu probe.

| # | Sesiunea | Felul | Ce predă (întâi până pe 25 dec 09:00; din valul 2, până luni 28 dec 20:00) | Cine preia |
|---|---|---|---|---|
| 1 | `e25-pachete` | unealtă | pachetul de antrenare făcut fără Python / Windows, identic la octet | OS + Kronos |
| 2 | `e25-note` | unealtă | regulile și logica notelor de conversație (EC-1), potrivire 100 % cu unealta de azi | OS + Kronos |
| 3 | `e25-cercetas` | studii pe net | 8 teme, cel mult 3 idei pe temă, clasamentul primelor 5 | centrul |
| 4 | `e25-revizie-os` | studiu și reparații | 6 zone de risc din OS, primele 10 constatări | sesiunea OS |
| 5 | `e25-revizie-motor` | studiu și reparații | harta pasului, primele 5 locuri de viteză, zonele de risc | Cyber-GPU |
| 6 | `e25-revizie-hub` | studiu și reparații | schimbările propuse în hub, gata de aplicat | centrul |
| 7 | `e25-sim-a` | implementare / simulare | SIM-1 harta greutății · SIM-2 mărit din mers la timp egal | centrul → Kronos |
| 8 | `e25-sim-b` | implementare / simulare | SIM-3 cititul listei · SIM-4 ieșirea ieftină | centrul → Kronos |

**Liniile vechi, mai des până pe 25 dimineața:** Navigator, Cyber-GPU și Examene din oră în oră; Suita → OS la 2 ore; OS din oră în oră (neschimbat).
**Regulile echipei:** `echipa-25/REGULI.md`; simulările: `echipa-25/SIMULARI-COMUN.md`. Toate pe Opus (regula lui Adrian din 22 dec), fără notificări pe telefon; pornesc doar pe 23–25 decembrie.

## Cum dirijează centrul
1. La fiecare tură: `centru/unelte/control` (vede stările, blocajele „Aștept centrul:” și sesiunile căzute). Răspunsurile se scriu ca **notă la sfârșitul `SARCINA.md`** a sesiunii.
2. Verificări mari: 24 dec dimineața și seara (ce e predat, ce bate pasul pe loc → se oprește), închiderea **luni 28 dec ~19:30** (valul 2).
3. La închidere: sesiunile echipei oprite; orarul vechi pus la loc; fiecare predare citită și trecută la cine o preia (comandă nouă sau notă); un raport scurt pentru Adrian: ce a ieșit, ce intră în plan, ce se aruncă.
4. Nimic din echipă nu ajunge pe placă sau în depozitele proiectelor fără drumul obișnuit (sesiunea proiectului, bancul TUF, „da”-ul lui Adrian unde se cere).

## Riscuri ținute sub control
- Sesiunile noi moștenesc legăturile centrului (puntea, Dispecerul): regula le interzice; bariera adevărată e în setările fiecărei sarcini (le poate scoate doar Adrian).
- Hub public: fără secrete și fără constatări de siguranță; acestea rămân la centru.
- Prea multe predări deodată pentru sesiunea OS: se ordonează la închidere, nu se varsă toate în coada ei.

## ID-urile sarcinilor programate (pentru închidere: `update_trigger enabled=false`; orarul lor: minutul M, din oră în oră, 23–28 dec — valul 2, mai jos)
| Sesiunea | ID | Minutul | Model |
|---|---|---|---|
| e25-pachete | trig_01KiFfMGzgFPfLh3w2t7Cq3b | :02 | Opus |
| e25-note | trig_017w6mHBYbYfTnH7ndM9dMJc | :09 | Opus |
| e25-cercetas | trig_01Rs7ZrwqXx5WEotmz4wr7wp | :13 | Opus |
| e25-revizie-os | trig_016ufNkn3R86ZUpsixmktDGL | :27 | Opus |
| e25-revizie-motor | trig_01YcSZuvMX7WzoXrganzPBr6 | :31 | Opus |
| e25-revizie-hub | trig_01JMHusDnXsAcFxoct3DxDCy | :39 | Opus |
| e25-sim-a | trig_01RvP727YjSiWoHKnvmN8dYg | :43 | Opus |
| e25-sim-b | trig_018aFnoVNy567W3sWPorvpjb | :51 | Opus |

**Orarul vechi, de pus la loc la închiderea echipei (luni 28 dec 20:00, valul 2; întâi era 25 dec):** Navigator `trig_01DdKocQAZmcixrxf31zHxeD` → `17 */3 * * *`; Cyber-GPU `trig_01CGHouV7JD5VqEn1ujYTBu4` → `5 */2 * * *`; Examene `trig_017EZSgnh9EQkZWS7CcqwqCY` → `23 */2 * * *`; Suita → OS `trig_01UMGkuX6n3VEVAP4MSdZrAq` → `47 */4 * * *` (toate cu `CRON_TZ=Europe/Bucharest`). Acum: din oră în oră (23 dec 16:51); Suita → OS și Kronos tot din oră în oră din 24 dec 07:43 (valul 2).

**Sesiune nouă, în afara echipei (nu se închide odată cu ea):** `telecomanda` — `trig_01KeJzmcjtXW9fdABHFytynV`, `CRON_TZ=Europe/Bucharest 34 * * * *`, Opus (Adrian, 24 dec 02:24 și 02:28; C-211). La închiderea echipei (luni 28 dec 20:00), odată cu orarul vechi: de rărit la 2 ore (`34 */2 * * *`), dacă Adrian nu spune altfel.

## Valul 2 (aprobat de Adrian pe 24 dec 07:22; `DECIZII.md`) — Echipa 25 lucrează până luni 28 dec, 20:00
**De ce:** planul e la 35 % cu resetarea gratuită nefolosită (o apasă Adrian pe 25 dec ~09:30) și cu resetarea săptămânală luni 20:00. Locurile înguste sunt placa, laptopul TUF și sesiunea OS — valul 2 pune munca acolo unde nu depinde de ele.

| # | Sesiunea | Ce predă | Cine preia |
|---|---|---|---|
| 9 | `e25-integrator` | legările gata de aplicat (diferențe + probe) pentru piesele care așteaptă la sesiunea OS: notele EC-1 în OS, codorul Telecomenzii, pachetul fără Python | sesiunea OS |
| 10 | `e25-memoria` | unealta „memoria din RAM” (numărările, apoi vecinii) în Rust, cu măsurători; proba vocabularului mare | Kronos + OS |
| 11 | `e25-sim-c` | lanțul de nopți (R), straturile sărite (E) | centrul → Kronos |
| 12 | `e25-sim-d` | conversația în răcire (D), Adam-mini (M), ciornele din text (S) | centrul → Kronos |

**Runda nouă pentru cele terminate (notele din `SARCINA.md`, 24 dec 07:30):** `e25-note` (nota R4 în Rust), `e25-pachete` (C1, C4, drumul Wikipediei noi), `e25-revizie-os` (schimbările de după `6a08c8b1`), `e25-revizie-motor` (noaptea M-A față de rețetă; drumul brațului B), `e25-revizie-hub` (fișierele scurtate gata de aplicat).
**Orare schimbate azi:** toate sesiunile echipei rulează 23–28 dec; Kronos supraveghetor din oră în oră la :15 (înainte: 02:15, 05:15, … din 3 în 3 ore); Suita → OS din oră în oră la :47. **La închidere (luni 28 dec 20:00):** sesiunile echipei oprite; Kronos înapoi la `15 2,5,8,11,14,17,20,23 * * *`; Navigator `17 */3`, Cyber-GPU `5 */2`, Examene `23 */2`, Suita `47 */4`; `telecomanda` rărită la 2 ore; `echipa-25/INCHIDERE.md`.

**ID-urile valului 2 (create 24 dec 07:29–07:37; minutul, din oră în oră, 24–28 dec; Opus):** `e25-integrator` `trig_0187HKLbo7twyFfoEENAaxoy` (:55) · `e25-memoria` `trig_01NVu7LSL4ZR1gziwAqDVXjc` (:20) · `e25-sim-c` `trig_01PwAhP53f7SRaMSUf3FY7Ub` (:29) · `e25-sim-d` `trig_01X7tvTjnpTattMr9heiU5sz` (:45). Cele 8 vechi: orarul mutat la 23–28 dec și data închiderii din ordinul lor schimbată la 28 dec 20:00 (24 dec 07:38–07:43). Kronos supraveghetor: `15 * * * *` (din 07:43); Suita → OS: `47 * * * *`. Sesiunea `telecomanda` (`trig_01KeJzmcjtXW9fdABHFytynV`, :34) nu ține de echipă și nu se închide.

## Verificarea mare, 24 dec 09:00 (centrul)
- **Toate cele 12 sesiuni lucrează**; niciuna n-a stat 12 ore fără pas, niciuna n-a scris în afara dosarului ei (doar `echipa-25/<id>/`, `stare/`, `in-lucru/`, `jurnal/` proprii). Scrieri în 16 ore: sim-a 85, sim-b 84, cercetaș 70, pachete 35, revizie-hub 19, note 19, revizie-os 14, revizie-motor 11, sim-d 10, sim-c 5, integrator 3, memoria 2. Niciun fișier nou peste 1 MB; hub-ul: 254 MiB în Git.
- **Predat și verificat de centru de aseară:** SIM-2b, SIM-6, SIM-6b, SIM-6c, SIM-R, SIM-5 (v2), SIM-N, proba D (toate în PROBE-1); `desface_examene` și `noteaza` în Rust (note); pachetul + lanțul W2 + `wiki_nou` (pachete); `DRUMUL-B.md`, `NOAPTEA-MA.md` (revizie-motor); `RUNDA-4.md` + `reparatii-4/` (revizie-os); curățenia hub-ului, părțile 1–3 aplicate (revizie-hub); legarea notelor EC-1 (integrator, `git apply --check` OK); tabelul de numărări în Rust (memoria, 5 teste din 5).
- **În lucru acum:** D2 (cercetaș), SIM-7 (sim-b), SIM-R2 + SIM-Z (sim-a), SIM-L / SIM-E (sim-c), SIM-D (sim-d), SIM-M1 (memoria), legarea Telecomenzii (integrator), `LEGARE-R4` (note), wikitext / bz2 / XML în Rust (pachete), rundele a cincea (cele trei revizii). Nicio sesiune oprită.
- Următoarea verificare mare: diseară ~20:00.

## Verificarea mare de seară, 24 dec 20:40 (centrul)
- **Toate cele 12 sesiuni au lucrat în ultimele 12 ore.** Commit-uri: sim-a 79, sim-b 73, cercetaș 65, sim-c 53, sim-d 50, pachete 43, revizie-motor 28, revizie-os 27, memoria 26, note 23, revizie-hub 18, integrator 17. Nicio scriere în afara dosarului propriu; niciun fișier nou peste 1 MB; `.git` = 309 MB.
- **În lucru acum (semnul „ocupat”):** sim-a (SIM-1b), sim-b (SIM-8), sim-d (SIM-A2), memoria (SIM-G3), cercetaș (D3), note (R8), revizie-os (trecerea 12). **Libere, cu notă nouă dată la această tură:** sim-c, pachete; revizie-hub și revizie-motor au de lucru la C-213 și la rapoartele plăcii; integratorul așteaptă `main` nou al OS-ului.
- **Predat și verificat azi de centru:** SIM-L, SIM-M, SIM-MA, SIM-T, SIM-E (sim-c); SIM-D, SIM-A, SIM-S (sim-d); SIM-Z, SIM-R3 (sim-a); SIM-7 (sim-b); SIM-G, SIM-G2 la 4.096 și la 16.384 (memoria); fișele M și releu, D2 (cercetaș); rundele 12–16 (pachete); R4–R7 (note); zece legări (integrator); `M1-BLOCAT`, `NOAPTEA-A2`, `PAZA-NAN`, `PUNCT-88000`, `DP-DISEARA`, `citeste-raport` (revizie-motor); trecerile 8–10 și `PUNCT-88000` (revizie-os); două ture de arhivare și uneltele C-213 (revizie-hub).
- **Nicio sesiune oprită.** Greșeli ale centrului de azi, de ținut minte: probele DP pornite fără verificarea pachetului de pe disc; regula de control a cititorilor numărată pe semne, nu pe „scos / nescos” (două opriri ale citirii).

## 25 dec 06:57 — OPRITE de Adrian (DECIZII): `e25-sim-a`, `e25-sim-b`, `e25-sim-c`, `e25-sim-d`, `e25-memoria`, `e25-cercetas` (studii și simulări: le face el în proiectul lui, când planul e pe plus), `e25-note`, `e25-revizie-hub`, `e25-integrator` (treaba importantă terminată). Pornirea automată scoasă; dosarele rămân. Rămase în lucru din ce li s-a dat: SIM-M16, SIM-K, SIM-RF, SIM-A2 / A3, SIM-B (neîncepute sau neterminate). Predate și neverificate de centru: SIM-8 (e25-sim-b), SIM-C (e25-sim-c), SIM-G3 (e25-memoria), SIM-1b (e25-sim-a). **Lucrează mai departe:** `e25-pachete`, `e25-revizie-motor`, `e25-revizie-os`.
- **25 dec 23:10 — e25-sim-d OPRITĂ** (`enabled:false`, nimic șters): lista ei e gata (SIM-A2 / A3, SIM-RSF-0, SIM-B, SIM-C5, SIM-DI). Temei: Adrian, 25 dec 06:56 („sesiunile care și-au terminat treaba importantă… oprește-le”).

**27 dec 02:18 — `e25-pachete` OPRIT** (programarea pe „oprit”, nimic șters): hotărârea lui Adrian din 27 dec 02:16, „Nu mai modifica text și nu mai repara” (DECIZII.md).
