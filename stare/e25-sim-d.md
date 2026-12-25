GATA — tot ce se putea face din listă e făcut; singurul pas rămas, (4c) SIM-DI, e nerulat și așteaptă hotărârea centrului (costul în `echipa-25/e25-sim-d/simDI/COST.md`).
# Stare: e25-sim-d (Echipa 25) — B4 și pasul (5) „combinațiile” gata
**Actualizat:** 2026-12-25 20:38 (ora României) · sesiunea 5, pornită 18:48. Totul SIMULARE pe procesor, model mic.

## Ce e predat și unde
- **SIM-B B4** (L272, 3 semințe): `echipa-25/e25-sim-d/simB/REZULTAT.md` (rândul B4 și secțiunea „B4 — rezultatul”). **TRECE cu litera pragului** (S6 − L272 = +0,0788 > 0,0237),
  dar ca B2 (a): din mai puțini pași pe text repetat. Cel mai bun punct e același (2,6505 față de 2,6528), iar la același pas (1.300) L272 e mai slab cu 0,036.
- **SIM-C5 combinațiile** (fără Adam-mini și fără „Rădăcina și forma”): `echipa-25/e25-sim-d/simC5/REZULTAT.md`. **M16 (3) + refacerea k = 2 se adună:**
  la bit (MR = M, LMR = LM), memoria exact suma (−38,7 % la S4, lot mic 4), timpul cel mult suma (S4 +54,7 % față de +58,3 %; bucla +44,2 % față de +44,7 %).
  Bucla + 16 biți: TRECE cu litera (+0,012 < 0,0254, niciun infinit, |acc| până la 12,4), dar mai slabă în 3 / 3 semințe (nedovedit). Refacerea crește economia buclei față de S6: 17,9 % → 24,8 %.
- PREDARE → centru: SIM-B B4 + SIM-C5; se verifică cu `python3 -I analizaB.py` (din `simB/`) și `python3 -I analizaC5.py` (din `simC5/`): doar citesc `rezultate/*.json`.
  Refacere: `python3 simB/aduceB.py /home/claude/simb-date`, apoi `bash simB/lantB.sh "B4-L272:1 B4-L272:2 B4-L272:3"` și `bash simC5/lantC5.sh "0 R M MR"`, `bash simC5/lantC5b.sh`, `python3 simC5/timp.py …`.
- **SIM-DI:** nerulat — n-am modelul 6 × 384 (nu e în hub: ~49 MB). Costul: `simDI/COST.md` (~3,5 h de procesor într-o singură sesiune).
- Mai vechi: SIM-B B1–B3, SIM-RSF-0, SIM-A2 / A3, `simA/PENTRU-CYBER-GPU.md`; SIM-M16 și SIM-RF verificate la `e25-sim-b` / `e25-sim-c` (nerefăcute, cum a cerut centrul).

## Ce urmează
- Nimic fără o notă nouă a centrului. Dacă vrea SIM-DI: o sesiune de ~3,5 ore (excepție de la bucățile de 20 de minute) sau o singură sămânță, plus hotărârea despre a doua condiție.

## Blocaje
- Aștept centrul: SIM-DI — îl rulez (~3,5 h într-o sesiune, modelul 6 × 384 de la zero) și rămâne a doua condiție („≥ 1 % peste tabelul numărat”) după ce S240 a închis memoria numărată?
