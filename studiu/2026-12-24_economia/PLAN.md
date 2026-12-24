# Economia planului — același lucru făcut cu mai puțin (C-213)

**De la:** Adrian, 24 dec 2026, 18:58 și 19:03 (vorbele lui în `DECIZII.md`). **Ține de:** centrul de comandă.

## De ce
- Contorul lui Adrian: 24 dec 07:13 → 35 %; 18:37 → 56 % (toate modelele). Azi ~1,8 % pe oră. Ca 100 % să țină 7 zile: ~0,6 % pe oră. **Azi mergem de 3 ori peste.**
- Consumul e „până la dublu” doar până pe 3 ianuarie (scris în pagina lui de consum). După aceea, aceeași muncă poate costa de două ori mai mult din plan.
- Nu știm încă măsurat cât ia fiecare sesiune. Primul lucru e măsura.

## Ce NU se încetinește
Placa, antrenările lui Kronos, lucrul la sistemul de operare.

## Ce se hotărăște luni 28 dec, la resetare (nu acum)
Închiderea Echipei 25 (plan vechi), cititorii pe buget, orarul sesiunilor, ce model la ce treabă, poarta de pornire pusă în regulile sesiunilor. **Până atunci orarul nu se schimbă** (Adrian, 19:03: „Da pornește așa”, la întrebarea „…fără să schimb încă orarul sesiunilor?”).

## Uneltele (de construit acum, cât planul e dublu; gata până pe 3 ianuarie)
| # | Unealta | Ce face | Cine o scrie | Cum se judecă |
|---|---|---|---|---|
| U0 | `centru/CONSUM.md` | tabelul contorului (poza lui Adrian dimineața și seara) și ce a mers în fiecare interval | centrul | există și e la zi |
| U1 | `am-treaba <sesiune>` | program fără model: spune `TREABA: <de ce>` sau `NIMIC` (notă nouă, poștă nouă, predare nouă pentru ea, lucru început) | `e25-revizie-hub` | probă pe istoria hub-ului din ultimele 72 h: câte porniri ar fi fost `NIMIC`; nicio pornire cu treabă adevărată ratată |
| U2 | `fisa <sesiune>` | o pagină de pornire: ce e nou pentru ea și regulile care o privesc, în loc să citească tot hub-ul | `e25-revizie-hub` | cuvinte citite la pornire: azi față de fișă |
| U3 | `ritm` + `centru/RITM.md` | maneta cu trei trepte (economic / normal / plin): orarul fiecărei sesiuni pe fiecare treaptă; unealta tipărește ce are de schimbat centrul | `e25-revizie-hub` | tabelul complet, cu toate sesiunile; schimbarea o face doar centrul |
| U4 | `centru/sabloane/` | șabloane: trezirea de poștă, nota către o sesiune, rezultatul unei probe, rândul din registru | `e25-revizie-hub` | trezirea de poștă scrisă cu șablonul e de cel puțin 3 ori mai scurtă |
| U5 | `proba` | din „CERERE DE PROBĂ” face lista pentru stick: rândurile literă cu literă, ceasul, `antrenare punct-513` înainte și după, cuvintele oprite, potrivirea cu pachetul de pe disc; tipărește ce rămâne de verificat cu mâna | `e25-revizie-os` | pe cererile de azi (DP, M-1, `--nefinit-unde`) dă listele scrise de centru; ar fi prins refuzul de la probele DP |
| U6 | `citeste-raport` | din rapoartele unei liste scoate: ce a rulat și ce nu (cu motivul), timpii, pierderile, viteza, NaN, sha256 al punctului la început și la sfârșit; scrie scheletul rezultatului | `e25-revizie-motor` | pe rapoartele de azi (`1801`…`1809`, `1624`) dă ce a citit centrul cu mâna |
| U7 | sita de program + proba cu model mai ușor la citire | în lucru la Laborator (ordinul de la 18:33) | `laborator-tuf` | 27 din 30; 9 din 10 |

## Reguli pentru unelte
Scrise de noi, fără biblioteci noi. Fiecare cu teste pe un hub inventat și cu o probă pe date adevărate. Se predau în dosarul sesiunii (`gata/economie/`); în `centru/unelte/` le mută doar centrul, după verificare. Nicio unealtă nu pornește sesiuni, nu schimbă orare și nu atinge chei: doar citește hub-ul și tipărește.

## Pârghii care sunt doar ale lui Adrian
Citirea în masă pe creditul lui de API (chei și bani); un depozit separat de date pe contul lui pentru cititori în cloud.
