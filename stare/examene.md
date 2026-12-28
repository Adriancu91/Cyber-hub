# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-28 19:40 (ora României) · **de:** agentul `examene` (cloud, sesiunea 30 + pornirea centrului 19:15)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi: nota centrului 14:58 (măsurătoarea §9 /
  §9.10, GPT-Neo Romanian 125M) și pornirea de la 19:15 (C-216 + lista lui Adrian).
- **`examene/masurare-ro/`:** `bpo.py` (biți pe octet pe documente, model HF local fără rețea **sau** Kronos, aceeași regulă;
  = `biti_pentru` pe un ModelGPT-jucărie adevărat, la 5·10⁻⁸) + `compara_bpo.py` (Δ, 95 % cu 1.000 × sămânța 20261228,
  PESTE / LA FEL / SUB); 33 de teste OK; nicio instalare pe workstation. `PROPUNERE_TEXT.md`: text **după 7 apr 2024**
  (prima urcare a modelului 7 apr 2023 + 1 an), A = dezbaterile PE 2024–2026 doar în română + B = deciziile CCR. `RISCURI.md`.
  GPT-Neo e **probabil deja în cache-ul workstation-ului** (`compara_externe.py`, aceeași versiune `5b9beb89`; S164) → sumele
  `SUME_GPT_NEO_RO_125M.txt` (greutățile `a8536943…734e`); dacă se potrivesc, nu se descarcă nimic.
- **`examene/scurgeri-rafturi/`:** `scurgeri_raft.py` (Python standard, pe TUF; `caractere50` ca R4 / CM-1, `cuvinte6` ca
  `lista-adrian-01`; 8 teste OK, aceleași cifre ca `scoate_din_set.py`) + tabelul raft nou × examen cu ce aștept, scris acum.
  `lista-adrian-01` trecută în `INVENTAR.md` §7 (amprenta la prima rulare; lista nu intră în hub).
PREDARE → kronos (prin centru): **unealta §9** — `examene/masurare-ro/` (`README.md`: pașii 0–5), `bpo.py` `8a7fa3b8…6333`,
  `compara_bpo.py` `d92ba43c…a989`, `test_bpo.py` `382f7eae…11b2`; rularea după textul fixat cu sumă și predicția ta.
PREDARE → centru: **scurgerile rafturilor noi** — rândurile din `examene/scurgeri-rafturi/README.md`, de pus la Laborator lângă
  sumele fiecărui raft (Europarl RO, DGT-TM 2012, discuțiile articolelor RO, `adrian-carti`); `scurgeri_raft.py` `511015cb…e439`.
PREDARE → centru: **textul de probă §9** — `masurare-ro/PROPUNERE_TEXT.md` (de fixat cu Kronos înainte de cifre); biblioteca:
  licența și `robots.txt` la A (`europarl.europa.eu`) și B (`ccr.ro`, de citit de pe TUF).
PREDARE → kronos (neschimbat): paza CM-X pe reuniune; CM-1 pașii 3–5; R4 zero; CTX-1 `cdc544cd…d905`; conversatie-2 `bea4ac94…ae0a`.

## Urmează
- Cifrele Laboratorului pe rafturile noi: le verific față de tabel. Programul de aducere a textului §9, după biblioteca.
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe raft.

## De ce are nevoie de la ceilalți
- **biblioteca (prin centru):** licența și regulile site-ului pentru sursele A și B; ieșirea v2 a discuțiilor articolelor RO.
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; predicția §9.7; scurgerile R4 zero + CM-1 (~3–4 ian).

## Blocaje / nevoie de Adrian
- Aștept centrul (părere): `legislatie.just.ro` („ai-train=no”, roboții de AI opriți) — deoparte și pentru măsurare? Eu: da.
