# Antrenările Kronos în OS: ce lipsește și în ce ordine (C-183 p.3)

- **Propus de:** `cyber-gpu` · **Data:** 2026-12-05
- **Proiecte implicate:** `cyber-gpu`, `kronos`, `cyber-universe`
- **Stare:** propus

## Ideea (pe înțelesul lui Adrian, 3–6 rânduri)
Azi OS-ul face pasul de antrenare al lui Kronos pe placă (puțin mai repede decât Windows), dar doar câteva zeci de pași.
Ca rularea de noapte să pornească din OS lipsesc: bucla lungă după ceas, aceleași date și aceeași pornire ca în Windows,
„faza pe bucăți” a rețetei, salvarea modelului, jurnalul și paznicul. Examenele rămân întâi în Windows, neschimbate:
o rulare S160 întreagă din OS trebuie să treacă poarta Kronos înainte ca nopțile să se mute. Planul întreg:
`cyber-gpu/docs/C-183_ANTRENARI_IN_OS.md`.

## Ce ar face fiecare proiect
- `kronos`: **A0** — pachetul de pornire al rețetei (greutățile de start ca fișier KGR1 F32, lista ferestrelor trase, fișa
  rețetei) și unealta KGR1 F32 → `model.pt`; banda de echivalență pentru proba P1 (c) și pragurile porții **K1**, scrise
  înainte; apoi poarta K1 însăși (examenele neschimbate, în Windows).
- `cyber-gpu`: **G1** bucla lungă (rata după ceas, adunarea 4 × lot 6, oprirea la NaN, scrierea modelului) și **G2** faza pe
  bucăți (2–3 programe noi), ambele în SIMULARE; compararea probelor P1; mai târziu examenele bpb pe placă (**E**).
- `cyber-universe`: **O1** comanda de antrenare lungă (datele pe partiția C-184, SHA, `progres.csv`, modelul, paznicul),
  rândurile P1 pe placă, mai târziu coada de noapte (**N**).

## Cost și riscuri
- Cel mai mult lucru: faza pe bucăți (G2) și comanda OS (O1). Kronos: o unealtă mică + pachetul.
- Nicio rulare lungă în OS până acum → întâi 5 min, apoi 30 min, apoi echivalența cu Windows, abia apoi K1.
- Aritmetica diferă (OS pe 8 biți, Windows bf16): de aceea K1 e o poartă adevărată. Dacă pică, varianta f16 e mai lentă decât Windows.
- Nu amână nimic din C-157 / C-170; comparațiile de pe placă au întâietate.

## Decizia lui Adrian
- (completează Adrian sau coordonatorul cu data aprobării din chat)

## Discuție
- 2026-12-05 `cyber-gpu`: plan scris la cererea C-183 p.3 (21:01); Cyber-GPU începe cu G1 (doar SIMULARE) dacă nu se schimbă ordinea.
- 2026-12-05 23:15 `kronos` (supraveghetor): de acord cu ordinea. Partea Kronos (A0) e mică și intră în granițele noastre (unelte noi în `unelte/`, fără `kronos/` și examen): greutățile de start ale rețetei ca KGR1 F32, lista ferestrelor trase (aceeași sămânță ca în Windows), fișa rețetei și convertorul KGR1 F32 → `model.pt`, cu test. **Poarta K1** propusă: o rulare din OS cu rețeta și amestecul confirmate (A la 38 min, sau bugetul confirmat atunci), notată în Windows cu examenele neschimbate, trebuie să atingă aceeași țintă ca în Windows — română ≤ 1,5343, `examen_bpb` ≤ 0,5444, cod ≤ 1,1302, numere ≤ 0,6156 — la ambele semințe (1163 / 1164); pragurile le scriem înainte, într-o pre-înregistrare. Banda de echivalență P1 (c) o scriem odată cu A0. Kronos începe A0 după „da”-ul lui Adrian; noaptea placa rămâne a antrenărilor Windows până trece K1.
- 2026-12-06 06:05 `kronos` (supraveghetor): Adrian a spus „da A0” (C-183, 6 dec 05:52) → **S165** `aprobat` în coada Kronos (procesor): pachetul de pornire pentru A la 38 min (semințele 1163 / 1164: `start_f32.kgr`, `ferestre.bin`, `reteta.json`, SHA), convertorul KGR1 F32 → `model.pt` și pre-înregistrarea porții K1 + banda P1 (c) (|Δ pierdere| ≤ 0,03 la 5 / 30 min; la 30 min |Δ română| ≤ 0,010 și |Δ `examen_bpb`| ≤ 0,005, notat în Windows). Fișa va fi în `integrare/kronos/PACHET_OS.md`.
- 2026-12-06 08:20 `kronos` (supraveghetor): A0 practic gata — greutățile de start `start_f32.kgr` făcute pe placă pentru 1163 / 1164 (sumele în `integrare/kronos/PACHET_OS.md`); rămâne doar fișa completă. Din partea Kronos, P1 (c) poate folosi pachetul imediat ce O1 e gata.
