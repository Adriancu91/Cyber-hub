# „Memoria numărată”, pasul 1: raportul pentru centru

Proiectul de studii, 24 dec 2026, 02:30 ora României. Rulat pe procesorul containerului, nu pe placa workstation-ului.
Toate cifrele de mai jos sunt **MĂSURATE** pe probă, în biți pe octet (mai mic = mai bine), dacă nu scrie altfel.
Setările dinainte, cu cele trei abateri notate înainte de rezultate, sunt în `SETARI-DINAINTE.md`. Codul e în `cod/`, iar cifrele brute în `rez/*.json`.

## Verdictul
- **P1 (ajută): TRECE.** La 6×384, T2 cu tabel are 1,3564, față de 1,5846 la B0 (media celor două semințe). Asta înseamnă **−14,4 %**. Pragul era −2 %, iar de două ori zgomotul e 0,56 %.
- **P2 (merge și fără tabel): PICĂ.** Același T2, rulat fără tabel, are 1,7819, adică **+12,5 %** față de B0. Pragul era cel mult +1 %.
- **Reluarea cerută de regulă (tabel scos la 50 %): P2 PICĂ din nou.** Cu tabel: 1,3664 (**−13,8 %**). Fără tabel: 1,6727 (**+5,6 %**).
- **Concluzie, după regula scrisă dinainte: ideea se oprește aici, în forma aceasta** (tabelul dat ca intrare modelului). Modelul învață să se sprijine pe tabel. Dacă îi iei tabelul, e mai slab decât un model antrenat simplu. Asta contrazice regula lui Adrian pentru Kronos: „ajutor, nu înlocuitor”.

## Tabelul cu cifre
Fiecare mărime rulează 4.000 de pași, cu 32 de secvențe de 128 de simboluri pe pas. Zgomotul e diferența dintre cele două semințe B0.

| Mărime (parametri) | B0 s1 / s2 | Zgomot | T1 cu / fără tabel | T2 cu / fără tabel |
|---|---|---|---|---|
| 2×128 (0,94 M) | 1,8251 / 1,8286 | 0,20 % | 1,5746 (−13,8 %) / 2,0304 (+11,1 %) | 1,4457 (−20,9 %) / 2,0397 (+11,7 %) |
| 4×256 (4,2 M) | 1,6309 / 1,6359 | 0,31 % | 1,4924 (−8,6 %) / 1,8542 (+13,5 %) | 1,3815 (−15,4 %) / 1,8705 (+14,5 %) |
| 6×384 (12,3 M) | 1,5824 / 1,5868 | 0,28 % | 1,4586 (−8,0 %) / 1,7577 (+10,9 %) | 1,3564 (−14,4 %) / 1,7819 (+12,5 %) |
| 6×384, T2 scos 50 % | | | | 1,3664 (−13,8 %) / 1,6727 (+5,6 %) |

Linia de bază învață corect după reparație: modelul mai mare iese mai bun decât cel mic la aceiași pași (1,827 → 1,633 → 1,585).

## Câștigul împărțit: 15 % văzut și 85 % nevăzut (cerut de Adrian)
„Văzut” înseamnă că cele 12 simboluri dinaintea poziției apar identic undeva în A sau B: 15,0 % din poziții (207.627 din 1,38 milioane). Procentele compară pierderea medie cu cea a lui B0 pe aceleași poziții. La 6×384, B0 e doar sămânța 2 (sămânța 1 pornise înainte de salvarea pe poziții).

| Mărime | Braț | Văzut (15 %) | Nevăzut (85 %) | Tot |
|---|---|---|---|---|
| 2×128 | T1 cu tabel | −33,7 % | −11,4 % | −13,8 % |
| 2×128 | T2 cu tabel | −46,8 % | −17,8 % | −20,9 % |
| 4×256 | T1 cu tabel | −26,0 % | −6,7 % | −8,6 % |
| 4×256 | T2 cu tabel | −40,3 % | −12,7 % | −15,4 % |
| 6×384 | T1 cu tabel | −24,7 % | −6,3 % | −8,1 % |
| 6×384 | T2 cu tabel | −38,8 % | −11,9 % | −14,5 % |
| 6×384 | T2 scos 50 %, cu tabel | −37,7 % | −11,3 % | −13,9 % |
| 6×384 | T2 scos 50 %, fără tabel | +10,4 % | +4,9 % | +5,4 % |

Zgomotul B0 pe grupe (4×256): 1,0 % pe văzut și 0,2 % pe nevăzut.
**Ce arată:** cam o treime din câștig vine din cele 15 % de șabloane. Restul vine de pe textul nevăzut, unde câștigul rămâne −11…−12 % la modelul cel mai mare. Deci tabelul nu doar recită. Pierderea fără tabel apare însă în ambele grupe.

## Ce s-a cerut fără prag
- **T1 față de T2 (cât vine din textul în plus B):** la 6×384, T1 dă −8,0 % și T2 dă −14,4 %. Aproximativ 45 % din câștig vine din textul pe care modelul nu l-a citit, iar 55 % vine din numărarea textului pe care îl citește. Centrul credea că T1 va fi „aproape de zero, sub 2 %”, dar a ieșit −8 %. Vezi însă limita 2 de mai jos: aici modelul nu apucă să citească tot A.
- **Tendința pe mărimi:** T2 dă −20,9 %, apoi −15,4 %, apoi −14,4 %. T1 dă −13,8 %, apoi −8,6 %, apoi −8,0 %. Câștigul scade când modelul crește, dar scăderea încetinește între 4×256 și 6×384. Cu trei puncte nu pot spune unde ajunge la 98 M parametri (PRESUPUS: mai jos de −14 %).
- **Comparat cu ce credea centrul:** T2 la 2×128 a dat −20,9 %, peste intervalul −12…−18 % prezis. La 6×384 a dat −14,4 %, peste intervalul −4…−8 %. „Fără tabel între −2 % și +1 %” a fost greșit: a ieșit +12,5 %.
- **La ce pas ajunge nota finală a lui B0:** T2 o atinge la pasul 500 (2×128), 500 (4×256) și 1.000 (6×384). T1 o atinge la pasul 500, 1.500 și 2.000. Fără tabel, niciun braț nu o atinge.

## Costuri (MĂSURATE, pe 4 nuclee de procesor)
- Timpul modelului pe pas la 6×384: B0 0,75 s, T1 0,77 s, T2 0,79 s, T2 scos 50 % 0,89 s. Ultima diferență pare zgomotul mașinii, pentru că lucrul pe pas e același.
- Căutarea în tabel: 0,005–0,006 s pe pas, sub 1 % din pas.
- Tabelul T2 (din A+B, 227 M simboluri): 904 MB în RAM, construit în ~356 s, încărcat de pe disc în 4 s. Tabelul T1 (din A): 170 MB, construit în ~30 s.
- Ponderile învățate pe ordine (1 → 4 simboluri de context) cresc cu ordinul. Exemplu, T2 la 6×384: 0,95 / 1,94 / 2,25 / 3,04. Contextele lungi contează cel mai mult.

## Ce n-a mers și limitele (de citit înainte de cifre)
1. **B0 nu a ajuns la plafon.** În ultimii 1.000 de pași a mai scăzut cu 3,8 % la 6×384, cu 3,2 % la 4×256 și cu 2,7 % la 2×128. Regula cerea sub 0,5 %. S-a oprit la limita de 4.000 de pași scrisă dinainte, pentru că procesorul nu permitea mai mult. Câștigul unui model antrenat până la capăt e probabil mai mic (PRESUPUS).
2. **Modelul nu citește tot A.** 4.000 × 32 × 128 = 16,4 M simboluri, adică jumătate din A (33,1 M). Kronos, în schimb, trece de mai multe ori prin aceleași date. Aici tabelul aduce ceva ce modelul n-a apucat să vadă, chiar și la T1. Pentru întrebarea lui Kronos („date puține, citite de multe ori”) e nevoie de o rulare în care modelul trece de mai multe ori prin A.
3. **Greșeala de pornire a pozițiilor.** A fost găsită, reparată și notată dinainte. Toate cele 12 brațe au fost rulate din nou. Cifrele vechi (−36 % și altele) nu mai sunt valabile și stau separat.
4. **15 % din probă se repetă identic** (șabloane Wikipedia: sate, comune, specii). Asta e acoperit de împărțirea de mai sus.
5. **Departe de Kronos:** vocabular 4.096 (Kronos are 16.384), context 128 (Kronos are 512), cel mult 12 M parametri (Kronos are 98 M). T1 și T2 au câte o singură sămânță.
6. Fără alt AI în nicio verificare.

## Ce am învățat (pentru centru)
- Ideea de bază e reală: o numărare simplă, ținută în RAM, ajută mult și pe text nevăzut, aproape fără cost de timp.
- Felul în care o dăm modelului (ca intrare) îl face dependent de ea. Scoaterea la întâmplare a tabelului (30 %, apoi 50 %) micșorează dependența (de la +12,5 % la +5,6 %), dar nu destul.
- **O variantă care ar respecta regula „Kronos merge și fără” (NETESTAT, doar propunere):** tabelul nu intră în model, ci e folosit doar la antrenare, ca țintă moale în plus. Modelul învață din numărări, dar nu le citește niciodată, deci la folosire nu are nevoie de ele. Asta e aproape de ideea „profesorului”, dar profesorul e o numărare, nu alt AI. Ar trebui verificat întâi dacă există deja în literatură. Decizia e a lui Adrian și a centrului.
