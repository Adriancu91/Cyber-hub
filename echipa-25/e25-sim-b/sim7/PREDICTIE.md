# SIM-7 · Memoria ca rezervă de fapte — predicția și pragul (scrise 2026-12-24 08:15, înaintea oricărei cifre a probei)

SIMULARE pe procesor (2 fire), model mic 4 × 256, lumea inventată a cercetașului (`echipa-25/e25-cercetas/proba-d/`).
Sarcina: nota centrului din 24 dec 07:50 din `SARCINA.md`. Nimic de aici nu spune ceva despre Kronos sau despre placă.

## Pragul (scris de centru, copiat neschimbat)
- **(b) „rezerva ajută la fapte”** dacă cea mai slabă sămânță (b) e peste cea mai bună sămânță (a) **și** media (b) ≥ 2 × media (a).
- **(c) „află lucruri noi doar din rezervă”** dacă răspunsurile exacte ≥ 30 %. (Hotărât acum: pe **media celor 4 semințe**; dau și fiecare sămânță.)
- Paza: cu λ = 0, (b) iese **identic** cu (a) (verificat în program, întrebare cu întrebare).

## Datele (hotărâte acum)
- Lumea: `cod/genereaza7.py` = `genereaza.py` al cercetașului (primii 2.000 de oameni la bit aceiași, verificat) + **200 de oameni
  de reglaj** (sămânța 2027), făcuți după. Pe ei se aleg k, τ, λ. Cei 1.000 de probă (indicii 1.000–1.999) rămân întregi, ca în notă.
- Vocabularul: ca la cercetaș, din lumea veche (1.776 de simboluri). Notă cinstită: contopirile BPE au văzut și textul oamenilor
  de probă (numele și valorile sunt aceleași liste ca la ceilalți; nu cred că schimbă ceva, dar o scriu).
- **(a)**: o biografie (o formulare) pentru **toți** cei 2.200, apoi întrebările doar pentru cei 1.000 „de învățare”.
- **(b)**: **același model** ca (a) (aceeași sămânță), plus memoria la ieșire în timpul răspunsului.
- **(c)**: biografiile **doar** pentru cei 1.000 de învățare + întrebările lor; oamenii de probă și de reglaj nu apar deloc la antrenare.
- Bugetul (ca în runda a doua a cercetașului, care a trecut paza): **7.200 de pași de text + 1.200 de pași de întrebări**, lot 16 × 128,
  lr 1e-3 / 3e-4, tăiați în bucăți de 1.800 de pași. **4 semințe (1–4)** la (a) și la (c). Ordinea: a1, c1, a2, c2, a3, c3, a4, c4.

## Memoria (ca la SIM-6)
- **Cheia:** intrarea în FFN-ul ultimului strat, după normă (`ln2` din blocul 4); **valoarea:** simbolul care urmează; căutare
  **exactă**, distanța L2 la pătrat. Fiecare text intră în memorie singur, de la poziția 0 (biografia + „\n”; întrebarea + răspunsul).
- **Memoria (b):** tot textul de învățare al modelului (a): cele 2.200 de biografii + întrebările și răspunsurile celor 1.000 de învățare.
- **Memoria (c):** textul de învățare al modelului (c) + **biografiile celor 1.000 de probă și ale celor 200 de reglaj** (cheile făcute cu modelul (c)).
- **Amestecul**, la fiecare simbol al răspunsului: p = (1 − λ)·p_model + λ·p_vecini, p_vecini ∝ exp(−d/τ) pe cei k vecini.
- **Reglajul** (doar pe cei 200 de reglaj, separat pe braț și pe sămânță): k ∈ {1, 4, 8, 16, 32, 64}, λ ∈ {0; 0,05; 0,1; 0,2; …; 0,9; 1},
  τ ∈ {0,25; 0,5; 1; 2; 4} × mediana distanței celui mai apropiat vecin pe reglaj. Criteriul: răspunsuri exacte pe reglaj (cu
  prefixul bun, care e același lucru cu alegerea lacomă când toate simbolurile ies bune); la egalitate λ mai mic, apoi k mai mic,
  apoi τ mai mic. Dacă alegerea iese la marginea de sus a lui k sau τ, lărgesc **o dată** (k până la 256, τ până la 16 ×), tot pe
  reglaj, **înainte** să mă uit la probă, și notez.
- **Nota pe probă:** alegere lacomă reală cu memoria (cel mult 16 simboluri, până la „\n”), potrivire exactă, ca nota cercetașului.
- **Informativ (fără prag):** memoria doar din biografii (fără întrebări); cât de des printre vecinii primului simbol al răspunsului
  e o cheie din biografia **aceluiași om**; ghicitul orb.

## Paza liniei de bază
Pierderea scade lin; memoria biografiilor ≥ 80 % la capătul textului ((a): pe oamenii de probă; (c): pe cei de învățare);
întrebările văzute ≥ 80 %; λ = 0 identic. Dacă nu: mă opresc și caut greșeala, fără verdict.

## Ce cred dinainte
- **(a)** media 5–12 % (cercetașul: 8,5 %, semințele 6,7 și 10,4); zgomotul 2–6 puncte.
- **(b)** media 8–14 %: memoria caută după **forma** contextului; starea de la „Răspuns:” seamănă cu alte întrebări, nu cu
  biografia omului, deci vecinii vin mai ales de la alți oameni. Verdict: **NU TRECE**, cu încredere ~75 %.
- **(c)** fără memorie ~2 % (ghicitul orb); cu memorie 2–8 %. Verdict: **sub 30 %**, cu încredere ~90 %.
- Vecinii „aceluiași om” la primul simbol al răspunsului: sub 20 % din cazuri.
- λ ales: mic (≤ 0,3) la (b); la (c) poate ieși mare, dacă modelul singur nu știe nimic.

## Ce nu va spune proba
Nimic despre Kronos, despre placă sau despre faptele din Wikipedia; o lume inventată cu 6 atribute fixe, un model de ~3,6 mil. de
parametri, un singur fel de cheie (cel din SIM-6). Un „nu” aici înseamnă „nu cu memoria asta, la modelul ăsta”, nu „ideea nu merge”.
