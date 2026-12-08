# Resursele: cine lucrează unde (CIORNĂ, 8 dec 2026)

> Ciornă pentru `RESURSE.md`. Rândurile [SG-n] depind de decizia cu acel număr din `PLAN.md` §1. Acesta e **singurul text despre placă**: `REGULI_CASCADA.md`, `placa/COADA.md` și GHID-ul trimit aici, nu îl repetă.

## Mașinile
| Mașina | A cui e | Cine lucrează acolo | Reguli |
|---|---|---|---|
| **Workstation** (RTX 3070 Ti 8 GB, 128 GB RAM) | vezi „Placa” | executantul Kronos (în Windows); probele OS / driver (OS-ul nostru, de pe stick); centrul (chatul de pe workstation) | fără mașină virtuală; doar OS-ul nostru atinge placa în afara Windows |
| **Laptopul TUF** (RTX 3060 6 GB, 64 GB RAM, Ubuntu) | `laborator-tuf` | sesiunea laboratorului, bancul de teste, simulările | memoria video sub ~5,5 GB; paza termică 80 / 85 / 70 °C; nicio scriere a driverului nostru sau a Wi-Fi-ului în plăcile lui fără „DA” |
| **ThinkPad L15** | `suita-office` | sesiunile suitei | în afara hub-ului |
| **Cloud** | toate | sesiunile programate (vezi „Orarul”) | fiecare doar în repo-ul lui și în fișierele lui din hub |
Legătura workstation ↔ TUF: Tailscale.

## Placa workstation-ului
| Când | A cui e | Reguli |
|---|---|---|
| **Ziua, 07:00–19:00** [SG-5] | probele OS / driver, din `placa/COADA.md` | o singură probă odată; doar centrul o pornește; pachetul de probă după `REGULI.md` §6 |
| **Noaptea, 19:00–07:00** [SG-5] | Kronos (laboratorul Kronos; ultima pornire scrisă în sarcină) | o singură sarcină grea odată; pre-înregistrare înainte; granițele din `REGULI_CASCADA.md` |
| Linia lungă de conversație (#651 și urmașii) | pe pauză | până la o decizie nouă a lui Adrian |
**Predarea plăcii:** doar după ce rezultatele sunt scrise și urcate. Biletele (`porneste-test.txt`, `laborator-ocupat.txt`) se verifică la fiecare predare; un bilet rămas se raportează, nu se șterge pe ghicite.
**Limite:** temperatura — paznicul Kronos 83 °C; în OS 80 / 85 / 70 °C. Memoria — în OS rezerva de cel puțin 256 MiB; la Kronos [SG-6].
**Butonul STOP** (`C:\Kronos\cyber-test\STOP`) și cheile de pe stick sunt ale lui Adrian.

## Excepții în vigoare (le scrie doar centrul, cu data și cu până când)
| De când — până când | Ce | Aprobat |
|---|---|---|
| 8 dec 12:00 — până la repornire | pauza C-190: fără probe OS pe placă; Kronos rulează doar S171 (8→9 dec, de la 19:00) | Adrian, 8 dec 09:27 |

## Bancul de teste de pe TUF [SG-3]
Întâietatea: (1) candidatul de placă, (2) verificarea dinaintea unirii unei ramuri, (3) lucrul laboratorului, (4) rularea completă de noapte, (5) simulările. Dacă TUF e ocupat sau oprit mai mult de 30 de minute, proba trece pe Release-ul GitHub.

## Orarul sesiunilor din cloud (ora României) [SG-4]
| Sesiune | Când |
|---|---|
| Kronos supraveghetor | 02:15, 05:15, 08:15, 11:15, 14:15, 17:15, 20:15, 23:15 |
| Cyber Universe OS | la 2 ore, la :35 |
| Cyber-GPU | la 3 ore, la :05 |
| Centrul | verificări la :50, din 2 în 2 ore între 07 și 23, plus o trezire pentru fiecare rezultat așteptat; niciodată fără o trezire în așteptare |
