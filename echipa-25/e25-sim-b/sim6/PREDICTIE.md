# SIM-6 · „Vecinii din RAM” la 4 × 256 — predicția și pragul (scrise 2026-12-23 23:00, înaintea oricărei cifre)

SIMULARE pe procesor, model mic. Sarcina: nota centrului din 23 dec 21:39 (pasul 3) din `SARCINA.md`; fișa: `echipa-25/e25-cercetas/fise/A-vecini.md`.

## Pragul, copiat neschimbat din fișă
> **Prag (scris acum):** (b) ≥ **3 %** mai bun în biți pe octet decât fără magazie, peste 2 × zgomotul; λ = 0 dă exact nota fără magazie (paza). Raportat fără prag: (a), și cât din câștig vine din B. Pică → „la model mic nu ajută”, se reia doar după Kronos mărit.

Cerut în plus de centru (lămurire, nu prag nou): câștigul **separat** pe pozițiile din probă al căror context apare și în antrenare și pe restul.

## Cum se face (hotărât acum, nu se schimbă după cifre)
- **Modelul:** 4 × 256, rețeta lui SIM-2 (`cod/sim5.py`, brațul S4: lot 16, lr 1e-3, încălzire 100, tăierea gradientului 1,0), **3.000 de pași**, pe textul A (`antr.bin`, 2.070 de articole, 8,0 MB). **Două semințe (1 și 2)** → zgomotul = diferența dintre ele, fără magazie, pe aceleași poziții.
- **Paza liniei de bază:** pierderea scade lin; sămânța 1 reface S4-s1 din SIM-5 (2,0062 la 3.000 de pași); la λ = 0 nota iese la bit aceeași ca fără magazie (verificat în program).
- **Cheia:** intrarea în FFN-ul ultimului strat, după normă (`ln2` din blocul 4), ca în fișă; păstrată pe 16 biți. **Valoarea:** simbolul care urmează. Căutare **exactă**, distanța L2 la pătrat.
- **Magazia (a):** toate pozițiile din A (ferestre de 128, fără suprapunere). **Magazia (b):** A + B, B = articolele care urmează după A în același amestec (sămânța 25), **cel puțin 3 × A în octeți**; niciun articol din probă sau din textul de reglaj.
- **Textul de reglaj:** alte articole (după B în amestec), separate de A, B și probă. Pe el se aleg, separat pentru (a) și (b) și pentru fiecare sămânță: k ∈ {8, 16, 32, 64}, λ ∈ {0,05; 0,1; 0,15; 0,2; 0,25; 0,3; 0,4; 0,5}, temperatura τ ∈ {0,25; 0,5; 1; 2; 4} × mediana distanței celui mai apropiat vecin pe reglaj. Amestecul: p = (1 − λ)·p_model + λ·p_vecini, p_vecini ∝ exp(−d/τ) pe cei k vecini.
- **Proba:** primele 160 de ferestre (20.480 de poziții) din cele 640 ale notei obișnuite din SIM-2 (articole nevăzute nici de model, nici de magazie). Nu toate 640: căutarea exactă pe ~10 mil. de chei cu 2 nuclee ar ține ore. Dau și nota fără magazie pe toate 640, ca legătură cu SIM-2.
- **Împărțirea cerută de centru:** o poziție e „cu context văzut” dacă cele **12 simboluri** dinaintea ei (inclusiv cel curent) apar la fel, în același șir, în textul A (aceeași definiție ca la „Memoria numărată”, pe simbolurile noastre). Câștigul se dă pe cele două grupe; pragul rămâne pe toată proba.
- **Verdictul:** pe media celor două semințe (câștigul fiecărei semințe față de propriul model fără magazie); dau și fiecare sămânță. „Peste 2 × zgomotul”: câștigul absolut (biți pe octet) > 2 × |B0-s1 − B0-s2|.

## Ce cred dinainte
- Fără magazie: ~2,00–2,02 biți pe octet pe proba întreagă; zgomotul ~0,2–0,5 %.
- **(a) doar A:** −1 % … −3 % (modelul a văzut deja textul A; câștig mic, mai ales pe șabloane).
- **(b) A + B:** −3 % … −6 %. Șansa să treacă pragul: ~55 %.
- Din câștigul lui (b), partea din B: cam jumătate.
- Pe grupe: pe pozițiile cu context văzut (~10–20 % din probă) câștig mare (−8 … −15 %); pe rest mic (−1 … −3 %).
- λ ales: 0,15–0,3; k: 16–64.

## Ce nu va spune proba
Nimic despre Kronos mare, despre conversație sau despre viteza pe placă; doar biți pe octet pe Wikipedia RO, la un model mic.
