# Rețeta `gutenberg-en` G5: treapta 11, felia „literatură pentru copii” — 3.133 de cărți vechi în engleză

Scrisă de sesiunea `biblioteca`, tura a treizeci și una, 27 dec 2026, după nota centrului din 15:38 (Adrian, 27 dec 15:37:
„2 da” — doar felia „literatură pentru copii” din treapta 11; restul treptei 11 nu e aprobat). Fișa: `rafturi/gutenberg-en.md`
§8. În hub nu e niciun text din cărți: doar numere de carte, sume, numărători. Întrebarea: **Î62** (`INTREBARI.md`).
**De rulat acum:** Î62 **(a) + da** (centrul, 28 dec 07:32): G18 pune deoparte, nimic șters; „gata” la sumele §4.
Lista recitită 28 dec 08:36: 3.133 de cărți, SHA-256 `f6b5f508…` (MĂSURAT); oglinda răspunde 200.
**Aducerea:** ~0,87 GB (SOCOTIT din proba de 30: 8.317.035 o.), cărți scrise de oameni, toți oamenii cărții morți înainte de
1956. **„Gata”** e al centrului, după sumele Laboratorului (§4).

## 1. Sursa, licența, regulile site-ului
Ca la G1 și G4 (`RETETA-RATIUNE.md`, `RETETA-T6T7.md` §1): domeniul public, regula celor 70 de ani pentru toți oamenii
cărții (anii din catalog), fără antetul și licența site-ului (le scoate `gutenberg_text`); **doar din oglinda oficială
`gutenberg.pglaf.org`**, câte o cerere la 2 secunde. `robots.txt` al sitului mare recitit azi (27 dec): oprește doar
căutarea (`/ebooks/search`); oglinda nu are `robots.txt`. Text de model sau tradus automat: nu (cărți dinainte de 1956;
traducerile fără traducător scris au ieșit deja la așezare, Î43).

## 2. Ce se aduce (ales înainte, fără nicio alegere „după gust”)
Din `biblioteca/manifeste/gutenberg-en-rafturi.tsv` (SHA-256 `9c7e2088…eff063`) toate cărțile cu raftul
`t11-literatura-copii` (**3.151**, MĂSURAT), **minus 18 la care nu e scris niciun an al morții** (coloana a treia goală: în
catalog apar doar ilustratorul sau „Anonymous” / „Various”, deci nu știm nici anul cărții — regula mai strictă, C1).
Rămân **3.133** (MĂSURAT; lista are SHA-256 `f6b5f508efea3835978766188d35bda3ab045ec9410a95c582de6a3fb76d49d2`).
```sh
B=<biblioteca-kronos>/gutenberg-t11copii-20261227; mkdir -p $B/carti; cd $B
awk -F'\t' '$2=="t11-literatura-copii" && $3!="" {print $1}' $H/biblioteca/manifeste/gutenberg-en-rafturi.tsv > lista.txt   # 3.133; sha256 f6b5f508…
while read n; do
  d=$(echo $n | sed 's/.$//' | sed 's/./&\//g')        # 928 → 9/2/ ; cel mai mic număr din listă e 11: 1/11/
  for f in $n-0.txt $n.txt; do
    c=$(curl -sS --limit-rate 1M -w '%{http_code}' -o carti/$f "https://gutenberg.pglaf.org/$d$n/$f"); sleep 2
    if [ "$c" = 200 ]; then echo "$n $f" >> adus.txt; break; else rm -f carti/$f; fi
  done
  grep -q "^$n " adus.txt 2>/dev/null || echo $n >> fara_text.txt
done < lista.txt
(cd carti && LC_ALL=C sha256sum *) > sume.txt
```
Timp: **~2,5–3,5 ore** (în probă 14 / 30 de cărți au venit la prima cerere, 16 la a doua; 2 s între cereri). Se poate
rula de azi; e gata cu mult înainte de 3 ianuarie. **Predicție (SOCOTIT din proba de 30):** ~3.100 de fișiere aduse
(30 / 30 în probă), ~0,87 GB.

## 3. Curățarea
**3a. Regula nouă G18 (semnele de ură din text; Î62):** cartea în care apare măcar o dată unul din cuvintele de mai jos
(insulte rasiale tari; numărate pe fișierul adus, cuvinte întregi, fără să țină seama de litere mari) **nu intră pe raft**:
stă deoparte, în `deoparte-g18.tsv` (număr de carte și câte semne; nimic șters), până hotărăște centrul.
```sh
R='nigger|niggers|darkey|darkeys|darkie|darkies|pickaninny|pickaninnies'
while read n f; do printf '%s\t%s\t%s\n' $n $f $(grep -o -i -w -E "$R" carti/$f | wc -l); done < adus.txt > semne-g18.tsv
awk -F'\t' '$3>0 {print $1"\t"$3}' semne-g18.tsv > deoparte-g18.tsv
awk -F'\t' '$3==0 {print $2}' semne-g18.tsv > intra.txt          # ordinea listei
```
Cuvintele mai slabe („savage”, „redskin”, „coon” — care e și ratonul) **rămân**: sunt în multe cărți de aventuri și în
probă n-au însemnat ură spusă de carte; le numără totuși centrul în Î62 dacă vrea.
**3b. `gutenberg_text` 0.2.0, ca la G4** (G13n, G16, G17):
```sh
(cd $H/biblioteca/unelte/gutenberg_text && cargo test --release --offline)    # 10 teste verzi
G=$H/biblioteca/unelte/gutenberg_text/target/release/gutenberg_text
L="domeniu public (autor, traducator, editor morti inainte de 1956); transcriere de voluntari, fara antetul si licenta site-ului"
$G --iesire $B/raft --sursa gutenberg-en-t11-copii --licenta "$L" --g13-strans --g16 --g17 $(sed 's|^|carti/|' intra.txt)
```
Nimic nu se rescrie; regulile G1–G17 sunt cele din `RETETA-T6T7.md` §3.

## 4. Cum se verifică (judecata scrisă înainte de cifra Laboratorului)
1. Testele: 10 verzi.
2. **Oglinda dă aceleași fișiere ca mie:** cele 30 de fișiere ale probei (`t11copii/proba-30-alese.tsv`) au în `sume.txt`
   exact sumele din `t11copii/proba-30-sha256.txt` (MĂSURATE aici, 27 dec). Altă sumă → oprire și scris centrului.
3. **G18 dă aceleași cifre ca mie:** în `semne-g18.tsv`, la cele 30, coloana a treia e cea din `proba-30-alese.tsv`
   (2 cărți cu semne: 23263 cu 10, 37357 cu 2; restul 0).
4. **Programul dă aceleași cifre ca mie:** rulat doar pe cele 28 fără semne (`--iesire $B/proba28`, fișierele în ordinea
   `LC_ALL=C sort` a numelor) → `texte.jsonl` SHA-256 `521bb08934e6ad51a8941f2c293d7ae903a97539fb5ae98e27719783bec1a669`,
   `numaratori.json` `2e4308371cd3a8261fb646fdc69d6c41a14048048c3b34eb2f0de6b90e97ad11` (= `t11copii/proba-28-numaratori.json`:
   27 de cărți, **1.246.356 de cuvinte**; afară `49624:prea-scurta`).
5. **Rularea întreagă — predicția** (SOCOTIT din proba de 30, grosier: cărțile sunt foarte inegale, de la 7.000 la 110.000
   de cuvinte): **deoparte la G18 ~7 % din cărți (plaja 3–12 %, adică ~90–380); pe raft 2.700–3.000 de cărți,
   100–160 mil. de cuvinte** (mijlocul: 3.133 × 1.246.356 / 30 ≈ **130 mil.**). În afara plajei → mă uit înainte de orice
   predare. În hub vin doar `numaratori.json`, `fara_text.txt` și `deoparte-g18.tsv` (numere) și sumele.

## 5. Ordinea de citire (`CITITOR.md`), dacă revin cititorii
Întâi cărțile cu „savage” / „redskin” des (aventuri cu indieni și „sălbatici”), apoi o probă pe restul.
