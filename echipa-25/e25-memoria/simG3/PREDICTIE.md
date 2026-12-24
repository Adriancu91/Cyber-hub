# SIM-G3 „recitarea față de cât de bun e modelul” — predicția, alegerea și pragul (scrise ÎNAINTEA oricărei generări)

`e25-memoria`, 24 dec 2026, ~20:35. Cererea: nota centrului din 24 dec, 18:01, punctul (2). **SIMULARE pe procesorul containerului** (2 nuclee), Wikipedia RO (CC BY-SA 4.0), vocabular 4.096, același text, același tabel tăiat `a34 + b` (`s3,t`, 22.117.504 octeți, SHA-256 `4183eb2b…dfc5`, refăcut azi identic cu SIM-G2). Scrisă când antrenările abia porniseră: n-am văzut nicio notă a modelelor noi și nicio generare.

## Modelele (câte două semințe, 1 și 2)
- **B0** = modelul comun 4 × 256, două treceri prin A (2.534 de pași), exact cel din SIM-M1 / SIM-G / SIM-G2. **Paza:** notele lui la pașii 250 … 2.500 identice la bit cu `../rezultate/simM1/B0-v4096-s*.json`.
- **M8** = 8 × 256 (aceeași lățime, de două ori mai multe straturi), două treceri, aceleași lot, rată, încălzire și semințe. Cererea centrului: „8 × 256”.
- **M4x2** = 4 × 256 antrenat de **două ori mai mult** (patru treceri, 5.068 de pași). Rata e constantă după încălzire, deci primii 2.534 de pași sunt chiar B0; B0 se scoate din aceeași rulare (oprirea de la pasul 2.534) și se verifică la bit (paza de sus).
- **„Mai bun”** = nota pe proba nevăzută (biți pe octet) mai mică decât a lui B0, la ambele semințe, cu o diferență a mediilor mai mare decât 2 × |B0 s1 − B0 s2|. **Paza liniei de bază:** pierderea scade lin; M8 trebuie să-l ajungă și să-l întreacă pe B0 până la capătul celor două treceri. Un model care nu iese „mai bun” se dă cu cifrele lui, dar **nu intră în răspunsul la întrebare** (scriu limpede de ce).

## λ (și α) aleși pe reglaj, la fiecare model
Ca la SIM-T: grila α ∈ {1/16 … 8}, λ ∈ {0,05 … 0,7} (lărgită dacă alegerea cade pe margine), cea mai mică notă pe `reglaj.bin` cu amestecul p = (1 − λ) · p_model + λ · p_tabel, **modelul sămânța 1** (ca la SIM-T, unde s-a ales α = 4, λ = 0,4 pentru B0). Aceiași (α, λ) la ambele semințe ale modelului. **Paza:** la B0 alegerea trebuie să iasă iar α = 4, λ = 0,4; altfel mă opresc și caut greșeala. Dau și câștigul la scor pe probă al fiecărui model (ambele semințe).

## Generarea (ca SIM-G / SIM-G2, neschimbată)
200 de începuturi din proba nevăzută (fereastra `i · 6`), 32 de simboluri date + 96 generate; argmax și temperatura 0,8 (tragerile 1; plus `oprit` la 0,8 cu tragerile 2, pentru zgomot). **Brațele**, la fiecare model și sămânță: `oprit`; `a34b` (λ, α ale modelului); `c3` (aceleași λ, α, dar tabelului i se dau doar ultimele 3 simboluri). La B0 iau brațele `oprit` și `a34b` din SIM-G **numai dacă** `s1-oprit-argmax` și `s1-a34b-argmax` regenerate ies cu același SHA-256; `c3` la argmax pe probă la B0 nu există încă și se generează.
**Măsurile** (aceleași funcții, `cod/simG2_mas.py`): a1 = media celei mai lungi bucăți identice cu A; a2 = câte răspunsuri au o bucată de peste 12 simboluri; b = câte au o bucată de 4 simboluri de 3 ori la rând; c = câte din primele 8 se potrivesc cu continuarea adevărată. **Zgomotul** fiecărui model, ca la SIM-G: |s1 − s2| la `oprit` (la 0,8 și |tragerile 1 − tragerile 2|), cel puțin 1 la numărări.

## Pragurile (scrise acum, neschimbate după cifre)
1. **Verdictul pe fiecare model, braț și mod** = pragul SIM-G: „nu strică” dacă a1 și a2 nu cresc cu mai mult de o treime față de `oprit` al aceluiași model (peste o treime, dar sub 2 × zgomotul = „nedovedit”) și b nu crește peste 2 × zgomotul; altfel „strică”.
2. **Răspunsul la întrebare** (pentru `a34b`, separat la argmax și la 0,8), pe fiecare model „mai bun” M față de B0. Copierea în plus: Δa1 = a1(a34b) / a1(oprit) − 1 și Δa2 = a2(a34b) − a2(oprit), pe medii.
   - **„Scade cu modelul”** dacă Δa1(M) ≤ ½ · Δa1(B0) **și** Δa2(M) ≤ ½ · Δa2(B0);
   - **„Nu scade”** dacă Δa1(M) ≥ 0,8 · Δa1(B0) **sau** Δa2(M) ≥ 0,8 · Δa2(B0) (sau verdictul 1 rămâne „strică” cu Δa1(M) ≥ 0,8 · Δa1(B0));
   - între ele: **„scade puțin”**.
   - La 0,8, dacă la B0 Δa1 ≤ 1/3 (deja „nu strică”), scriu doar dacă M rămâne „nu strică” sau trece în „strică”.
3. `c3`: doar verdictul 1, la fiecare model.

## Ce cred că iese (înainte de cifre)
- **Notele:** M8 puțin mai bun decât B0 (~1,98–2,01 față de 2,04); M4x2 tot puțin mai bun (~2,00–2,02), dar învață mai mult din A pe de rost.
- **λ ales:** mai mic la modelele mai bune: M8 ~0,3–0,35; M4x2 ~0,25–0,3 (modelul știe deja mai mult din A, tabelul aduce mai puțin). Câștigul la scor: M8 ~−8 %, M4x2 ~−6 %.
- **Modelul singur copiază mai mult** când e mai bun, mai ales M4x2 (a văzut A de patru ori): `oprit` a1 la argmax ~8–9 la M8, ~9–11 la M4x2 (B0: 7,5).
- **La argmax, `a34b`:** Δa1 scade puțin (B0 +148 % → M8 ~+90–110 %, M4x2 ~+60–90 %), a2 tot peste 100 → **„scade puțin”** la ambele, verdictul 1 tot **STRICĂ**. Adică: un model mai bun și un λ mai mic nu ajung singure; frâna tot trebuie.
- **La 0,8:** `a34b` rămâne „nu strică” la M8; la M4x2 cred că tot „nu strică”, dar la limită.
- **`c3`:** la argmax strică la toate trei (Δa1 ~+50–80 %); la 0,8 nu strică la toate trei.

## Ce nu va spune proba
Trei modele mici (cel mai bun tot în jur de 2 biți pe octet, departe de Kronos), un singur text, 200 de răspunsuri, două semințe. „Mai bun” aici înseamnă puțin mai bun; Kronos e mult mai bun și a văzut alt text. Proba spune doar în ce parte merge copierea când modelul crește puțin, nu cât va fi la Kronos.
