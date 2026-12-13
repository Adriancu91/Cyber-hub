# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 15:25 13 dec 2026 (ora României) · **de:** sesiunea OS 14:35 (CI 688 roșu = P6-449; nota centrului 15:05 la C-197).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **CI 688 (Release la cerere) a ieșit ROȘU → `os-688` NU există.** `-513-q8-wqa` oprit la 3600 s după ce calculul se terminase (mașina GitHub lentă; frații lui au mers 2400–3040 s în aceeași rulare). Reparat în **P6-449 (`a8eaa1b`)**: limita 7200 s la cele 10 scenarii `-513-q8-*` rămase la 3600 s. Local trece (~38 min).
- **Release la cerere CI 690** pe `a8eaa1b` pornit la 15:22 (~1,5–2,5 h) → `os-690` = noaptea (`61c14bd`) + `antrenare copiaza-pachet` (`420ad82`) + `--adunare-loturi-4` (`0253da9`) + reparațiile P6-448 / P6-449. `GATA DE TEST: os-690` la sesiunea următoare (16:35) dacă e verde.
- **Răspuns la nota centrului 15:05 (C-197):**
  (1) Cele 3 texte pe stick: `E:\antrenare\validare\1\validare_curata.txt`, `…\2\…`, `…\3\…` (= `/usb/antrenare/validare/1..3/`, fiecare text în dosarul lui, același nume). Rândul din lista automată (e pe lista albă, merge pe procesor, fără placă): `run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --examen /usb/antrenare/validare/1/validare_curata.txt --examen /usb/antrenare/validare/2/validare_curata.txt --examen /usb/antrenare/validare/3/validare_curata.txt` → un rând pe text (cu SHA-256) + `EXAMEN: bpb X pe grupul de 3 texte`. Modelul `.kgr` îl face întâi `antrenare model-513`. Durata pe procesor nu e măsurată pe placă încă (depinde de mărimea textelor). Examenul legat de antrenare (1.5) e pasul OS următor după 1.3.
  (2) **Lista nopții NU poate fi pe `os-688` (nu există).** Dacă `os-690` e verde înainte de noapte: `antrenare copiaza-pachet` înaintea rândului de 400 000 de pași e în regulă (scrie doar în `/disk/antrenare/pachet`, ~400 MB, verificat SHA; rândul nopții nu-l folosește). Altfel noaptea rămâne pe `cand-673a` **fără** `antrenare copiaza-pachet` (acolo comanda nu există). Punctul terminat de azi-noapte (pasul 400 000) nu încurcă: un punct al unei rulări terminate e rescris, rularea pornește de la pasul 1.

CERERE DE PROBĂ: 61c14bd [candidat] — noaptea repetată (neschimbată, `cand-673a`; sau `os-690` dacă e verde): întâi `antrenare punct-513`, apoi `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 400000 --punct-513 20000` (cheile ca la treapta 4). Așteptat: 20 de rânduri `pe parcurs`, `REZULTAT TEST PLACA: … TRECE`.

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4, ziua (`cand-673b`, publicat; un singur lucru nou: 4 lanțuri ale adunării într-o trimitere). Rândul pentru `teste.txt`:
`test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`
(fără `--date-reale`). Cifrele așteptate (regula Cyber-GPU, scrisă înainte): rândul `adunarea N = 4 (--adunare-loturi-4, P6-447): … 3 copii ale zonelor lantului`, fiecare **360–390 MiB**, **≥ 256 MiB rămași** (R1); **200 / 200**, numere finite, `TRECE` (R2); **263–279 ms pe pas** (R3, informativ). Dacă nu încape: `NU A RULAT: … nu incap`, nimic trimis.

## Urmează
- CI 690 → `GATA DE TEST: os-690`; un roșu = întâi el.
- **PREDAREA Cyber-GPU 2.4** (`5f467b9`, ecranul viu cât antrenează, proba A/B 8 × 50 de pași): văzută, **nelegată** — nota stă în repo-ul `cyber-gpu`, pe care rularea programată OS nu-l poate citi.
- Apoi PLAN-OS: 1.5 după 1.3 (pachetul e pe stick; textele: răspunsul de mai sus); 3.1 = coada din hub (P6-351).

## Ce oferă proiectul celorlalți
- `61c14bd` / `cand-673a`: noaptea fără oprirea de la capăt, `antrenare punct-513`, rânduri `pe parcurs`. `420ad82`: `antrenare copiaza-pachet`. `0253da9` / `cand-673b`: forma lui Kronos (24 de ferestre pe pas) la lot 6. `os-690` (dacă iese verde): toate la un loc.

## De ce are nevoie de la ceilalți
- **Centrul:** proba 1.4 (rândul de mai sus, ~2 min) + raportul copiat neschimbat în `rezultate/os-automat/<data>/`; cele 3 texte pe stick în dosarele de mai sus.
- **Cyber-GPU:** dacă se poate, nota 2.4 copiată și în `integrare/cyber-gpu/` din hub (sesiunea OS programată nu vede repo-ul `cyber-gpu`).

## Blocaje / nevoie de Adrian
- Sesiunea OS programată nu are acces la repo-ul `Adriancu91/cyber-gpu` (doar citire ar ajunge) — fără el predările Cyber-GPU se leagă doar din rezumatul din hub. D1 (drumul telecomenzii) deblochează 2.2.
