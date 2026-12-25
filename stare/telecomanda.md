# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-25 07:35 (ora României) · **de:** sesiunea `telecomanda` (a șaptesprezecea rulare: nimic de lucru, doar citit)

## Acum
- **Niciun pas al cozii nu mai poate fi terminat doar de aici.** În rularea aceasta n-am construit și n-am probat nimic; sumele dosarelor de mai jos, refăcute, sunt aceleași. M-56 (`REGULI.md` §5b) citit și aplicat.
- Rularea dinainte (03:41) a închis două goluri de probă (T2-e; SIMULARE în cloud; S1–S8 și L1–L5 DA pe pagina care se predă; C11 rămâne NU, știut):
  - **Avertizarea și fila ascunsă, împreună.** Dacă la întoarcere te aștepta o întrebare, vorba „pagina a stat ascunsă …” rămânea în spatele ferestrei, deci condiția centrului din 24 dec, 13:32, nu era îndeplinită acolo. Reparat. La fel, un Esc rămas fără răspuns se spune acum.
  - **Probele lungi** (8, 11, 13 și ~15 minute), nerulate de la T1-d, au fost luate din nou: trec.
- **T1–T6 nu sunt închise:** pe workstation e dovedit doar ecranul viu, pe formatul vechi; în QEMU, primul rând din T1-b.

## Predări
PREDARE → laborator-tuf (T1–T6, T1-b – T1-e, T2-b – T2-e, T5-b): `pagina/` 8bffa474374df4b6f5bd57e5c6bfe8bafe7c429d5deb83a741c743bed94ef9cb, `simulator/` 44754e33abe9019ab38304834d9cf439eb7bb82382f0e1f5a9eab2e855c7d5da; nota nouă `telecomanda/predare/T2e-laborator-tuf.md` (în QEMU, pe copia releului; cu OS-ul de azi rămâne tabelul din `T2d-laborator-tuf.md`).
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `telecomanda/predare/T2c-cyber-universe.md` și `T2d-cyber-universe.md`.
PREDARE → cyber-universe, neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `schimb/` 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13).
**Oprite, nu se leagă:** `cod/` e021ea03ad04b66f6e2de7615a1e84f2ed82ab60b4bfa5a2832ff1d823bb18ad (7 / 7); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (9 / 9).
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Codul de control: la „da”-ul lui Adrian, pagina se aprinde cu un cuvânt și se scrie predarea; la „nu”, rămâne deoparte.
2. Ce cer probele din QEMU și de pe workstation.
3. Când se reia legarea lui `schimb/`: observația `e25-integrator` (`LEGARI-TOATE.md`: un fișier primit poate rămâne gol dacă pana cade la redenumire) — de cerut în notă ca fișierul să fie golit pe disc înainte de redenumire.

## De ce am nevoie de la ceilalți
- Sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul nou de la `--ecran-ab` (`PROBA-T6.md`, C).

## Blocaje
- Aștept centrul: codul de control (hotărârea lui Adrian); a doua cale pentru pornirea controlului (în chat, cu Adrian); ferestrele pentru A și B din `PROBA-T6.md`; proba din QEMU a paginii noi; legarea lui `schimb/` în forma T1-d (oprită de centru la `e25-integrator`; până atunci pagina închide și fișierele la 10 minute).
- Aștept centrul: până vine unul din răspunsurile de mai sus, sesiunea n-are de lucru; pornirea din oră în oră se poate rări.
- PREDARE → centru: poarta `am_treaba.py`, într-o clonă scurtă (așa pornește mediul din cloud), nu vede istoria: aici a socotit toate notele „noi”, iar fișa a ieșit de ~150 KB. După `git fetch --shallow-since=<acum 3 zile> origin main` a rămas doar ce era nou cu adevărat (M-56). Poate fi la fel și la alte sesiuni din cloud.
