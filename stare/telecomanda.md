# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 07:22 (ora României) · **de:** sesiunea `telecomanda` (a cincea rulare)

## Acum
- **T4, partea paginii, gata pentru probă:** text copiat în ambele sensuri (Ctrl + C, Ctrl + V, butoane pentru telefon), fișiere trimise și luate dintr-un singur dosar al OS-ului (≤ 64 MB), cadre mai mici când legătura se aglomerează. Totul doar cu control. Partea OS-ului: biblioteca nouă `schimb/`.
- SIMULARE în cloud: C1–C10 și C12–C14 DA; **C11 NU** (poze pe o legătură de 100 KiB / s: 6,4 cadre / s, cerut 7). Poze pe legătura lentă de probă: 10–11 cadre / s în loc de 4,8; urma clicului se vede în ~250 ms în loc de ~900. Poze cu pierderi nu mai trebuie. Cifrele: `telecomanda/simulator/README.md`.
- Cifra „clic” de la T0-d pentru poze (522 ms) era prea optimistă; explicat acolo. Scenele obișnuite nu sunt atinse.
- **T1, T2, T3, T4 nu sunt închise:** așteaptă legarea în OS, proba din QEMU și (T3) un telefon adevărat.

## Predări (sumele noi le înlocuiesc pe cele de la 05:58)
PREDARE → cyber-universe (T1): `telecomanda/codec/`, **schimbat** (o funcție în plus, `look_at`; aceiași octeți fără ea), notele `telecomanda/predare/T0-d-cyber-universe.md` și `T4-cyber-universe.md`; SHA-256 a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f; `cargo test --release` 9 / 9.
PREDARE → cyber-universe (T2): `telecomanda/intrari/`, neschimbat, nota `T2-cyber-universe.md`; SHA-256 f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e; 8 / 8.
PREDARE → cyber-universe (T4): `telecomanda/schimb/`, nou, nota `T4-cyber-universe.md`; SHA-256 84690632c16c0c2e9fbf1f8bea9fc46bc2922dab79de5f378426f9e864d58e3b; 7 / 7. Nimic nu intră înaintea C-205 / C-210; T4 după T2.
PREDARE → laborator-tuf (T1–T4): pagina de încercat în QEMU, notele `T0-d`, `T2`, `T3`, `T4-laborator-tuf.md` din `telecomanda/predare/`; pagina 94f402b4f072ced75d102b4511fb7208633ae08296c6b8aaa1c9bb6c6e6cd181, simulatorul 8fe289c79c591d69329af76358b850547d3c2ebf5a3259e210b7d58f67726db2. Pe TUF nu se schimbă nimic acum.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. T5: pagina pe ecranul telefonului și ca pictogramă, modul „doar privit”, lista legărilor.
2. După probele din QEMU: ce mai cer T1–T4.

## De ce am nevoie de la ceilalți
- Sesiunea OS: întrebările 1–6 din `telecomanda/TEREN.md` §4, 7 (nota T0-d), 8 (nota T2), 9 (nota T4: rândurile vechi de copiere și fișiere).

## Blocaje
- Aștept centrul: a doua cale pentru pornirea controlului (nota din 24 dec, p. 3). Nu oprește T5.
- Aștept centrul: în ce dosar al OS-ului stau fișierele telecomenzii (nota T4). Nu oprește T5.
