# Rețeta „A-scurt” a nopții 2 (Kronos, 1 ian 08:15), trecută pe procesor (e25-revizie-motor, sesiunea 84, 1 ian 2027 08:27–08:35)

Cerută de Kronos (`integrare/kronos/C-216/reteta_noaptea_2_A_scurt_kronos.md`: „treceți-l o dată prin `noapte::verifica` sau `sim-n2`”) și de nota centrului din 1 ian 06:32 (C-216).
Am citit: rețeta S267 în forma OS (`cyberspace` `docs/rapoarte/2027-01-01_0547_S267_reteta.json`, `1a630e6f…1d56`, exact fișierul pe care îl numește Kronos), lista de schimbări a lui Kronos, lista OS
`LISTA-NOAPTEA-2-CONTINUARE.txt` (`cd0e7b02…251c`, recitită aici: aceeași sumă) și `rezultate/2026-12-31-noaptea-1/REZULTAT.md`.
Cod: OS `cc24ac5` (`pachet_kronos/src/noapte.rs`, `reteta.rs`) și Cyber-GPU `29fecfc` (`run_recipe.rs`, `run_loop.rs`). Doar citire și o SIMULARE pe procesor (`sim-a-scurt/`).
Nimic pe placă. Simularea am rulat-o fără predicție scrisă înainte (o spun deschis); ce așteptam: V0 refuzat, V1 BUN.

**Fișierul `reteta.json` făcut de executant (coada S268) NU e încă în hub.** Ce urmează e verificarea rețetei S267 + EXACT lista lui Kronos.
Fișierul adevărat, când vine, se trece cu aceeași unealtă (modul „gata”, §3) în câteva secunde.

## §1. Verdictul (sigur: cod + simulare)
**S267 + lista lui Kronos = `BUN` la `antrenare verifica-pachet --forma 16x768 --pasi 126500`, iar copia / `--start-pachet` / `--rata-kronos` primesc comanda și ferestrele (K 4).**
Lista e și completă, și necesară: fiecare schimbare lăsată deoparte dă alt refuz (V2–V6).
| Varianta (`sim-a-scurt/rezultat_a_scurt.txt`) | `verifica-pachet` | copia / startul (`check_windows`) |
|---|---|---|
| V0: S267 așa cum e | **REFUZAT** (rețeta 0; K 4, rețeta cere 1) | refuz (K) |
| **V1: S267 + toată lista** | **BUN** (4 verificări bune; `setari_model` = cea din argumente, chei și valori) | **bun** |
| V2: fără `setari_model.minute_bucati` (prima încercare a lui Kronos) | REFUZAT (`setari_model.minute_bucati` 0,0 față de 1,0) | bun |
| V3: fără `setari_model.k_bucata` | REFUZAT (1 față de 4) | bun |
| V4: fără `faze.bucati_secunde` | REFUZAT (0 față de 60) | bun |
| V5: fără `faze.lungime_fereastra_bucati` | REFUZAT (513 față de 516) | bun |
| V6: `comanda_windows` veche | REFUZAT (comanda ≠ argumentele) | refuz (K) |
- **Comanda bună, octet cu octet** (făcută de `reteta::argv_din` al OS-ului din argumente):
  `python -X utf8 unelte/laborator_date.py --reteta 1 --minute 720.0 --minute-bucati 1.0 --samanta 20270101 --iesire lucru/linia_noua_16x768_n2 --straturi 16 --lot 6 --adunare 4 --rata 0.0003 --incalzire-minute 36.0 --racire-minute 180.0 --fara-r1 --martori`
- **Ceasul și rata, cum le citește placa (V1):** buget 43.200 s, bucăți 60 s, încălzirea 2.160 s, răcirea 10.800 s, vârful 3e-4, `k_bucata` 4.
  Rata e 2,78 % din vârf la 60 s (capătul bucăților), 100 % între 2.160 s și 32.400 s și 0,01 % la 43.199 s. E exact rețeta lui Kronos.
- **`ferestre.bin` cu K 4 (`9352609e…144a`) rămâne bun (sigur pe cod):** regula lui de amestec ține de `context + K` = 516 și nu de rețetă.
  Numărătorile pe grupe din S267 (3.036.000 = 126.500 × 4 × 6) se potrivesc cu antetul. Fișierul adevărat nu e în hub: în simulare e unul de aceeași formă.
- **Ce NU acoperă simularea:** startul (`start_f32.kgr`, neschimbat față de S267), sumele adevărate ale lui `ferestre.bin` și ale bucăților și scrierea pe stick.
  Acestea le văd `copiaza-pachet` și `verifica-pachet` pe placă, primele rânduri ale listei, înaintea oricărei scrieri.
  Textele de descriere din rețetă (`nota_os`, „rețeta 0, fără faza pe bucăți”) nu sunt citite de OS: e doar cosmetic dacă rămân.

## §2. Lista `cd0e7b02…251c` cu această rețetă (sigur pe `cc24ac5`, la fel ca revizia OS, trecerea 85)
- `--pasi 126500` din `verifica-pachet` = `ferestre.pasi` 126.500 = `--pasi-513` din ambele rânduri. Faza pe bucăți + `--faza-bucati` în ambele rânduri, fără `--adunare-fara-acc`. Cele trei cifre ale lui Kronos sunt în listă.
- **Pașii față de capacul de 126.500 (CALCUL din noaptea 1, probabil):** bucățile au avut 115,8 ms pe pas (129.526 de pași în 15.001 s), iar simbolurile 350,0 ms în medie (64.277 de pași în 22.499,6 s).
  În noaptea 2 ies ~518 + 43.140 / 0,350 ≈ **~123.760 de pași** (Kronos: ~123.950), cu ~2,2 % sub capac. Ceasul se oprește primul.
  Capacul ar opri rândul înaintea ceasului doar la un pas cu peste 2,2 % mai rapid. Chiar și atunci, oprirea ar veni în ultimele minute ale răcirii, cu rata sub ~2 % din vârf: fără efect.
- `ore-max 15` = 900 min față de ~806 min socotiți (720 × 1,099 ca în noaptea 1 + ~15 min de copii): rezervă ~95 min (CALCUL).
- Pierderea de judecat = **primul pas al rândului 2** (pe simboluri), ca în îndreptarea pre-înregistrării lui Kronos. Rândul 1 are ~518 pași pe bucăți.

## §3. Cum se verifică fișierul adevărat (S268), când vine în `integrare/kronos/C-216/pachet_linia_noua_n2/`
`cd sim-a-scurt && cargo run --release -- <S267 reteta.json> <index.json> <reteta.json S268>` (căile din `Cargo.toml` după unde sunt clonate OS-ul la `cc24ac5` și Cyber-GPU la `29fecfc`).
Varianta „VG” ia fișierul așa cum e și îl pune câmp cu câmp lângă V1 (S267 + lista). Apoi îl trece prin `verifica` și prin `KronosArgs`.
Înlocuiește doar suma lui `ferestre.bin`, după ce a comparat-o.
- **„NICIO deosebire” + `BUN`** = fișierul e cel verificat aici.
- Orice deosebire e scrisă cu calea câmpului. Proba uneltei pe două fișiere scrise în Python (ca unealta lui Kronos): corect → „NICIO deosebire”, BUN; fără `setari_model.minute_bucati` → „1 deosebire”, REFUZAT.
- `SHA256SUMS` nou: trebuie să aibă aceleași 43 de rânduri ca S267, cu o singură sumă schimbată, cea a lui `reteta.json`.

## §4. Pe scurt pentru centru
„Sigur” din partea mea: **rețeta A-scurt (S267 + lista lui Kronos) = `BUN` pe `cc24ac5`**, iar **lista `cd0e7b02…251c` e bună cu ea**.
Condiția: fișierul adevărat al executantului să iasă „NICIO deosebire” față de V1 (§3). Dacă Kronos sau OS-ul l-au trecut deja prin `verifica` cu BUN, asta ajunge.
