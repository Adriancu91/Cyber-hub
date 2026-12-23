# SIM-3b — rezultatul: cititul pasajului cu mai multe exemple și mai mulți pași (SIMULARE pe procesor, model mic; 2026-12-23 22:45)

**Verdictul după pragurile scrise (aceleași ca la SIM-3): (a) „citește” TRECE; (b) „merge și fără” TRECE.**
Condițiile, pragul și predicția: `PREDICTIE.md`. Cifrele: `rezultate/sim3b/*.json`; verdictul se reface cu `python3 cod/raport.py`.

## Tabelul (biți pe octet ai răspunsului bun, pe 600 de perechi din articole nevăzute; mai mic = mai bine)
| Brațul | cu pasajul bun | fără pasaj | cu pasaj la întâmplare | text obișnuit (proba) |
|---|---|---|---|---|
| B0b, sămânța 1 | 1,5557 | 1,2235 | 1,6111 | 1,9720 |
| B0b, sămânța 2 | 1,4673 | 1,2210 | 1,5402 | 1,9801 |
| **L1b**, sămânța 1 | **0,3848** | **1,1278** | **2,5245** | **1,9696** |

**Pe drum (L1b, pasajul bun față de fără pasaj):** pasul 500: −0,2 %; 1.000: −2,1 %; 1.500: −12,2 %; 2.000: −37,5 %; 2.500: −56,8 %; 3.000: −65,9 %.

- **(a):** la L1b, pasajul bun scade biții răspunsului cu **65,9 %** față de fără pasaj și cu **84,8 %** față de pasajul la întâmplare
  (pragul: cel puțin 20 % față de ambele) → **trece**. La SIM-3 (de 6 ori mai puține exemple cu pasaj, jumătate din pași) era 0,7 %.
- **(b):** zgomotul B0b (diferența dintre semințe): 0,0025 la răspunsuri, 0,0081 la text. L1b fără pasaj față de media B0b: **−0,0945**
  la răspunsuri (mai bun, nu mai slab), −0,0064 la text; ambele sub pragul „nu mai slab cu mai mult de 2 × zgomotul” → **trece**.
- **Copierea a apărut** (pragul meu fără verdict: câștig peste 10 % pe drum): între pașii 1.000 și 1.500, apoi a crescut repede.

## Ce trebuie văzut lângă verdict (nu ține de prag)
- **Un pasaj greșit strică mult:** cu pasajul la întâmplare, L1b dă 2,52 biți/octet — de peste 2 ori mai rău decât fără niciun pasaj (1,13).
  Modelul a învățat să copieze din orice pasaj i se pune în față, fără să judece dacă se potrivește. Pentru regula lui Adrian
  („ajutor, nu înlocuitor”) asta e partea grea: fără pasaj merge, cu pasajul bun merge foarte bine, dar cu unul greșit merge prost.
- L1b fără pasaj e chiar mai bun decât B0b (−0,09). Nu știu de ce (o singură sămânță la L1b; **nedovedit**, nu l-aș folosi).

## Predicția față de rezultat
Am prezis 10–30 % și o șansă de ~35 % să treacă (a): **am subestimat** (66 %). Am prezis apariția mai degrabă bruscă după ~1.500: aproape
corect (−12 % la 1.500, −38 % la 2.000). (b) trece — corect. Textul obișnuit mai bun decât la SIM-3 la final — corect (1,97 față de 2,18).

## Ce NU spune proba
- Perechile sunt după tipar: pasajul **începe chiar cu răspunsul** (prima propoziție a articolului), deci „cititul” aici e copiere aproape
  literală dintr-un loc ușor de găsit. Nu spune nimic despre întrebări adevărate, pasaje lungi sau răspunsuri care cer să combini idei.
- O singură sămânță la L1b; model 4 × 256, 3.000 de pași. Nimic despre Kronos, despre rezerva de date a lui Adrian sau despre placă.
