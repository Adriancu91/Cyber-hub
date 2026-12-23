# SIM-6b · „Vecinii din RAM” pe un model antrenat de 4 ori mai mult — pragul și predicția (scrise 2026-12-24 01:05, înaintea oricărei cifre)

SIMULARE pe procesor, model mic. Sarcina: nota centrului din 24 dec 00:47 (punctul 1) din `SARCINA.md`. Proba de dinainte: `sim6/` (−14,2 % la 3.000 de pași).

## Pragul (scris de centru, copiat neschimbat)
> câștigul (b) rămâne ≥ 3 % și peste 2 × zgomotul la modelul mai bun = „rămâne”; sub 1 % = „se topește”; între = „scade”.

Paza ca la SIM-6: λ = 0 dă exact nota fără magazie; pierderea scade lin.

## Cum se face (hotărât acum, nu se schimbă după cifre)
- **Modelul:** 4 × 256, aceeași rețetă ca SIM-6 (`cod/sim5.py`, brațul B0: lot 16, lr 1e-3 constant după încălzirea de 100 de pași, tăierea gradientului 1,0), **12.000 de pași** în loc de 3.000, semințele 1 și 2. Antrenarea se taie în 4 bucăți de câte 3.000 de pași (~18 min fiecare), reluate din starea completă (greutăți, optimizator, generatoare de numere). Paza în plus: la pasul 3.000, sămânța 1 trebuie să refacă **la bit** nota din SIM-6 (2,006211…).
- **Magaziile, textele, proba:** aceleași ca la SIM-6 (A = `antr.bin`, B = 3,05 × A, reglajul de 77 de articole, primele 160 de ferestre = 20.480 de poziții din proba nevăzută); **cheile refăcute cu modelul nou** (intrarea în FFN-ul ultimului strat, după normă, pe 16 biți). Căutare exactă.
- **Grila, lărgită acum, înaintea oricărei cifre** (la SIM-6 parametrii aleși ieșiseră la marginea grilei): k ∈ {8, 16, 32, 64, 128, 256}; λ ∈ {0,05; 0,1; 0,15; 0,2; 0,25; 0,3; 0,4; 0,5; 0,6; 0,7}; τ ∈ {1/16, 1/8, 1/4, 1/2, 1, 2, 4} × mediana distanței celui mai apropiat vecin pe reglaj. Alegerea se face **doar pe reglaj**. Dacă alegerea iese tot la marginea grilei (la λ sau τ), programul lărgește grila în direcția aceea (λ până la 0,9; τ până la 1/64 sau 16) **tot pe reglaj, înainte de a calcula ceva pe probă**, și notează lărgirea. k nu trece de 256 (atâția vecini se păstrează); dacă iese 256, se notează „la marginea lui k”.
- **Împărțirea:** ca la SIM-6 — context de 12 simboluri văzut în A / restul; plus „văzut în A sau B” / „nevăzut nicăieri” (ca `extra6.py`). Doar lămurire; pragul e pe toată proba.
- **Zgomotul:** |s1 − s2| fără magazie, pe aceleași poziții. Verdictul pe media celor două semințe.
- **Costul, pe un rând:** milisecunde de căutare pe poziție (2 nuclee, căutare exactă) și GB de magazie (pe 16 biți).
- **Modelul mai mare (6 × 384 la 12.000 de pași):** ar cere ~3 ore de antrenare pe sămânță pe 2 nuclee; **nu încape în sesiunea aceasta** înaintea SIM-5 (punctul 2 din notă). Rămâne pentru o sesiune de după SIM-5, cu aceeași predicție de mai jos.

## Ce cred dinainte
- Fără magazie, la 12.000 de pași: ~1,85–1,92 biți pe octet pe proba întreagă (față de 2,01 la 3.000); s-ar putea să se vadă puțină supraînvățare spre capăt (A e trecut de ~9,5 ori). Zgomotul ~0,2–0,5 %.
- **(a) doar A:** −3 % … −5 % (modelul a învățat mai mult din A, deci A în RAM aduce mai puțin nou).
- **(b) A + B:** **−8 % … −11 %**. Verdict așteptat: **„rămâne”** (cred cu ~80 %); „scade” ~18 %; „se topește” ~2 %.
- Partea din câștig adusă de B: peste jumătate (B e text pe care modelul nu l-a văzut niciodată).
- Pe grupe: context văzut în A — câștig tot mare (−35 … −50 %); restul — −6 … −9 %.
- Parametrii: λ 0,3–0,5, k 64–256, τ mic (1/8–1/4 × mediana).
- Costul: aceeași magazie (5,4 GB la A + B), ~50–60 ms pe poziție.

## Ce nu va spune proba
Nimic despre Kronos mare (1,24 biți pe octet), conversație sau viteza pe placă. Un model de 4,2 mil. de greutăți antrenat 12.000 de pași e tot mult mai slab decât Kronos; dacă câștigul scade de la 3.000 la 12.000 de pași, panta spune ceva, dar nu ajunge pentru o extrapolare sigură.
