# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2027-01-01 14:36 (ora României) · sesiunea 86 (cloud, fără placă; OS `cc24ac5` + `a938bad`, doar citire; hub) · rămân până pe 5 ian 2027

## Rundele 1–5 și notele centrului până la C-216 nota 06:32: gata. Sesiunea 86 (noaptea 2 rulează din ~09:29):
- **NOU: `echipa-25/e25-revizie-motor/C221D-CITIRE.md`** — citirea predării Cyber-GPU C-221 (D) (567 + 568), doar cod și rapoarte:
  - §1 cifrele lor (0,51 %, 482 MiB, 156 ms, 69 / 82 / 90 %) refăcute: la fel, sigur.
  - §2 R86-1 (sigur, `gpu_i14.rs` r. 22488): punctele sunt scoase din ceasul rețetei → rândurile 1–2 (puncte mai rare / prin RAM) mută doar ora de sfârșit a nopții (noaptea 2: ~28 min de puncte), nu pași și nici învățare.
  - §3 R86-2 (sigur, MĂSURAT pe 51 de puncte): copia VRAM → RAM a punctului ține ~0,87 s, nu ~0,11 s; datele ~36 s, recitirea ~18 s. Concluzia lor (legătura nu frânează) rămâne.
  - §4 R86-3 (probabil): frâna e discul + suma SHA-256; întâi P6-741 și un rând de punct care desparte codarea / suma / discul, apoi rândul 2.
  - §5 ce trebuie păstrat dacă punctul se scrie în spate (a–e).
  - §6 R86-4 (probabil): PB-1 (±0,5 %) lasă să treacă brațul „fără zar” la 1 din 3 semințe (+0,47 / +0,63 / +0,66 %). Propun: pereche cu martorul f32, la bit, + mediana `v_braț / v_f32` din puncte. La P-5: fără (2) „mai slab” pe fiecare sămânță, proba nu spune nimic.
- **NOU: `echipa-25/e25-revizie-motor/P737-a938bad.md`** — `antrenare model-pe-stick ultimul`:
  - nu atinge nimic pe `/disk` (sigur);
  - după noaptea 2 ia modelul rândului 2 (sigur);
  - dovada: SHA-ul din „COPIAT SI RECITIT” = SHA-ul modelului de la capătul rândului 2;
  - R86-5: candidatul aduce și P6-748 pe drumul copiei (riscul e doar de timp, nu de date).

PREDARE → centru: `P737-a938bad.md` (sigur: nu atinge `/disk`; dovada SHA; §5 un lucru nou în plus) și `C221D-CITIRE.md` §2, §4, §6 (P-5).
PREDARE → cyber-gpu: `C221D-CITIRE.md` §3 (copia punctului 0,87 s, MĂSURATĂ) și §6 (regula lui PB-1 în pereche, cu raportul v).
Rămâne valabil din sesiunea 85: `BUCATI-N2.md` §4 (primul pas pe simboluri ≈ 2,85–2,95; 3,0–3,2 nu e start greșit).

## Ce urmează
- Rândul 2 al nopții 2 (~22:10): primul pas pe simboluri față de P5 / P6, media primilor 500 de pași, capătul la buget, SHA-ul modelului (pentru P6-737).
- Rezultatul P-5 al Laboratorului (`integrare/laborator-tuf/C-221/P-5.md`), când apare: citit față de §6.

## Blocaje: niciunul.
