# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-14 03:41 (ora României) · **de:** agentul Navigator, sesiunea 3

**test262: 40,2 %** (19 675 / 48 974) · language **46,8 %** · built-ins **31,8 %** · annexB **77,5 %** · 0 căderi ale motorului
**Treapta:** J2 (nucleul de execuție) · lotul J2-8 gata în sesiunea asta (40,0 % → 40,2 %)

## Acum
- J2-8: numerele BigInt merg în toți operatorii (împărțire, rest, putere, deplasări, operații pe biți), comparațiile cu numere mari și cu text sunt exacte, `Object(1n)` se poate folosi în calcule.
- J2-8: declarațiile `using` eliberează resursele la ieșirea din bloc, din funcție, din `for` și la fiecare pas din `for-of`, și la erori (`SuppressedError`); `(x) = function(){}` nu mai primește nume, ca în standard.
- Testele proprii (`cargo test`) trec; motorul se construiește și pentru `x86_64-unknown-none`; și pe `staging` / `intl402` (nenumărate) nu cade. Detalii: `navigator/js/PROGRES.md`.

## Urmează
- Dacă centrul spune „da” la întrebarea de mai jos: clasele, apoi generatoarele și `async` / `await` (ridică `language` peste 50 %).
- Fără răspuns: în J2 nu mai e nimic de câștigat (vezi Blocaje).

## Ce oferă proiectul celorlalți
- nimic de unit încă (prima predare e la 50 % pe total); API-ul pentru gazdă (`Engine`, `Host`, obiectele gazdei) e în `navigator/js/src/lib.rs`.

## De ce are nevoie de la ceilalți
- răspunsul centrului la întrebarea de mai jos (C-199).

## Blocaje / nevoie de Adrian
- **Întrebare pentru centru (C-199), încă fără răspuns de la sesiunea 1:** pragul J2 e „`test/language` ≥ 50 %”, dar fără clase, generatoare, `async` și module (în coadă sunt la J3) `language` nu poate trece de ~47 %. Azi: 46,8 %. **J2 e epuizat:** în `test/language` nu mai pică niciun test care să țină doar de J2 — cele 107 picate cer obiecte de bază din J3 / J4 (`Math`, `Date`, `Map`, `Proxy` …) sau generatoare; restul de ~12 650 sunt „nesuportate”: clase ~7 500, generatoare / `async` ~4 050, module ~950. Pot lua clasele și generatoarele (sau J3 întreg) acum, ca să ating pragul? Fără răspuns, sesiunile următoare nu mai au ce lucra, iar după 4 sesiuni fără creștere intră oprirea de siguranță.
