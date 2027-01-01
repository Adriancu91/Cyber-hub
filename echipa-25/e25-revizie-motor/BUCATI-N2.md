# Noaptea 2: S268 trecut independent prin `sim-a-scurt` + rândul 1 (faza pe bucăți) și ce înseamnă pentru primul pas pe simboluri (e25-revizie-motor, sesiunea 85, 1 ian 2027 11:27–11:45)

Am citit: `integrare/kronos/C-216/pachet_linia_noua_n2/` (`reteta.json` `f2478a00…1ff6`, `SHA256SUMS`), `rezultate/2027-01-01-noaptea-2/LISTA-PUSA.txt`,
raportul rândului 1 (`rezultate/os-automat/2027-01-01/ciclu-auto-20270101-0942*.txt`), pre-înregistrarea nopții 2 (`cyberspace` `docs/preinregistrari/2027-01-01_noaptea_2.md`, §5.2 și §8.3)
și, pentru noaptea 1, `ciclu-auto-20261231-1944.txt` + `ciclu-auto-20270101-0220-randuri-513.txt`. Cod: OS `cc24ac5`, Cyber-GPU `29fecfc`. Doar citire și SIMULARE pe procesor.
Predicția scrisă înainte: `PREDICTIE-BUCATI-N2.md` (commit `21537577`, 11:31).

## §1. S268, a doua citire (sigur: cod + simulare)
- `sim-a-scurt` (modul „gata”), rulat de mine pe fișierul din hub: **„fata de V1: NICIO deosebire”**, `verifica-pachet --forma 16x768 --pasi 126500` **BUN** (4 / 4), `check_windows` **Ok**. Același rezultat ca al centrului (PREDARE 09:22).
- `SHA256SUMS` S268: 43 de rânduri, față de S267 se schimbă **doar** rândul lui `reteta.json` (`1a630e6f…` → `f2478a00…`). Fișierul din hub = cel din `cyberspace` (aceeași sumă).
- Lista pusă (`LISTA-PUSA.txt`) are suma `cd0e7b02…251c`: e lista pe care am dat-o bună în `RETETA-A-SCURT.md` §2.

## §2. Rândul 1 al nopții 2, citit (sigur, din raport)
- Startul: pasul 1 pe bucăți **7,9861** (r. 264), la întâmplare ar fi 9,70. La capătul fazei pe bucăți a nopții 1 era 5,315 (media ultimului sfert, `…1944.txt` r. 2372).
  Cei 64.277 de pași pe simboluri din noaptea 1 au „uitat” deci o bună parte din bucăți (+2,67). E de așteptat: la bucăți intrarea e media a 4 simboluri, iar ieșirea are 4 ținte.
- 518 pași pe bucăți, rata de la 0 la 8,3e-6 (2,78 % din vârf). Ultimul pas 6,4188, media ultimului sfert **6,4695** (r. 334). Toate numerele finite, paza scării: 0 pași săriți (r. 295).
- **Cu o rată atât de mică, pierderea pe bucăți a scăzut cu 1,5.** Faza a refăcut ~57 % din ce se uitase: (7,986 − 6,470) / (7,986 − 5,315).
  Motivul (sigur, `gpu-compute` `train.rs` r. 1903–1935): Adam împarte la √v. Cu m și v pornite de la zero, fiecare greutate se mișcă cam cu rata la fiecare pas, oricât de mic e gradientul.
  În 518 pași asta face ~2,2e-3 pe greutate, cam cât 7 pași la vârful nopții 2. Nu e „greutățile abia se mișcă” (îndreptarea §8.1 a lui Kronos).

## §3. SIM-B2: strică asta vorbirea pe simboluri? (SIMULARE pe procesor, `sim-bucati-n2/`, ieșirea în `rezultat_b2.txt`)
Model mic pe octeți (256 de simboluri, context 64, 2 straturi × 64), cu oracolul CPU al Cyber-GPU: pasul pe simboluri, pasul pe bucăți (K 4), tăierea 1,0 și AdamW ca pe placă.
Textul e Project Gutenberg #1342 (domeniul public). Drumul imită nopțile. **Noaptea 1 mică:** 2.000 de pași pe bucăți, apoi 1.000 pe simboluri, cu ceasul Kronos și vârful 6e-4.
**Noaptea 2 mică:** m și v de la zero, vârf 3e-4, 518 pași pe bucăți cu rata exactă a plăcii, apoi simboluri cu m și v mai departe. Martorul face la fel, dar fără bucăți.
Am rulat și variante cu rata bucăților ×0,25 / ×4 / ×16. Cifrele sunt ale modelului mic. **De luat e mecanismul, nu numerele plăcii.**

| varianta | bucăți refăcut (din uitare) | simboluri, set deoparte, față de martor | după 50 / 200 / 300 de pași pe simboluri |
|---|---|---|---|
| ×0,25 | 23 % | +0,006 | +0,003 / +0,000 / +0,000 |
| **×1 (rata plăcii)** | **60 %** (placa: **57 %**) | **+0,068** (+3,4 %); pe lotul primului pas **+0,094** (+4,8 %) | +0,032 / +0,006 / +0,004 |
| ×4 | 86 % | +0,205 | +0,118 / +0,031 / +0,020 |
| ×16 | 97 % | +0,406 | +0,279 / +0,103 / +0,066 |
- **Potrivirea:** la rata plăcii, modelul mic reface aceeași parte din bucăți ca placa (60 % față de 57 %). Probabil e în același fel de regim, deși e de ~2.000 de ori mai mic.
- **Ce spune (probabil):** faza scurtă pe bucăți **ridică puțin** pierderea pe simboluri, cu ~3–5 %. Creșterea se șterge în ~200–300 de pași pe simboluri (~2 min pe placă).
  Pe modelul de la capătul nopții nu are efect.
- **Predicțiile mele (`PREDICTIE-BUCATI-N2.md`):**
  - P1 NU: +0,068, peste pragul meu de 0,05.
  - P2 DA.
  - P3 NU, la limită: +0,006 la 200 de pași, față de pragul 0,005. La 300 de pași e +0,004.
  - P4 NU: creșterea nu e liniară (×0,25 dă 0,09 din ×1, ×4 dă 3,0 din ×1).

## §4. Ce înseamnă pentru „dovada startului” (pre-înregistrarea §8.3: primul pas al rândului 2 între 2,0 și 3,0)
- N1 pe ferestrele noi: 2,7950, pe doar 2 ferestre (S267). Plus ~3–5 % de la bucăți (SIM-B2): **primul pas pe simboluri ≈ 2,85–2,95 (probabil).** E aproape de marginea de 3,0.
- **O cifră între 3,0 și ~3,2 nu ar însemna start greșit.** Startul greșit dă ~9,85, iar suma `start_f32.kgr` `7dd7f930…` e citită deja (centrul, 10:02).
  O asemenea cifră ar veni din faza pe bucăți și din zgomotul unui singur lot de 24 de ferestre. Pre-înregistrarea nu spune ce se face între 3,0 și 9: spun asta **acum, înainte de cifră**.
  Pragurile rămân ale lui Kronos. Dovada care nu depinde de bucăți: media pierderii pe simboluri în primele ~500 de pași, din rândul „pe ferestre de 500” al raportului.
- **P6 (predicție nouă, după SIM-B2 și înainte de cifră; P5 rămâne cum l-am scris):** primul pas pe simboluri între **2,75 și 3,15**, cel mai probabil ~2,9. Peste 3,0: ~30 %.
  Media pașilor 519–1.000 sub primul pas. La 2.000 de pași pe simboluri, pierderea sub 2,80.

## §5. Pe scurt
- **PREDARE → centru:** S268 e BUN, a doua citire independentă, la fel cu a centrului (§1).
  Pentru citirea de la ~22:10: dacă primul pas pe simboluri iese 3,0–3,2, nu e semn de start greșit (§4). Se citește cu media primelor 500 de pași.
- **PREDARE → kronos:** §2–§3. Faza pe bucăți de 1 minut **nu** lasă greutățile pe loc: reface ~57 % din bucăți și ridică simbolurile cu ~3–5 %. Probabil, pe model mic.
  Creșterea se șterge în câteva sute de pași. Pentru nopțile următoare, dacă se vrea „fără bucăți” (rețeta 0), e nevoie de cod nou în OS (`RETETA-N2.md`).
