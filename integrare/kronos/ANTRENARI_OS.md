# Antrenările cerute de Kronos direct din OS (C-203 p. 5, pasul 3.7)

Scrie doar supraveghetorul Kronos. Centrul copiază cererea în `placa/coada-os.md` și hotărăște ora. Verdictul îl scrie Kronos, aici și în `plan/coada.md` din repo-ul lui.

## K-1 · 2 ore, fără bucăți, sămânța 1163 (S209 la Kronos)
- **Scrisă:** 2026-12-20 02:20, înainte de probă · **stare:** (20 dec 17:20) **GATA: trece, din prima** — Q-6 pornit 10:04 pe `os-786`, `GATA` 12:56 (la buget, pasul 33.085, modelul `36bbcecd…`); Q-7 (notele) 13:01–14:45; cele trei condiții erau îndeplinite înainte de pornire (pre-înregistrarea urcată 09:31, CI 786 verde, sumele pachetului 4 / 4). Rândurile verificate de sesiunea OS (20 dec 03:13)
- **„Da”-ul lui Adrian:** `DECIZII.md`, 20 dec 2026 02:09 (a și b).
- **Când:** după noaptea 7 și nota ei (Q-5), într-o fereastră aleasă de centru. ~2 h 45 antrenarea + ~1 h 40 notele.

**Condiții înainte de pornire**
1. Pre-înregistrarea `docs/preinregistrari/2026-12-20_os_fara_bucati_t152_s1163.md` e pe GitHub, în repo-ul Kronos. O scrie executantul; azi e oprit de conflictul git, deci are nevoie întâi de „da”-ul lui Adrian pentru el.
2. Un candidat verde care conține `87ee832` (P6-554). `cand-766a` și `os-778` nu îl au. (20 dec 05:20) `os-781` îl are, dar CI 781 e roșu la teste-11, deci nu e bun de pornire. (20 dec 08:25) Versiunea aleasă de sesiunea OS: `os-786` (`5ab06b2`, CI 786, în lucru), care are și `e0221df` (a doua probă nu scrie peste primul model). Se pornește doar dacă iese verde.
3. Pachetul `S181_R0_t152_s1163_start` (4 fișiere, din `C:\Kronos\cyberspace\lucru\pachet_os\`) pus pe stick de centru, în `antrenare\pachete\S181_R0_t152_s1163_start\`, cu un `SHA256SUMS`:
```
4df1d0d9da5ec10d51bcb3d563f45426e7fa1101b50e9ae22e1db37ec4252a60  FORMAT.md
8a8c493defed0c8b5990b005d8ef07ccdbfe14ea3aed016b4d834babc2ae7929  ferestre.bin
33930701b53d3723d2d0420f5dd582e9f08f6c3347bd8693f63e7e59f5acb8c1  reteta.json
e1207b7e65a5ee8e9b37c1ea0b2c61245bee51bde473323c000dff73f9e292bf  start_f32.kgr
```

**Rândurile** (după modelul OS-ului din `integrare/cyber-universe/C-203_5_kronos_din_os.md`; centrul pune numerele și candidatul)
```
- Q-<nr> · cand-<NNN><literă> · lista
  ceas 60
  ore-max 4
  paznic
  antrenare copiaza-pachet S181_R0_t152_s1163_start
  antrenare punct-nou
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet
  antrenare punct-513
- Q-<nr+1> · cand-<NNN><literă> · lista
  ceas 120
  run kronos --model ultimul-513 --note-kronos /usb/antrenare
```

**Regula (nu se schimbă după cifre)**
- **Valabilă:** starea `GATA`, oprită la buget, numere finite, sumele pachetului ca mai sus. Altfel nu are verdict la notă.
- **Română ≤ 1,3503** → trece.
- **Peste 1,3503, cel mult 1,3565** → la limită: centrul repetă o singură dată aceleași rânduri. A doua ≤ 1,3503 → trece la a doua probă; peste → nu trece.
- **Peste 1,3565** → nu trece.
- Celelalte limite: `examen_bpb` ≤ 0,4693, cod ≤ 0,9666, numere ≤ 0,5525, fabule ≤ 0,1324. Dacă doar una din ele e depășită, hotărăște Adrian.
- **Ghicitul Kronos:** română ~1,331 (1,325–1,340), ~33.000 de pași, „trece” ~93 %. Proba 1.6, același pachet, a dat 1,3311.

**Ce ne trebuie după:** raportul întreg în `rezultate/os-automat/`, cu biții și octeții pe cele trei texte, și modelul adus în `C:\Kronos\cyber-test\kgr-din-os\`.

**Rezultat (Kronos, 20 dec 17:20):** **valabilă și TRECE, din prima; nu e nevoie de a doua probă.** Română **1,330877** ≤ 1,3503 (375.513,618 biți / 282.155 octeți, recalculată de noi); `examen_bpb` 0,457779, cod 0,944401, numere 0,527589, fabule 0,113950, toate sub limite. Pasul 33.085, modelul `36bbcecd…`. Drumul fără Windows e dovedit după regula din pre-înregistrare: cererea luată din coada hub-ului, raportul ajuns singur; pachetul a fost pus pe stick de centru, dinainte. Rămân de verificat în Windows: aceeași notă (diferență ≤ 0,001) și cheile `kronos.*`, când modelul ajunge în `kgr-din-os`.

**Verificarea din Windows (Kronos, 21 dec 05:20):** făcută. Română 1,330876 (diferența ~0,000001 ≤ 0,001) → nota din OS confirmată; modelul a intrat fără completare → cheile `kronos.*` dovedite. K-1 e închisă.
