# Rețeta `legi-ue` v1 — actele UE în română din DGT-Acquis (B4; Î9, Î55) — **DE RULAT PE TUF după verificarea centrului**
Scrisă de sesiunea `biblioteca`: ciorna 26 dec 2026, v1 27 dec 2026 (tura a douăzeci și noua), după „da”-ul centrului la
Î55 (27 dec 07:06: (1)(a), (2) „nu”, (3)(a)–(d)). Fișa: `rafturi/legi.md` §10–§11; catalog 9.3; manifestul
`manifeste/legi-ue-dgt.json`. Raft separat **„drept UE (traducere oficială)”**, niciodată pe treapta 1, în niciun set fără
hotărârea lui Adrian; eticheta anului pe fiecare act, „niciodată legea de azi” (Î21).

## 1. Sursa și licența
- Pagina: `https://joint-research-centre.ec.europa.eu/language-technology-resources/dgt-acquis_en` (citită 26 dec 2026;
  recitirea din 27 dec n-a mers — unealta de citire n-a primit voie la timp; nimic nu arată o schimbare): cesiune gratuită
  „for all kinds of use” după Decizia Comisiei din 12 dec. 2011 (JO L 330/39). **Lângă date și în fișa setului:** adresa de
  mai sus, data ultimei actualizări a fișierelor (15 mar. 2024, antetul serverului) și mențiunea „datele DGT-Acquis sunt
  proprietatea Comisiei Europene”.
- `robots.txt` al serverului de fișiere răspunde 403: centrul a spus „da” la aducerea celor două arhive legate pe pagina
  JRC (Î55 (1 a)). Doar aceste două adrese, o singură dată, cu pauză între ele:

| fișier | adresa | octeți | SHA-256 (MĂSURAT 27 dec, aducerea de probă) |
|---|---|---|---|
| `data.ro.txt.zip` | `https://wt-public.emm4u.eu/Resources/DGT-Acquis-2012/data.ro.txt.zip` | 96.284.001 | `211957b9da82ff65e04d3f406750ea38233f8cb45370b5fb9a2ca2df379aecd0` |
| `data.a1.txt.zip` | `https://wt-public.emm4u.eu/Resources/DGT-Acquis-2012/data.a1.txt.zip` | 840.278 | `f3f26c396d5ed0d75ef19c88bc9d50e6294cdf7c8914d5c2b909486d04a02c70` |

Înăuntru câte un singur fișier: `data.ro.txt` (427.121.092 o., `20317a33…6bb`) și **`a1.txt`** (nu `data.a1.txt`;
99.415.146 o., `7fadb8b9…8c7`). Altă sumă → oprire, scris centrului.

## 2. Pașii (pe TUF; `H` = hub-ul la commitul acestei rețete; `D` = un dosar nou, gol, al bibliotecii)
```sh
cd $D && curl -fsS -o data.ro.txt.zip <adresa 1> && sleep 10 && curl -fsS -o data.a1.txt.zip <adresa 2>
sha256sum data.ro.txt.zip data.a1.txt.zip            # = tabelul de sus
unzip -q data.ro.txt.zip && unzip -q data.a1.txt.zip && sha256sum data.ro.txt a1.txt
cd $H/biblioteca/unelte/dgt_acquis && cargo build --release --offline && cargo test --release --offline   # 12 teste verzi
./target/release/dgt_acquis --ro $D/data.ro.txt --a1 $D/a1.txt --iesire $D/ue --persoane --serii l       # ~15 s
python3 -I $H/biblioteca/retete/legi-ue/martor/dgt_martor.py $D/data.ro.txt $D/a1.txt $D/ue-martor --persoane --serii l  # ~1 min
for f in docs.jsonl afara.tsv numaratori.json; do cmp $D/ue/$f $D/ue-martor/$f; done                      # la fel
sha256sum $D/ue/*                                    # = §3
```
Memorie: sub 1 GB (martorul ține fișierele în memorie: ~2 GB; dacă TUF e ocupat, martorul se poate sări — sumele din §3 îl
înlocuiesc). În hub vin doar `ue/numaratori.json` și sumele. `docs.jsonl` rămâne pe TUF.

## 3. Ce trebuie să iasă (MĂSURAT aici, 27 dec 2026, unealta 0.2.0 = martorul, la octet)
| fișier | octeți | SHA-256 |
|---|---|---|
| `ue/docs.jsonl` | 163.399.044 | `b7ed29742a919a824a6bcf31f09e0185b0907e4d91922d95f1d1d0daefd23bf9` |
| `ue/afara.tsv` | 2.787.834 | `562892c0d9326d656fcd2b5bcae1afc8c32f0e8b4a8e134dfab58195becbbaf7` |
| `ue/numaratori.json` | 594 | `57ff8234df966d521c6f72646209e02e919281a56de209f204dd51293de8af4c` |

**Raftul: 15.436 de acte din seria L, 22.340.464 de cuvinte** (2004–2011). Ies: 57.520 din alte serii (C, CE, CA),
1.596 cuprinsuri, 23.679 sub 100 de cuvinte, 877 cu liste de persoane, 478 care nu sunt proză românească, 67 de dubluri și
2.508 acte-șablon repetate. Îndreptări de așezare și codare: 21.970 de titluri dublate scoase, 39.997 de titluri lipite
despărțite, 10.907 rânduri de formulă în alte limbi scoase (53.487 de cuvinte), 629.992 de litere cu sedilă aduse la
virgulă (numărate pe toate seriile).

## 4. Regulile (scrise în `unelte/dgt_acquis/src/lib.rs`, aceleași în martor; primul motiv câștigă)
Îndreptări, în ordine, înaintea motivelor (niciun cuvânt nu se rescrie): **DA12** sedilă → virgulă (ş ţ Ş Ţ → ș ț Ș Ț);
**DA9** titlul dublat (primul paragraf = rândurile de titlu de după el, lipite); **DA10** titlul unui articol lipit de text
(„vigoarePrezentul”) → capăt de paragraf, doar înaintea unui cuvânt care deschide ≥ 50 de paragrafe în rulare (numele de
firme lipite rămân); **DA11** rândurile formulei de încheiere și semnare scrise în celelalte limbi ale UE (scurte, fără
nicio literă sau cuvânt românesc, cu ≥ 10 semne de formulă în ±12 paragrafe) ies; rândurile românești rămân.
Motive (ies documente întregi, scrise în `afara.tsv`): **SERIE** (doar L — Î55 (3 a); în date nu există LM), **CUPRINS**
(`-toc`), **SCURT** (< 100 de cuvinte), **PERSOANE** (tiparele: data / locul nașterii, pașaport, „privind numirea”, „de
numire a” — Î55 (3 b)), **NU_E_PROZA_RO** (< 12 % cuvinte de legătură românești: acte lăsate în altă limbă, liste de
specii sau de coduri), **DUBLURA** (același text), **APROAPE_DUBLURA** (același act-șablon cu alte cifre și date: cheia
fără cifre, fără numele lunilor și fără ultimele două paragrafe).

## 5. Predicția (scrisă ÎNAINTE, în ciornă) și ce a ieșit
| | prezis | măsurat |
|---|---|---|
| `randuri` | 4.900.254 | **4.900.254** ✓ |
| `randuri_ro_goale` | 20–50 % | **45,6 %** ✓ |
| `reluate` | 0 | **0** ✓ |
| cuvinte (toate seriile, unealta 0.1.0) | 30–90 mil. | **56,95 mil.** (50,81 scrise + 6,14 afară) ✓ |

## 6. Proba citită și ce urmează
Șase probe de câte 30 (pe bucăți: început, trei locuri din mijloc, sfârșit), regulile îndreptate între ele; ultima:
**29 / 30 curate** (1 cu un cuvânt lipit), 0 bănuieli de traducere automată (`MASINA`), 0 altă limbă. Pe larg:
`rafturi/legi.md` §11. **„Gata” e cerut centrului: Î57** (și semnăturile demnitarilor). După „gata”: `PREDARE → kronos`
pentru raftul separat; seria C doar după o probă separată, mai târziu (Î55 (3)).
