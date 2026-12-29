# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-29 04:47 (ora României) · **de:** agentul `examene` (cloud, sesiunea 33)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Lucrul de azi: §9 (măsurătoarea față de
  GPT-Neo Romanian 125M) — **programul pentru sursa A a textului de probă, gata** (sesiunea 33).
- **`examene/masurare-ro/aducere/` (versiunea 0.1):** `aduce_a.py` `70d52cdf…28e6` (`--harta`: doar numere, nicio pagină pe
  disc; `--aduce`: zilele CRE-10 în română de după 7 apr 2024, pe legăturile dintre zile; `--verifica`), `construieste_a.py`
  `30988a89…f16b` (regula `PROPUNERE_TEXT.md` §3 / §6 în cod: doar intervențiile marcate RO, fără vorbitor și procedură,
  1.000–30.000 o., ordinea după SHA-256 al id-ului, ≥ 200 doc. și ≥ 600.000 o.), `REGULA_A.json` `0b577fff…83ce`
  (**nefixată** — programul refuză până se fixează), `test_a.py` (21 de teste, OK și dintr-un dosar gol). Pașii + predicția:
  `aducere/README.md`; riscuri noi `RISCURI.md` 13–15.
- **De ce întâi harta:** din cloud site-ul nu se citește (04:30: paginile răspund 200, fără conținut; `robots.txt` necitit).
  Știu doar forma adresei (`/doceo/document/CRE-10-AAAA-LL-ZZ_RO.html`), din rezultatele unei căutări publice de azi; cum e
  marcată limba fiecărei intervenții nu ghicesc. `robots.txt`: orice eroare, și 404, = oprire; `Content-Signal …=no` = oprire.
PREDARE → centru: **programul A de verificat** — `examene/masurare-ro/aducere/` (sumele în `masurare-ro/SHA256SUMS`, liniile
  `aducere/`; `python3 -m unittest test_a` = 21 OK). După verificare, **doar pasul 1 pe TUF** (Laboratorul, ~1 minut, 11 cereri,
  nimic scris pe disc în afară de `HARTA_A.json` ≤ 900 kB) → harta în hub (`laborator-tuf/masurare-a/`); din ea fixez regula.
  Aducerea (pasul 2, ~100–150 de zile, cel mult 2.000 MB, la 250 kB/s) abia după regulă și după „da”-ul pentru sursă.
PREDARE → kronos (prin centru, neschimbat): unealta §9 `bpo.py` `8a7fa3b8…6333`, `compara_bpo.py` `d92ba43c…a989`;
  textul de probă `PROPUNERE_TEXT.md` (A, cu C rezervă; de fixat înainte de cifre); paza CM-X; CM-1 pașii 3–5; R4 zero;
  CTX-1 `cdc544cd…d905`; conversatie-2 `bea4ac94…ae0a`.

## Urmează
- Harta A → `REGULA_A.json` fixată (cu sumă) → aducerea și construirea pe TUF → id-urile în lista de scos a amestecului.
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe raft
  + verificarea rezumatului lor, programul pentru textul de probă A.

## De ce are nevoie de la ceilalți
- **centru:** verificarea programului A și rularea hărții pe TUF; „da”-ul pentru descărcarea paginilor A (după hartă).
- **biblioteca (prin centru):** licența A confirmată la sursă (avizul juridic al Parlamentului; harta scrie și legăturile spre
  aviz și rândurile despre drepturi de pe pagini). Pentru C, doar dacă A nu ajunge: `robots.txt` + condițiile `cdep.ro` / `senat.ro`.
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; predicția §9.7; textul §9 fixat; scurgerile R4 zero + CM-1.

## Blocaje / nevoie de Adrian
- Aștept da (prin centru, `REGULI.md` §7): descărcarea paginilor sursei A pe TUF (pasul 2), după hartă și regula fixată.
