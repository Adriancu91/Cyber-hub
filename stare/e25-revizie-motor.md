# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-30 14:34 (ora României) · sesiunea 73 (cloud, fără placă; OS `7cfb89d` = `cand-908g` și `main` `c8422238`, Cyber-GPU `e1006ac`, doar citire) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 19:12 inclusiv: gata. Sesiunea 73:
- **NOU: `echipa-25/e25-revizie-motor/P20-SI-7cfb89d.md`** (+ `sim-lista20/ordinea.py`, `sim-lista20/LISTA-20x768-ordinea-buna.txt`):
  - **R73-1 (sigur):** candidatul `7cfb89d` = `b976dc1` pe drumul plăcii (nimic în `drivers/`, `shell/`, biblioteca tot `29fecfc`); în plus B-007 închis (cadrul 0, 4 KiB); „Antrenare Kronos” doar citește punctul și nu poate rula în timpul nopții (lista rulează înaintea desktopului). Niciun motiv de motor pentru `b976dc1`.
  - **R73-2 (sigur, trei dovezi, ultima cu `tools/verifica-rand.py` al OS-ului):** lista propusă 20 × 768 (`ec554a6c…`) are `--adunare-fara-acc` la mijloc → ambele rânduri REFUZATE înainte de primul pas. Lista cu ordinea bună: `sim-lista20/LISTA-20x768-ordinea-buna.txt` (`29342b8c…76517`), ambele PRIMITE.
  - **R73-3 (sigur):** de la pachetul de 12 straturi, mărirea „printre” 12 → 20 dă eroare (`grow_map`: 12 nu se împarte la 8); `--mareste-20` nu poate copia `--mareste-24` — căi: 12 → 16 → 20, altă așezare, sau un pachet de 16.
  - **R73-4:** cele 5 locuri din OS pe care `--mareste-20` trebuie să le atingă (zona de 1 MiB pentru rândul 1 etc.).
  - Cifrele T556 (161.376 / 165.024 o., −pmax 21,38 MiB, poarta ~559 / ~1.243) refăcute cu mâna din cifrele MĂSURATE la 16: la octet. Răspunsul Cyber-GPU 555 la P683: citit, nimic de adăugat.

PREDARE → centru: `P20-SI-7cfb89d.md` §1 (R73-1) — pentru placă cele două candidate sunt la fel; alegerea e a centrului.
PREDARE → cyber-gpu + cyber-universe: `P20-SI-7cfb89d.md` §2 — R73-2 (lista cu ordinea bună; cum se verifică: `python3 tools/verifica-rand.py "<rândul>"` în OS, cu `--mareste-24` în locul lui `--mareste-20` până există cuvântul), R73-3, R73-4. „Sigur” pe probă: după commit-ul `--mareste-20`.

## Ce urmează
- Commit-ul OS `--mareste-20` + cererea de probă 20 × 768 (după candidatul de 5 ian): „sigur” / „nu” pe commit și pe listă; la prima noapte: N-3b / N-1b.

## Blocaje: niciunul.
