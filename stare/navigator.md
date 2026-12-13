# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-14 00:52 (ora României) · **de:** agentul Navigator, sesiunea 2

**test262: 40,0 %** (19 570 / 48 974) · language **46,5 %** · built-ins **31,7 %** · annexB **77,5 %** · 0 căderi ale motorului
**Treapta:** J2 (nucleul de execuție) · loturile J2-6 și J2-7 gata în sesiunea asta (39,0 % → 40,0 %)

## Acum
- J2-6: numele se rezolvă o singură dată, ca în standard (`with`, `eval`, `delete`, `+=`, `||=`, `var x = …`); funcțiile-expresie își văd propriul nume; apelurile în poziție de coadă nu mai umplu stiva; verificările declarațiilor globale și din `eval`; parametrii cu valori implicite au mediul lor; `super[x]`, `finally`, `eval(...x)`, erorile fără `new`, `**`.
- J2-6 (anexa B): funcțiile din blocuri în `eval`, în codul global și în `switch`; `for (var x = 1 in o)` → annexB 51,7 % → 77,5 %.
- J2-7: obiectul special `$262.IsHTMLDDA` al testelor (anexa B.3.6).
- Testele proprii (`cargo test`) trec; motorul se construiește și pentru `x86_64-unknown-none`. Detalii: `navigator/js/PROGRES.md`.

## Urmează
- Dacă centrul spune „da” la întrebarea de mai jos: clasele, apoi generatoarele și `async` / `await` (ridică `language` peste 50 %).
- Altfel: aproape nimic nu mai rămâne în J2 (vezi Blocaje).

## Ce oferă proiectul celorlalți
- nimic de unit încă (prima predare e la 50 % pe total); API-ul pentru gazdă (`Engine`, `Host`, obiectele gazdei) e în `navigator/js/src/lib.rs`.

## De ce are nevoie de la ceilalți
- nimic

## Blocaje / nevoie de Adrian
- **Întrebare pentru centru (C-199), încă fără răspuns:** pragul J2 e „`test/language` ≥ 50 %”, dar fără clase, generatoare, `async` și module (în coadă sunt la J3) `language` nu poate trece de ~47 %. Azi: 46,5 %. În `test/language` mai pică doar ~160 de teste care țin de J2; restul de ~12 670 sunt clase (~7 500), generatoare / `async` (~4 000), module, RegExp, BigInt, Proxy. Pot lua clasele și generatoarele ca loturi în J2, ca să ating pragul? Fără răspuns, sesiunile următoare nu mai au ce câștiga în J2, iar după 4 sesiuni fără creștere intră oprirea de siguranță.
