# Biții pe item — `biti_item/` și regula (veriga 6 din `NOTARE-IN-OS.md`)

Scris de e25-note, 24 dec 2026, runda R6 (2). **SIMULARE pe procesor / citire de cod**; nimic pe placă.

## Ce e în crate (`biti_item/`, `no_std + alloc`)
Tot ce e în jurul modelului: `biti_jsonl(itemi.jsonl, model)` → `biti.jsonl`, câte un rând pe item, în ordinea itemilor:
`{"id": …, "biti": …, "octeti": …}` (`json.dumps` cu `ensure_ascii=False`, biții ca `repr(float)` din Python).
Modelul intră prin trăsătura `Model`, cu trei lucruri pe care le are deja orice model Kronos: `codifica(text)`
(tokenizatorul), `context()` (512 azi) și `nats(fereastră)` = câte un `−ln p` pentru fiecare simbol următor din fereastră.
Sesiunea OS are de legat doar `nats` (o trecere prin motor, cu log-softmax) și tokenizatorul.

## Regula folosită (de unde vine fiecare bucată)
1. `a = codifica(raspuns)`, `p = codifica(prompt)`, **codificate separat**, șirul = `p + a` — ca `simboluri_notate`
   (`unelte/examen_ec1.py` al lui Kronos, r. 169–176; „codificat separat, ca la antrenare”, r. 59).
2. Dacă `a` are mai mult de `context` simboluri: **refuz**, cu mesajul lui Kronos
   „`<id>: răspunsul are N simboluri, peste context`” (r. 175). Răspunsul nu se taie
   (și `construieste.py` al lui R4 scrie în manifest: „promptul lung se taie din STÂNGA …; răspunsul întreg”).
3. Fereastra = ultimele `context + 1` simboluri (`ids[-(context + 1):]`, r. 176): promptul se taie din stânga.
4. Modelul vede fereastra fără ultimul simbol; biții = suma ultimelor `n` valori `−ln p`, împărțită la `ln 2`
   (`cross_entropy(logits[-n:], …, reduction="sum") / log(2)`, r. 189–190), cu `n = min(len(a), len(fereastră) − 1)`
   (așa iese din tăierea `logits[-n:]` a lui Python când promptul e gol).
5. **Octeții = lungimea UTF-8 a lui `raspuns`, neschimbat** — nu ca la N1 din EC-1 (vezi mai jos): așa îi cere
   `noteaza.py`, care refuză altfel: R4 r. 55, raționament r. 55, planificare r. 59, context r. 80, cod r. 55.

## Unde regula nu e limpede (întrebări pentru Kronos; hotărârea e a lui / a centrului)
- **Unealta lui Kronos pentru biții pe item nu există încă** (în depozitul lui, `plan/coada.md`, punctul 7 din 15:20 îi
  cere chiar regula). Singura regulă scrisă în cod azi e N1 din EC-1; restul de mai sus e citit din ea.
- **Spațiul din față.** N1 notează `" " + raspuns.strip()` și numără octeții acelui șir (r. 59–61, r. 164–166). La
  examene `noteaza.py` cere octeții lui `raspuns` neschimbat, deci regula N1 nu se poate lua cu totul: la rândurile cu
  alegere ale lui R4 (`raspuns` = „ varianta”) iese același șir, dar la rândurile „biti” (R4-BAC, R2 la raționament …)
  N1 ar adăuga un spațiu și `noteaza.py` ar refuza. Am ales `raspuns` neschimbat. **De confirmat.**
- **Promptul gol.** Fără simbol de început, primul simbol al răspunsului nu are ce să-l prezică și nu se notează (cum
  face și N1). De confirmat sau de pus un simbol de început.
- **Răspunsul gol.** La N1, `logits[-0:]` ar nota *tot* promptul (`-0` e `0` în Python); crate-ul refuză („răspunsul e gol”).
  La examenele de azi nu apare (R4: „ v” sau ≥ 200 de semne).
- **Răspunsul mai lung decât contextul.** Refuzul oprește tot fișierul. La R4-BAC-RO „răspunsul” e textul de citire
  întreg (≥ 200 de semne, de obicei mult mai mult); dacă trece de 512 simboluri, nu se poate nota după regula de azi.
  De hotărât: refuz, sau ferestre glisante pe răspuns (și cum).
- **Pozițiile.** La GPT cu memorie, fiecare poziție primește ceva în plus (`_pozitii("", ids)`, r. 186 la EC-1) — calculat
  pe fereastra tăiată. Crate-ul nu știe de asta: e treaba lui `nats` din motor.
- **Rotunjirea.** Pe placă, `cross_entropy` adună în `float32`; crate-ul adună în `f64` valorile date de motor. Același
  model dă biți apropiați, nu identici la ultima cifră cu unealta din Windows (notele compară biți, deci nu schimbă alegerea
  decât la egalitate aproape exactă).
- **Forma rândului.** Ordinea cheilor `id, biti, octeti` e cea din README-uri; Kronos n-a scris încă un `biti.jsonl`.

## Proba
Unealta lui Kronos neexistând, verdictele le dă **un oracol Python scris separat de mine** (`vectori/fa_vectori_biti.py`),
după regula de mai sus, cu un **model de probă determinist** (tokenizator pe octeți UTF-8 cu 12 îmbinări fixe;
`−ln((c(x, y) + 1) / (c(x) + V))` din numărările de perechi pe un text mic scris de mine), același în testul Rust.
Fereastra și numărul simbolurilor notate sunt verificate în plus cu `simboluri_notate` **adevărat** al lui Kronos (citit
din depozitul lui, importat neschimbat) la cele 703 rânduri la care N1 și regula examenelor dau același șir.
- **338 din 338** fișiere identice la octet (300 inventate + 38 de `itemi_r4.jsonl` scrise de `construieste.py` adevărat
  pe probele 6969), cu refuzurile; contexte 4…512, prompt gol, prompt peste context, `\r\n`, rânduri goale.
- Proba de mutație: **10 din 10** (fereastra, `min`, ordinea adunării, `ln 2`, octeții, răspunsul gol, granița
  contextului, `repr(float)`, codificarea împreună, fereastra de un simbol).
Se verifică: `cargo test --release --offline` în `biti_item/` (< 1 s).
