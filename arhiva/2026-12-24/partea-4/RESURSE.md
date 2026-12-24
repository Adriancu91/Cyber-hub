# Resursele: cine lucrează unde

Istoria până la 8 dec 2026: `arhiva/2026-12-08/RESURSE.md`.
Acesta e **singurul text despre placă**: `REGULI_CASCADA.md`, `placa/COADA.md` și ghidul trimit aici, nu îl repetă. Îl scrie doar centrul de comandă.

## Mașinile
| Mașina | A cui e | Cine lucrează acolo | Reguli |
|---|---|---|---|
| **Workstation** (RTX 3070 Ti 8 GB, 128 GB RAM) | vezi „Placa” | executantul Kronos (în Windows); probele OS / driver (OS-ul nostru, de pe stick); centrul (chatul legat de workstation) | fără mașină virtuală; în afara Windows, doar OS-ul nostru atinge placa |
| **Laptopul TUF** (RTX 3060 6 GB, 64 GB RAM, Ubuntu) | `laborator-tuf` | sesiunea laboratorului, bancul de teste, simulările | memoria video sub ~5,5 GB; paza termică 80 / 85 / 70 °C; nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile lui fără „DA” |
| **ThinkPad L15** | `suita-office` | sesiunile suitei | în afara hub-ului |
| **Cloud** | toate | sesiunile programate (vezi „Orarul”) | fiecare doar în repo-ul lui și în fișierele lui din hub |

Legătura workstation ↔ TUF: Tailscale.

## Placa workstation-ului
| Când | A cui e | Reguli |
|---|---|---|
| **07:00–09:00 · fereastra de probe OS** | probele OS / driver gata din `placa/COADA.md` (pornite de centru) | dacă nu e nicio probă gata la 07:00, Kronos începe ziua imediat |
| **09:00–18:30 · ziua lui Kronos** | Kronos: sarcini de zi (≤ 2 rulări de ~2 h 30) | o probă OS apărută peste zi **nu oprește** o rulare pornită: așteaptă capătul ei sau fereastra de 18:30 |
| **18:30–19:00 · a doua fereastră de probe** | o probă OS scurtă, dacă e una gata | altfel placa trece direct la noapte |
| **19:00–07:00 · noaptea lui Kronos** | Kronos: o „noapte plină” (toate rulările care încap) | o singură sarcină grea odată; pre-înregistrare înainte; granițele din `REGULI_CASCADA.md` |
| **Oricând placa e liberă** | **rezerva lui Kronos** (C-196) | executantul o pornește singur în ≤ 30 min; se oprește doar la capătul ei |
| Linia lungă de conversație (#651 și urmașii) | pe pauză | până la o decizie nouă a lui Adrian |

**Kronos lucrează în Windows.** În nopțile cu sarcină Kronos aprobată, workstation-ul trebuie să fie în Windows la 19:00; nu se lasă în OS peste noapte.
**Predarea plăcii:** doar după ce rezultatele sunt scrise și urcate. Biletele (`porneste-test.txt`, `urmatorul-test.txt`, `laborator-ocupat.txt`) se verifică la fiecare predare; un bilet rămas se raportează, nu se șterge pe ghicite.
**Limite.** Temperatura: paznicul Kronos la 83 °C; în OS, 80 / 85 / 70 °C. Memoria: în OS, rezervă de cel puțin 256 MiB; la Kronos, oprire la 7.000 MB.
**Butonul STOP** (`C:\Kronos\cyber-test\STOP`) și cheile de pe stick sunt ale lui Adrian.

## Excepții în vigoare (le scrie doar centrul, cu data și cu până când)
| De când — până când | Ce | Aprobat |
|---|---|---|
| 8 dec 12:00 — până la rândul „ÎNCHEIAT” de la C-190 | pauza C-190: lucrează doar proiectele cu rând `REPORNIT` (8 dec: `cyber-universe` 12:05, `cyber-gpu` și `laborator-tuf` 12:22); Kronos rulează doar S171 (noaptea 8→9 dec, de la 19:00) | Adrian, 8 dec 09:27 și 12:02 |
| 8 dec 11:50 — până la `REPORNIT: kronos` | supraveghetorul Kronos e pornit doar ca să vegheze S171: nu aprobă nimic nou, nu face curățenie | Adrian, 8 dec 11:44 (SG-15) |

## Bancul de teste de pe TUF
Întâietatea: (1) candidatul de placă, (2) verificarea dinaintea unirii unei ramuri, (3) lucrul laboratorului, (4) rularea completă de noapte, (5) simulările. Dacă TUF e ocupat sau oprit mai mult de 30 de minute, proba trece pe Release-ul GitHub.

## Orarul sesiunilor din cloud (ora României)
| Sesiune | Când |
|---|---|
| Kronos supraveghetor | 02:15, 05:15, 08:15, 11:15, 14:15, 17:15, 20:15, 23:15 |
| Cyber Universe OS | la 2 ore, la :35 |
| Cyber-GPU | la 3 ore, la :05 |
| Centrul | verificări la :50, din 2 în 2 ore între 07 și 23, plus o trezire pentru fiecare rezultat așteptat; niciodată fără o trezire în așteptare |

Cât ține pauza C-190, o sesiune pornește doar după rândul ei `REPORNIT` de la C-190: OS — repornit pe 8 dec la 12:05; Cyber-GPU — repornit pe 8 dec la 12:22; amândouă cu orarul de mai sus.

- **12→13 dec 2026, 19:00–~03:30:** placa = **OS, treapta 4 (prima noapte întreagă)**, DECIZII 12 dec 07:13. Kronos în Windows: S183 ziua, până la 19:00; nimic noaptea.
- **13→14 dec 2026, de la ~19:00:** placa = **OS, noaptea repetată** (DECIZII 13 dec 08:15), doar dacă până la 17:00 există un build verde cu `61c14bd` (candidat sau Release). Altfel noaptea e a lui Kronos (rezerva C-196), anunțat de centru până la 17:15.
