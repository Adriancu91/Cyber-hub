# Resursele: cine lucrează unde

Istoria până la 8 dec 2026: `arhiva/2026-12-08/RESURSE.md`.
Acesta e **singurul text despre placă**: `REGULI_CASCADA.md` (în depozitul Kronos, `plan/REGULI_CASCADA.md`), `placa/COADA.md` și ghidul trimit aici, nu îl repetă. Îl scrie doar centrul de comandă.

## Mașinile
| Mașina | A cui e | Cine lucrează acolo | Reguli |
|---|---|---|---|
| **Workstation** (RTX 3070 Ti 8 GB, 128 GB RAM) | vezi „Placa” | antrenările Kronos și probele OS / driver (OS-ul nostru, de pe stick sau de pe Kingston, pornite de centru); executantul Kronos în Windows (notele, pachetele, rezerva); centrul (chatul legat de workstation) | fără mașină virtuală; în afara Windows, doar OS-ul nostru atinge placa |
| **Laptopul TUF** (RTX 3060 6 GB, 64 GB RAM, Ubuntu) | `laborator-tuf` | sesiunea laboratorului, releul, Dispecerul, bancul de teste | întâi releul și Dispecerul; „performance”, bancul pe 5 locuri, paza pe baterie și frâna de 98 °C (`DECIZII.md` 23 dec 23:42–24 dec 07:09; amănuntele în nota de sus din `laborator-tuf/COADA-UNELTE.md`); simulările pe placa video a laptopului oprite; nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile lui fără „DA” |
| **ThinkPad L15** | `suita-office` | sesiunile suitei | în afara hub-ului (partea pentru OS: agentul `suita-os`, în cloud) |
| **Cloud** | toate | sesiunile programate (vezi „Orarul”) | fiecare doar în repo-ul lui și în fișierele lui din hub |

Legătura workstation ↔ TUF: Tailscale.

## Placa workstation-ului
| Când | A cui e | Reguli |
|---|---|---|
| **Până la capătul mutării** (`DECIZII.md` 9) | întâi OS-ul: probele și antrenările din OS, la rând, din `placa/COADA.md` (pornite de centru) | **antrenările Kronos se fac în OS** (C-205), cu pachetele aprobate; o probă apărută peste zi **nu oprește** o antrenare pornită: așteaptă capătul ei |
| **Ziua** | probele OS / driver cu plan, între antrenări | centrul le pune în `placa/COADA.md`, cu ora; nimic pe placă cât rulează o antrenare Kronos |
| **19:00–07:00 · noaptea** | o singură antrenare, aleasă de centru până la 17:15 (în OS) | pre-înregistrare înainte; granițele din `plan/REGULI_CASCADA.md` (depozitul Kronos) |
| **Oricând placa e liberă** | **rezerva lui Kronos** (C-196), în Windows | executantul o pornește singur în ≤ 30 min; se oprește doar la capătul ei |
| Linia lungă de conversație (#651 și urmașii) | pe pauză | până la o decizie nouă a lui Adrian |

**Windows e rezerva:** după o antrenare în OS, OS-ul se întoarce singur în Windows pentru notele lui Kronos (EC-1 și celelalte, cât nu există în OS), pentru pachete și pentru rezervă.
**Predarea plăcii:** doar după ce rezultatele sunt scrise și urcate. Biletele (`porneste-test.txt`, `urmatorul-test.txt`, `laborator-ocupat.txt`) se verifică la fiecare predare; un bilet rămas se raportează, nu se șterge pe ghicite.
**Limite.** Temperatura: paznicul Kronos la 83 °C; în OS, 80 / 85 / 70 °C. Memoria: în OS, rezervă de cel puțin 256 MiB; la Kronos, oprire la 7.000 MB.
**Butonul STOP** (`C:\Kronos\cyber-test\STOP`) și cheile de pe stick sunt ale lui Adrian.

## Excepții în vigoare (le scrie doar centrul, cu data și cu până când)
| De când — până când | Ce | Aprobat |
|---|---|---|
| — | nicio excepție în vigoare (pauza C-190 s-a încheiat pe 9 dec, comanda închisă pe 23 dec) | — |

## Bancul de teste de pe TUF
Pe TUF, înaintea oricărui alt lucru: releul și Dispecerul (`DECIZII.md` 23 dec 20:24). Apoi bancul: (1) candidatul de placă, (2) verificarea dinaintea unirii unei ramuri, (3) lucrul laboratorului, (4) rularea completă de noapte, (5) simulările. Dacă TUF e ocupat sau oprit mai mult de 30 de minute, proba trece pe Release-ul GitHub.

## Orarul sesiunilor din cloud (ora României)
Orarul stă într-un singur loc: `DECIZII.md`, „În vigoare acum”, rândul 21. Aici doar ce nu e acolo:
| Sesiune | Când |
|---|---|
| Kronos supraveghetor | 02:15, 05:15, 08:15, 11:15, 14:15, 17:15, 20:15, 23:15 |
| Centrul | verificări la :50, din 2 în 2 ore între 07 și 23, plus o trezire pentru fiecare rezultat așteptat; niciodată fără o trezire în așteptare |
| Echipa 25 | din oră în oră, până luni, 28 dec 2026, 20:00 (Adrian, 24 dec 07:22; orele: `echipa-25/PLAN.md`) |
