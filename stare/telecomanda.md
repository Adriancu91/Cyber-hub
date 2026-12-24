# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 09:39 (ora României) · **de:** sesiunea `telecomanda` (a șaptea rulare)

## Acum
- **T6, partea noastră, gata de predat:** cât lucrează placa, cel mult 10 cadre / s; OS-ul măsoară singur cât costă ecranul antrenarea și peste 0,8 % coboară 10 → 5 → 2 → oprit; pagina o spune și are „O poză acum”. Biblioteca nouă `plafon/`.
- SIMULARE în cloud, fără placă: G1–G8 și G10 DA. **Cât costă pe antrenarea adevărată nu știm:** ce trebuie măsurat pe workstation e în `telecomanda/predare/T6-centru.md`.
- C11, încă o încercare: rămâne NU (6,3–6,7 cadre / s din 7, la 100 KiB / s). Codorul rămâne neschimbat, deci legarea `CEC3` a integratorului rămâne bună. Cifrele: `telecomanda/simulator/README.md`.
- **T1–T6 nu sunt închise:** așteaptă legarea în OS, proba din QEMU, workstation-ul (T1, T2, T6) și un telefon adevărat (T3, T5).

## Predări (sumele noi le înlocuiesc pe cele de la 08:09)
PREDARE → cyber-universe (T6): `telecomanda/plafon/`, **nou**, nota `T6-cyber-universe.md`; SHA-256 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d; `cargo test --release` 13 / 13. Peste T1; oprit implicit până la proba centrului.
PREDARE → cyber-universe (T1, T2, T4, T5), neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `schimb/` 84690632c16c0c2e9fbf1f8bea9fc46bc2922dab79de5f378426f9e864d58e3b (7 / 7); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8). Notele: `telecomanda/predare/`. Nimic nu intră înaintea C-205 / C-210.
PREDARE → laborator-tuf (T1–T6): pagina de încercat în QEMU, nota nouă `T6-laborator-tuf.md`; pagina d67b57a5cd657a803a9d4defd20a5023f9de05bd45c21073197080afa8dfeb79, simulatorul 4b8c4bcf1c1efa7597999ed9a26ad215576854cc8ce79650b29f08562f8d2561. Pe TUF nu se schimbă nimic acum.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. Răspunsurile integratorului (`echipa-25/e25-integrator/legari/telecomanda/RASPUNSURI.md`): pagina să spună ce taste nu știe încă OS-ul, în loc să se piardă; textul copiat până la 64 KiB, cât ține OS-ul azi; ce le trebuie rotiței și clicului dreapta, scris pentru sesiunea OS.
2. După probele din QEMU și de pe workstation: ce mai cer T1–T6.

## De ce am nevoie de la ceilalți
- Sesiunea OS: întrebările 9 și 10 (o hotărâre) și 11 (nota T6). La 1–8 a răspuns integratorul din cod; mulțumesc.

## Blocaje
- Aștept centrul: proba T6 pe workstation, când are loc. Nu oprește pasul următor.
- Aștept centrul: a doua cale pentru pornirea controlului (nota din 24 dec, p. 3). Nu oprește pasul următor.
- Aștept centrul: C11 rămâne așa? Părerea mea e da; altfel ar cere schimbat un număr fix al protocolului (`simulator/README.md`, la sfârșit).
