# C · Lățimea dublată prin clonare (768 → 1.536), cu aceleași răspunsuri la pornire
**Ce e:** fiecare matrice a modelului mic se pune de două ori pe rânduri și pe coloane, împărțită la 2; înglobarea, LN-urile și
deplasările se repetă; capetele atenției se dublează (12 → 24, aceeași mărime a capului). Modelul de 2 ori mai lat dă exact
aceleași ieșiri ca cel mic, apoi se antrenează mai departe. Adâncimea rămâne aceeași.

**Sursa (deschisă):** Samragh, Mirzadeh, Alizadeh, Faghri, Cho, Nabi, Naik, Farajtabar — „Scaling Smart: Accelerating Large
Language Model Pre-training with Small Model Initialization” (arXiv 2409.12903 v1, 2024; https://arxiv.org/html/2409.12903v1).
Licența: neafișată în textul citit → doar ideea.
**Raportat:** lățime × 2 la OPT 350 M → 1,3 mld., Pythia 410 M → 1,4 mld., OLMo 1 mld. → 2,9 mld.: aceeași precizie medie finală
cu **2,2–4×** mai puțin antrenament, și precizie finală mai bună; OLMo-ul mare ajunge cu 250 mld. simboluri în loc de 2,4 trilioane.
Sursa mai bine antrenată ajută mai mult la început, diferența se strânge apoi; 1,3 mld. × 2 bate 350 M × 4 (ambele spre 5,3 mld.).
**Probleme raportate:** **uitare bruscă la începutul antrenării** (mai ales la OLMo), recuperată „cu antrenare suficientă”, cauză
necunoscută; neuronii dublați pornesc identici (au observat că se despart, probabil din dropout — dacă rețeta noastră n-are dropout (nu am verificat), la noi
s-ar putea să nu se despartă: risc nedovedit); zgomotul adăugat: textul lucrării se contrazice (puțin folos / grăbește).
Bonus de reținut (din MSG, fișa rampei): acolo greutățile noi la întâmplare + mască au bătut copierea pe lățime.

**Ce cere de la motor:** o lățime nouă peste tot: toate programele plăcii sunt reglate pe E = 768, 12 capete; E = 1.536 cere
forme noi de pătrățele, probe la bit, harta mărimilor refăcută; plus regula de clonare în `grow` (ușoară).
**Costul:** 12 × 1.536 ≈ 365 M greutăți (≈ 4× pe strat) → nu încape azi; ar cere stratul refăcut + Adam-mini și probabil mai
mult (socoteala nu e făcută pentru E = 1.536). Pasul ~3–4× mai lent. Mult lucru de motor înainte de primul rezultat.
**Riscuri:** uitarea de la început; simetria fără dropout; lucrarea e de la 350 M în sus, engleză, cu sute de miliarde de simboluri
(noi: ~1,35 mld. de simboluri în amestec — un model de 4× nu are text destul, cf. `idei/2026-11-10_kronos-mare-pe-ce-avem.md` p. 4).

**Proba mică pe procesor (propusă, pentru mai târziu):** 4 × 128 antrenat 10 % din T, clonat la 4 × 256, față de 4 × 256 de la zero,
timp egal T, aceeași mașină și text ca SIM-2; L de 2 ori (zgomotul). **Prag:** (a) imediat după clonare nota identică (≤ 0,002);
(b) la T clonatul mai bun decât cel de la zero cu ≥ 2 × zgomotul și fără „uitare” mai mare de 0,05 biți/octet în primii 200 de pași.
**Verdict: MAI TÂRZIU.** Câștigul raportat e mare, dar cere o lățime nouă în tot motorul și text de câteva ori mai mult. Întâi
adâncimea (fișele stivei și rampei), care folosește forma de azi.
