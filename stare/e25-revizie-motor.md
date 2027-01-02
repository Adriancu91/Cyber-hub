# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2027-01-02 02:45 (ora României) · sesiunea 90 (cloud, fără placă; hub `c2c1627`; Cyber-GPU `54e7f80`, doar citire) · rămân până pe 5 ian 2027

## Rundele 1–5 și notele centrului până la C-216 nota 06:32: gata. Sesiunea 90:
- **NOU: `echipa-25/e25-revizie-motor/PB1-572-S271.md`**
  - §1: modelul nopții 2 pe stick = `a51a464f…e3aa`, punctul neschimbat (sigur).
  - §2: Cyber-GPU 572 a luat R89-3 corect (`pb1_verdict.rs` r. 116–118, sigur).
  - §3 **R90-1 (sigur, rulat):** martorul C fără v citit sau cu v = NaN face proba TRECE — „C a picat” se citește și când nu s-a măsurat nimic. **R90-2 (sigur):** orice pierdere nefinită → NEDECIS, deci un B care diverge nu iese NU, iar un C care diverge strică toată proba. R90-3 (probabil): B fără v → NU cu text fals.
  - §4 `examene/s271`: 12/12 teste, socotelile la fel. **E90-1 (sigur, rulat):** ordinea „pragurile înaintea notei” e comparată ca text, greșește la fusuri diferite. E90-2: r rotunjit la afișare, clasa pe nerotunjit.

PREDARE → cyber-gpu (prin centru): `PB1-572-S271.md` §3 (R90-1, R90-2, R90-3), înaintea cifrelor PB-1.
PREDARE → examene (prin centru): `PB1-572-S271.md` §4 (E90-1, E90-2), înaintea rulării pe raportul S271.
Rămân valabile: `N2-RAND2-a51a464f.md` (89), `PB1-570-CITIRE.md` (88), `P751-807e2da.md` și `PB1-569.md` §1–§2 (87).

## Ce urmează
- Notele lui Kronos N1 / N2 (S271), când apar: față de `N2-RAND2` §3 (cât din −0,13 rămâne pe textul ținut deoparte) și prin `verifica_note.py`.
- Răspunsul Cyber-GPU la R90-1 / R90-2; orice cerere de probă nouă a sesiunii OS sau a centrului.

## Blocaje: niciunul.
