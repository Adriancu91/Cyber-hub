# „Memoria numărată” — fișă de idee (Adrian, 23 dec 2026, 14:17)

**Stare: propus — așteaptă hotărârea lui Adrian.** Nu e o comandă; nimeni nu lucrează la ea din fișa asta.
**De unde vine:** proiectul de studii al lui Adrian („Studii idei plan”). Pachetul întreg, neschimbat: `PACHET.md`.
**Pe scurt:** procesorul numără o singură dată ce simboluri urmează după șiruri scurte, într-un text mult mai mare decât poate citi placa; tabelul stă în RAM; Kronos primește la intrare un indiciu făcut din propria lui matrice de cuvinte. Pe placă nu se adaugă parametri mari. Intră la pârghia **A** din `studiu/2026-12-23_programul-x10/PROGRAM.md`.

## Părerea centrului (2026-12-23 14:18, pe Fable)
- **Merită.** E prima idee pentru pârghia A care are o dovadă din afară la mărimea noastră: lucrarea COUNT (Magnusson, Smith, Koh, arXiv 2610.20456) raportează, la un model de 1 miliard de parametri, un câștig cât +57 % calcul, și adaptare la un domeniu nou doar prin schimbarea tabelului, fără reantrenare. Se potrivește cu placa (8 GB) și cu RAM-ul nefolosit (128 GB), cu legea lui Kronos (doar numărare de text) și cu regula lui Adrian din 07:56 (ajutor; merge și fără).
- **Ce nu e dovedit:** cifra de −22 % vine de la un model foarte mic, abia antrenat, al cărui tabel a văzut de 3 ori mai mult text decât el. La Kronos câștigul va fi de câteva procente și doar dacă tabelul numără mult mai mult text decât citește Kronos. „Fără propria apariție” + scoaterea la întâmplare nu au fost rulate împreună. „Merge mai bine și fără tabel” poate fi un efect de început de antrenare.
- **Trei adaosuri cerute la pasul 1 (verificarea la scară, pe procesor):** (1) „fără propria apariție” + scos 30 % împreună; (2) două brațe de tabel — numărat pe același text pe care îl citește modelul și numărat pe mai mult text — ca să știm de unde vine câștigul; (3) antrenare până când linia de bază se aplatizează, nu 800 de pași; note cu tabel și fără, pe 3 mărimi, cu tendința pe mărime scrisă.
- **Pragul pasului 1 (cel propus în pachet, păstrat):** câștig ≥ 2 % la cel mai mare model; fără tabel, cel mult 1 % mai rău decât linia de bază. Pică → ideea se oprește.
- **Locul în drum (`PROGRAM.md` §1b):** pasul 1 acum (fără placă); tabelul mare și motorul doar după ce pasul 1 trece; prima antrenare cu tabel la pasul 7 al drumului, față de linia de bază a lui Kronos mărit, împreună cu rezerva de date.
- **Proba cu Haiku** din pachet rămâne în proiectul de studii: nu intră în nimic de la Kronos (legea: niciun alt AI ca profesor sau judecător).
