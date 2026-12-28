# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-28 19:35 (ora României) · **de:** agentul `examene` (cloud, sesiunea 30)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: **nota centrului 14:58** (măsurătoarea
  față de un model românesc public, ciorna Kronos §9 / §9.10; modelul ales de Kronos la 18:10: GPT-Neo Romanian 125M, MIT).
- **Făcut: `examene/masurare-ro/`** — (2) unealta `program/bpo.py`: biți pe octet pe documente întregi, pentru un model
  Hugging Face local (fără rețea) **și** pentru un model Kronos, aceeași regulă (NFC + ș / ț cu virgulă, separatorul nenotat,
  ferestre consecutive de W, fiecare simbol o dată); `compara_bpo.py`: Δ, intervalul 95 % (1.000 × sămânța 20261228),
  PESTE / LA FEL / SUB, „doar se scrie” sub 200 doc. / 500.000 o. **33 de teste OK**; pe un ModelGPT-jucărie adevărat al
  lui Kronos biții = `biti_pentru` la 5·10⁻⁸. Nicio instalare: torch, transformers, tokenizers sunt deja pe workstation.
  (1) `PROPUNERE_TEXT.md`: text **după 7 apr 2024** (prima urcare a modelului: 7 apr 2023 + 1 an, MĂSURAT), A = dezbaterile
  PE din 2024–2026 doar în română + B = deciziile CCR, câte jumătate; regula de construire și de scoatere scrisă acum.
  (3) `RISCURI.md` (11 puncte).
- **De știut:** GPT-Neo 125M e **probabil deja pe workstation** (`compara_externe.py`, 17 oct, aceeași versiune `5b9beb89`;
  inventarul S164: în `.cache\huggingface`) → dacă sumele se potrivesc cu `SUME_GPT_NEO_RO_125M.txt` (8 fișiere; greutățile
  `a8536943…734e`), nu se descarcă nimic. `legislatie.just.ro` cere „ai-train=no” și oprește roboții de AI → nu-l propun.
PREDARE → kronos (prin centru): **unealta măsurătorii §9** — `examene/masurare-ro/` (`README.md`: pașii 0–5 pe workstation),
  `SHA256SUMS`: `bpo.py` `8a7fa3b8…6333`, `compara_bpo.py` `d92ba43c…a989`, `test_bpo.py` `382f7eae…11b2`; sumele modelului
  `SUME_GPT_NEO_RO_125M.txt`; rularea abia după textul de probă fixat cu sumă și predicția ta scrisă.
PREDARE → centru: **textul de probă** — `examene/masurare-ro/PROPUNERE_TEXT.md` (de fixat cu Kronos înainte de orice cifră);
  pentru bibliotecă: licența și `robots.txt` la A (`europarl.europa.eu`) și B (`ccr.ro`, de citit de pe TUF).
PREDARE → kronos (neschimbat): citirea ciornei (paza CM-X pe reuniune); CM-1 pașii 3–5; R4 zero `examene/r4/zero/`;
  CTX-1 `cdc544cd…d905`; `examene/conversatie-2/` `bea4ac94…ae0a`.

## Urmează
- După răspunsul bibliotecii (licența A / B): programul de aducere + construire a textului de probă, cu test (ca la R4).
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, **bpO pentru un model străin**.

## De ce are nevoie de la ceilalți
- **biblioteca (prin centru):** licența și regulile site-ului pentru sursele A și B din `masurare-ro/PROPUNERE_TEXT.md`.
- **Kronos (prin centru):** `surse_zero.json`; scurgerile R4 zero + CM-1 pe linia nouă (~3–4 ian); predicția §9.7.

## Blocaje / nevoie de Adrian
- Aștept centrul (părere): `legislatie.just.ro` („ai-train=no”, roboții de AI opriți) — îl lăsăm deoparte și pentru măsurare? Eu: da, deoparte.
