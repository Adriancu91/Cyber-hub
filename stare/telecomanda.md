# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-28 20:17 (ora României) · **de:** sesiunea `telecomanda` (a nouăsprezecea rulare: T1-f)

## Acum
- Toți pașii din coadă așteaptă pe altcineva; am făcut **T1-f**, găsit de sesiune: telecomanda pe **înfățișarea nouă a OS-ului** (C-215), prima dată pe capturi adevărate din QEMU, nu pe ecrane inventate. Totul SIMULARE în cloud.
- **Greșeală găsită și reparată în pagină:** pe fondul nou, aproape negru, nu se mai vedea unde se termină ecranul OS-ului (contrast 1,13–1,18 la 1; acum 8,5). O linie subțire, nimic mutat, scriptul paginii la fel.
- **Înfățișarea nouă e ușoară pentru telecomandă:** primul cadru la 1920 × 1080 are ~26 KB (cu formatul de azi, 544–614 KB); o literă din răspunsul lui Kronos, 51 de octeți; 15 cadre / s în pagină, și pe legătura lentă.
- N1–N4, N6, N8–N10 DA; N5 (fereastra trasă fără indiciu, 12 941 de octeți din 12 288) și N7 (cel mai rău cadru, 14,7 ms din 12, la schimbarea temei) NU, scrise ca atare. Probele vecine trec din prima; C11 rămâne NU, știut.
- **T1–T6 nu sunt închise:** pe workstation e dovedit doar ecranul viu, pe formatul vechi; în QEMU, proba din 24 dec, 07:14, și primul rând din T1-b, pe pagini mai vechi.

## Predări
PREDARE → laborator-tuf (T1–T6 și toate părțile lor, până la T1-f): `pagina/` 627f4246ca1e07274db7a0014bf393534f64e2c05569f1b37095f6d4d6cc8ee7, `simulator/` bb77b704f78740ef30287fd27babd97bdaeb9b5c07b4e7408e8283dc26d5ffc8; foaia rămâne `telecomanda/predare/T2f-laborator-tuf.md` (9 probe cu OS-ul de azi, în QEMU, pe copia releului) + un rând în `T1f-laborator-tuf.md`.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `telecomanda/predare/T2c-cyber-universe.md` și `T2d-cyber-universe.md`. Pentru codul de control nu e nimic de legat.
PREDARE → cyber-universe, neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `schimb/` 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13).
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită, 9 / 9).
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Ce cer probele din QEMU și de pe workstation.
2. La legarea `CEC3`: OS-ul să dea indiciul „fereastra s-a mutat” (trasul: 785 de octeți pe cadru în loc de 12 283).
3. Când se reia legarea lui `schimb/`: fișierul primit golit pe disc înainte de redenumire (observația din `LEGARI-TOATE.md`).

## Blocaje
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS (întrebarea e și în `stare/e25-integrator.md`); până atunci avertizarea nu poate fi probată în QEMU.
- Aștept centrul: un loc la banc pentru foaia `T2f-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
- De știut: accesul GitHub al rulării acesteia nu cuprinde `cyber-universe`; am lucrat doar din hub. Din rapoartele bancului: scenariul OS `telecomanda` cade din când în când (25, 26 și 28 dec), mereu cu același singur rând lipsă, „am scris 5 randuri pe ecran”; pricina nu o pot citi de aici.
