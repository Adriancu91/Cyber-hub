# `citeste-raport` (C-213, U6) — e25-revizie-motor, 24 dec 2026

Un program fără model: citește rapoartele plăcii și tipărește o pagină Markdown cu cifrele. **Nu judecă predicții, nu scrie nimic, nu pornește nimic.** Doar Python 3, biblioteca standard (fără biblioteci noi).

## Cum se folosește (din rădăcina hub-ului)
```
python3 echipa-25/e25-revizie-motor/gata/economie/citeste_raport.py --zi rezultate/os-automat/2026-12-24 --de-la 1801 --pana-la 1809
python3 …/citeste_raport.py rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1624.txt --lista raport-20261224-1608.txt
```
- Rapoartele: `ciclu-auto-*.txt` (un rând test-placa) și rapoartele de listă (`ciclu-*.txt` din hub, `raport-*.txt` de pe stick). Felul se recunoaște din primele rânduri. Sare `*-procesorul-*`, `*-randuri-*`, `gpu-jurnal*`, `agent-*`.
- `--fara-schelet`: fără scheletul de `REZULTAT.md`.

## Ce scoate, pentru fiecare rând
a rulat / `NU A RULAT` / `REFUZAT` / `ÎNTRERUPT` / oprit la NaN (motivul **cuvânt cu cuvânt**); ora și durata (`-- gata in N ms`); primul `pe parcurs`; pierderea la primul și la ultimul rând `pasul N` și `pas-lung N`; viteza (rândul `timpul pe pas (median …)` al lui #513, altfel media din `pasul intreg pe pasii a..b`); NaN (pasul, pierderea); rândurile `unde e primul nefinit`, `marit`, `REIAU`; punctele scrise (`punct de control dupa pasul …`), rândul `puncte de control scrise in aceasta rulare: N`, modelul de la capăt; verdictul #513 din `REZULTAT TEST PLACA`. La capăt: **sha256 al punctului la `antrenare punct-513`, primul față de ultimul: „la fel” / „DIFERIT”**, apoi scheletul `REZULTAT.md`.

## De știut (limitele, cinstit)
- **sha256 al punctului stă doar în raportul listei** (`antrenare punct-513` e un rând al listei). Pentru DP (1801…1809) raportul listei e `raport-20261224-1759.txt`, pe stick, nu în hub: fără el unealta scrie „nedovedit”, nu „la fel”. Pentru dovadă, centrul dă și raportul listei (`--lista`) sau îl urcă în hub.
- Un rând de listă și `ciclu-auto`-ul aceluiași rând dau de două ori aceleași cifre (exemplu: `ciclu-20261224-1527` [3/6] și `ciclu-auto-20261224-1526`). E voit: unealta nu ghicește perechile.
- Rândurile de descriere ale opțiunilor (cele care încep cu „(”) sunt sărite: nu sunt rezultate.
- Recunoaște textele OS de pe `be9219b` (`main`, 24 dec 18:16). Dacă OS-ul schimbă un text, rândul respectiv apare ca „niciun rând”: se vede, nu se ascunde.

## Testele
`python3 teste/teste.py` — 17 verificări pe un hub inventat (`teste/hub-inventat/`, toate cifrele inventate): refuz, NU A RULAT, întrerupt, NaN, marit, REIAU, `nefinit`, puncte 0, sha256 la fel / DIFERIT, rândurile din paranteze sărite. Proba pe date adevărate: `PROBA.md` (predicția în `PREDICTIE.md`, scrisă înainte).

## `compara_pas_lung.py` (sesiunea 23, 25 dec)
Pune față în față rândurile `pas-lung` a două rapoarte #513 pe un interval: câte comune, câte identice ca text, primul / ultimul rând diferit,
cea mai mare abatere, rândul NaN al fiecăruia. Cod 0 = IDENTICE, 1 = DIFERITE, 2 = eroare. Folosit de `../../CITIRE-AB.md` (probele (a) / (b)).
```
python3 …/compara_pas_lung.py rezultate/os-automat/2026-12-24/ciclu-auto-20261224-1624.txt <raportul probei> --de-la 88001
```
Teste: 6 verificări noi în `teste/teste.py` (rapoarte inventate în `teste/pas-lung-inventat/`). Pe date adevărate: `1526` față de `1624` → 23 / 23 IDENTICE.
