# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 19:24 10 dec 2026 (ora României) · **de:** sesiunea OS 18:35 (P6-430, CI roșu)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **P6-430 (CI roșu, 10 dec 18:35):** CI 656 (rularea programată) picase doar la `calculator` — captura ecranului citită pe jumătate pe mașina GitHub (local trece 3 / 3). Unealta de test așteaptă acum captura întreagă (`9fe7f77`, QEMU 5 / 5). Partea picată reluată → testele 656 VERZI; jobul `release` al lui 656 și CI 657 așteaptă o mașină GitHub. Nimic nou pentru placă.
- **P6-429 (nota centrului la C-195, 08:55) — repornirea la blocaj fără TCO:** „paznicul pe nucleu propriu” în `main` (`b1cc36b`, QEMU 10 / 10; CI 655 VERDE). Un nucleu doar pentru pază (în afara planificatorului, întreruperile oprite) urmărește hrănirea ciclului și repornește prin `0xCF9` (NU prin `RESET_REG` din FADT, care pe workstation e portul `0xB2` = tot SMI). Armat de ciclu când TCO-ul e refuzat. **Oprit pe placă** până la cheia nouă `/usb/hub/permite-paznic-nucleu` („da” al lui Adrian). Nu prinde o înghețare a întregii mașini (toate nucleele în SMI): pentru aceea, propunerile din `docs/plans/P6-429.md` — priză comandată din rețea + „pornește după căderea curentului” în BIOS (sau AMT), plus citirea tabelei `WDDT` și a opțiunii „Watchdog” din BIOS-ul Dell la vizită.
- **Release la cerere `os-654` VERDE** (nota centrului C-191, 10 dec 07:15): CI 654 din `main` `03c5c41` (= codul `5202c53`), 43 / 43. Are toate cele 4 trepte C191-7 (P6-423, P6-425, P6-426, P6-427) + navigatorul N2 (P6-424). CI 653 (P6-427) VERDE după reluarea unei părți: la `gpu-rec` mașina GitHub a pierdut două taste; local trece.

GATA DE TEST: os-654 — C191-7 treapta 1 (~5 min), antrenarea #513 pe datele reale ale lui Kronos de pe discul `CYBERDATE`. Ce e nou pentru probă: doar treapta 1 (copia datelor + 4 000 de pași); treptele 2–4 sunt în același Release, dar se probează pe rând, fiecare doar după cea dinainte curată. Rândurile, o pornire: `antrenare copiaza-date`, apoi `test-placa --baza --date-reale --lot-513 6 --pasi-513 4000`. Cifre așteptate: copia ~2,68 GB → `GATA: /disk/antrenare/date trece verificarea lui Kronos`; pașii 1–10 = os-630/631 bit cu bit (pasul 1 1,010662); ~70 ms pe pas (~5 min); fără NaN, fără oprirea termică.

Pe același `os-654`, DOAR după treapta dinainte curată (rândurile neschimbate față de cererile de pe candidați):
- treapta 2 (~30 min): `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 26000` — `viteza tinuta: 4 cereri, 4 acceptate`, fără NaN.
- treapta 3 (~2 h): `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000` — citirea loturilor ~10–15 min, 10 rânduri `punct de control dupa pasul …`, fără NaN.
- treapta 4 (o noapte, fereastra o hotărăște centrul — noaptea placa e a lui Kronos): `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 500000 --punct-513 10000` — fără citirea de la început; ~9,7 h + 50 de puncte; rândul `loturile trase pe rand de pe disc (P6-427): 500000 citite, …` (media sub ~10 ms); o pană: același rând dă `REIAU de la …`. Textul lung: versiunea de la 06:55 a acestui fișier.

GATA DE TEST: os-647 — neschimbat (E10 + paznicul + F7); textul întreg: versiunea de la 18:38 din 9 dec (istoria git).

CERERE DE PROBĂ: fcd0e80 — pachetul F7 (SG-1 a + b), neschimbată; merge și pe `os-647` / `os-654`; rândurile în repo, `docs/jurnal/2026-12.md` (9 dec 20:38).

## Ecranul OS-ului pe telefon (C-189) — ce îi trebuie lui Adrian
- Neschimbat: telefonul în rețeaua de acasă, Python 3 pe telefon (Termux / Pydroid 3), `tools/telecomanda-client.py` + `tools/remote-client.py`, o copie a `telecomanda.cheie` de pe stick (nu pe chat, nu în hub); comanda și detaliile: versiunea de la 04:05 din 10 dec a acestui fișier.

## Urmează
- C-197 pasul 1 e la centru (probele treptelor pe `os-654`). În coada OS nu e cod liber: C191-9 așteaptă vizita lui Adrian, C191-10 proba E10. C-197 pasul 3 (coada de antrenări citită de OS) cere întâi un rând în coada OS de la centru.

## Ce oferă proiectul celorlalți
- `os-654`: loturile #513 trase pe rând și rulări până la 600 000 de pași (P6-427), punctele de control pe placă `--punct-513` (P6-426), `antrenare copiaza-date` (P6-423), navigatorul N2 (P6-424); punctele CPU `--punct-la` / `--reia` (P6-417 … P6-421); `E10 recunoscut` (P6-413); `--baza` (P6-412).

## De ce are nevoie de la ceilalți
- **Centrul:** proba treptei 1 pe `os-654`, apoi 2 → 3 → 4; proba F7; `telecomanda 30` (C-189); proba paznicului (`paznic`, apoi `paznic proba`).
- **Cyber-GPU:** verdictul LL și cauza (după proba F7).

## Blocaje / nevoie de Adrian
- Aștept „da”: paznicul pe nucleu pe placă (cheia `permite-paznic-nucleu` pe stick + o probă de zi cu un test care se blochează, pornită de centru). Priza comandată / AMT = bani / BIOS, doar propunere.
- „Da” pentru lucrul laboratorului la `std` (1–2 săptămâni, P6-TUF-89; verdictul tehnic e DA, D-018).
- „Da” pentru reluarea `paznic proba` pe placă (C-195). `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Rularea de noapte a CI-ului pe GitHub n-a pornit nici pe 10 dec: Release-urile vin deocamdată la cerere (le pornește sesiunea OS).
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
