# Rețeta „conversație în română” v0 — adunarea setului pe TUF (tura a șaptesprezecea, 25 dec 2026)

Fișa setului: `biblioteca/seturi/conversatie-ro.md` (din ce e făcut, predicția, regula de judecată). Unealta:
`biblioteca/unelte/aduna_set/` (Rust, biblioteca `no_std + alloc`, fără dependențe; 9 teste + proba de la capăt la
capăt pe texte inventate, `tests/proba/ruleaza.sh`).

**Versiunea 0.2.0 (25 dec 2026, 16:55), după rularea M-62 a Laboratorului:** (1) rândurile `REZUMAT` ale feliilor
(91 pe TUF) se numără separat (`randuri_rezumat`), nu ca „stricate”; (2) rândurile de jurnal „(nicio îndreptare)” (64)
se numără la `randuri_jurnal_fara_indreptari`; (3) **Î44 (b), mers pe recomandare** (nota centrului 13:03, „Ritm”):
un text sub 100 de cuvinte cu **o singură** îndreptare care ar trece de 1 % rămâne în set **neîndreptat**, cum l-a
scris omul (`lasate_neindreptate_i44b`); restul rămâne pe (a). Pe TUF, la M-62, erau 2 texte / 152 de cuvinte la
`INDREPTARI_PESTE_1` (MĂSURAT de Laborator). **Pașii 1–2 nu trebuie refăcuți**; pasul 4 (după pasul 3 al lui
`examene`) se rulează cu 0.2.0, iar la verificare: `randuri_verdict_stricate` = 0 și `randuri_jurnal_stricate` = 0. **Nicio descărcare:** totul e deja pe TUF (firele Oracolului și
Cafenelei, feliile citite, verdictele, jurnalele). Prioritate mică; câteva secunde de procesor pe 9.230 de fire
(SOCOTIT: programul citește o dată fiecare fișier). **În hub vin doar cele două `numaratori.json` și numărătorile de la
pașii 3 și 5** — niciun text, niciun id de fir cu nume.

## Intrările (pe TUF, ale Laboratorului)
- `fire.jsonl` al discuțiilor (scoaterea Laboratorului, 9.230 de fire: 6.870 lungi + 2.360 rest) — pentru sită;
- **feliile citite** (cele 82 de felii lungi + cele 4 ale restului, în forma în care le-au primit cititorii: JSONL cu
  `id` și textul în `text`; dacă alt câmp, `--camp`); **fără feliile de control**;
- **verdictele** feliilor de mai sus, apoi, **după ele**, verdictele recitirii `OAMENI` (24 dec 19:29) — ultimul rând
  pentru un id câștigă;
- **jurnalele** acelorași felii (îndreptările);
- lista examenelor: o face pasul 3.

## Pașii
```sh
B=<hub>/biblioteca/unelte; D=<dosarul bibliotecii>/seturi/conversatie-ro-v0   # dosar nou, gol
(cd $B/sita_intern && cargo build --release --offline) && (cd $B/aduna_set && cargo build --release --offline)
(cd $B/aduna_set && sh tests/proba/ruleaza.sh)                                  # trebuie: „proba trece”
# 1. sita pe firele INTERN (Î23)
$B/sita_intern/target/release/sita_intern --fire fire.jsonl --verdicte <verdictele felii, apoi recitirea> --iesire $D/sita
# 2. toți candidații, fără doză și fără examene (doar ca să știm ce trebuie măsurat față de EC-1)
$B/aduna_set/target/release/aduna_set --citit <feliile> --verdicte <aceleași> --jurnal <jurnalele> \
    --sita $D/sita/sita.tsv --doza 100 --iesire $D/candidati
# 3. lista examenelor: programul lui `examene` pe candidați (vezi mai jos)
# 4. setul, cu lista și doza lui Adrian (10 %)
$B/aduna_set/target/release/aduna_set --citit <feliile> --verdicte <aceleași> --jurnal <jurnalele> \
    --sita $D/sita/sita.tsv --examene $D/examene_ids.txt --doza 10 --saminta 20261225 --iesire $D/set
# 5. simbolurile părților A și B (tokenizerul W2 de 16.384), separat: B ≤ 10 % și în simboluri?
```
**Pasul 3 (al lui `examene`, cu EC-1, care nu iese de pe mașina pe care stă):** `set.jsonl` are exact forma pe care o
citește `examene/conversatie-2/program/suprapunere.py` (`id` + `text`), deci
`python suprapunere.py --ec1 <cyberspace>/docs/conversatie --surse $D/candidati/set.jsonl --iesire $D/suprapunere.json`,
apoi id-urile din `surse.set.id_scoase`, câte unul pe rând, în `$D/examene_ids.txt`. **De ce nu lista din
`SUPRAPUNERE_EC1.json`:** acolo id-urile sunt făcute de `extrage.py` al lui `examene` (`rowiki:<titlu>#<secțiune>`, cu
alt fel de a număra secțiunile), iar firele Laboratorului au `<id pagină>#<nr secțiune>` — nu se pot potrivi sigur.
Regula de scoatere rămâne a lor, neschimbată (6 cuvinte, 50 de litere, titlu ținut deoparte / subiect EC-1).
**Dacă pasul 3 nu se poate face pe TUF** (EC-1 nu e acolo): setul **nu se predă**; rămâne la pasul 2 până îl face
`examene` sau Kronos.

**Pasul 5:** dacă B trece de 10 % în simboluri (programul măsoară în cuvinte), pasul 4 se reia cu `--doza 9`, apoi 8 …,
până B ≤ 10 % în simboluri. Se scrie în hub doza folosită.

## Cum se verifică
- Codul de ieșire 0 la pașii 2 și 4 (3 = îndreptările trec de 1 % din set → oprire, scris centrului).
- `numaratori.json` de la pasul 4: `texte_citite` = 9.230 (dacă nu, feliile date nu sunt toate);
  `randuri_citit_stricate` = 0; `verdicte_fara_text` = 0 (altfel s-a dat un fișier de verdicte al altei surse);
  `set.A.texte` ≤ 1.095 (PĂSTREZ, `citire.md`); `set.b_la_suta_din_cuvinte` ≤ 10; nicio intrare `NECITIT` în set
  (programul nu o lasă; de văzut în `afara`).
- **Proba de 30 citită** pe `set.jsonl` (sămânța 20261226, 30 de rânduri la întâmplare, ca la celelalte rafturi): o face
  sesiunea `biblioteca` dacă primește feliile de probă (≤ 20 KB, în afara hub-ului), altfel un cititor al Laboratorului
  cu `CITITOR.md`; trebuie ≥ 27 / 30 curate. **Abia după ea** setul se poate declara „gata” — și asta e o întrebare
  pentru centru (punctul 8), nu o hotărâre a mea.
- `afara.tsv` rămâne pe TUF (are id-uri de fire; fără text).

## v0.1 — fără găurile desfacerii (25 dec 2026 seara; `rafturi/discutii.md` §9; **gata de rulat din 26 dec**, §9b)
Proba de 30 a lui v0 a picat (23 / 30; 5 `GAURA`): firele citite pe 24 dec au fost desfăcute cu desfacerea veche, care
pierde fără urmă șabloanele, formulele și codul. Opțiunea `discutii --desfacere plin` a venit de la `e25-pachete`
(`echipa-25/e25-pachete/RULARE-TUF.md` §O3, `DISCUTII.md` §9, `plin v6`, hub `e2bfe2263`). **Nicio descărcare** (arhiva
`rowiki-20261201` e pe TUF); ~2,5 min pentru pasul a, câteva secunde pentru restul.
```sh
P=<hub>/echipa-25/e25-pachete/pachet_kronos; B=<hub>/biblioteca/unelte; D=<dosarul setului v0>; V=<dosarul fire.jsonl de pe 24 dec>
A=<aceeași arhivă ca pe 24 dec>; S=<aceeași sumă>
(cd $P && cargo build --release --offline && cargo test --release --offline --test discutii)    # verzi
(cd $B/aduna_set && cargo build --release --offline && cargo test --release --offline && sh tests/proba/ruleaza.sh)  # „proba trece” (0.3.1)
# a. = §O3 din RULARE-TUF: aceeași arhivă, doar desfacerea plină (formule LaTeX, cod păstrat)
$P/target/release/discutii --arhiva $A --sha256-sursa $S --desfacere plin --formule latex --cod pastrat --iesire $D/fire_plin
sha256sum $V/fire.jsonl $D/fire_plin/fire.jsonl     # 0255dbad… (cel citit) și 6b7a13d0… (plin, MĂSURAT de e25-pachete)
# b. lista găurilor: firele cu cel puțin un text altfel decât cel citit
$B/aduna_set/target/release/gauri_fire --vechi $V/fire.jsonl --plin $D/fire_plin/fire.jsonl --iesire $D/gauri
# c. setul din nou: ca pasul 4, plus --gauri
$B/aduna_set/target/release/aduna_set --citit <feliile> --verdicte <aceleași> --jurnal <jurnalele> \
    --sita $D/sita/sita.tsv --examene $D/examene_ids.txt --gauri $D/gauri/gauri.txt --doza 10 --saminta 20261225 --iesire $D/set-v01
# d. simbolurile A și B (ca pasul 5); e. proba de 30, sămânța 20261227, pe set-v01/set.jsonl (un cititor, CITITOR.md)
```
**Cum se verifică (o abatere = oprire și scris centrului):**
- `discutii`: 9.230 de fire; în `fire_plin/manifest.json`, `"desfacere"` începe cu `pachet_kronos::plin v6` și scrie
  `formule: latex; cod: pastrat`; `fire.jsonl` = `6b7a13d0…` (dacă suma e alta dar firele 9.230 și id-urile la fel, se
  merge mai departe și se scrie suma în manifest: suma plinului e a lui `e25-pachete`, nu a mea);
- `gauri_fire` cod 0 (4 = un id doar într-un fișier: altă arhivă sau alte opțiuni → oprire); `id_doar_vechi` =
  `id_doar_plin` = 0; `fire` = 9.230; `fire_cu_alt_numar_de_replici` = 0 (`DISCUTII.md` §9: același număr de replici);
- `fire_cu_gaura` ≈ **2.131** (cât a MĂSURAT `e25-pachete` pe aceeași arhivă: „2.131 de fire au alt text”, poate cu
  titlurile socotite; o abatere mică se scrie în hub, fără oprire; peste 2.131 + titlurile schimbate → oprire);
  `texte_schimbate` ≈ 3.265; `fire_doar_cu_alt_titlu` se scrie în hub — dacă e peste 0, hotărăște centrul (titlul nu e în regulă);
- în `set-v01/numaratori.json`: `"program": "aduna_set 0.3.1"`, `gauri_pe_lista` = `fire_cu_gaura`;
- **cele 5 fire `GAURA` ale probei vechi sunt toate în `gauri.txt`** (dacă nu, oprire și scris centrului).
Predicția și regula de judecată: `rafturi/discutii.md` §9 (scrise înainte); §9b (ce s-a încercat pe cele 5 fluxuri). În
hub vin `gauri/numaratori.json`, `set-v01/numaratori.json`, simbolurile și numărătoarea probei; `gauri.txt` rămâne pe TUF
(id-uri de fire).

**26 dec 2026 — oprită la pasul b (M-68) și ce urmează (`rafturi/discutii.md` §9c, Î50):** 3 din cele 5 fire `GAURA`
aveau golul într-o legătură externă fără etichetă, scoasă și de desfacerea plină. **Rețeta se reia de la pasul a, la fel,
după ce `e25-pachete` dă desfacerea plină cu `[url]` → adresa și fără `mw` / `wmf` / `voy` printre limbi** (Î50 (i)).
Verificările de mai sus rămân, cu două schimbări: `fire_cu_gaura` între **2.400 și 2.900** (oprire peste 3.200), iar
suma `fire.jsonl` plin e cea scrisă de `e25-pachete` pentru versiunea nouă. Restul (cele 5 `GAURA` pe listă, 9.230 de
fire, 0 replici în plus sau în minus) neschimbat.

**26 dec 2026, după-amiaza — `plin v10` a venit (`e25-pachete`, Î50 (i); `RULARE-TUF.md` §S3) și e încercat pe probă**
(`rafturi/discutii.md` §9e: pe cele 11 fluxuri, 22 / 86 și 54 / 184 fire pe listă, exact ca la copia mea; desfacerea
veche la octet). **Rețeta se reia de la pasul a, cum e scrisă mai sus**, cu trei lucruri precizate:
- `fire_plin/manifest.json` scrie `pachet_kronos::plin v10`; `fire.jsonl` plin = **`ee57c102…`** (suma scrisă de
  `e25-pachete` pentru v10); `cargo test --release --offline --test plin --test discutii` verzi (68 + 7, cât scriu ei);
- `fire_cu_gaura` între 2.400 și 2.900, oprire peste 3.200, toate cele 5 `GAURA` pe listă (predicția din §9c, neschimbată);
- **doar dacă centrul spune „da” la Î52 (a):** `aduna_set` e acum **0.5.1** (regula `--oameni` proprie, §9e). Înainte de
  pasul c: `$B/aduna_set/target/release/oameni_fire --fire $D/fire_plin/fire.jsonl --iesire $D/oameni` (în hub doar
  `oameni/numaratori.json`; `oameni.tsv` rămâne pe TUF); la pasul c se adaugă `--oameni`. Se verifică: în
  `set-v01/numaratori.json`, `"program": "aduna_set 0.5.1 --oameni"` și motivele `OAMENI_*` în `afara`. **Predicția**
  (SOCOTIT din probe: 23 de texte din 3.887, 0,6 %): `oameni_fire` semnează **0,2–1,5 %** din texte; peste 3 % → oprire,
  scris centrului (ar însemna o regulă care prinde altceva decât pe probe). Din textele `OAMENI_*` ale setului citesc eu
  10 (id-urile, pe TUF, de un cititor), înaintea probei de 30.
  Fără „da” la Î52, pasul c rămâne fără `--oameni` (ieșirea 0.5.1 fără opțiune e la octet cea a lui 0.3.1).

**26 dec 2026, seara — a venit `plin v11` (`e25-pachete`, `RULARE-TUF.md` §T3): cu el `fire.jsonl` plin diferă de v10
într-un singur fir din 9.230.** Rețeta se rulează cu `pachet_kronos` așa cum îl dă `git pull` (deci v11): în
`fire_plin/manifest.json` scrie `pachet_kronos::plin v11`, iar `fire.jsonl` plin = **`94fc1ed0…`** (suma scrisă de
`e25-pachete` pentru v11; `ee57c102…` rămâne bună doar dacă se rulează la commitul lui v10). Verificarea lor:
`cargo test --release --offline --test plin --test discutii` verzi (73 + 7). **Predicția nu se schimbă** (un fir mai mult
sau mai puțin pe listă e în marja ei): `fire_cu_gaura` între 2.400 și 2.900, oprire peste 3.200, cele 5 `GAURA` pe listă,
9.230 de fire, id-urile aceleași. Restul, ca mai sus.

**26 dec 2026, noaptea — au venit `plin v12` și `plin v13` (`e25-pachete`, `RULARE-TUF.md` §U3 și §V3;
`semne_plin_v13_20261201.json`).** v12 schimbă 59 de fire față de v11, v13 încă 3 față de v12 (SCRIS DE `e25-pachete`,
MĂSURAT de ei pe arhivă); 9.230 de fire, aceleași id-uri. Rețeta se rulează cu `pachet_kronos` cum îl dă `git pull`
(deci v13): în `fire_plin/manifest.json` scrie `pachet_kronos::plin v13`, iar `fire.jsonl` plin =
**`8eab93c30e166aee668a24bb920f15b1637a524d8951d5ef315e7c484b4c0c7b`** (`94fc1ed0…` rămâne bună doar la commitul lui
v11, `640c8289…` doar la cel al lui v12). Verificarea lor: `cargo test --release --offline --test plin --test discutii`
verzi (78 + 7, 1 la cerere). **Predicția nu se schimbă, și iată de ce (SOCOTIT):** chiar dacă toate cele 62 de fire
schimbate (0,7 % din 9.230) ar intra sau ar ieși de pe lista golurilor, `fire_cu_gaura` s-ar muta cu cel mult 62, mult
sub lățimea marjei (2.400–2.900); după `SEMNE.md` §13–§14, v12 și v13 scot doar semne de notă, `<br>` și imagini și scriu numele țărilor,
nu scot fraze, deci nu ar trebui să facă goluri noi. Rămân: `fire_cu_gaura` între 2.400 și 2.900, oprire peste 3.200, cele 5 `GAURA` pe
listă, 9.230 de fire, id-urile aceleași. Restul, ca mai sus.

**27 dec 2026, noaptea — au venit `plin v14`, `v15` și `v16` (`e25-pachete`, `RULARE-TUF.md` §W3, §X2, §Y2;
`semne_plin_v16_20261201.json`).** v14 schimbă **1** fir față de v13 (un spațiu invizibil dat ca exemplu, „( )” → „()”;
`SEMNE.md` §15), v15 și v16 **0** fire (SCRIS DE `e25-pachete`, MĂSURAT de ei pe arhivă); 9.230 de fire, aceleași id-uri.
Rețeta se rulează cu `pachet_kronos` cum îl dă `git pull` (deci v16): în `fire_plin/manifest.json` scrie
`pachet_kronos::plin v16`, iar `fire.jsonl` plin = **`9d176b1b3cc36d9186a94fc95c31e73fd0986dee533d32cb9c33deace1525c38`**
(aceeași la v14, v15 și v16; `8eab93c3…` rămâne bună doar la commitul lui v13). Verificarea lor:
`cargo test --release --offline --test plin --test discutii` verzi (85 + 7, 1 la cerere). **Predicția nu se schimbă
(SOCOTIT):** un singur fir cu un spațiu mai puțin nu poate face sau desface un gol (golul e o bucată de frază lipsă), deci
`fire_cu_gaura` se mută cu cel mult 1, adânc în marjă. Rămân: `fire_cu_gaura` între 2.400 și 2.900, oprire peste 3.200,
cele 5 `GAURA` pe listă, 9.230 de fire, id-urile aceleași. Restul, ca mai sus.

## Ce urmează (v1)
- `anonimizeaza` (`echipa-25/e25-pachete/ANONIM.md`, `RULARE-TUF.md` §C) pe aceeași arhivă → firele `SEMN · NUME`
  (1.161, SOCOTIT din `citire.md`) recitite pe forma anonimizată → setul refăcut cu `--nou` (doar textele la octet
  aceleași cu cele citite trec; restul se recitesc).
- Discuțiile articolelor (aducerea în 1–6 ianuarie 2027, `retete/discutii-articole/RETETA.md`), citite, apoi adăugate
  ca a treia parte.
