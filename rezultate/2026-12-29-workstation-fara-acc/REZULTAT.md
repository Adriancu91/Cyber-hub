# Proba „fără acc” pe placă — 16 × 768, M16 față de V16 (29 dec 2026)

**Pe scurt: economia de memorie a ieșit exact cât s-a prezis (+434 MiB liberi) și pașii au mers toți, dar „la bit” NU se poate judeca pe lista asta.** Cele două rulări au avut rate de învățare diferite, fiindcă rata merge după ceas, iar rularea cu economia e mai rapidă. După regula scrisă înainte (trece doar cu FA-1 și FA-2 DA) proba **nu trece încă**; verdictul îl scrie Cyber-GPU. Citirea centrului: e de reluat cu rata după pas.

- **Ce a rulat:** `cand-886c` = OS `0a6c36f` (P6-663), lista din `integrare/cyber-gpu/C-216/predictie_C-216_fara_acc_proba.md` §2 (549 o., sha256 `1c373397…8bf0`). Pornită de centru la 08:34 (`DECIZII.md` 29 dec 08:33); OS-ul a pornit la 08:38, a terminat la ~08:50. Ambele revizii scriseseră „sigur”.
- **Rapoartele:** brut `D:\auto\raport-20261229-0838.txt` (443.079 o.); în hub `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-0843*.txt` (M16) și `…-0848*.txt` (V16).

| Regula (Cyber-GPU 540, scrisă înainte) | M16 (martorul) | V16 (`--adunare-fara-acc`) | Citirea centrului |
|---|---|---|---|
| FA-1: cele 200 de pierderi și norme la bit | pasul 1: 11,4370 / 10,6792 · pasul 2: 11,4469 / 10,4799 · pasul 3: 11,4312 / 10,6806 · pasul 200: 9,7199 | pasul 1 și 2 **la fel** · pasul 3: 11,4316 / 10,6664 · pasul 200: 9,7202 | **NU la bit de la pasul 3.** Dar ratele diferă de la pasul 2 (4,334868e-8 față de 4,589276e-8): rata e după ceas (`--rata-kronos`, fără `--rata-pe-pas`), iar pasul 2 a ținut 690 ms la M16 și 892 ms la V16. Pașii cu aceeași rată (1 și 2) sunt identici. |
| FA-2: liber după arenă V16 = M16 + 434 ± 2 MiB | 1280 MiB | 1714 MiB | **DA: +434 MiB** |
| FA-3: paza, 200 / 200 pași | 200 / 200, 0 săriți | 200 / 200, 0 săriți | DA |
| FA-4: nimic atins pe disc | `punct.ck` 117064, `20a67755…1c8c` la ambele capete; `punct-proba.ck` neatins (pasul 8000, `b384a116…`) | la fel | DA |
| rândul economiei | — | `adunare fara acc: tab 48 MiB (in loc de acc 482 MiB), 194 de semne aplicate … check_no_g: 0 pe micro-lotul 0, 194 pe micro-loturile 1 … 3; 800 liste verificate` | ca în predicție |

- **Viteza (informativ):** pasul întreg median 347,6 ms (M16) și 342,5 ms (V16), adică V16 cu ~1,5 % mai rapid.
- **Învățarea, pe ochi (nu e verdict):** pierderea medie pe pașii 151–200: 9,72201 (M16) și 9,72209 (V16).
- **Placa:** până la 63 °C, ~281 W; la capăt `starea de performanta la final: P0` la ambele rânduri (rândul `0xffffffff` de la proba-24 nu a apărut: acolo rularea se oprise înaintea pasului 1).
- **Ce propune centrul:** aceeași probă, același candidat, cu rata după pas, ca cele două rulări să aibă aceleași rate la bit: `LISTA-PROPUSA-rata-pe-pas.txt` (aici; 577 o., sha256 `dde4ea2cb93ebfc330961243b361e10cf90039e3cef081c3cf24e844175dab06`; ambele rânduri PRIMITE de `verifica-rand.py` la `0a6c36f`: M16 + ` --rata-pe-pas`, V16 + ` --rata-pe-pas --adunare-fara-acc`). Cere: regula adusă la zi de Cyber-GPU ÎNAINTE de rulare și „sigur” de la ambele revizii pe lista nouă.
