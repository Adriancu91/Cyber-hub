# Citirea rapoartelor (citeste-raport, C-213 U6; doar cifre, fără judecăți)

## Lista: ciclu-20261224-1527.txt
- `comanda: Q-25 (ciclu-test cand-801k)`
- `CICLU ESUAT: antrenare #513 pe placa (arena in VRAM): NU A TERMINAT (vezi randul de mai sus); REZULTAT: 6 rulate, 0 refuzate, 12765 s; teste pe placa pornite: 2`
- `-- raportul listei: /usb/auto/raport-20261224-1154.txt`
- `/usb/VERSIUNE: commit 36dee321e76127b8abdb7cff021e69309abed56a`
- `pornit: 2026-12-24 11:54:35 · ceasul de siguranta: 60 min`
- `== REZULTAT: 6 rulate, 0 refuzate, 12765 s; teste pe placa pornite: 2 ==`

- [1/6] `antrenare copiaza-pachet S230_A2_v1_t304` · 96 s · a rulat
- [2/6] `antrenare punct-nou` · 0 s · a rulat
### [3/6] din ciclu-20261224-1527.txt
- rândul: `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 170000 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati`
- pornit: 2026-12-24 11:56:14 · durata: 67.7 min (4060 s) · a rulat, **oprit la NaN**
- primul `pe parcurs`: `pe parcurs 2026-12-24 11:59:38: #513: semnatura punctelor de control: vocabular 16384 E 768 capete 12 straturi 12 context 512; pasi 170000; lot 6 x 128; date sintetice; mixt 1; F7 0; rata kronos 6e-4 912 4560 18240; start pachet; adunare 4; loturi diferite in adunare 4; ferestre pachet; bucati 4`
- pierderea (rândurile `pasul N`): primul pasul 1 → 7.3962; ultimul pasul 90290 → 2.7153902 (74 rânduri)
- pierderea (rândurile `pas-lung`): primul pasul 1 → 7.396167; ultimul pasul 90289 → 2.511338 (913 rânduri)
- viteza: rândul de viteză lipsește; pasul întreg pe pașii 2..13151: media 273181 µs, mediana 273215 µs
- **NaN:** pasul 90290, pierderea 2.7153902, norma `NaN`
- REIAU: `#513: punctele de control (--punct-513 4000, P6-426): REIAU de la punctul din /disk/antrenare/punct-513/punct.ck (dupa pasul 77139 din 170000, pierderea 4.944749): greutatile urca cu arena, m si v imediat dupa, pasii continua de la 77140 cu aceleasi loturi`
- puncte de control scrise: 3 (pașii 80000, 84000, 88000; ultimul sha256 e01eb2b4f55cdf0f…)
- verdictul #513 din `REZULTAT TEST PLACA`: `antrenare #513 pe placa (arena in VRAM): NU A TERMINAT (vezi randul de mai sus)`

- [6/6] `antrenare punct-513` · 14 s · a rulat

## Lista: ciclu-20261224-1533.txt
- `comanda: Q-26 (ciclu-test cand-801k)`
- `CICLU ESUAT: REZULTAT: 0 rulate, 1 refuzate, 23 s; teste pe placa pornite: 2`
- `-- raportul listei: /usb/auto/raport-20261224-1532.txt`
- `/usb/VERSIUNE: commit 36dee321e76127b8abdb7cff021e69309abed56a`
- `pornit: 2026-12-24 15:32:55 · ceasul de siguranta: 120 min`
- `== REZULTAT: 0 rulate, 1 refuzate, 23 s; teste pe placa pornite: 2 ==`

- [1/1] `run kronos --model ultimul-513 --note-kronos /usb/antrenare` · ? · **REFUZAT**: `REFUZAT: ultimul-513: antrenarea din /disk/antrenare/punct-513/punct.ck nu e terminata (pasul 88000) (nimic nu s-a rulat)`

### ciclu-auto-20261224-1526.txt
- pornit: 2026-12-24 15:26:41 · durata: 67.7 min (4060 s) · a rulat, **oprit la NaN**
- primul `pe parcurs`: niciunul (în acest fișier)
- pierderea (rândurile `pasul N`): primul pasul 78000 → 2.6528; ultimul pasul 90290 → 2.7153902 (14 rânduri)
- pierderea (rândurile `pas-lung`): primul pasul 1 → 7.396167; ultimul pasul 90289 → 2.511338 (913 rânduri)
- viteza: rândul de viteză lipsește; pasul întreg pe pașii 2..13151: media 273181 µs, mediana 273215 µs
- **NaN:** pasul 90290, pierderea 2.7153902, norma `NaN`
- REIAU: `#513: punctele de control (--punct-513 4000, P6-426): REIAU de la punctul din /disk/antrenare/punct-513/punct.ck (dupa pasul 77139 din 170000, pierderea 4.944749): greutatile urca cu arena, m si v imediat dupa, pasii continua de la 77140 cu aceleasi loturi`
- puncte de control scrise: 3 (pașii 80000, 84000, 88000; ultimul sha256 e01eb2b4f55cdf0f…)
- verdictul #513 din `REZULTAT TEST PLACA`: `antrenare #513 pe placa (arena in VRAM): NU A TERMINAT (vezi randul de mai sus)`

### ciclu-auto-20261224-1624.txt
- pornit: 2026-12-24 16:24:57 · durata: 15.9 min (955 s) · a rulat, **oprit la NaN**
- primul `pe parcurs`: niciunul (în acest fișier)
- pierderea (rândurile `pasul N`): primul pasul 89000 → 2.5463; ultimul pasul 90290 → 2.7153902 (3 rânduri)
- pierderea (rândurile `pas-lung`): primul pasul 1 → 7.396167; ultimul pasul 90289 → 2.511338 (913 rânduri)
- viteza: rândul de viteză lipsește; pasul întreg pe pașii 2..2290: media 273432 µs, mediana 273430 µs
- **NaN:** pasul 90290, pierderea 2.7153902, norma `NaN`
- REIAU: `#513: punctele de control (--punct-513 4000, P6-426): REIAU de la punctul din /disk/antrenare/punct-513/punct.ck (dupa pasul 88000 din 170000, pierderea 2.319762): greutatile urca cu arena, m si v imediat dupa, pasii continua de la 88001 cu aceleasi loturi`
- puncte de control scrise: niciun rând `punct de control dupa pasul`
- verdictul #513 din `REZULTAT TEST PLACA`: `antrenare #513 pe placa (arena in VRAM): NU A TERMINAT (vezi randul de mai sus)`

### ciclu-auto-20261224-1801.txt
- pornit: 2026-12-24 18:01:58 · durata: 2.6 min (154 s) · **NU A RULAT**
- motivul, cuvânt cu cuvânt: `#513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`
- primul `pe parcurs`: niciunul (în acest fișier)
- pierderea: niciun rând de pas #513
- viteza: niciun rând
- NaN: niciun rând
- puncte de control scrise: niciun rând `punct de control dupa pasul`
- verdictul #513 din `REZULTAT TEST PLACA`: `antrenare #513 pe placa (arena in VRAM): --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`

### ciclu-auto-20261224-1804.txt
- pornit: 2026-12-24 18:04:38 · durata: 2.4 min (142 s) · **NU A RULAT**
- motivul, cuvânt cu cuvânt: `#513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`
- primul `pe parcurs`: niciunul (în acest fișier)
- pierderea: niciun rând de pas #513
- viteza: niciun rând
- NaN: niciun rând
- puncte de control scrise: niciun rând `punct de control dupa pasul`
- verdictul #513 din `REZULTAT TEST PLACA`: `antrenare #513 pe placa (arena in VRAM): --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`

### ciclu-auto-20261224-1807.txt
- pornit: 2026-12-24 18:07:13 · durata: 2.3 min (141 s) · **NU A RULAT**
- motivul, cuvânt cu cuvânt: `#513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`
- primul `pe parcurs`: niciunul (în acest fișier)
- pierderea: niciun rând de pas #513
- viteza: niciun rând
- NaN: niciun rând
- puncte de control scrise: niciun rând `punct de control dupa pasul`
- verdictul #513 din `REZULTAT TEST PLACA`: `antrenare #513 pe placa (arena in VRAM): --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`

### ciclu-auto-20261224-1809.txt
- pornit: 2026-12-24 18:09:41 · durata: 2.3 min (139 s) · **NU A RULAT**
- motivul, cuvânt cu cuvânt: `#513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`
- primul `pe parcurs`: niciunul (în acest fișier)
- pierderea: niciun rând de pas #513
- viteza: niciun rând
- NaN: niciun rând
- puncte de control scrise: niciun rând `punct de control dupa pasul`
- verdictul #513 din `REZULTAT TEST PLACA`: `antrenare #513 pe placa (arena in VRAM): --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); nimic trimis`

## Punctul de control (`antrenare punct-513`)
- ciclu-20261224-1527.txt [6]: pasul 88000, pierderea 2.319762, sha256 `e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a`
- început față de sfârșit: un singur rând cu sha256, nu am ce compara

## Schelet pentru `REZULTAT.md` (de completat de om)
```
# <proba> pe placă — <zi>, <ora>: <A RULAT / NU A RULAT>
**Versiunea:** <cand-…> (`<commit>`). **Lista:** <rândurile>. **Rapoartele:** `ciclu-20261224-1527.txt`, `ciclu-20261224-1533.txt`, `ciclu-auto-20261224-1526.txt`, `ciclu-auto-20261224-1624.txt`, `ciclu-auto-20261224-1801.txt`, `ciclu-auto-20261224-1804.txt`, `ciclu-auto-20261224-1807.txt`, `ciclu-auto-20261224-1809.txt`
## Ce a ieșit
- ciclu-auto-20261224-1526.txt: NaN la pasul 90290, pierderea 2.7153902
- ciclu-auto-20261224-1624.txt: NaN la pasul 90290, pierderea 2.7153902
- ciclu-auto-20261224-1801.txt: NU A RULAT — #513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); 
- ciclu-auto-20261224-1804.txt: NU A RULAT — #513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); 
- ciclu-auto-20261224-1807.txt: NU A RULAT — #513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); 
- ciclu-auto-20261224-1809.txt: NU A RULAT — #513: --ferestre-pachet (P6-435 c): NU A RULAT: reteta 1 are faza pe bucati (K = 4); pe placa nu exista: doar pachetele fara bucati (S181_R0_t152_s1163_start); 
- Punctul: <nedovedit din fișierele date>
## De ce / Ce urmează
<de scris de om>
```
