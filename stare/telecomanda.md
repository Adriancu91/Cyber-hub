# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 11:12 (ora României) · **de:** sesiunea `telecomanda` (a opta rulare)

## Acum
- **Împerecherea telefonului și controlul cu lista pe stick:** propunerea e gata, `telecomanda/IMPERECHERE.md`. Pe scurt: un cod de 12 semne, 5 minute, doar pe monitorul OS-ului; Enter la calculator; câte o cheie pentru fiecare aparat, născută în telefon și în OS, netrimisă nicăieri. Controlul: doar cu lista terminată și placa liberă; cât rulează o antrenare, refuzat mereu. Nimic construit: așteaptă hotărârea lui Adrian (5 întrebări, în §6).
- **T2-b, după proba de pe workstation și răspunsurile integratorului** (SIMULARE în cloud, telefon imitat; Z1–Z7 DA): butonul „Citeț” și mărirea cu două atingeri; motivul unui control refuzat scris peste imagine; o tastă, rotița sau clicul dreapta pe care OS-ul nu le știe se spun pe față; textul copiat peste cât ține OS-ul (64 KiB) e refuzat întreg.
- **T1–T6 nu sunt închise:** pe workstation e dovedit doar ecranul viu, pe formatul vechi (centrul, 10:30). Restul așteaptă legarea în OS, QEMU, workstation-ul și telefonul adevărat.

## Predări (sumele de aici le înlocuiesc pe cele de la 09:39)
PREDARE → cyber-universe (T2-b): nota `telecomanda/predare/T2b-cyber-universe.md`; `schimb/`, **schimbată**, 4e70b6a18dc2f28196ccf143854d946b7a985cce010deae79903c74f4cf4fa93; `cargo test --release` 8 / 8.
PREDARE → cyber-universe, neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13). Nimic nu intră înaintea C-205 / C-210.
PREDARE → laborator-tuf (T1–T6, T2-b): pagina 725bc4ba93135ba63c7789e3483ab35b9fa6626da762b090f95e4397141fd1b9, simulatorul 9e708a3f290e6c6116e27c3b3cb85479cf7d09eb666ebf892fc4a1f19aa31da2; nota nouă `T2b-laborator-tuf.md`. Pe TUF nu se schimbă nimic acum.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. După „da”-ul lui Adrian la `IMPERECHERE.md`: biblioteca `imperechere/`, ecranul de împerechere din pagină, probele.
2. Până atunci: regula „când se poate da controlul” ca bibliotecă mică, oprită, cu probe, dacă centrul o vrea înainte; altfel, ce cer probele din QEMU și de pe workstation.

## De ce am nevoie de la ceilalți
- Sesiunea OS: întrebările 9 și 10 (o hotărâre) și 11 (nota T6); acum și nota T2-b.

## Blocaje
- Aștept centrul: hotărârea lui Adrian la cele 5 întrebări din `telecomanda/IMPERECHERE.md` §6. **Oprește pasul următor.**
- Aștept centrul: a doua cale pentru pornirea controlului (nota din 24 dec, p. 3) și proba T6 pe workstation. Nu opresc nimic.
