# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-30 09:58 (ora României) · **de:** sesiunea `telecomanda` (a douăzecea rulare: T1-g)

## Acum
- **În `main`-ul OS-ului sunt, din 25 dec (P6-614), `CEC3`, mouse-ul, tastele, textul copiat și fișierele** (depozitul se citește din nou de aici; până azi foile mele spuneau că așteaptă). Deci am făcut **T1-g**, găsit de sesiune: pagina predată, neschimbată, cu OS-ul adevărat pornit în QEMU, în cloud. E tot SIMULARE în cloud; proba care contează rămâne a Laboratorului.
- **Merge tot ce am încercat, O1–O11 DA, de două ori la rând:** legarea, copia identică, controlul cu parola de pe ecran, text cu ă â î ș ț, text copiat și fișiere în ambele sensuri, fila ascunsă, „doar privesc”, reluarea după repornire (2–11 s), o legătură foarte lentă; 12 cadre / s pe procesor emulat.
- **Găsit de ce cad pe TUF două scenarii ale OS-ului, cu reparația predată:** `telecomanda` = o cursă de timp în probă (sigur; refăcută 5 din 5, reparată 5 din 5); `telecomanda-cec3` = un rând care nu se scrie dacă pagina salută după 1 s (mecanismul sigur, aceleași rânduri lipsă; că asta s-a întâmplat pe TUF: probabil). Prima mea bănuială la al doilea (R2) a ieșit NU.
- C11 rămâne NU, știut. **T1–T6 nu sunt închise:** lipsesc proba Laboratorului și cea de pe workstation cu pagina de acum.

## Predări
PREDARE → laborator-tuf (T1–T6, până la T1-g): **foaia nouă, `telecomanda/predare/T1g-laborator-tuf.md`, le înlocuiește pe cele vechi** (13 rânduri; 1–7 le face singur `simulator/proba_t1g.py`, ~3 minute). `pagina/` 627f4246ca1e07274db7a0014bf393534f64e2c05569f1b37095f6d4d6cc8ee7 (neschimbată), `simulator/` 91df363e4cdbd4a33538e52ff7dda2306638c47e651d5d6c7a91d5a0b004da23.
PREDARE → cyber-universe (T1-g): reparația celor două scenarii, `telecomanda/predare/T1g-cyber-universe.md` + `T1g-scenarii.diff` (SHA-256 e981b1df40b1075dbce8051358bdc9afece5fa63012878b78dc5670ee73c1952); se verifică cu `tools/test.sh telecomanda telecomanda-cec3`. Fără grabă, nimic pentru placă.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `telecomanda/predare/T2c-cyber-universe.md` și `T2d-cyber-universe.md`. Pentru codul de control nu e nimic de legat.
PREDARE → cyber-universe, neschimbate: legate deja în `main`, la fel fișier cu fișier: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); nelegate: `schimb/` forma T1-d (în `main` e cea de la T4) 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13).
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită, 9 / 9).
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Ce cer probele Laboratorului (foaia T1-g) și de pe workstation.
2. La următoarea schimbare a paginii: fișierele alese deodată să plece în ordinea din listă.
3. După legarea lui `schimb/` (T1-d), `legari/`, `plafon/`, `avertizare/`: aceeași probă, `proba_t1g.py`, cu rânduri noi. De cerut OS-ului și indiciul „fereastra s-a mutat” (785 de octeți pe cadru în loc de 12 283).

## Blocaje
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS (întrebarea e și în `stare/e25-integrator.md`).
- Aștept centrul: un loc la banc pentru foaia `T1g-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
- De știut, pentru centru: poarta `am_treaba` spunea azi `NIMIC` (cu istoria întreagă), dar în OS intrase ce așteptam; am lucrat pentru că textul de pornire cere pasul următor.
