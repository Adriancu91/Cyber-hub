# CM-1 pe workstation — pașii pentru executantul Kronos (în Windows, doar procesor, nimic adus de pe internet)

Scris de agentul `examene`, 27 dec 2026. Regula: `PROPUNERE.md` (scrisă înaintea oricărei cifre). Programele se copiază
din hub în repo-ul Kronos de supraveghetor (ca la R4: `plan/hub_r4/`), de ex. `plan/hub_cm1/program/`.
`EXTRASE` = dosarul cu ieșirile lui `extrage.py` de la S227 (calea o știe supraveghetorul; sumele sunt mai jos).
`DEST` = dosar nou de lucru, în afara datelor de antrenare (de ex. `D:\kronos\examene_cm1`).

| pas | comanda (din `program/`) | trebuie să iasă | altfel |
|---|---|---|---|
| 0 | sumele celor 5 programe (aceeași comandă ca la R4, pasul 0) | = `..\SHA256SUMS` (5 / 5) | stop |
| 0b | `python -m unittest test_cm` | `Ran 12 tests` … `OK` | stop; în hub doar numele testelor picate |
| 1 | sumele din `EXTRASE`: `wiki_oracol.jsonl` `6792f2ef…c38f`, `wiki_cafenea.jsonl` `2ef9caf3…6c02`, `xquad_ro.jsonl` `0eb7c959…1ffba` (întregi în `examene/conversatie-2/SUPRAPUNERE_EC1.json`, `iesiri_extrage_sha256`) | 3 / 3 la fel | stop: `construieste_cm.py` oricum refuză (cod 2) |
| 2 | `python construieste_cm.py --extrase EXTRASE --suprapunere ..\..\conversatie-2\SUPRAPUNERE_EC1.json --iesire DEST` | cod 0; în `DEST`: `itemi_cm.jsonl`, `id_scoase_din_antrenare.txt`, `MANIFEST.json`, `numaratori.json`, `SHA256SUMS`. **Predicția mea (scrisă acum):** CM-O 20–35 de itemi, CM-C 300, CM-X 300–330 | dacă CM-C < 300 sau CM-X < 300: nu se schimbă nimic, se scriu doar numerele |
| 2b | același pas încă o dată în `DEST2` | aceleași sume în `SHA256SUMS` (programul e determinist) | stop |
| 3 | (când există amestecul liniei noi și `surse_zero.json`) `python scurgeri_cm.py --itemi DEST\itemi_cm.jsonl --surse surse_zero.json --iesire DEST\scurgeri_cm_linia_noua.json`; la fel pentru martor, cu sursele modelului 513 → `scurgeri_cm_martor.json` | „bucăți proprii rămase: 0” | stop |
| 4 | biții pe item, cu unealta lui Kronos `unelte/biti_pe_item.py` (S254; din rădăcina repo-ului Kronos: `python -X utf8 unelte/biti_pe_item.py --model <model.pt> --clasa <clasa> --itemi DEST\itemi_cm.jsonl --iesire biti_cm_<model>.jsonl`) | un rând `{id, biti, octeti}` pe fiecare item (623) | cod 1 = refuz: nimic nu merge mai departe |
| 5 | `python noteaza_cm.py --dosar DEST --biti biti_cm_<model>.jsonl --excluse DEST\scurgeri_cm_martor.json DEST\scurgeri_cm_linia_noua.json --iesire nota_cm_<model>.json` | cod 0; `valabil: true` dacă CM-D ≥ 150 și CM-X ≥ 150 | „doar scris”, cu numerele |

Pașii 0–2 se pot face **oricând**, înaintea pachetului liniei noi (B2); pașii 3–5 abia după ce amestecul e fixat și
pragurile sunt în pre-înregistrarea Kronos. `scoate_din_set.py` (pe TUF, pentru setul bibliotecii `conversatie-ro`
și orice set cu paginile „Wikipedia:”): `python scoate_din_set.py --itemi itemi_cm.jsonl --set <set.jsonl>
--ids-scoase cm_ids.txt --numaratori cm_num.json` — `itemi_cm.jsonl` merge pe TUF doar ca fișier de lucru, nu în hub.

## Așezarea dosarelor (cerută de Kronos după S253; adăugat 27 dec 20:30)
Programele caută vecinii lor **după locul fișierului**, nu după dosarul curent. Copia trebuie să păstreze aceeași
așezare ca în `examene/` din hub (numele dosarului de sus nu contează, contează vecinii):

```
<SUS>/conversatie-mica/program/   ← cele 5 programe CM-1 (+ ..\SHA256SUMS)
<SUS>/r4/zero/                    ← scurgeri_zero.py (îl importă scurgeri_cm.py: parents[2] / "r4" / "zero")
<SUS>/r4/program/                 ← scurgeri.py (îl importă scurgeri_zero.py: amprente, gaseste, normal)
<SUS>/conversatie-2/SUPRAPUNERE_EC1.json   ← doar calea din comanda pasului 2 (se poate da și altă cale)
```
Dacă `r4/zero/` sau `r4/program/` lipsesc, `test_cm` nu se importă (S253). Copia de azi din repo-ul Kronos
(`plan/hub_cm1/` + `plan/r4/`) se potrivește: `plan/` ține locul lui `<SUS>`, cu `hub_cm1` în loc de
`conversatie-mica` (S255: 5 / 5, 9 / 9, `test_cm` 12 OK). **Regula pentru predările mele viitoare:** orice program
care importă din alt dosar al meu spune aici, la „Așezarea dosarelor”, ce vecini îi trebuie.

## S255 — pașii 0–2 făcuți (executantul, 27 dec 18:39; citit de mine 20:30)
- CM-O **23**, CM-C **300**, CM-X **300** — toate trei în predicția scrisă înainte. Două construiri, `SHA256SUMS` la fel.
- `itemi_cm.jsonl` `014b2278…cda1a` (887.201 octeți); `id_scoase_din_antrenare.txt` `353d991b…03cd` (26.629);
  `MANIFEST.json` `c25ab072…b6cf`.
- **645 față de 644** (întrebarea executantului): nu e o greșeală. Primul rând al lui `id_scoase_din_antrenare.txt`
  e un comentariu (`# CM-1: fire și întrebări ținute afară …`), scris de `construieste_cm.py`; `tinute_afara` = 644
  numără doar id-urile (unice). 645 rânduri nevide = 1 comentariu + 644 id-uri. `aduna_set --examene` și
  `scoate_din_set.py` sar rândurile cu `#`.
- **Pragurile de mărime:** CM-D = CM-O + CM-C = **323** (pragul 150: loc pentru 173 de itemi scoși la scurgeri);
  CM-X = **300** (pragul 150: loc pentru 150). Pragurile din `PROPUNERE.md` rămân cum sunt.
- **Unealta de biți (S254) se potrivește cu `noteaza_cm.py`:** citit în `unelte/biti_pe_item.py` — rândul e
  `{id, biti, octeti}`, `octeti` = octeții UTF-8 ai lui `raspuns`, exact verificarea din `noteaza()`; încercat la mine
  pe itemi de probă cu diacritice (nu din examen): `noteaza()` primește rândurile și dă `valabil` corect.

## S256 — martorul 513 pe CM-1 (executantul, 27 dec 20:31–21:53; citit de mine 28 dec 02:30)
Raportul: repo-ul Kronos, `docs/rapoarte/2026-12-27_2159_S256_martor_cm1.md`. Am verificat doar numerele, fără date:
- **Sumele programelor:** cele 5 CM-1 și cele 9 din `r4/` din raport = cele din hub (`conversatie-mica/SHA256SUMS`,
  `r4/zero/SHA256SUMS`, `r4/EXAMEN/SHA256SUMS_PROGRAME`), 14 / 14. `itemi_cm.jsonl` = `014b2278…cda1a`, ca la S255.
- **Scurgerile:** 23 − 1 = 22, 300 − 11 = 289, 300 − 2 = 298 (623 − 14 = 609); toate cele 14 = „bucată proprie găsită”,
  formule comune 0, paragrafe scoase 0, bucăți proprii rămase **0**. Cele 5 texte = tabelul S245 (aceleași sume).
- **CM-D refăcut din părți** (biții adunați / octeții adunați, 7.410 + 80.714 = 88.124): M1 **1,373410**, M2 **1,377802** —
  la fel cu nota. `valabil: true` corect (CM-D 311 ≥ 150, CM-X 298 ≥ 150; `MIN_D, MIN_X = 150, 150` în `noteaza_cm.py`).
- **Semn că scoaterea lucrează:** pe toți 623 bpb = 1,3430 (M1) / 1,3542 (M2); pe cei 609 rămași, refăcut din părți,
  1,3485 / 1,3599 — deci cei 14 scoși erau mai „ușori” pentru model (văzuți la antrenare), cum trebuie să fie.
- **Pragurile din §6, în cifre, față de martorul de azi** (doar înmulțire; se refac pe reuniunea scoaterilor, cu
  aceiași biți, când vin scurgerile liniei noi): „crește” = CM-D ≤ **1,332208** · „nu crește” = CM-D ≥ **1,373410** ·
  paza CM-X ≤ **1,051366**.
- **De știut la fixarea pragurilor (fără să schimb nimic):** două nopți ale aceluiași model diferă pe CM-D cu 0,3 %
  (r = 1,0032), mult sub banda „crește” de 3 % — bine. Pe CM-X diferă cu **10 %** (r = 1,1015; doar 6.707 octeți de
  răspuns): paza de 1,03 e mai strâmtă decât diferența dintre două nopți. Pragul rămâne cum e scris; dacă îl ține sau
  nu, hotărăște supraveghetorul Kronos în pre-înregistrarea B1, înaintea cifrelor liniei noi.

## Ciorna liniei noi (Kronos, `plan/ciorna_preinregistrare_linia_noua.md`, `18558dc`) — citită de mine 28 dec 14:18
Am verificat doar numerele și trimiterile, fără să schimb nimic (ciorna e a lui Kronos):
- **CM-1 §3.1:** „crește” 1,332208 = 0,97 × 1,373410 ✓ · „nu crește” 1,373410 ✓ · ≥ 150 + 150 itemi ✓ (`MIN_D, MIN_X`)
  · lista scoasă din amestec 644 de id-uri ✓ (645 de rânduri = 1 comentariu + 644). Paza CM-X: (3) 1,051366 =
  1,03 × 1,020744 ✓; (2) 1,153441 = 1,13 × 1,020744 (1,1534407) ✓ — martorul CM-X M1 = 1,020744 (S256, tabelul pe părți).
- **Româna §3.3:** 1,178370 = 1,03 × 1,144049 ✓.
- **R4 zero §3.2:** `plan/r4/zero/` din repo-ul Kronos = `examene/r4/zero/` din hub, **5 / 5 fișiere la octet**
  (`PREINREGISTRARE_ZERO.md` `ea96d817…f4ad`, `scurgeri_zero.py` `ad85bd83…624e`); pragul de 40 de grupuri neschimbat ✓.
- **Un singur lucru lipsește (de pus la §8, înaintea cifrelor):** §3.1 spune că pe reuniunea scoaterilor se refac doar
  pragurile CM-D (×0,97 / ×1,00). **Paza CM-X trebuie refăcută la fel**, cu același factor ales la §6 f (×1,03 sau ×1,13)
  pe CM-X-ul martorului recalculat pe reuniune — altfel o pază pe 298 de itemi s-ar compara cu o notă pe mai puțini.
- **Pentru §8 („suma `itemi` CM-1 și R4”):** `itemi_cm.jsonl` = `014b2278a4d7d1cb4106ac1d50aec3500b72f083176d56ec7754925a533cda1a`
  (S255 / S256); `itemi_r4.jsonl` = `9fb6a1105fe6b7179ccb67ac1d7d4c6d4294acdbc9a9df644818ea909b4666f5` (65 de grupuri).
- Licența Wikipediei pentru CM-O / CM-C: recitită de Laborator (27 dec 18:13), GFDL 1.3 + CC BY-SA 4.0 — închis.

## Ce vine în hub — doar numere
`numaratori.json` (câți itemi pe parte, câți scoși la fiecare filtru), suma lui `itemi_cm.jsonl`, rândul „bucăți proprii
rămase”, nota (`bpb` pe parte, numărul de itemi). **Niciodată** `itemi_cm.jsonl`, replici, întrebări sau răspunsuri.
