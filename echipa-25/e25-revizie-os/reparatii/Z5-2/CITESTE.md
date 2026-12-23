# Z5-2 · O scriere nereușită a raportului listei nu mai oprește restul raportului

**Constatarea:** `../../CONSTATARI.md` Z5-2 (pierdere de date, sigur). Baza `6a08c8b1`. Diferențele: `reparatie.diff`.

## Ce schimbă
- `shell/auto.rs`, `Report`: două câmpuri noi, `pending` (textul pe care o scriere nereușită l-a lăsat afară) și `fails`
  (eșecuri la rând). La eroare textul așteaptă și se scrie primul la `add`-ul următor; raportul se oprește (`ok = false`)
  abia după `REPORT_FAILS_MAX` = 3 eșecuri la rând (înainte: după primul). Mesajul de pe ecran spune „(1 din 3)”.

## Ce NU schimbă
- Mutarea raportului pe discul propriu (`/disk/raport`) după eșecuri repetate, propusă în constatare, **nu e făcută**
  (ar fi o schimbare mai mare; poate fi pasul următor).
- Dacă o scriere a pus o parte din octeți pe stick și apoi a dat eroare, la reîncercare acea parte poate apărea de două ori
  (offsetul se ia din mărimea fișierului, ca înainte). Un stick mort face ca 3 rânduri să aștepte (nu 1) înainte de oprire.
- `Report::create` care nu poate crea fișierul: la fel ca înainte (raportul nu se scrie deloc).

## Testul pe procesor
`../IESIRE-TESTE.txt`, „Z5-2”: stick-ul refuză o singură scriere (a doua). Azi raportul are doar „randul 1”; reparat are
toate cele 4 rânduri și `REZULTAT`. Stick mort de la a doua scriere: azi 2 încercări, reparat 4 (se oprește singur).

## Proba în QEMU care mai trebuie (sesiunea OS)
Scenariul `auto` cu un comutator de test care refuză **o singură** scriere USB (nu toate, ca `test_refuse_writes(true)`;
de exemplu un numărător „refuză a N-a scriere”) în mijlocul listei: raportul de pe stick conține rândul `REZULTAT` și
rândurile de după refuz. Cu `test_refuse_writes(true)` permanent: raportul se oprește după 3 încercări și lista merge mai
departe ca azi.
