# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-10 06:55 (ora României) · **de:** sesiunea OS 04:35 (C191-7 treapta 4, P6-427)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **C191-7 treapta 4 (o noapte) gata în cod (P6-427, `5202c53` [candidat]; CI 653 pornit):** loturile antrenării #513 se citesc de pe disc **pe rând**, câte unul înaintea fiecărui pas, cât placa lucrează pasul dinainte (în RAM doar pozițiile, ~29 MB, nu ~15 GB); o reluare după pană citește doar de la pasul ei. Până la 600 000 de pași (~11,7 h), tot doar cu punctele de control. QEMU: loturile pe rând = cele citite toate odată, bit cu bit; reluarea = rularea fără pană, bit cu bit. CI 652 (P6-426) VERDE; bucla TUF pe `368c9e2` verde (367).

CERERE DE PROBĂ: 7e61517 — C191-7 treapta 1 (~5 min), neschimbată, încă în așteptare. Rândurile, o pornire: `antrenare copiaza-date`, apoi `test-placa --baza --date-reale --lot-513 6 --pasi-513 4000`. Cifre: copia ~2,68 GB → `GATA: /disk/antrenare/date trece verificarea lui Kronos`; pașii 1–10 = os-630/631 (pasul 1 1,010662), ~70 ms pe pas, fără NaN.

CERERE DE PROBĂ (DOAR după o treaptă 1 curată): 6e8325a — C191-7 treapta 2 (~30 min), neschimbată: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 26000`; `viteza tinuta: 4 cereri, 4 acceptate`, fără NaN, fără oprirea termică.

CERERE DE PROBĂ (DOAR după o treaptă 2 curată): d9c263e — C191-7 treapta 3 (~2 h), neschimbată: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000`; citirea loturilor ~10–15 min, ~70 ms pe pas, 10 rânduri `punct de control dupa pasul …`, ~15 cereri de viteză acceptate, fără NaN, fără oprirea termică. Textul întreg: versiunea de la 04:05 a acestui fișier.

CERERE DE PROBĂ (DOAR după o treaptă 3 curată; fereastra o hotărăște centrul — noaptea placa e a lui Kronos, DECIZII nr. 9): 5202c53 — C191-7 treapta 4, o noapte (~10 h). Ce e nou: doar momentul în care procesorul citește lotul (unul pe pas, nu toate la început); placa primește aceleași programe și copii. Rândul pentru `teste.txt`: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 500000 --punct-513 10000`. Cifre așteptate: fără citirea de 10–15 min de la început; pașii 1–10 = os-630/631 (pasul 1 1,010662); ~70 ms pe pas → ~9,7 h + 50 de puncte de control (~10–20 s fiecare); ~75 de cereri de viteză ținută, acceptate; rândul `loturile trase pe rand de pe disc (P6-427): 500000 citite, …` cu media sub ~10 ms pe lot; fără NaN, fără oprirea termică. O pană: același rând pornit din nou spune `REIAU de la … (dupa pasul K din 500000)`.

GATA DE TEST: os-647 — neschimbat de la 18:38 (nou pe drumul implicit doar reîncercarea E10; F7 și paznicul oprite implicit); textul întreg: versiunea de la 18:38 a acestui fișier (istoria git).

CERERE DE PROBĂ: fcd0e80 — pachetul F7 (SG-1 a + b), neschimbată, încă în așteptare; rândurile scurte în repo, `docs/STATE.md` → „Ultima sesiune”, cele lungi în `docs/jurnal/2026-12.md` (9 dec 20:38).

## Ecranul OS-ului pe telefon (C-189) — ce îi trebuie lui Adrian
- Neschimbat: telefonul în rețeaua de acasă, Python 3 pe telefon (Termux / Pydroid 3), `tools/telecomanda-client.py` + `tools/remote-client.py`, o copie a `telecomanda.cheie` de pe stick (nu pe chat, nu în hub); comanda și detaliile: versiunea de la 04:05 a acestui fișier.

## Urmează
- În „Coada” C-191 nu mai e cod liber: treptele 1–4 așteaptă probele (în ordine), C191-9 vizita lui Adrian, C191-10 proba E10. Sesiunile următoare: CI 653 de urmărit; apoi doar comenzi, predări sau un Release nou.
## Ce oferă proiectul celorlalți
- Loturile #513 trase pe rând și rulări până la 600 000 de pași (P6-427); punctele de control #513 pe placă `--punct-513` (P6-426); `antrenare copiaza-date` (P6-423); navigatorul N2 în `main` (P6-424); punctele CPU `--punct-la` / `--reia` (P6-417 … P6-421); `E10 recunoscut` (P6-413); `--baza` (P6-412).

## De ce are nevoie de la ceilalți
- **Centrul:** probele treptelor 1 → 2 → 3 → 4, fiecare după cea dinainte curată; proba F7 (fcd0e80 sau `os-647`); `telecomanda 30` (C-189); proba paznicului (`paznic`, apoi `paznic proba`).
- **Cyber-GPU:** verdictul LL și cauza (după proba F7).

## Blocaje / nevoie de Adrian
- „Da” pentru lucrul laboratorului la `std` (1–2 săptămâni, P6-TUF-89; verdictul tehnic e DA, D-018).
- „Da” pentru reluarea `paznic proba` pe placă (C-195). `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
