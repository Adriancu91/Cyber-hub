# Rețeta „manuale EN, pasul întâi” (B6): două arhive de surse LaTeX, scrise înainte de 2023

Scris de sesiunea `biblioteca`, 24 dec 2026. **Nu se rulează fără nota centrului** (sursă nouă pe TUF = punctul 7).
Fișa: `biblioteca/rafturi/manuale.md` (M1, M2). Aici doar aducerea și verificarea; scoaterea textului așteaptă cititorul
LaTeX (R0–R4 din fișă, §4), pe care îl scriu eu în `biblioteca/unelte/`.

## 1. Ce se aduce
| sursa | adresa | licența (citită 24 dec) | octeți | sumă | regulile site-ului |
|---|---|---|---|---|---|
| M1 Light and Matter, sursele | `https://archive.org/download/light_and_matter_source_code/lm.tar.gz` | CC BY-SA 4.0 (fișa arhivei); cărțile CC BY-SA 3.0 (pagina de drepturi); fără fotografiile și desenele altor autori | 230.187.504 (SCRIS DE SURSĂ) | SHA-1 `4abc121157fe169de4ff569848c411adae664304`, MD5 `55aaacbea215ec409ca148288001526d` (SCRIS DE SURSĂ, `archive.org/metadata/light_and_matter_source_code`) | `archive.org/robots.txt`: nimic oprit aici |
| M2 Lessons In Industrial Instrumentation, sursele | `https://www.ibiblio.org/kuphaldt/socratic/sinst/book/liii.tar.gz` | CC BY 4.0 (`…/socratic/sinst/index.html`) | 306.863.538 (MĂSURAT, antetul HTTP; `Last-Modified: 4 Jan 2019`) | nescrisă de sursă → Laboratorul o măsoară (SHA-256) și o trece în manifest | `ibiblio.org/robots.txt`: `Crawl-delay: 2`; o singură cerere |
Împreună ~537 MB (SOCOTIT), sub pragul de 5 GB. Viteza: o cerere pe arhivă, fără grabă (prioritate mică).

## 2. Cum se verifică (Laboratorul)
1. M1: SHA-1 și MD5 egale cu cele de sus; `tar tzf` arată un dosar `.git` (scris în fișa arhivei).
2. M2: `Content-Length` = 306.863.538; SHA-256 măsurat, trecut în `biblioteca/manifeste/manuale-en.json` (adresa, licența, data, octeții, suma).
3. În hub vin doar: manifestul, numărul de fișiere `.tex`/`.latex` și octeții lor, data ultimului commit din `.git` (M1).
4. Nimic din text nu intră în hub; nimic nu intră pe un raft până la proba de 30 citită pe text scos (după cititorul LaTeX).

## 3. Ce urmează după aducere
- M1: data ultimului commit trebuie să fie ≤ 2022 pentru textul cărților (predicția mea: ultimul commit de text ≤ 2021).
- Cititorul LaTeX → text; proba de 30 de secțiuni pe fiecare sursă; fișa la `rafturi/manuale.md`.
