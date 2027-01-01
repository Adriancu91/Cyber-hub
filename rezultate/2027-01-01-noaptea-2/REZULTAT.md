# Noaptea 2 a liniei noi — rezultatul (1 ian 2027)

Scris de centru la 22:29 din raportul brut al stației (`raport-20270101-0928.txt`, 802.938 octeți) și din ciclul rândului 2
(`rezultate/os-automat/2027-01-01/ciclu-auto-20270101-2215.txt`). MĂSURAT = citit din raport; SOCOTIT = aritmetică pe cifre măsurate.

## Pe scurt
- **A mers până la capătul bugetului, fără nicio eroare:** 7 rânduri rulate, 0 refuzate, 46.079 s. Pornită 09:22, OS 09:29, capăt 22:17.
- **Pierderea pe simboluri: ~2,35 la început → ~2,15 la sfârșit** (mediile primilor și ultimilor 10.000 de pași, SOCOTIT din rândurile
  „pas-lung”, câte unul la 100 de pași). Ultima fereastră de 500 de pași: **2,1330** (noaptea 1: 2,2628). Ultimul pas: **2,0093**
  (noaptea 1: 2,3065). Câștigul nopții: ~0,13 pe fereastra de la capăt.
- **Pași:** 123.819 din 126.500 (oprită la bugetul rețetei, ceasul 43.200,6 s); cu noaptea 1: 317.622 de pași în total.

## Datele rulării (MĂSURAT)
| Ce | Cifra |
|---|---|
| Model | 16 × 768, 126.383.616 greutăți; toate citite la sfârșit, 0 care nu sunt numere |
| Start | `start_f32.kgr` din pachetul `linia_noua_16x768_n2` = modelul nopții 1 (SHA-256 `7dd7f9306548ec21…`), pachet BUN, verificat BUN |
| Rețeta | 1; bucăți 60 s; vârf 3e-4 (atins la pasul 6.524); încălzire 2.160 s; răcire 10.800 s; buget 43.200 s |
| Ferestre | noi, `9352609e…` (sămânța 20270101) |
| Faza pe bucăți | pașii 1–518; pierderea pe bucăți 7,9861 → 6,4188 (nu se compară cu simbolurile) |
| Faza pe simboluri | de la pasul 519; pașii 600 / 700 / 800 / 900 / 1.000: 2,142 / 2,217 / 2,021 / 2,266 / 2,450 (deci startul e modelul nopții 1, nu zero) |
| Pe parcurs | 14.000: 2,311 · 38.000: 2,148 · 62.000: 2,511 · 86.000: 2,020 · 110.000: 2,004 · 123.000: 1,942 |
| Pasul | mediana 349,47 ms (din 124 de rânduri „pasul întreg”) |
| Puncte de control | 31, fiecare recitit; 1.762 s scoase din ceas (~57 s fiecare) |
| Paza scării | S = 16.384 neschimbat; 0 pași săriți; 0 refaceri |
| Placa | 278,4 W mediana din 290 W; P0; „încetinire 0x4” = plafonul de putere, nu căldura |
| Punctul | `punct.ck`: pasul 123.819, pierderea 2,009286, `d315fe422a4960fd611d8a25285e4f4c0651fc4995b631dceab337032e2f7eae`, 1.447 MiB |
| Punctul nopții 1 | pus deoparte înainte: `/disk/antrenare/deoparte/punct-513-pas193803.ck`, `b3f998af…9d50`, recitit |
| **Modelul** | `/disk/antrenare/punct-513/model_513_pas_123819.kgr`, 505.773.728 octeți, recitit de pe disc „ACEIASI OCTETI” |
| **SHA-256 al modelului** | `a51a464fde7fcfd1c1e1da95330eb36338ed8da8486026853900d8804ffde3aa` |

## Ce spune cinstit cifra
- Startul era deja la ~2,3 (noaptea 1). După încă 12 ore pe același text, cu ferestre noi și rata la jumătate, a coborât la ~2,13–2,15.
  E un câștig mic față de prima noapte (9,85 → 2,31): modelul a trecut acum de ~10 ori prin același text.
- Pierderea e pe textul de antrenare. Cât din câștig e învățat și cât e „pe de rost” spun doar notele lui Kronos pe setul ținut deoparte.
- Pentru noaptea 3 contează textul nou, nu încă o trecere pe cel vechi.

## Modelul pe stick (pentru chat)
- Lista separată `LISTA-MODEL-PE-STICK.txt` (ceas 30 / ore-max 2 / punct-513 / model-pe-stick 123819 / punct-513), pornită **22:29**;
  socotit ~65 min. Rândul „COPIAT ȘI RECITIT” și confirmarea sumei de pe stick se adaugă aici la capăt.
- **Suma de referință pentru Laborator (S269) și Kronos (S270) e cea de mai sus** (`a51a464f…e3aa`), scrisă de OS la capătul antrenării.
- **Pe stick, confirmat (raportul brut `raport-20270101-2233.txt`, 3 rulate, 0 refuzate, 3.798 s; OS 22:34 → 23:37):**
  `/usb/kgr-din-os/model_513_pas_123819.kgr` = `D:\kgr-din-os\model_513_pas_123819.kgr` — „COPIAT ȘI RECITIT de pe stick, ACEIASI OCTETI”,
  505.773.728 octeți, SHA-256 `a51a464fde7fcfd1c1e1da95330eb36338ed8da8486026853900d8804ffde3aa` (aceeași ca pe discul OS-ului);
  copia a luat 3.706 s (~136 KB/s). `punct-513` înainte și după: pasul 123.819, `d315fe42…7eae`, neschimbat. Stația în Windows, LIBERĂ, din ~23:38.
