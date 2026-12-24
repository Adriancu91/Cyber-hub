# SIM-G2 „memoria care nu recită” — predicția, alegerea pe reglaj și pragul (scrise ÎNAINTEA oricărei generări)

`e25-memoria`, 24 dec 2026, 14:30. **SIMULARE pe procesorul containerului** (2 nuclee), modelul comun 4 × 256, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0), aceleași date, modele și tabel ca SIM-G (`../simG/PREDICTIE.md`, `../simG/REZULTAT.md`). Cererea: nota centrului din 24 dec, 14:05, punctul (1). Punctele (2) (vocabularul 16.384) și (3) (`PENTRU-KRONOS.md`) vin după; pentru (2) scriu o predicție separată înaintea rulării.

## Ce rămâne ca la SIM-G (neschimbat)
- Modelele B0 sămânța 1 și 2 (două treceri prin A), reantrenate în containerul nou; **paza:** cele 12 note identice la bit cu `../rezultate/simM1/B0-v4096-s*.json`, altfel mă opresc.
- Tabelul tăiat **`a34 + b`** (`s3,t`, 22.117.504 octeți), α = 4, **λ₀ = 0,4**. Amestecul p = (1 − λ) · p_model + λ · p_tabel; la 0,8 tragerea din p^(1/0,8) renormalizat, cu sămânța tragerilor `[st, b]` pentru fiecare început (aceeași la toate brațele).
- Proba: cele 200 de începuturi din proba nevăzută (fereastra `i · 6`), 32 de simboluri date + 96 generate. Măsurile (a1, a2, b, c) și zgomotul: exact ca SIM-G.
- **Brațele de bază nu se mai generează toate:** iau `oprit` și `a34b` (argmax și 0,8, ambele semințe, plus `oprit` 0,8 cu tragerile 2) din `../rezultate/simG/masuri.json`, **după ce verific** că, în containerul nou, `s1-oprit-argmax-t1` și `s1-a34b-argmax-t1` ies cu același SHA-256 ca în `../rezultate/simG/gen-*.json`. Dacă nu ies identice, le generez pe toate din nou și le folosesc pe cele noi.

## Cele trei frâne (fiecare aplicată doar la generare, peste `a34 + b`)
p_max = cea mai mare probabilitate a modelului singur la pasul acela (înainte de amestec și de temperatură).
- **(a) λ după siguranța modelului.** Candidații: `ap0.4` λ = 0,4 · (1 − p_max); `ap0.8` λ = 0,8 · (1 − p_max); `at0.3` λ = 0,4 dacă p_max < 0,3, altfel 0; `at0.5` λ = 0,4 dacă p_max < 0,5, altfel 0.
- **(b) Frâna de recitare.** Semnul se citește **din tabelul tăiat însuși** (funcția nouă `urmare_unica` din crate, fără schimbare de format): un pas e „forțat” dacă contextul ultimelor k simboluri e în tabel cu **o singură urmare păstrată** și simbolul scris e chiar acea urmare. r = câți pași forțați la rând s-au scris chiar acum. Dacă r ≥ m, λ = 0 la pasul acesta; r se numără mai departe și cu memoria oprită și cade la 0 la primul pas neforțat („până se rupe bucata”). Candidații: k ∈ {3, 4} × m ∈ {1, 2, 4, 8}.
- **(c) Doar contextele scurte la generare.** Tabelului i se dau doar ultimele 2 (`c2`) sau 3 (`c3`) simboluri (coboară singur la lungimi mai mici).

## Alegerea pe reglaj (nu pe probă), câte una pe frână și pe mod (argmax / 0,8)
- Reglajul: 100 de începuturi din `reglaj.bin` (fereastra `i · 12`, i = 0 … 99; text necitit de model), 32 + 96, doar modelul sămânța 1, tragerile 1. Se generează și `oprit` și `a34b` pe reglaj.
- Un candidat **trece pe reglaj** dacă: a1 ≤ 4/3 · a1(oprit); a2 ≤ 4/3 · a2(oprit) + 1; b ≤ b(oprit) + 2 (pe reglaj am o singură sămânță, deci fără zgomot măsurat).
- Dintre cei care trec: la (a) cel cu **cel mai mare câștig la scor pe reglaj** (biți pe octet, regula folosită și la notare); la (b) cel cu **cea mai mare parte de pași cu memoria pornită** la generarea pe reglaj; la (c) `c3` dacă trece, altfel `c2`. Egalitate → primul din listă. Dacă nu trece niciunul: cel cu a1 cel mai mic, și scriu că nu trece nici pe reglaj.

## Pragul (pe probă, același ca SIM-G, neschimbat)
„**Memoria nu strică**” pentru o frână și un mod dacă: (a) nici a1, nici a2 nu cresc cu mai mult de o treime față de memoria oprită (o creștere de peste o treime, dar sub 2 × zgomotul = „nedovedit”); (b) răspunsurile cu repetări nu cresc cu mai mult de 2 × zgomotul. Altfel „strică”. Pe media celor două semințe.
**Ținta centrului:** la argmax „NU STRICĂ” **și repetările tot jos** — scris dinainte: b cel mult jumătate din b(oprit) (46 → cel mult 23 la argmax).
**Câștigul la scor păstrat:** la (a), biți pe octet pe probă cu aceeași regulă, ca procent din câștigul lui `a34 + b` simplu (λ = 0,4), la ambele semințe; la (b) și (c) scorul rămâne cel întreg (frâna lucrează doar la generare). Fără prag: cifre.

## Ce cred că iese (înainte de cifre)
- **(a)** ajută doar puțin la argmax: recitarea pornește tocmai unde și modelul e destul de sigur (a văzut A de două ori), iar λ mai mic tot împinge spre urmarea numărată. Cred: niciun candidat (a) nu trece pe reglaj la argmax; pe probă a1 ~13–15 (+75–100 %), a2 ~90–120 → **STRICĂ la argmax**; la 0,8 NU STRICĂ. Câștigul la scor păstrat: ~75–85 % la `ap0.4`, ~95 % la `ap0.8`.
- **(b)** e cea mai bună: rupe exact bucla „context cu o singură urmare → urmarea → alt context cu o singură urmare”. Cred că trece pe reglaj cu k = 4 și m = 2 sau 4; pe probă a1 ~8,5–10 (+15–30 %), a2 ~20–35 (peste o treime, dar sub 2 × 12 + 10 → „nedovedit”) → **NU STRICĂ la argmax**, repetările ~5–12 (tot jos). Nu sunt sigur: modelul singur, după două treceri, poate continua bucata și fără memorie.
- **(c)** `c3` tot copiază (contextul de 3 e deja lung pentru un model de 4.096) → STRICĂ la argmax; `c2` cred că trece: a1 ~9 (+20 %), dar repetările urcă la ~15–25 (memoria slabă rupe mai puține bucle). La 0,8 NU STRICĂ.
- **Pe scurt, aștept:** (b) atinge ținta, (c2) atinge pragul la limită, (a) nu.

## Ce nu va spune proba
Model mic și slab, text mic, un singur fel de text, 200 de răspunsuri, două semințe, reglaj cu o singură sămânță. Frânele sunt alese pe acest model; la Kronos pragurile lor (m, τ) pot fi altele și trebuie alese pe reglajul lui. „Copiere” = bucată identică de simboluri în A, nu spune dacă e un nume, o expresie fixă sau un paragraf.
