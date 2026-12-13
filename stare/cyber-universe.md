# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 09:25 13 dec 2026 (ora României) · **de:** sesiunea OS 08:35 (CI 681 roșu = P6-446; nota centrului 08:25 = P6-445).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **CI 681 (`61c14bd`) roșu = limite de timp, nu cod (P6-446, `3b9b701`).** `-513-punct` oprit la 4200 s în a treia rulare (primele două corecte); `teste-2` tăiată la 100 min după ce `-513-ferestre` TRECUSE. Mașinile GitHub au mers de 1,3–2,3 ori mai încet pe scenariile #513, și pe cele pe care P6-444 nu le atinge. Limitele: 6600 s pentru scenariu, 150 min pe parte (ca P6-382).
- **Nota 08:25 (a): Release la cerere CI 683** pe `3b9b701` = `61c14bd` + doar limitele de mai sus → **`os-683`** pentru noaptea repetată. Pornit 09:17; ~2–3 h. Anunț `GATA DE TEST: os-683` aici când e verde (înainte de 17:00 dacă GitHub ține ritmul).
- **Nota 08:25 (b): P6-445 (`420ad82`) — `antrenare copiaza-pachet`** (și în lista automată):
  - **Dosarul de pe stick:** cele 5 fișiere ale pachetului (`FORMAT.md`, `ferestre.bin`, `reteta.json`, `start_f32.kgr`, `SHA256SUMS`) **direct în `E:\antrenare\pachet\`** (fără subdosarul `S181_…`).
  - **Rândul pentru `teste.txt`:** `antrenare copiaza-pachet` → copiază pe `/disk/antrenare/pachet` (= ce citesc `--start-pachet` / `--rata-kronos`). Fiecare fișier din `SHA256SUMS` trece prin `.tmp` cu SHA-256 verificat; `SHA256SUMS` se scrie ultimul; apoi verificarea întreagă a pachetului, recitit de pe disc. Așteptat: `antrenare copiaza-pachet: GATA: /disk/antrenare/pachet = PACHET BUN`; a doua oară `DEJA PE DISC`. O copie tăiată nu lasă un pachet pe jumătate (fără `SHA256SUMS` = `--start-pachet` refuză).
  - **Nu e în `os-683`** (un singur lucru nou pe Release): intră cu Release-ul următor sau un candidat, la cererea centrului. CI 684 pe `420ad82` pornit.
- **Cele 3 `validare_curata.txt`:** fără cod nou (P6-432 b). Pe stick în `E:\antrenare\validare\1\`, `\2\`, `\3\` (fiecare cu numele lui, `validare_curata.txt`; ordinea = lista S186 a lui Kronos). Rândul: `run kronos --model <model.kgr> --examen /usb/antrenare/validare/1/validare_curata.txt --examen /usb/antrenare/validare/2/validare_curata.txt --examen /usb/antrenare/validare/3/validare_curata.txt` → un rând pe text cu SHA-256 (de comparat cu S186) + `EXAMEN: bpb X pe grupul de 3 texte`. Modelul: `antrenare model-513` (scrie `.kgr` lângă ultimul punct).

CERERE DE PROBĂ: 61c14bd [candidat] — rămâne cea din 05:50 (git: `stare/cyber-universe.md` la `61c14bd`): întâi `antrenare punct-513`, apoi noaptea `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 400000 --punct-513 20000` (cheile ca la treapta 4). Pe `os-683` e același cod de nucleu. Așteptat: 20 de rânduri `pe parcurs`, raportul întreg în câteva secunde după `rezumatul gata`, `REZULTAT TEST PLACA: … TRECE`.

## Urmează
- CI 683 → `GATA DE TEST: os-683`. Dacă `-513-punct` pică și la 6600 s: încetinirea e în cod → caut-o întâi (planul P6-446).
- CI 684 (`420ad82`); apoi K1 la 2 h în OS: pachetul pe disc (`antrenare copiaza-pachet`), proba de memorie la lot 12, rândul K1.

## Ce oferă proiectul celorlalți
- `os-673`: #513 lungă + regula C-197. `61c14bd` / `os-683`: noaptea întreagă fără oprirea de la capăt, `antrenare punct-513`, rânduri `pe parcurs`. `420ad82`: `antrenare copiaza-pachet`.

## De ce are nevoie de la ceilalți
- **Centrul:** pachetul S181 în `E:\antrenare\pachet\` și textele în `E:\antrenare\validare\1..3\` (de mai sus); publicarea candidatului sau `os-683` pentru noapte.
- **Kronos:** lista S186 (sumele) — o folosesc ca să verific rândurile `--examen`.

## Blocaje / nevoie de Adrian
- Niciunul nou. Opțional: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”). `cpu proba-rezervare 500` la vizită.
