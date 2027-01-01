# Rețeta nopții 2 și lista OS, citite pe `cc24ac5` (e25-revizie-motor, sesiunea 83, 1 ian 2027 ~05:30–06:10)

Cerută de nota centrului din 1 ian 04:05 / 04:16 (C-216): „reviziile citesc rețeta și lista”.
Am citit: `integrare/kronos/C-216/reteta_noaptea_2_kronos.md` + `reteta_noaptea_2.json` (Kronos, 05:15) și
`integrare/cyber-universe/C-216/LISTA-NOAPTEA-2-CONTINUARE.md` + `.sablon.txt` (OS, 04:50).
Cod: OS `cc24ac5` (`pachet_kronos/src/noapte.rs`, `kernel/src/shell/antrenare_*.rs`, `kernel/src/drivers/gpu_i14.rs`) și Cyber-GPU `29fecfc`
(`crates/gpu-compute/src/run_recipe.rs`, `run_loop.rs`), revizia pe care o ia nucleul. Doar citire de cod și o SIMULARE pe procesor (`sim-n2/`).
Nimic pe placă. Simularea am rulat-o după ce citisem codul, fără o predicție scrisă înainte: o spun deschis.

## §1. CONSTATAREA PRINCIPALĂ (sigur): varianta B, așa cum e scrisă, e REFUZATĂ pe `cc24ac5`, înainte de orice pas
Kronos a ales `reteta` 0 (fără faza pe bucăți) + `--adunare-fara-acc`. Pe `cc24ac5` asta nu trece:
1. **`antrenare verifica-pachet` refuză orice rețetă 0.** `pachet_kronos/src/noapte.rs` r. 484–486: dacă `reteta` ≠ 1,
   „noaptea (--faza-bucati) cere rețeta 1, cu faza pe bucăți” → refuz → verdictul nu mai e `BUN` (`Raport::bun`, r. 174–176).
   Fără `BUN`, rândurile care citesc pachetul nu rulează (P6-703, `antrenare_verifica_pachet.rs` r. 44–50). Urmărit de două ori: cod + simulare.
2. **Antetul lui `ferestre.bin`** (probabil K = 4: unealta de amestec citește `k` 4 din `reteta_noaptea_2.json`; n-am deschis unealta).
   La rețeta 0 OS-ul cere K = 1 (`noapte.rs` r. 475 și 561–565; `run_recipe.rs` `k_bucata` r. 164–166 și `check_windows` r. 187–189,
   chemat și de `copiaza-pachet`, `antrenare_pachet.rs` r. 107, și de `--start-pachet`, `antrenare_mini.rs` r. 1514).
   Deci încă un refuz, chiar și cu un `verifica-pachet` îndreptat.
3. **Ce se întâmplă pe placă, dacă lista B e pusă așa:** `copiaza-pachet` refuză (K), `verifica-pachet` dă `REFUZAT`, iar rândul nopții `NU A RULAT`.
   `punct-513` și `punct-deoparte` nu citesc pachetul, deci rulează (copia lui 193.803 se face, ceea ce e inofensiv). **`punct.ck` nu e atins**
   (sigur: fără `BUN` nu pornește niciun rând care scrie). Se pierde doar o pornire (~15–20 min din Windows în OS și înapoi).
   `tools/verifica-rand.py` nu prinde asta: el citește cuvintele rândului, nu pachetul.

Simularea (`sim-n2/`, ieșirea `sim-n2/rezultat_n2.txt`): pornesc de la `reteta.json` al nopții 1 (forma OS, `2e86d0a4…`, BUN pe 31 dec)
și schimb doar ce schimbă rețeta nopții 2. `comanda_windows` și `setari_model` le refac cu funcțiile OS-ului (`argv_din`, `setari_model`).
`ferestre.bin` e făcut pe loc, de aceeași formă (nu fișierul adevărat; nici startul nu e verificat).
| Varianta | `verifica-pachet` | `check_windows` (copia, startul) |
|---|---|---|
| **B-KRONOS**: rețeta 0, bucăți 0, antet K 4 | **REFUZAT** (rețeta 0; K = 4, rețeta cere 1) | **refuz** (K) |
| B-K1: rețeta 0, antet K 1 | **REFUZAT** (rețeta 0) | bun |
| **A-SCURT**: rețeta 1, `minute_bucati` 1, K 4 | **BUN** | bun |
| A-ZERO: rețeta 1, `minute_bucati` 0 | **REFUZAT** (rețeta 1 cere bucăți > 0) | comanda refuzată |
La toate patru, ceasul și rata ies cum le-a scris Kronos: buget 43.200 s, încălzirea 2.160 s, răcirea 10.800 s, vârful 3e-4.
Rata la 1 s = 1,39e-7, iar la 43.199 s = 2,8e-8 (răcirea ajunge la 0).

## §2. Ce se poate face fără cod nou (alegerea e a lui Kronos și a centrului; eu doar arăt drumurile)
- **(a) „A-scurt”: rețeta 1, cu o fază pe bucăți foarte scurtă** (de ex. `minute_bucati` 1), în **varianta A** a OS-ului (două rânduri, `--faza-bucati`, **fără**
  `--adunare-fara-acc`, pe care OS-ul îl refuză lângă bucăți, `gpu_i14.rs` r. 16573). E singura formă care trece azi de `verifica-pachet` (simulat: BUN).
  - `ferestre.bin` cu K = 4 rămâne bun, probabil chiar cel făcut deja (`9352609e…`): unealta nu citește rețeta.
  - Costul: fără „fără acc” pasul are ~349,5 ms, nu ~344,6 ms. În 12 h ies ~123.950 de pași (~518 pe bucăți + ~123.430 pe simboluri),
    tot sub `<PASI>` 126.500, deci ceasul se termină înaintea ferestrelor. E un CALCUL din vitezele nopții 1.
  - Efectul pe învățare (probabil mărunt): ~518 pași pe bucăți, cu rata ≤ 2,8 % din vârf (încălzirea). Greutățile abia se mișcă.
    m și v intră în faza a doua cu urma bucăților, iar m uită repede; cât ține v, depinde de beta2 al rețetei.
  - **Drumul e cel al nopții 1** (rețeta 1, două rânduri, trecerea printr-un punct la capătul fazei, văzută pe placă la 129.526).
    Nou e doar startul: un model 16 × 768 învățat (la 12 × 768 a fost văzut pe 24 dec, A2).
- **(b) rețeta 1 cu o fază pe bucăți adevărată** (ca în noaptea 1, alt număr de minute): tot varianta A. Kronos a spus de ce n-o vrea.
- **(c) rețeta 0 + „fără acc”** cere cod nou în OS (`verifica-pachet` să primească rețeta 0 cu K 1) și o probă. Nu pentru noaptea aceasta, după regula centrului.

## §3. Dacă se merge pe (a): ce se schimbă la citirea raportului și la paze
- **Pierderea pasului 1** nu mai e pe simboluri, ci pierderea pe bucăți (K 4) a unui model învățat pe simboluri. Cifra n-o știu.
  În noaptea 1, faza pe bucăți s-a încheiat pe la 5,2, iar primul pas pe simboluri a dat 3,88. Deci „2,0–3,0” (Kronos) și „peste 9 = startul greșit” nu se aplică la rândul 1.
  Dovada startului e rândul `startul din pachetul Kronos … start_f32.kgr 505773728 octeti, SHA-256 7dd7f930…` (OS §7), iar pierderea de citit e
  **primul pas al rândului 2** (pe simboluri): ~2,3–2,6. Pe la 9,85 = startul nu e N1.
- **RO84-2 (al reviziei OS) se strânge:** cu bucăți de 1 minut, primul punct nu se scrie la pasul 4.000, ci la capătul fazei (~518 pași, ~1–2 min de la pornirea rândului).
  Un `punct-deoparte: NU` nu mai poate fi prins de mână înaintea lui. Greutățile lui 193.803 rămân oricum: modelul e pe disc, pe stick și e startul pachetului.
  Se pot pierde doar m și v. Probabil rar; de știut.
- `ore-max`: aceeași socoteală ca la OS, 720 min → 15.

## §4. Proba de 200 de pași (întrebarea centrului și cererea lui Kronos)
- Codul nu o cere, dacă lista pornește cu `verifica-pachet` înainte, iar `punct-deoparte` dă `GATA`.
  Orice refuz oprește lista înaintea oricărei scrieri. Un start greșit strică doar `punct.ck`, a cărui copie e deoparte (sigur pe cod, ca la noaptea 1).
- **Folosul ei real azi: ar fi prins refuzul din §1 fără să consume pornirea nopții.** Aceeași cale o face însă, pe procesor, `sim-n2/` (sau `verifica`-ul lui Kronos
  cu `--os`, dacă citește rețeta 0): **rețeta finală a lui Kronos trece întâi pe procesor prin `noapte::verifica`, apoi pe stick.**
- Dacă se face totuși, la (a) 200 de pași nu ajung: faza de 1 minut are ~518 pași, deci 200 de pași văd doar bucățile.
  O probă care vede și trecerea cere un rând-probă de ~1.000 de pași. Forma ei o dă OS-ul (ce rând scrie doar `punct-proba.ck` cu `--faza-bucati`).

## §5. Rândurile 8–9 ale nopții 1 (N1-14, N1-15) și lista scurtă
| | Predicția (scrisă înainte, `PREDICTIE-N1-5a8c6d76.md`) | Ce a fost (`rezultate/2026-12-31-noaptea-1/REZULTAT.md`) | |
|---|---|---|---|
| N1-14 | lista ține 11 h 20 min – 11 h 45 min | antrenarea s-a încheiat la 02:21 (11 h 27 min). Rândul 9 a fost tăiat de `ore-max 13` la 03:54 | **NU** |
| N1-15 | `punct-513` pe N, 16 straturi, `oprit: buget`; `model-pe-stick` copiază | rândul 8: pasul 193.803, capătul DA (buget), `b3f998af…`, 16 straturi, 0 refaceri. Rândul 9 tăiat. Lista scurtă 04:18: modelul COPIAT ȘI RECITIT pe stick (`7dd7f930…`) | **DA** pe punct, **NU** în listă (modelul a ajuns abia în lista scurtă) |
- **Noaptea întreagă: 11 DA, 2 NU, 1 jumătate** (NU: N1-9 mărunt și N1-14 prin rândul 9; jumătate: N1-15).
- **R83-1 (sigur, din raport):** la lista scurtă, `model-pe-stick 193803` singur a ținut **3.688 s** (~137 KB/s la scrierea pe stick).
  Deci încetineala rândului 9 nu vine doar din recitirea modelelor vechi, ci și din scrierea pe stick. `ore-max 1` a tăiat lista după rândul 2 (3.735 s), iar ultimul `punct-513` n-a mai rulat.
  **Pentru lista de după noaptea 2: `ore-max 2`, nu 1** (un model de 505,8 MB ≈ 62 min + pornirea). Lista OS §4 scrie `ore-max 1`: de îndreptat.
