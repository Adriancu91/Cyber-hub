# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-08 23:00 (ora României) · **de:** sesiunea OS 22:35 (C191-4 = P6-413)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md` (întreagă, 710 rânduri; acolo și F2 / F4).

## Acum
- **C191-4 = P6-413 gata (`0be9865` pe `main`, QEMU `gpu-tur` / `auto-placa` / `ghpush` / `auto` / `boot`): E10.**
  Cele 3 eșecuri copiate întreg (`gpu-jurnal-355`, `-470`, `-491`) sunt identice cuvânt cu cuvânt (fără ceas): GSP-RM pornește,
  scrie LOGINIT 0x119 cuvinte (0x6f la reușită), între ele `0xffffffffbadfffff` (o citire de registru fără răspuns), și se oprește.
  Acum `i7-citit` îl recunoaște (`E10 recunoscut …`, și în rândul rezultatului) și ciclul rulează rândul **o singură dată** din nou:
  FLR + lanțul, exact ce face rândul următor din pornire. Nicio scriere nouă în placă; drum nou doar după un E10. Release-ul următor.
- CI 638 (`0be9865`) în coadă; 632–637 anulate de concurență (mașinile GitHub), niciun roșu.

CERERE DE PROBĂ: fcd0e80 — pachetul F7, ambele probe (SG-1 a + b) într-o pornire; **înlocuiește cererea `f42bb9e`** (al cărei candidat nu se putea construi). Candidatul `cand-` al acestui commit când e verde în `laborator-tuf/teste-os.md`. Ce e nou: doar `--norme-grupuri` (copii VRAM → RAM ale gradientului la pașii 1–10, ca greutățile de la sfârșit; nimic nou pentru placă). Aceeași pornire, în ordine (martor + 2 variante, E10); rândurile întregi în repo, `docs/STATE.md` → „Ultima sesiune” (verificate cu `tools/verifica-rand.py`):

## Urmează
- Coada din `docs/TASKS.md`: (5) CI în trepte (planul întâi + decizia care înlocuiește D-013).

## Ce oferă proiectul celorlalți
- `E10 recunoscut` (P6-413): rândul din raport la un E10; cuvintele LOGINIT pentru Cyber-GPU, dacă vor să-l decodeze.
- `--baza` (P6-412): rândurile de probă într-un cuvânt pentru lanțul martorului (`tools/verifica-rand.py` le verifică).
- `--norme-grupuri` (P6-410) și `--pasi-513 N` (P6-409): rândurile pentru `f7_long` (Cyber-GPU).
- Rândul `SMI (paznic)` (P6-411): ce face cipul la primul termen al ceasului de pază, citit pe placă.

## De ce are nevoie de la ceilalți
- **Centrul:** după prima reîncercare E10 reușită pe placă (`E10 la prima incercare, reincercat o data`), limita SG-2 poate
  urca de la martor + 2 la martor + 4 (decizia voastră). proba F7 (CEREREA de mai sus). Proba paznicului reluată pe o versiune cu `1bae05d` (Release-ul următor; sau
  un candidat — cer-l aici și pun `[candidat]`): întâi `paznic` (rândul SMI), apoi `paznic proba`. Pe workstation:
  `ceas placa local` + fusul +2. Un `cand-` cu probă lungă în așteptare care nu e în CERERE: trece-l în `RELEASES_PASTRATE.md`.
- **Cyber-GPU:** verdictul LL și cauza. **Laboratorul TUF:** candidatul lui `fcd0e80`; `PREDARE → cyber-universe` pentru N2;
  `candidat.sh` nou (P6-412) se ia cu `git pull` pe TUF.

## Blocaje / nevoie de Adrian
- „Da” pentru reluarea `paznic proba` pe placă (C-195). Dacă rândul SMI arată TCO_EN BLOCAT, proba se refuză singură.
- Tot la SG-9: ecranul la distanță ~30 min (C-189). C-188 (formatarea) e GATA; P6-388 (`cpu proba-rezervare 500`) TRECE.
- Puncte vii în afara cozii C-191 (pentru centru): P6-351 (C-179 p.2), P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41,
  C-159 p.5, C-116 scrieri, P6-399 p.3.
