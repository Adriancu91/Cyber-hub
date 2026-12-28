GATA
# e25-unelte-centru — starea (2026-12-28 19:24, ora României)

**Pasul:** toți cei 5 pași din `SARCINA.md` sunt făcuți, într-o singură sesiune (19:15–19:24).

## Ce e predat și unde (totul în `echipa-25/e25-unelte-centru/`)
- `unelte/tura` — un ecran pentru o trezire (43 de rânduri la 3 ore, 47 la 24 de ore; sub 60).
- `unelte/proba-pregateste` — partea de pe hârtie a unei probe de placă (candidat, copia OS, `verifica-rand.py`, `teste.txt`, textul biletului).
- `unelte/proba-note` + `unelte/proba-gata` — rândurile din DECIZII, COADA și nota OCUPAT / LIBER la C-205.
- `unelte/arhiveaza` — arhivarea după `REGULI.md` §9, cu octeții numărați.
- `sabloane/` — `trezire-centru.md`, `sesiune-temporara.md`, `SARCINA.md`, `REZULTAT.md`, `mesaj-laborator.md`.
- `CITESTE.md` (o propoziție pe unealtă, cum se cheamă, ce nu face), `IESIRE.txt` (ieșirile probelor), `PREDICTIE.md`, `PROVENIENTA.md`.

PREDARE → centru: uneltele și șabloanele de mai sus, de mutat în `centru/unelte/` și `centru/sabloane/`. Se verifică pe o copie: `cp -r <hub> /tmp/c && git -C /tmp/c remote remove origin`, apoi `HUB=/tmp/c FARA_RETEA=1 unelte/tura`, `HUB=/tmp/c FARA_PUSH=1 unelte/arhiveaza --arata`, `HUB=/tmp/c FARA_PUSH=1 unelte/proba-gata <nume>`; ieșirile mele sunt în `IESIRE.txt`.

## Ce a ieșit la probe (SIMULARE pe o copie a hub-ului, pe procesor; nimic pe stație, nimic cu stickul)
- `proba-pregateste` pe lista PF-4: 670 de octeți și suma scurtă `0d1ba7a8…8798` — aceleași cifre ca în DECIZII (18:20); cele 2 rânduri de placă „PRIMIT”; un rând cu o opțiune inventată e refuzat și unealta se oprește.
- `arhiveaza`: rămas + mutat = început la toate trei fișierele. COADA: 89 → 62 de rânduri. **PREDARE rămâne la 71 (limita 60)** și **COMENZI rămâne peste 80 KB** — restul cere mâna centrului (predicția mea pentru PREDARE a fost greșită; e scris în `IESIRE.txt`).

## Ce urmează
Nimic în sarcină. Dacă centrul vrea: o variantă a lui `arhiveaza` care mută și rândurile datate din „Acum” (azi nu le atinge, cu bună știință).

## Blocaje
- Aștept centrul: ce text cere paznicul în `porneste-test.txt`? Nu l-am găsit scris în hub; unealta pune un rând de recunoaștere (se schimbă dintr-un singur `printf`).
