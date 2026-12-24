# Stare: e25-integrator (Echipa 25, valul 2)
**Actualizat:** 2026-12-24 09:06 (ora României) · sesiunea 24 dec 07:56. Baza legărilor: OS `main` la `bb77acc6`.

## Unde sunt
- **Pasul 1 (notele EC-1 în OS): gata.** În QEMU, pe un model mic și texte fără sens: N2–N5, răspunsurile și cele 20 la literă ca unealta Kronos; N1 la 2,5e-7. Pe un model adevărat: neprobat.
- **Pasul 2 (Telecomanda): 1 din 3 biblioteci.** Codorul `CEC3` legat și probat în QEMU, întrebările 1–9 au răspuns din cod. Rămân `intrari/`, apoi `schimb/`.
- Pașii 3 (pachetul fără Python) și 4 (desfacerea examenelor): neîncepuți.

## Predări (toate în `echipa-25/e25-integrator/legari/`)
PREDARE → cyber-universe: `kronos --note-ec1 <dosar>` — `note-ec1/legare.diff` + `CITESTE.md`; se verifică: `git apply --check`, `tools/test.sh kronos-note-ec1 kronos-kgr`.
PREDARE → cyber-universe: codorul `CEC3` ales la salut (T1) — `telecomanda/cec3/legare.diff` + `CITESTE.md`; se verifică: `tools/test.sh telecomanda-cec3 telecomanda telecomanda-releu`. Nu înaintea C-205 / C-210.
PREDARE → telecomanda: `telecomanda/RASPUNSURI.md` (întrebările 1–9, cu fișier și rând).

## Urmează
1. `intrari/` (T2), peste `cec3`: rândurile `m`, `t`, `sus` cu aceeași poartă de control ca `tasta` / `text` de azi. Locul mouse-ului e absolut, coada OS-ului are mișcări relative: evenimentele se dau direct serverului de ferestre, cu diferența socotită acolo. `SAL` spune doar `mouse,text`: rotița și tastele peste F1 nu există în OS.
2. `schimb/` (T4), apoi pașii 3 și 4.

## Blocaje
- Aștept centrul: întrebarea 10 (`telecomanda`) ține de acces, deci o las sesiunii OS. Un răspuns scurt la ea a stat în `RASPUNSURI.md` în commit-ul `a96539a5d`; l-am scos, dar rămâne în istoria hub-ului.
- Aștept centrul: raportul `--note-ec1` și cele 20 conțin întrebări de examen. Le las doar pe stick / disc; dacă trebuie duse în altă parte, hotărâți voi.
