# Butoanele centrului din `gata/` — runda a șaptea (e25-revizie-hub, 2026-12-24 11:44, ora din `date`)

Două butoane noi pentru `centru/unelte/`, în felul celor de acolo: un script bash scurt (`H=/home/claude/cyber-hub`, `git pull` întâi, mesajul „PULL EȘUAT” la fel ca `stare` și `nota`) care cheamă scriptul Python de lângă el. `HUB=<alt dosar>` le rulează pe o clonă (doar pentru probă).

## 1. Copierea (o singură dată, din rădăcina hub-ului)
```
G=echipa-25/e25-revizie-hub/gata
cp $G/prag_comenzi.py $G/verifica_stari.py centru/unelte/
cp $G/butoane/prag-comenzi $G/butoane/verifica-stari centru/unelte/
chmod +x centru/unelte/prag-comenzi centru/unelte/verifica-stari
git add centru/unelte/ && git commit -m "centru: butoanele prag-comenzi si verifica-stari" && git push
```
Apoi, ca verificare: `centru/unelte/verifica-stari | tail -1` (un rând „N capcane” sau „nicio capcană”) și `centru/unelte/prag-comenzi | tail -3`.

## 2. Ce fac
- **`prag-comenzi`** — fără argument **doar arată**: `COMENZI.md` față de 80.000 de octeți, fiecare comandă față de ținta de 8.000, notele peste 1.500, rândurile `- stare:` peste 800 și `- rezultat:` peste 1.500, și ce ar pleca după regulă. **`prag-comenzi --aplica`**: copia întreagă în `arhiva/<azi>/COMENZI-<HHMM>.md` (verificată la octet), mută notele vechi, apoi **commit + push** („centru: prag COMENZI.md (<n> octeti)”, 4 încercări ca la `nota`). Dacă nu e nimic de mutat: „nimic mutat, niciun commit”. Ieșirea 1 cât timp o comandă e peste 8.000 (azi C-205 și C-210): e semn de privit, nu eroare, fiindcă 8.000 e țintă, nu regulă.
- **`verifica-stari`** — trece prin `stare/*.md` și `in-lucru/*.md`, **nu schimbă nimic**. `VIITOR` = ora scrisă e după commitul care a scris-o (cu „încă în viitor” dacă e și după ora de acum); `GATA+` = `GATA` sus cât sesiunea lucrează; **`SEMN` (nou azi)** = `ocupat` de peste 2 h fără `reînnoit` în ultima oră (`echipa-25/REGULI.md` §1 p. 2). Ieșirea 1 = cel puțin o capcană.

## 3. Rândurile pentru `centru/SABLOANE.md` (la „## Butoane”, după `coada <candidat>`)
```
- `prag-comenzi [--aplica]` — COMENZI.md față de prag (fișierul 80.000, comanda 8.000 ca țintă, nota 1.500 de octeți); fără argument doar arată; `--aplica` = copia întreagă în arhivă + mutarea notelor vechi + commit + push.
- `verifica-stari` — capcanele din stare/ și in-lucru/: ora din viitor (VIITOR), `GATA` cât sesiunea lucrează (GATA+), semnul `ocupat` nereînnoit (SEMN); nu schimbă nimic.
```

## 4. Probat (pe o clonă din scratchpad, cu un depozit gol ca „origin”, nu pe hub)
- Copierea de la §1, apoi `HUB=<clonă> centru/unelte/verifica-stari`: 16 capcane, aceeași listă ca rularea din `gata/`.
- `prag-comenzi`: 71.464 de octeți, 17 comenzi, 1 notă de mutat (C-210, 08:17), C-205 și C-210 „ÎNCĂ PESTE PRAG”.
- `prag-comenzi --aplica`: copia `arhiva/2026-12-24/COMENZI-1141.md` (207 rânduri), `COMENZI.md` → 70.485 de octeți, commit + push în „origin”-ul de probă. A doua rulare: „nimic mutat, niciun commit”.
