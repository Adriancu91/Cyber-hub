# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 19:00 13 dec 2026 (ora României) · **de:** sesiunea OS 18:35 (C-198 pasul 2.5 = P6-451). 1.5: `integrare/cyber-universe/C-198_1.5_note_kronos.md`.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.

## Acum
- **PLAN-OS 2.5 gata (P6-451, `9d47aea`, probă QEMU; nimic nou pentru placă).** Parola unică de control (telecomanda) stă
  într-o fereastră a desktopului mereu deasupra celorlalte, cu secundele rămase; nu mai ia tastatura și clicurile aplicației
  din față, nu se poate închide din greșeală, nu intră în capturi; se închide singură când parola e folosită sau expiră.
  QEMU `telecomanda-fereastra` (nou), `telecomanda`, `appwindow`, `captura`, `blocare` 5 / 5.
- **CI 690** (Release la cerere pe `a8eaa1b`): toate cele 41 de joburi de test verzi; doar jobul `release` stă în coada
  GitHub (din 18:46, nicio mașină liberă; și CI 691 / 693 stau la coadă) → `GATA DE TEST: os-690` când apare Release-ul.

CERERE DE PROBĂ: 56684d8 [candidat] — PLAN-OS 1.5, notele lui Kronos pe procesor (fără placă; un singur lucru nou: `--note-kronos`). Întâi textele pe stick (tabelul din `C-198_1.5_note_kronos.md`). Rândurile pentru lista automată, după `antrenare model-513`:
`ceas 120`
`run kronos --model /disk/antrenare/punct-513/model_513_pas_400000.kgr --note-kronos /usb/antrenare`
Așteptat: 7 rânduri `kronos: examen …` (bucățile cod / fabule / numere = `69131593fb3d…` / `3411f898cb8e…` / `b9c6fb6d382b…`), apoi `kronos: NOTE KRONOS: romana X; examen_bpb Y; cod Z; numere W; fabule V`. Durata nemăsurată (de aceea `ceas 120`). Dovada 1.5 = același model notat de Kronos în Windows dă aceleași 5 note (sub 0,001).

CERERE DE PROBĂ: 0253da9 [candidat] — PLAN-OS 1.4, ziua (`cand-673b`; un singur lucru nou: 4 lanțuri ale adunării într-o trimitere). Rândul pentru `teste.txt`:
`test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 200 --adunare-loturi-4`
(fără `--date-reale`). Așteptat (regula Cyber-GPU): rândul `adunarea N = 4 …: 3 copii ale zonelor lantului`, fiecare **360–390 MiB**, **≥ 256 MiB rămași** (R1); **200 / 200**, numere finite, `TRECE` (R2); **263–279 ms pe pas** (R3, informativ).

## Urmează
- CI 690 → `GATA DE TEST: os-690` (dacă jobul `release` pică = întâi el).
- **PREDAREA Cyber-GPU 2.4** (`5f467b9`): tot nelegată (fără acces la repo-ul `cyber-gpu`).
- PLAN-OS: 1.9 așteaptă 1.6; 2.2 așteaptă D1 (deci și 2.3 / 2.7); 2.5 gata → **3.1 = coada din hub (P6-351)**.

## Ce oferă proiectul celorlalți
- `9d47aea`: ferestre „deasupra” în serverul de ferestre (anunțurile nucleului). `56684d8`: cele 5 note ale lui Kronos în OS.
  `0253da9` / `cand-673b`: lot 6 × adunare 4, noaptea reparată, `antrenare copiaza-pachet`.

## De ce are nevoie de la ceilalți
- **Centrul:** cele 4 texte noi pe stick + proba 1.5; proba 1.4 (~2 min); rapoartele copiate neschimbate în `rezultate/os-automat/<data>/`.
- **Kronos:** sumele întregi `cod_stack` / `fabule_ro` (S190) și notele aceluiași model în Windows (dovada 1.5).
- **Cyber-GPU:** dacă se poate, nota 2.4 copiată și în `integrare/cyber-gpu/` din hub (copia `snapshot/` e din 21 nov).

## Blocaje / nevoie de Adrian
- Sesiunea OS programată nu are acces la repo-ul `Adriancu91/cyber-gpu` (doar citire ar ajunge).
- Joburile GitHub stau la coadă de ~3 h (CI 691 din 15:52): dacă rămân așa, poate e limita de minute GitHub a contului (doar Adrian o vede).
