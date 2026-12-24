# SIM-G „ce face memoria cu textul scris de model” — predicția și pragul (scrise ÎNAINTEA oricărei măsurători)

`e25-memoria`, 24 dec 2026, 12:35. **SIMULARE pe procesorul containerului**, modelul comun 4 × 256, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0), aceleași date ca SIM-M1 / SIM-T (manifestul refăcut azi e identic cu `rezultate/MANIFEST-v4096.json`).

## Ce se rulează
- **Modelele:** B0 sămânța 1 și sămânța 2 (două treceri prin A), reantrenate azi; paza: notele lor trebuie să iasă identice la bit cu `rezultate/simM1/B0-v4096-s1.json` / `-s2.json`. Dacă nu, mă opresc și caut.
- **Începuturile:** 200, din proba nevăzută: ferestrele de 129 de simboluri ale probei (fără suprapunere, ca la SIM-M1), luate la pas egal (fereastra `i · 6`, i = 0 … 199). Începutul = primele 32 de simboluri ale ferestrei; continuarea adevărată = următoarele 96. Se generează **96 de simboluri** (32 + 96 = 128, fereastra modelului).
- **Brațele**, la fiecare sămânță: memoria **oprită** / **T1 întreg v1** (cel din SIM-M1, −9,56 %) / **T1 tăiat v2 `a34 + b`** (cel care ar fi legat, din SIM-T); fiecare cu **argmax** și cu **temperatură 0,8**. α = 4, λ = 0,4 (aleși pe reglaj la SIM-M1 / SIM-T, la ambele semințe; nu-i reglez aici). Amestecul: p = (1 − λ) · p_model + λ · p_tabel; la 0,8 se trage din p^(1/0,8) renormalizat, cu aceeași sămânță a tragerilor (o sămânță pentru fiecare început, aceeași la toate brațele). În plus, brațul „oprită” la 0,8 cu o a doua sămânță a tragerilor (pentru zgomot).
- Contextul tabelului = ultimele 4 simboluri (începutul + ce s-a generat).

## Măsurile
- **(a) copierea din textul numărat (A, 2,59 M simboluri):** pentru fiecare răspuns, cea mai lungă bucată de simboluri consecutive care apare identic în A. Dau (a1) **media** ei pe cele 200 de răspunsuri și (a2) **câte răspunsuri au o bucată de peste 12 simboluri** (≥ 13). Ca reper (nu intră în verdict): aceeași măsură pe continuarea adevărată (text scris de oameni, nevăzut).
- **(b) repetările:** câte răspunsuri conțin o bucată de 4 simboluri de 3 ori la rând (pozițiile i, i + 4, i + 8 identice). În plus: partea simbolurilor aflate în astfel de bucle.
- **(c) potrivirea cu continuarea adevărată:** din primele 8 simboluri generate, câte sunt egale cu cele adevărate pe aceeași poziție (media); și lungimea medie a începutului potrivit exact.

## Zgomotul
- La fiecare măsură și fiecare mod (argmax / 0,8): zgomot = |sămânța 1 − sămânța 2| la brațul cu memoria **oprită**; la 0,8, cel mai mare dintre acesta și |trageri 1 − trageri 2| (aceeași sămânță a modelului, sămânța 1). La numărări (a2, b), zgomotul e cel puțin 1 răspuns.
- Toate comparațiile se fac pe **media celor două semințe** (memoria pornită față de oprită, la aceeași sămânță).

## Pragul (al centrului, scris aici cu regulile zgomotului din `SIMULARI-COMUN.md`)
„**Memoria nu strică**”, pentru o variantă de tabel și un mod de generare, dacă ambele:
- **(a)** nici a1, nici a2 nu cresc cu **mai mult de o treime** față de memoria oprită. O creștere de peste o treime care e totuși sub 2 × zgomotul (în cifre absolute) se scrie „nedovedit”, nu „strică”. Dacă a2 e 0 cu memoria oprită, se judecă doar după 2 × zgomotul.
- **(b)** numărul de răspunsuri cu repetări **nu crește cu mai mult de 2 × zgomotul**.
Altfel: „**strică**” (spun la care măsură). Verdictul se dă separat pentru argmax și pentru 0,8 și pentru fiecare tabel; **verdictul principal e la tabelul tăiat `a34 + b`** (cel de legat). (c) nu intră în prag: e doar cifră.

## Ce cred că iese (înainte de cifre)
- Modelul e slab (2,04 biți pe octet), deci **la argmax buclează des**: cu memoria oprită, ~50 % din răspunsuri cu repetări; copierea a1 ~8 simboluri, a2 ~15 % din răspunsuri.
- **Cu memoria, la argmax, copierea crește**: la contextele văzute în A, tabelul (λ = 0,4) împinge spre urmarea numărată, deci răspunsul alunecă pe text din A. Cred a1 ~8 → ~11 (+35 %), a2 ~15 % → ~30 %. Repetările: la fel sau puțin mai puține (~50 % → ~45 %). Potrivirea (c): puțin mai bună (~1,4 → ~1,6 din 8).
- **La 0,8:** copierea mai mică peste tot (a1 ~6, a2 ~3 %), memoria o crește tot cu ~25–40 %; repetările rare (~5 %), neschimbate.
- `a34 + b` față de v1 întreg: aproape la fel (contextele scoase sunt cele văzute o dată, care tocmai ar împinge spre copiere lungă, deci poate ceva mai puțină copiere).
- **Verdictul pe care îl aștept: „strică” la argmax prin (a) (copierea), „nu strică” sau „nedovedit” la 0,8.** Nu sunt sigur: dacă modelul copiază deja mult singur (după două treceri), creșterea relativă poate rămâne sub o treime.

## Ce nu va spune proba
Model mic și slab, text mic, un singur fel de text; 200 de răspunsuri. Nimic despre Kronos (12 × 768), despre placă sau despre conversație. „Copiere” = bucată identică de simboluri în A, nu înseamnă neapărat ceva rău (nume, expresii fixe); reperul cu textul adevărat arată cât e „firesc”.
