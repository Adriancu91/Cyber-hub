# SIM-A — Adam-mini față de AdamW — REZULTAT (SIMULARE pe procesor, pe mașina comună PyTorch, nu pe oracol)

**Pe scurt (2026-12-24 18:35): la prag TRECE.** După 2.000 de pași, pe textul românesc ținut deoparte, Adam-mini ajunge în medie la
**5,3212** nats pe simbol, AdamW la **5,3263** (3 semințe): Adam-mini e cu **0,005 mai jos**, iar marja permisă era +0,0275
(2 × zgomotul AdamW, 0,0138). Starea optimizatorului scade de la **56,4 la 28,3 MiB** (−50 %): v-urile scad de la 7.386.624 la 37.536.
Pe drum Adam-mini merge puțin mai încet (cu 0,02–0,04 mai sus la pașii 500–1.000) și ajunge AdamW abia în răcire.

Totul e SIMULARE pe un procesor cu 2 fire, model 4 × 256 (7,4 mil. de greutăți, din care 4,2 mil. înglobarea legată de ieșire),
vocabular 16.384: nu spune nimic despre placă și nu promite nimic pentru Kronos (12 × 768). **Nu e pe oracolul din `gpu-compute`**:
documentația lui spune că e unealta de verificare a unui pas, nu o cale de antrenare (`PREDICTIE.md`, „De ce nu pe oracol”).
Predicția și adaosul (scrise înaintea cifrelor): `PREDICTIE.md`. Tabelul: `python3 analizaA.py` (ieșirea: `analizaA-rezultat.txt`);
cifrele: `rezultate/<braț><sămânță>.json` (+ `-pas1000.json`). Codul: `adam_mini.py` (scris de noi; verificarea: `verifica_adam_mini.txt`).

**Pragul (din fișă, neschimbat):** pierderea pe textul ținut deoparte la Adam-mini ≤ AdamW + max(0,005; 2 × zgomotul dintre semințe).
Pierderea = nats pe simbol pe 997 de ferestre fixe (133 de articole nevăzute); zgomotul = abaterea standard AdamW între semințe.

## Tabelul
| braț | sămânța | nats pe simbol | biți pe octet | pierderea pe lot la capăt | v-uri | starea optimizatorului (f32) |
|---|---|---|---|---|---|---|
| AdamW | 1 | 5,33701 | 1,97870 | 5,2895 | 7.386.624 | 56,4 MiB |
| AdamW | 2 | 5,33111 | 1,97651 | 5,2281 | 7.386.624 | 56,4 MiB |
| AdamW | 3 | 5,31078 | 1,96898 | 5,2566 | 7.386.624 | 56,4 MiB |
| Adam-mini | 1 | 5,32507 | 1,97428 | 5,2780 | 37.536 | 28,3 MiB |
| Adam-mini | 2 | 5,32207 | 1,97316 | 5,2247 | 37.536 | 28,3 MiB |
| Adam-mini | 3 | 5,31649 | 1,97109 | 5,2573 | 37.536 | 28,3 MiB |

- AdamW: media **5,32630**, abaterea standard **0,01376**. Adam-mini: media **5,32121**.
- Adam-mini − AdamW = **−0,00509**; marja = max(0,005; 0,02752) = 0,02752 → **TRECE**. (Ar trece și cu marja cea mică, 0,005.)
- Pe perechi de semințe (aceleași greutăți de pornire, aceleași loturi): −0,0119 / −0,0090 / +0,0057. Diferența e mai mică decât
  zgomotul, deci „mai bun” **nu** e dovedit; dovedit e doar „nu mai rău decât marja”.
- **Paza trece:** pierderea scade lin la toate rulările, fără salturi (curba: 9,75 → ~6,3 la 500 → ~5,88 la 1.000 → ~5,64 la 1.500 →
  ~5,32 la 2.000).

## Curba (nats pe simbol pe textul ținut deoparte)
| pasul | 0 | 500 | 1.000 | 1.500 | 2.000 |
|---|---|---|---|---|---|
| AdamW (media) | 9,750 | 6,292 | 5,878 | 5,634 | 5,326 |
| Adam-mini (media) | 9,750 | 6,333 | 5,901 | 5,649 | 5,321 |

Adam-mini e în urmă cu ~0,04 la 500 și ~0,02 la 1.000 (pe palier, cu rata mare), apoi recuperează în răcire. Cu un buget fără
răcire sau oprit la mijloc, comparația ar ieși altfel — de ținut minte pentru nopțile lui Kronos.

## Față de predicție
- AdamW 5,0–5,8 nats → 5,33 **da** (1,6–1,9 biți pe octet → 1,97, puțin peste); zgomotul 0,003–0,015 → 0,014 **da**.
- Adam-mini între AdamW − 0,02 și + 0,05 → −0,005 **da**. Verdictul TRECE (~55 %) **da**.
- Riscul pe care îl vedeam (înglobarea legată, un singur v pe simbol) nu s-a arătat la capăt; poate fi cauza întârzierii de pe palier
  (nemăsurat separat).

## Abateri și ce n-a mers
- **Adaosul 1:** rulările în 2 bucăți de 1.000 de pași (reluarea verificată, aceleași cifre), după ce prima rulare a mers peste
  20 de minute; am văzut două cifre AdamW din rularea oprită (scrise în adaos). Bucățile au durat 11–18 minute.
- Hotărât de noi (fișa nu spune): abaterile (bias) și LayerNorm păstrează v pe element; pozițiile, un v pe rând.
- Scăderea greutăților, tăierea gradientului, β, eps și rata: la fel la amândouă.

## Ce nu spune proba
- Nimic despre placă, despre 12 × 768 sau despre nopți lungi: 2.000 de pași × 16 × 128 = 4,1 mil. simboluri (~o trecere prin text).
- Câștigul de viteză din lucrare vine din loturi mai mari, nu din calcul; aici nu s-a măsurat viteza (pe procesor n-ar spune nimic).
- „Biți ficși” pe placă: suma pe bloc și ordinea ei trebuie fixate în motor; aici sumele sunt ale lui PyTorch.
- O singură rată (1e-3): lucrarea spune că merge cu hiperparametrii AdamW; n-am încercat altă rată.

## Cum se reface
Din `echipa-25/e25-sim-d/simA/`: `python3 aduceA.py /home/claude/simA-date` (aduce fișierul public Wikipedia RO, verifică SHA-256
din `MANIFEST.json`, face vocabularul și simbolurile; ~3 min), apoi `bash lantA.sh` (6 rulări × ~30 min, pe rând) și `python3 analizaA.py`.
