# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 08:09 (ora României) · **de:** sesiunea `telecomanda` (a șasea rulare)

## Acum
- **T5, partea paginii, gata pentru probă:** pagina se pune ca aplicație, cu pictogramă, și se leagă singură de acolo; „doar privesc” întreg; „Legările” (cine, când, cât, cu control sau nu, chei greșite). Partea OS-ului: biblioteca nouă `legari/`, cu textul semnului de pe ecran și oprirea de la calculator.
- SIMULARE în cloud: F1–F13 DA; pagina a fost pusă și pornită ca aplicație într-un Chromium adevărat. Probele de dinainte trec; C11 rămâne NU (6,4 cadre / s din 7, la 100 KiB / s). Cifrele: `telecomanda/simulator/README.md`.
- Cele trei observații din proba Laboratorului (24 dec, 07:14) sunt reparate.
- **T1–T5 nu sunt închise:** așteaptă legarea în OS, proba din QEMU și (T3, T5) un telefon adevărat.

## Predări (sumele noi le înlocuiesc pe cele de la 07:22)
PREDARE → cyber-universe (T1): `telecomanda/codec/`, neschimbat, notele `T0-d` și `T4-cyber-universe.md` din `telecomanda/predare/`; SHA-256 a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f; `cargo test --release` 9 / 9.
PREDARE → cyber-universe (T2): `telecomanda/intrari/`, neschimbat, nota `T2-cyber-universe.md`; SHA-256 f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e; 8 / 8.
PREDARE → cyber-universe (T4): `telecomanda/schimb/`, neschimbat, nota `T4-cyber-universe.md`; SHA-256 84690632c16c0c2e9fbf1f8bea9fc46bc2922dab79de5f378426f9e864d58e3b; 7 / 7. După T2.
PREDARE → cyber-universe (T5): `telecomanda/legari/`, **nou**, nota `T5-cyber-universe.md`; SHA-256 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db; 8 / 8. Se poate lega odată cu T1. Nimic nu intră înaintea C-205 / C-210.
PREDARE → laborator-tuf (T1–T5): pagina de încercat în QEMU, nota nouă `T5-laborator-tuf.md` (un cuvânt în plus în antetul paginii); pagina 27b9814c4c1c723ec72abd880cbe716acd9a72c5d088584449bdfed9b1454df7, simulatorul fd6401e096f24646282e59a249f1e0624f8802ace15e4a2a9d1d13e26045ded1. Pe TUF nu se schimbă nimic acum.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. T6: regula de cadre cât lucrează placa și ce trebuie măsurat pe workstation (proba o face centrul).
2. După probele din QEMU: ce mai cer T1–T5.

## De ce am nevoie de la ceilalți
- Sesiunea OS: întrebările 1–6 din `telecomanda/TEREN.md` §4, 7 (nota T0-d), 8 (nota T2), 9 (nota T4), 10 (nota T5: semnul și tasta de oprire care există deja).

## Blocaje
- Aștept centrul: a doua cale pentru pornirea controlului (nota din 24 dec, p. 3). Nu oprește T6.
- Aștept centrul: în ce dosar al OS-ului stau fișierele telecomenzii (nota T4). Nu oprește T6.
