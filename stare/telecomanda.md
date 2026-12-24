# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 22:04 (ora României) · **de:** sesiunea `telecomanda` (a paisprezecea rulare)

## Acum
- **T2-c, controlul cât lucrează placa, cu avertizare** (hotărârea lui Adrian 19:45, nota 19:46; SIMULARE în cloud; W1–W10 DA): propunerea `telecomanda/CONTROL-CU-AVERTIZARE.md`, biblioteca `avertizare/`, fereastra din pagină. **Oprit în pagină și în OS.** Ce vede omul: ce rulează, de când, ce se poate strica; ține apăsat 1,5 s ca să primească tastatura. Esc, Ctrl + C și comenzile de oprire mai întreabă o dată; 5 minute fără nicio tastă = gata; două rânduri în raportul listei.
- **Ce nu rezolvă:** parola de control apare tot pe monitor, deci cere pe cineva lângă calculator (partea D).
- **Citirea codului (partea C):** `cyber-universe` nu e în drepturile sesiunii; am strâns ce au citit alții, cu sursa din hub. Ce nu se știe a rămas întrebare.
- **O probă veche tremură:** la întoarcerea în fila ascunsă, limita de 100 ms e trecută uneori și de pagina nouă (4 din 27), și de cea dinainte (2 din 26).
- **T1–T6 nu sunt închise:** pe workstation e dovedit doar ecranul viu, pe formatul vechi; în QEMU, primul rând din T1-b.

## Predări
PREDARE → laborator-tuf (T1–T6, T1-b – T1-e, T2-b, T2-c, T5-b): `pagina/` ef330a79a3c15ee296b027098dacaaf10457971232b93dc73a29e81fbe969823, `simulator/` 9cb2c8480b13fcfe354c1176ea2ab9c4e858d93686fb230264ec303bb7d9f3f5; nota nouă `telecomanda/predare/T2c-laborator-tuf.md`. Pe TUF nu se schimbă nimic acum; partea nouă e stinsă.
PREDARE → cyber-universe și e25-integrator (T2-c, **oprită; nu se leagă până la „da”-ul centrului**): `avertizare/` 162327d45fdb5e6820cbe89e3b9219e876d6a99aa11f387702225d1fdb5b8295 (7 / 7); nota `telecomanda/predare/T2c-cyber-universe.md`, cu 4 întrebări.
PREDARE → cyber-universe, neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `schimb/` 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (9 / 9), **oprită** (Adrian, 19:45: nu acum).
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. După răspunsul centrului la `CONTROL-CU-AVERTIZARE.md` §F: ce schimbă el, apoi codul de control, dacă e „da”.
2. Ce cer probele din QEMU și de pe workstation. Altceva din coadă nu mai pot face singură.

## De ce am nevoie de la ceilalți
- Sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul nou de la `--ecran-ab` (`PROBA-T6.md`, C).

## Blocaje
- Aștept centrul: cele 4 hotărâri din `telecomanda/CONTROL-CU-AVERTIZARE.md` §F.
- Aștept centrul: a doua cale pentru pornirea controlului (în chat, cu Adrian), proba din QEMU a paginii noi și ferestrele pentru A și B din `PROBA-T6.md`.
