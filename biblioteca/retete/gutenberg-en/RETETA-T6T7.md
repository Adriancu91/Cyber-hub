# Rețeta `gutenberg-en` G4: treptele 6 (științe) și 7 (scris și limba engleză) — 1.429 de cărți vechi în engleză

Scrisă de sesiunea `biblioteca`, tura a treizecea, 27 dec 2026 (partea C3 din `centru/PLAN-5-IANUARIE.md`). Fișa:
`rafturi/gutenberg-en.md` §7. În hub nu e niciun text din cărți: doar numere de carte, sume, numărători.
**Aducerea:** sursă nouă pe TUF (punctul 7), sub 1 GB (~0,52 GB, SOCOTIT din proba de 28 de fișiere: 10.949.985 o.),
cărți scrise de oameni, toate dinainte de 1956 — intră în aprobarea lui Adrian din 25 dec 09:47 (descărcări publice sub
1 GB, cu licența citită), dacă centrul o verifică. **„Gata”** e al centrului (punctul 8), după sumele Laboratorului.
Întrebarea: **Î61** (`INTREBARI.md`).

## 1. Sursa, licența, regulile site-ului
Ca la rețeta G1 (`RETETA-RATIUNE.md`, „Sursa, licența, regulile site-ului”, citite 25 dec): domeniul public, regula
celor 70 de ani pentru toți oamenii cărții (anii din catalog), fără trimiterile la numele site-ului; **doar din oglinda
oficială `gutenberg.pglaf.org`**, câte o cerere la 2 secunde. `robots.txt` al oglinzii: lipsă (404, recitit azi, 27 dec).
Text de model sau tradus automat: nu (cărți dinainte de 1956; traducerile fără traducător scris au ieșit deja, Î43).

## 2. Ce se aduce (ales înainte, fără nicio alegere „după gust”)
Toate cărțile cu raftul `t6-*` sau `t7-*` din `biblioteca/manifeste/gutenberg-en-rafturi.tsv` (SHA-256
`9c7e2088…eff063`), în ordinea fișierului: **1.429** (MĂSURAT; lista numerelor are SHA-256 `5264143c…efb45`):
biologie 723, științe generale 124, Pământ și climă 110, astronomie 106, fizică 86, anatomie 52, chimie 45; limba
engleză 112, scris și retorică 71. Cele 316 cu semne și cele 919 afară (Î43) nu sunt în listă.
```sh
B=<biblioteca-kronos>/gutenberg-t6t7-20261227; mkdir -p $B/carti; cd $B
awk -F'\t' '$2 ~ /^t[67]-/ {print $1}' $H/biblioteca/manifeste/gutenberg-en-rafturi.tsv > lista.txt   # 1.429 de rânduri; sha256 5264143c…
while read n; do
  d=$(echo $n | sed 's/.$//' | sed 's/./&\//g')        # 18440 → 1/8/4/4/ (cel mai mic număr din listă e 22: 2/22/)
  for f in $n-0.txt $n.txt; do
    c=$(curl -sS --limit-rate 1M -w '%{http_code}' -o carti/$f "https://gutenberg.pglaf.org/$d$n/$f"); sleep 2
    if [ "$c" = 200 ]; then echo "$n $f" >> adus.txt; break; else rm -f carti/$f; fi
  done
  grep -q "^$n " adus.txt 2>/dev/null || echo $n >> fara_text.txt     # doar TeX / PDF: rămân pentru latex_text, mai târziu
done < lista.txt
(cd carti && LC_ALL=C sha256sum *) > sume.txt
```
Timp: ~1–1,6 ore (o cerere sau două pe carte, 2 s între ele). **Predicție (SOCOTIT din proba de 30):** ~1.330 de fișiere
aduse (28 / 30), ~100 fără text simplu (2 / 30), ~0,52 GB.

## 3. Curățarea (`gutenberg_text` 0.2.0, cu regula nouă G17)
```sh
(cd $H/biblioteca/unelte/gutenberg_text && cargo test --release --offline)    # 10 teste verzi
G=$H/biblioteca/unelte/gutenberg_text/target/release/gutenberg_text
L="domeniu public (autor, traducator, editor morti inainte de 1956); transcriere de voluntari, fara antetul si licenta site-ului"
$G --iesire $B/raft --sursa gutenberg-en-t6t7 --licenta "$L" --g13-strans --g16 --g17 $(awk '{print "carti/"$2}' adus.txt)
```
Ordinea fișierelor = ordinea listei (G9: la două ediții rămâne cea dată prima). Memorie: câteva sute de MB (G9 ține
paragrafele văzute). **G17** (oprită implicit, deci rafturile G1–G3 rămân la octet): (a) semnele `+…+` și `~…~` scoase;
(b) listele numerotate de rânduri scurte (desenele, portretele) afară; (c) reclamele editurii afară, iar în a doua
jumătate a cărții catalogul editurii taie tot până la capăt; (d) paragraful cu e-mail sau „Transcribed from …” (nota
unui voluntar, cu numele lui) afară; (e) semnele de pagină `{123}` scoase; (f) trimiterile scurte la planșe și notele de
bibliografie lipite de numărul lor afară; (g) paragrafele cu multe cuvinte franceze afară, iar cartea în care au un
sfert din cuvinte afară întreagă (`doua-limbi-g17g`). Nimic nu se rescrie.

## 4. Cum se verifică (judecata scrisă înainte de cifra Laboratorului)
1. Testele: 10 verzi.
2. **Oglinda dă aceleași fișiere ca mie:** cele 28 de fișiere ale probei (`t6t7/proba-30-alese.tsv`) au în `sume.txt`
   exact sumele din `t6t7/proba-28-sha256.txt` (MĂSURATE aici, 27 dec). Altă sumă → oprire și scris centrului.
3. **Programul dă aceleași cifre ca mie:** rulat doar pe cele 28 (`--iesire $B/proba28`, fișierele în ordinea
   `LC_ALL=C sort` a numelor) → `texte.jsonl` SHA-256 `98e3f214c57b0f1b77f6b03ec7a6316c779f58ef8fe48fc5268f547f302b820b`,
   `numaratori.json` `a84306a1f3c583021ece3350aff84223a409016d6185d70606d67df9b49e3c50` (= `t6t7/proba-28-numaratori.json`:
   26 de cărți, **1.518.809 cuvinte**; afară `29214:doua-limbi-g17g`, `39831:prea-scurta`).
4. **Rularea întreagă** — predicția (SOCOTIT din proba de 30, grosier: cărțile sunt foarte inegale): **1.200–1.330 de
   cărți intră, 60–85 mil. de cuvinte** (mijlocul: 1.429 × 50.627 de cuvinte pe carte din probă ≈ **72 mil.**). În afara
   plajei → mă uit înainte de orice predare. În hub vin doar `numaratori.json`, `fara_text.txt` (numere) și sumele
   (`sume.txt` are doar nume de fișiere și SHA-256).

## 5. Ordinea de citire (`CITITOR.md`), dacă revin cititorii
Treapta 7 întreagă (183 de cărți); treapta 6 pe probă, întâi astronomie, chimie, fizică (sunt mai puține și au mai multe
idei depășite de văzut).
