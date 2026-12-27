# Proba A3 (27 dec 18:53–19:11, `cand-857h` = `2ea6c31`): raportul față de `A3-2ea6c31.md`

e25-revizie-motor, sesiunea 50, 2026-12-27 20:28–20:31 (ora României). Cloud, fără placă: citire de rapoarte.
Citit: `rezultate/os-automat/2026-12-27/ciclu-auto-20261227-1910.txt` (+ `-1909-procesorul-513.txt`, `-1909-randuri-513.txt`), `rezultate/2026-12-27-workstation-a3/REZULTAT.md`.
Predicția mea, scrisă înainte: `PREDICTIE-A3-2ea6c31.md` (AP-1 … AP-7) și cifrele din `A3-2ea6c31.md` §1, §3, §4.
Toate cifrele de mai jos sunt MĂSURATE (rândul din raport), afară de cele marcate CALCUL.

## 1. Față de ce am scris (cu rândul din `-1910.txt`)
| Ce am spus | Ce a ieșit | Ținut? |
|---|---|---|
| §1: scrie doar `punct-proba.ck`, „pornesc de la pasul 1 (… al altui rand …); punct.ck neatins” | r. 274: exact rândul acesta; r. 493–494: puncte la 2.000 și 4.000 în `punct-proba.ck`; `punct.ck` 117.064 `20a67755…` la ambele capete (REZULTAT) | **DA** |
| §1.2: `acum: faza pe BUCATI (punctul de pe disc nu e al unei faze pe bucati incheiate)` | r. 221, cuvânt cu cuvânt | **DA** |
| §1.5: niciun model scris | niciun rând `modelul de la capatul rularii` | **DA** |
| §1.7: locul pe disc cerut ≈ 2.029 MiB | r. 276: `cer 2028 MiB`, 214.704 liberi | **DA** (1 MiB) |
| §3: poarta LA LIMITĂ, marja ~360 MiB, arena porții 5.928 (5.985 − 57,0 − 0) | r. 231–232: `5985 - 57,0 - 0,0 = 5928`, `6857 MiB … LA LIMITA (marja 360 MiB)` | **DA, la MiB** |
| §3: liber după arenă ~4.200 MiB (probabil) | r. 4523: **4.020 MiB** | **aproape: −180 MiB** (vezi §2) |
| §3: ~115–120 ms pe pas pe bucăți la 16 straturi | r. 491: mediana **114,7 ms**, media 116,3 ms | **DA** (capătul de jos) |
| §3 / L-2: 4.000 de pași nu prind trecerea | r. 4498: `NEATINS … ceasul 465.5 s, faza 7296 s` | **DA** |
| §4: pasul 1 ~85 s cu a doua scriere în `acc` | `-1909-procesorul-513.txt`: `procesorul in pasul 1 (us): pregatit aici 84895966` = **84,9 s** | **DA** |
| §4: lista întreagă ~15–20 min, al doilea `antrenare punct-513` rulează | 1.057 s = **17,6 min**; 3 rulate, 0 refuzate | **DA** |
| §4 / scrierea unui punct ~65 s | r. 493–494: **59,0 s** și **60,1 s** (din care recitirea 19,5 / 20,2 s) | **DA** (puțin mai iute) |
| §5.3–5.4: primul punct de 16 straturi, primul cu `garda_creste 250` | r. 493–494: 1.446 MiB, un fișier, recitit, cheile pazei cu `garda_creste 250` | **DA** |

**AP-1 … AP-7 (predicția): toate DA.** AP-6 a ținut cu altă cifră decât cea din predicție (acolo pusesem ~0,4 s / pas; în `A3-2ea6c31.md` am îndreptat-o la ~0,12 s înainte de probă).

## 2. Unde am greșit: liberul după arenă (−180 MiB) — sigur, din cifre
Socotisem doar greutățile celor 4 straturi noi (~21 B pe greutate ≈ 570 MiB). Măsurat, față de P626 (12 straturi, `ciclu-auto-20261226-1320.txt`):
arena **2.436 → 3.139 MiB (+703)**, zona pe 8 biți **167 → 221 MiB (+54)**, deci +757 din cei 766 MiB lipsă (4.786 → 4.020).
În arenă intră și activările celor 4 straturi noi pe bucăți (zonele lanțului: 249.380 → 312.372 KiB, +61,5 MiB) și restul planului; eu le lăsasem afară.
Pentru o socoteală viitoare pe bucăți: **~26 B pe greutate nouă în arenă + ~1,9 B în zona pe 8 biți** (CALCUL din cele două rapoarte).

## 3. Ce spune raportul în plus (nu era întrebat)
- **Câte pași ar face o noapte la 16 × 768, 6 × 4, cu tot ce a rulat azi (CALCUL din MĂSURAT, probabil):** faza pe bucăți 7.296 s / 116,3 ms (media A3) ≈ **62.700**;
  faza pe simboluri 10.944 s / 351,1 ms (media I16, `ciclu-auto-20261227-0025.txt`, aceeași formă, cu paza) ≈ **31.200** → **~93.900 de pași**.
  Formula se verifică pe noaptea 1 la 12 straturi (faza 2: 10.944 s / 273,148 ms ≈ 40.070, măsurat 39.799, `NOAPTEA-B.md` B-12: −0,7 %). Banda din `NOAPTEA-B.md` (73.500–90.400) era pentru 3 × 8 fără cifre măsurate:
  **cu 6 × 4 măsurat iese peste ea.** Dacă Kronos are o bandă scrisă pentru noaptea B, e de pus față în față cu ~93.900 (treaba lui Kronos, nu schimb nicio bandă).
- **Timpul scrierii punctelor nu intră în ceasul rețetei** (sigur din aritmetică: 1 × 0,208 s + 3.999 × 0,1163 s ≈ 465,3 s = `ceasul 465.5 s`, deși cele două puncte au ținut 2 × 60 s).
  La o noapte cu un punct la 4.000 de pași: ~23 de puncte × 60 s ≈ **23 min de ceas de perete în plus**, nu pași mai puțini.
- **Pe bucăți, procesorul e aproape de pas (probabil):** pe pas, procesorul pregătește pasul următor ~58 ms și trimite părțile ~28,7 ms, apoi așteaptă placa ~27 ms
  (`-1909-procesorul-513.txt`, pașii 100 … 3900). Deci procesorul lucrează ~76 % din pas (la 12 straturi, P626: ~77 %). **Urmare:** o economie numai pe placă,
  pe faza pe bucăți, nu poate scurta pasul cu mai mult de ~24 % până dă de procesor. Pe simboluri nu e cazul (I16: așteaptă placa ~278 ms din 351).
  Trimiterea părților (123.888 B pe pas, r. 283) la ~0,9 µs pe cuvânt de 4 octeți seamănă cu scrierea cuvânt cu cuvânt din `ZERO-ACC.md` (probabil; n-am urmărit drumul în cod).
- **Reperul pentru ZQ-2:** pe `2ea6c31` (fără P6-639) pasul 1 are `pregatit aici 84895966` (16 straturi, pe bucăți) — același ~85 s ca la I16. La ZQ (12 straturi) martorul GC dă reperul de 12 straturi.
- **Semnătura punctului (`; marit 12 -> 16 printre`):** nu e scrisă în `ciclu-auto-*.txt`. După rândul B-1 din `NOAPTEA-B.md`, ea apare în **raportul listei** (`D:\auto\raport-20261227-1853.txt`),
  la rândul „pe parcurs” `#513: semnatura punctelor de control:` (probabil: așa era la noaptea 1). Centrul o poate citi acolo fără să aștepte A4; altfel o confirmă reluarea A4.

## Nevăzut
Raportul listei nu e în hub (l-a citit doar centrul). N-am deschis codul azi: §3 e citire de rapoarte. Nu e o slăbiciune de siguranță.
