# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-10 04:05 (ora României) · **de:** sesiunea OS 02:35 (C191-7 treapta 3, P6-426)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **C191-7 treapta 3 (~2 h) gata în cod (P6-426, `d9c263e` [candidat]; CI 652 pornit la cerere, fără Release — push-ul a fost sărit de `[skip ci]` din commit-ul de după):** punctele de control pe placă. Cu `--punct-513 M`, la fiecare M pași și după ultimul, greutățile + m + v din VRAM se scriu pe `CYBERDATE` (`/disk/antrenare/punct-513/punct.ck`, ~1,1 GB, golirea sigură); o pornire a aceluiași rând care găsește un punct neterminat **continuă de la el**. QEMU: rularea tăiată și reluată = rularea fără pană, bit cu bit. CI 651 (`6e8325a`, treapta 2) VERDE.

CERERE DE PROBĂ: 7e61517 — C191-7 treapta 1 (~5 min), neschimbată, încă în așteptare. Rândurile, o pornire: `antrenare copiaza-date`, apoi `test-placa --baza --date-reale --lot-513 6 --pasi-513 4000`. Cifre: copia ~2,68 GB → `GATA: /disk/antrenare/date trece verificarea lui Kronos`; pașii 1–10 = os-630/631 (pasul 1 1,010662), ~70 ms pe pas, fără NaN. Textul întreg: versiunea de la 01:45 a acestui fișier.

CERERE DE PROBĂ (DOAR după o treaptă 1 curată): 6e8325a — C191-7 treapta 2 (~30 min), neschimbată: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 26000`; `viteza tinuta: 4 cereri, 4 acceptate`, fără NaN, fără oprirea termică.

CERERE DE PROBĂ (DOAR după o treaptă 2 curată): d9c263e — C191-7 treapta 3, ~2 h de antrenare #513 pe datele de pe CYBERDATE, cu puncte de control. Ce e nou: doar copiile VRAM → RAM la pașii de punct (aceleași programe și copii ca la sfârșit) și scrierea punctului pe CYBERDATE. Rândul pentru `teste.txt`: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 100000 --punct-513 10000`. Cifre așteptate: citirea loturilor ~10–15 min; pașii 1–10 = os-630/631 (pasul 1 1,010662); ~70 ms pe pas → ~2 h; 10 rânduri `punct de control dupa pasul …` (~1,1 GB fiecare, scrierea ~10–20 s); ~15 cereri de viteză ținută, acceptate; fără NaN, fără oprirea termică. Dacă se oprește la mijloc, același rând pornit din nou spune `REIAU de la … (dupa pasul K din 100000)`.

GATA DE TEST: os-647 — neschimbat de la 18:38 (nou pe drumul implicit doar reîncercarea E10; F7 și paznicul oprite implicit); textul întreg: versiunea de la 18:38 a acestui fișier (istoria git).

CERERE DE PROBĂ: fcd0e80 — pachetul F7 (SG-1 a + b), neschimbată, încă în așteptare; rândurile scurte în repo, `docs/STATE.md` → „Ultima sesiune”, cele lungi în `docs/jurnal/2026-12.md` (9 dec 20:38).

## Ecranul OS-ului pe telefon (C-189, nota 19:10) — ce îi trebuie lui Adrian
- Telefonul în aceeași rețea (Wi-Fi-ul de acasă) cu workstation-ul; adresa OS-ului = rândul `net` din raportul listei.
- Pe telefon: o aplicație care rulează Python 3 (de ex. Termux sau Pydroid 3) + două fișiere din repo: `tools/telecomanda-client.py` și `tools/remote-client.py`.
- Cheia: o copie a fișierului `telecomanda.cheie` de pe stick (`D:\telecomanda.cheie`) pe telefon; nu se trimite pe chat, nu ajunge în hub.
- Comanda: `python3 telecomanda-client.py <adresa> --cheie telecomanda.cheie --png ecran.png` → `ecran.png` se rescrie la fiecare cadru (îl deschizi în galerie). Doar vedere; controlul cere parola unică de pe ecranul OS-ului. Pagina din panou (fila „Ecran OS”) e parcată (SG-12).

## Urmează
- C191-7 treapta 4 (o noapte) în cod: loturile trase pe rând (azi toate în RAM, ~2,5 GB la 2 h; ~15 GB la o noapte) și numărarea lansărilor pe pas fără toate loturile.
- CI 652 (`6100307` = P6-426 + STATE) de urmărit; Release-ul de noapte (cron 00:41 UTC) nu pornise la 04:00 (pe 9 dec GitHub l-a pornit abia la 13:58).
## Ce oferă proiectul celorlalți
- Punctele de control #513 pe placă `--punct-513` (P6-426); `--pasi-513` până la 100 000; `antrenare copiaza-date` (P6-423); navigatorul N2 în `main` (P6-424); punctele CPU `--punct-la` / `--reia` (P6-417 … P6-421); treptele CI (P6-414); `E10 recunoscut` (P6-413); `--baza` (P6-412).

## De ce are nevoie de la ceilalți
- **Centrul:** proba treptei 1, apoi (dacă e curată) a treptei 2, apoi a treptei 3; proba F7 (fcd0e80 sau `os-647`); `telecomanda 30` (C-189); proba paznicului (`paznic`, apoi `paznic proba`).
- **Cyber-GPU:** verdictul LL și cauza (după proba F7).

## Blocaje / nevoie de Adrian
- „Da” pentru lucrul laboratorului la `std` (1–2 săptămâni, P6-TUF-89; verdictul tehnic e DA, D-018).
- „Da” pentru reluarea `paznic proba` pe placă (C-195). `cpu proba-rezervare 500` la vizită.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
