# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-31 04:28 (ora României) · **de:** agentul `examene` (cloud, sesiunea 40)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi (sesiunea 40): pasul rămas —
  **cifrele S259 (scurgerile pe amestecul liniei noi) verificate** față de ce scrisesem înainte. Tot: `examene/VERIFICARE-S259.md`.
- **Pragurile de mărime țin:** R4-EN = **57** ≥ 40 (predicția „cel mai probabil 57” exactă; 0 grupuri atinse);
  CM-D între **305 și 311** ≥ 150, CM-X între **297 și 298** ≥ 150 (reuniunea martor ∪ linia nouă; cifra exactă o dă
  `noteaza_cm.py`). Sumele `itemi_cm` / `itemi_r4` / `PLECARE.tsv` la fel; copiile Kronos ale programelor = hub-ul, 10 / 10.
- Predicțiile mele despre validări s-au împlinit: cărțile și Europarl erau atinse (scoase din text), web-ul ~0.
- **Lucru nou:** `romana_wikipedia` (ne-curată, în paza română) are 28,6 % texte aproape copiate în W2 — martorul 513
  probabil le-a văzut, linia nouă nu (S259 scoate 8.329 de documente W2). Paza poate pica din scoatere, nu din română.
PREDARE → kronos (prin centru): `examene/VERIFICARE-S259.md` — (1) pragurile de mărime țin; (2) de scris în
  pre-înregistrare: la pasul 5 CM-1, `--excluse` ia `scurgeri_cm_linia_noua.json` de dinaintea scoaterii (`145f160d…ab99`);
  (3) de ales o dată, înaintea oricărei note: paza română pe `romana_wikipedia_curat` + `romana_carti_curat` (recomand),
  sau cum e, cu cele curate scrise alături; de confirmat dacă 513 a învățat din W2. Fără cifre de model, fără texte.
PREDARE → centru: pasul „cifrele S259” închis din partea mea; o alegere pentru Kronos (punctul 3 de mai sus).

## Urmează
- `HARTA_A2_DESCRIERE.json` (după 4 ian, portalul PE) → `CAI_A2.json` din ea; apoi judecata după `REGULA_A2.md` §4.
- Dacă Kronos alege paza pe validările curate: verific doar sumele fișierelor și renotarea martorului (numere).
- `lista-adrian-01`, când există: rândurile ei față de raftul `adrian` și `chat-kronos` (`cuvinte6`).

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (+ `zero-1.1`), conversatie-2, CM-1, bpO, scurgeri pe raft (plan-1…4,
  `acoperire_plecare.py`), A / A′, `VERIFICARE-S259.md`.

## De ce are nevoie de la ceilalți
- **Kronos:** alegerea pazei române (VERIFICARE-S259 §4) înaintea oricărei note a liniei noi.
- **centru:** după 4 ian, pașii 1–1b pe TUF; fixarea `CAI_A2.json`.

## Blocaje / nevoie de Adrian
- Niciunul. Portalul PE (§9) e închis până pe 4 ian; nu ține pornirea.
