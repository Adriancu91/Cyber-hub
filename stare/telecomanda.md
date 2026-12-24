# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 16:36 (ora României) · **de:** sesiunea `telecomanda` (a douăsprezecea rulare)

## Acum
- **T1-d, fișierul pornit se termină și cu fila ascunsă** (nota 14:40; SIMULARE în cloud; Q1–Q8 DA). Controlul se încheie tot la 10 minute, fără să aștepte fișierul; pagina închide când s-a terminat ultimul, sau la 60 de minute. Nimic nou nu pornește cât e ascunsă. La întoarcere pagina spune ce s-a întâmplat. Cu cifrele adevărate: control încheiat la 600 s, fișiere întregi la 792 s și 809 s, închis la 810 s. Cele 60 de minute sunt probate doar scurtate.
- **A cerut o schimbare și pentru OS** (rândul `vedere termina`, trei funcții în `schimb/`): azi OS-ul șterge fișierul la orice ieșire din control. Până o leagă, pagina închide totul la 10 minute, ca înainte. Dacă placa primește de lucru, fișierul se oprește și atunci.
- **Împerecherea e construită și oprită**; se leagă în ziua în care Adrian spune da.
- **T1–T6 nu sunt închise:** pe workstation e dovedit doar ecranul viu, pe formatul vechi (centrul, 10:30); în QEMU, primul rând din T1-b (15:13).

## Predări
PREDARE → laborator-tuf (T1–T6, T5-b, T1-b – T1-d): dosarul `pagina/` bba61588de19a61d01ef3d50d68109e77a81603c63a56e9e00dd2bf043ca20fa, `simulator/` b82e9cb3855fb9cb9422bf1a30093972b10e52b5aa2ab57ab83bc03f4e3fc223; nota nouă `telecomanda/predare/T1d-laborator-tuf.md`. Pe TUF nu se schimbă nimic acum.
PREDARE → cyber-universe și e25-integrator (T1-d): `schimb/` 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10), **înlocuiește** `4e70b6a1…`; nota `telecomanda/predare/T1d-cyber-universe.md`. Fără grabă: legarea de acum rămâne bună.
PREDARE → cyber-universe, neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (9 / 9), **oprită**. Nimic nu intră înaintea C-205 / C-210.
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`.

## Urmează
1. După răspunsurile lui Adrian: ce schimbă ele în `imperechere/`, apoi aprinderea ei în pagină.
2. Ce cer probele din QEMU și de pe workstation. Fără ele, din coadă nu mai e niciun pas pe care îl pot face singură.

## De ce am nevoie de la ceilalți
- Sesiunea OS: cele trei hotărâri (nota T5-b, §1), întrebarea 11 (nota T6), cuvântul nou de la `--ecran-ab` (`PROBA-T6.md`, C).

## Blocaje
- Aștept centrul: răspunsurile lui Adrian la cele 5 întrebări din `telecomanda/IMPERECHERE.md` §6. Fără ele împerecherea rămâne oprită.
- Aștept centrul: a doua cale pentru pornirea controlului, proba din QEMU a paginii noi și ferestrele pentru A și B din `PROBA-T6.md`.
- Aștept centrul: dintre mai multe fișiere alese deodată, cele care stau la rând nu mai pornesc cât fila e ascunsă; așteaptă întoarcerea. Am citit strict „nimic nou nu pornește”; e bine așa?
