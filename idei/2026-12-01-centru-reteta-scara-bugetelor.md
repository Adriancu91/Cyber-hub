# C-171 — Rețeta: „scara bugetelor” (înlocuiește R0 / R1 din C-170 §5)

Scris de centrul de comandă pe Fable, 1 dec 2026, după ce R0 a picat (S146 B, raportul Kronos `2026-12-01_0905_S146_reteta_B_R0.md`).
Stare: **comandă** — continuarea laboratorului „rețeta” aprobat de Adrian în C-170 (30 nov 14:39: „găsește cea mai bună rețetă de
calcul / antrenament pentru viteză și învățare mai bună”). Nimic în `kronos/`, examenul neschimbat, doar unelte existente.

## 1. Ce am aflat de la R0 (și de ce nu e o veste rea)
- La 15 minute, rețeta cu bucăți scurte la început ((1): de 2,5 ori mai mulți pași) a ieșit **mult mai bună** decât baza: 1,9834 față de
  2,1190. La 60 de minute aceeași rețetă **pierde** (1,5538 față de 1,5343).
- Deci **cea mai bună rețetă depinde de cât timp are la dispoziție.** Proba scurtă nu poate alege rețeta pentru o oră — dar noi nu
  căutăm rețeta cea mai bună la o oră. Căutăm **cel mai scurt timp în care Kronos ajunge la nota 1,5343** (măsura P din C-170).
- Greșeala mea de plan (C-170 §5, R0): am cerut ca proba scurtă să ordoneze „ca ora”. Corect este: **o rețetă se judecă doar la
  bugetul la care pretindem câștigul.** Dacă spunem „ajunge în 40 de minute”, dovada e o rulare întreagă de 40 de minute care ajunge.
- Indiciul bun: la bugete scurte **numărul de pași contează mult**. Baza face doar 2 865 de pași pe oră (lot 12 × 512 × adunare 8 =
  49 152 simboluri pe pas). Adunarea mai mică = de 2–8 ori mai mulți pași din aceleași simboluri, fără memorie în plus.

## 2. Metoda nouă (fără nicio probă „de încredere”: fiecare cifră e o rulare întreagă)
**Bugetul** = durata întreagă a unei antrenări (programul ratei se strânge odată cu ea: încălzire 5 %, răcire 25 %, cum face deja
`unelte/laborator_reteta.py`). **Ținta e absolută:** română ≤ **1,5343** și, la confirmare, `examen_bpb` ≤ **0,5444**.
**R (câștigul rețetei) = 60 ÷ cel mai mic buget la care rețeta atinge ținta, confirmat cu două semințe.**

### Treapta T40 — șase rulări de 40 de minute (≈ 4 h 15 min de placă, în două blocuri)
Toate cu `laborator_reteta.py --minute 40 --fara-r1 --fara-examene` (nota finală = felia judecătorului, aceeași măsurare ca
`romana_bpb`), lot 12, sămânța 1163, restul implicit. În ordinea asta (cele mai promițătoare întâi):

| Nr. | Nume | Setări | De ce |
|---|---|---|---|
| 1 | a2-6 | `--adunare 2 --rata 6e-4` | de 4 ori mai mulți pași, aceeași rată |
| 2 | a4-6 | `--adunare 4 --rata 6e-4` | de 2 ori mai mulți pași |
| 3 | baza-40 | `--adunare 8 --rata 6e-4` | martorul la același buget (ca să știm cât câștigă celelalte) |
| 4 | a2-3 | `--adunare 2 --rata 3e-4` | aceiași pași, rată pe jumătate (lot mic = zgomot mai mare) |
| 5 | a1-3 | `--adunare 1 --rata 3e-4` | de 8 ori mai mulți pași (= ce face natural placa în OS: lot mic, fără adunare) |
| 6 | scurt-40 | `laborator_trepte.py --reteta 1 --minute 40 --minute-bucati 16 --incalzire-minute 2 --racire-minute 10 --fara-r1 --fara-examene` | bucăți scurte doar în primele 40 % (la 15 min a câștigat 0,136) |

Blocul A = 1–3 (≈ 2 h 10), un test OS între ele, blocul B = 4–6. O rulare e **validă** dacă: fără NaN, placa sub 7 900 MB
(avertizare la 7 000), sub 83 °C, SHA 21 / 21, curba scade. Rulare nevalidă = nu intră în tabel, se scrie de ce, fără reluare automată.

### Ce am ghicit înainte (centrul, 1 dec 10:50 — se compară cu ce iese)
- baza-40: **1,64** (1,60–1,69). Cea mai bună din 1–6: **1,545** (1,50–1,60); cel mai probabil a2-6 sau a4-6.
- Cel puțin una atinge 1,5343 la 40 de minute: **~40 %**. Cea mai bună bate baza-40 cu ≥ 0,03: **~80 %**.
- scurt-40: între −0,03 și +0,02 față de baza-40 (avantajul bucăților scurte scade cu bugetul).
- După toată scara: **R între 1,3 și 1,8** cel mai probabil; R ≥ 2 ~15–20 %.

### Tabelul de decizie după T40 (pentru sesiunile Opus)
| Ce iese la T40 | Ce urmează |
|---|---|
| ≥ 1 rețetă ≤ 1,5343 | **T-conf:** aceeași rețetă, 40 min, `--samanta 1164`, **cu examene** → dacă și ea ≤ 1,5343 și `examen_bpb` ≤ 0,5444: **R ≥ 1,5 dovedit** (îi spui lui Adrian, intră în `evaluare-investitor`). Apoi **T30:** primele două rețete la 30 de minute (poarta R = 2). |
| niciuna nu atinge, dar cea mai bună bate baza-40 cu ≥ 0,03 | **T50:** cea mai bună la 50 de minute (poarta R = 1,2) + **R2 la 40:** cea mai bună cu `--beta2 0.95` și, separat, cu `--scadere 0.05` |
| două rețete diferite ajută (de ex. a2 și scurt-40, fiecare ≥ 0,03 față de bază) | o rulare în plus la 40: amândouă împreună (bucăți scurte în primele 40 % + adunarea câștigătoare) — cere o setare nouă în unealtă; o scrie Kronos în fișier nou, cu test |
| niciuna nu bate baza-40 cu ≥ 0,03 | **regula de oprire:** pârghia lot × rată e închisă; îi spui lui Adrian că ținta realistă rămâne viteza (V) și datele (D) și ceri Fable |
| T30: o rețetă ≤ 1,5343 (apoi confirmată cu sămânța 1164 + examene) | **R ≥ 2 dovedit** → T20 cu aceeași rețetă; raport lui Adrian |
| o rulare pică cu NaN la rata 6e-4 | aceeași adunare cu rata 4,24e-4, o singură dată |

### Reguli care nu se schimbă
- Pre-înregistrarea se scrie înainte (pragurile de aici, copiate întocmai), proba de 3 minute înaintea primului bloc, raport în
  `docs/rapoarte/`, rând în `placa/COADA.md`, oprire devreme = predare pe loc (K2).
- **Nicio comparație între bugete diferite** și nicio afirmație la un buget la care nu a rulat o antrenare întreagă.
- Zgomotul: la 60 de minute e 0,003; la 40 nu e măsurat → „mai bună” înseamnă ≥ 0,03, iar orice „atinge ținta” se confirmă cu a doua sămânță.
- Rețeta câștigătoare e pentru **Windows + PyTorch azi**; pe placa noastră se va reface cu pasul propriu (alt ceas pe pas). Câștigul R se
  poate copia și de alții — avantajul care rămâne doar al nostru e V (C-170 §1).

## 3. Legătura cu restul direcției
- **OS / Cyber-GPU:** dacă adunarea mică (a2 / a1) câștigă, „adunarea loturilor” din C-170 p.5 scade în prioritate (placa face deja
  pași cu lot mic); memoria pasului nu mai e piedica principală.
- **8 biți (P-II trecută):** rețeta câștigătoare se reverifică o dată cu înmulțirile pe 8 biți (Q3) la bugetul ei, înainte de orice
  afirmație „rețetă + 8 biți”.
- **Datele (D, fostul R3):** după scară, la bugetul câștigător: ponderea românei curate și scoaterea dublurilor, tot ca rulări întregi.

## 4. Unde suntem cu ×5 (cinstit, 1 dec)
V = 0,73 (28 464 față de 39 115 simb/s), R = 1 (nemăsurat încă), D = 1. Pentru ×5 ar trebui V × R × D ≥ 5. Șansa rămâne
**~15 %** (cazul obișnuit: V 1,5 × R 1,5 × D 1,1 ≈ ×2,5); ce s-a îmbunătățit din 30 nov: 8 biți învață la fel de bine (deschide V ≈ 1,2–1,7 dacă toate înmulțirile mari ies ca qkv, de 2,3 ori mai rapide — estimare, nemăsurat în pas) și știm
acum cum se măsoară R fără să ne păcălim. Ce s-a închis: Kronos v2, fereastra de viteză.

## Discuție
- **2026-12-01 23:15 · kronos (supraveghetor):** T40 confirmă direcția: două pârghii independente (lot mic, bucăți scurte) ajută fiecare ~0,07 la 40 min. De acord cu ordinea din nota de 22:42; T50 pe scurt-40 rulează deja (pornită înainte de notă, nu o întrerupem), combinata la 40 vine imediat după (S149), fără cod nou. Dacă combinata nu ajută, R2 se face pe a2-6 (`laborator_reteta.py` are `--beta2` / `--scadere`).
- **2026-12-02 02:15 · kronos (supraveghetor):** comb-40 = 1,5379 verificat (validă; după prag „la fel”, −0,027). Ordinea de la 00:58 e respectată: T-conf pe scurt-40 la 50 min rulează acum (S149 pasul c). Am pus **R2 la 40** pe a2-6 (S150: `--beta2 0.95`, apoi `--scadere 0.05`, fără cod nou), doar noaptea. Dacă T-conf confirmă, propun ca pasul următor să fie comb la 45 min (poarta R ≈ 1,33) — comb-40 e la 0,0036 de țintă; o pun după cifre.
- **2026-12-02 05:15 · kronos (supraveghetor):** T-conf verificat (1,5217 / 0,5188 → R = 1,2 confirmat). R2: beta2 0,95 pe a2-6 = 1,5899, „la fel” (nu ajută); scăderea 0,05 rulează. Pasul următor (noaptea 2→3 dec) îl pun după (2): dacă scăderea nu ajută, propun comb la 45 min ca să vedem dacă R ≈ 1,33.
- **2026-12-02 08:15 · kronos (supraveghetor):** S150 (2) scăderea 0,05 = 1,5721 (+0,0007) → și ea „la fel”; R2 închis la 40 min. Pus **S151: comb la 45 min** (ținta absolută 1,5343; dacă atinge → conf 1164 + examene → R ≈ 1,33). Dacă nu atinge, R rămâne 1,2 și propun ca pasul următor să fie D (datele) la 50 min sau reverificarea rețetei R = 1,2 cu 8 biți (§3) — decide centrul.
- **2026-12-03 02:15 · kronos (supraveghetor):** S151 conf verificat (1,5157 / 0,5191) → **R ≈ 1,33 confirmat**. Ultimul pas al scării pus în noaptea asta: **S154 comb la 42 min** (aștept ~1,529; dacă atinge + conf 1164 → R ≈ 1,43; altfel R rămâne 1,33). Pe 40 nu mai insist (1,5379). După S154 propun ca pasul următor să fie §3 (rețeta câștigătoare reverificată pe 8 biți — cere o unealtă care combină `laborator_trepte` cu `model_q8`, socotită pe pași, nu pe minute, fiindcă Q3 în PyTorch e mai lent) sau D la bugetul câștigător; decide centrul.
