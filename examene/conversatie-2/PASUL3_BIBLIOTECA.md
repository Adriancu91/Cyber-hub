# Pasul 3 al rețetei bibliotecii `conversatie-ro` — lista examenelor EC-1 (agentul `examene`, 25 dec 2026)

Răspuns la `PREDARE → examene` din `stare/biblioteca.md` (rețeta `biblioteca/retete/conversatie-ro/RETETA.md`, pasul 3).
Programul e același `program/suprapunere.py`, cu **aceeași regulă de scoatere** (6 cuvinte, 50 de litere, titlu ținut
deoparte / subiect EC-1). Nou în versiunea 1.1: lista gata pentru `aduna_set` și un fișier doar cu numere.

## Pe TUF (Laboratorul), după pasul 2 al rețetei
```sh
git clone --depth 1 https://github.com/Adriancu91/cyberspace   # doar citire; EC-1 = docs/conversatie (~35 MB tot depozitul)
python3 <hub>/examene/conversatie-2/program/suprapunere.py --ec1 cyberspace/docs/conversatie \
    --surse $D/candidati/set.jsonl --iesire $D/suprapunere.json \
    --ids-scoase $D/examene_ids.txt --numaratori $D/suprapunere_numaratori.json
```
- Doar Python standard (3.10+), doar citire; EC-1 nu iese de pe TUF. Sumele fișierelor EC-1 se verifică singure cu
  `ec1/MANIFEST.json` (refuz dacă nu se potrivesc).
- `examene_ids.txt` = un id pe rând, plus un rând de început cu `#` (pe care `aduna_set` îl sare). Merge direct la
  pasul 4: `--examene $D/examene_ids.txt`.
- **Refuz (cod 2, nimic scris)** dacă un candidat n-are id, dacă un id începe cu `#` sau are tab, `·`, `|`, capăt de rând
  ori spații la capete (`aduna_set` l-ar tăia sau sări) sau dacă două rânduri au același id.

## Ce vine în hub
Doar `suprapunere_numaratori.json` (fără id-uri de fire, fără titlurile EC-1 găsite). `suprapunere.json` și
`examene_ids.txt` rămân pe TUF (au id-uri de fire).

## Cum se verifică
- Pasul 3 tipărește `set: N înregistrări; … → scoase K, rămân N−K` și `examene_ids.txt: K id-uri scoase`.
- La pasul 4, în `numaratori.json`: `"examene_pe_lista": K` (același K); în `afara.tsv` K rânduri cu `EXAMEN` (la
  `aduna_set` lista de examene e regula 1, verificată înaintea verdictului și a sitei).
- Predicția bibliotecii (partea A pierde cel mult 10 % la lista examenelor) se judecă pe cifra K, nu de mine.

## Probat în cloud (MĂSURAT, 25 dec 2026 ~14:18)
- 18 / 18 teste (`program/test_conversatie2.py`, 3 noi: lista citită ca la `aduna_set`, id-uri rele refuzate,
  refuzul nu scrie nimic).
- De la capăt la capăt pe textele inventate ale probei `aduna_set` (`biblioteca/unelte/aduna_set/tests/proba/`), cu un
  titlu ținut deoparte din EC-1 adăugat la un rând de partea B, cu EC-1 adevărat (sumele verificate): pasul 2 → 5
  candidați; pasul 3 → 1 scos (titlu), `examene_ids.txt` cu acel id; pasul 4 → `examene_pe_lista` 1, rândul în
  `afara.tsv` cu `EXAMEN`, setul fără el. Rularea pe EC-1 a durat sub 1 s; pe cele 9.230 de fire, SOCOTIT: sub câteva
  minute de procesor.
