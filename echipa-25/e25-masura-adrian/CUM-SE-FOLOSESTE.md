# Cum se folosește `noteaza.sh` (pentru sesiunile `kronos` și `examene`)

Cere doar `bash`, `awk`, `sed`, `sha256sum` (pe Windows: Git Bash). Întâi rulezi testele: `bash teste/ruleaza-teste.sh` → trebuie „0 gresite”.
Verificat aici doar cu bash 5.2 + mawk 1.3.4 (Linux); cu `gawk` din Git Bash **probabil** merge la fel, dar e netestat — de aceea testele întâi.

## Cele trei fișiere (rămân pe calculatoarele lui Adrian, niciodată în hub)
- **Întrebările** `lista-adrian-01.txt`: `NN F întrebarea` pe rând (`F` = `S`/`F`/`C`/`J`/`N`), numere 01…50 în ordine; rândurile goale și cele cu `#` se sar.
- **Răspunsurile** unei rulări `raspunsuri-<rulare>.txt`, scoase de unealta lui Kronos, într-una din două forme:
  - `NN răspunsul` pe un rând (doar `NN` = fără răspuns), sau
  - perechi `Întrebare: …` / `Răspuns: …` în ordinea listei (întrebarea trebuie să fie literă cu literă cea din listă, altfel refuză).
- **Notele** `note-<rulare>.txt`: `NN litera`, cu `b` / `g` / `j`.

## Pașii
1. `./noteaza.sh pregateste --rulare <nume> lista-adrian-01.txt raspunsuri-<nume>.txt <dosar>` → `masura-<nume>-de-citit.txt` și `note-<nume>.txt` (gol, de completat). Nu șterge un fișier de note existent.
2. Adrian completează literele.
3. `./noteaza.sh numara --rulare <nume> --data AAAA-LL-ZZ --conditii c1 --tabel RULARI.md --iesire numaratori.json lista-adrian-01.txt raspunsuri-<nume>.txt note-<nume>.txt`
   → `numaratori.json` (doar numere + amprente) și un rând în `RULARI.md`. Doar acestea două pot merge în hub.

`<nume>`: litere fără diacritice, cifre, punct, liniuță (de exemplu `linia16-pas2000`). Numele listei = numele fișierului, fără `.txt`.

## Ce refuză (fără să scrie nimic)
Notă lipsă, număr fără literă, altă literă decât b/g/j, notă dublată sau în afara listei; alt număr de răspunsuri decât de întrebări; listă care nu are forma regulii (implicit 10 din fiecare fel; altă formă doar cu `--forma S=..,F=..,C=..,J=..,N=..`, dacă supraveghetorul fixează alte numere); aceeași rulare trecută a doua oară în tabel; un `numaratori.json` care există deja (nu scrie peste el: fiecare rulare își are fișierul ei, de exemplu `--iesire numaratori-<nume>.json`); **listă schimbată** față de rândurile vechi (amprenta se face pe lista curățată, deci salvarea din Notepad nu o strică, dar orice literă schimbată da).

## Ce NU face
Nu pune întrebările lui Kronos (asta e unealta lui Kronos), nu caută scurgeri (filtrul lui Kronos, REGULA.md §6), nu judecă niciun răspuns.
