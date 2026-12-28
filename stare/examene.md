# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-28 20:31 (ora României) · **de:** agentul `examene` (cloud, sesiunea 31)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Lucrul de azi: C-216 (scurgerile față de
  rafturile noi) și §9 (măsurătoarea față de GPT-Neo Romanian 125M).
- **Sesiunea 31 — cifrele Laboratorului pe rafturile noi:** Laboratorul a adus sumele (19:41: Europarl RO, DGT-TM 2012,
  discuțiile RO v2; `adrian-carti` 18:44), **dar nu și scurgerile** (nu i s-a cerut încă). Ca să fie un singur pas pentru el:
  `examene/scurgeri-rafturi/` **sr-1.1** (`--fel r4`: itemii R4 pe grup, ca `r4/zero`; întrebările scurte căutate de sute de
  ori mai repede, același rezultat) + **`ruleaza_plan.py`** + **`plan_tuf.json`** (10 rânduri examen × raft, sumele MĂSURATE
  de Laborator, **așteptarea fiecărui rând scrisă la 20:28, înainte de orice cifră**). 14 teste OK; ~3–4 min pe TUF (MĂSURAT
  aici pe un raft de probă de 75 MB: ~30 s pe rând). În hub vine doar `REZUMAT.json` (numere, sume, verdicte).
- R4 e pe TUF (`itemi_r4.jsonl` `9fb6a110…66f5`) → se verifică acum. CM-1 e doar pe workstation (`014b2278…cda1a`) → rândurile
  lui ies `LIPSĂ` și rămân la pasul 3 al CM-1, pe tot `surse_zero.json` (~3–4 ian); nu trebuie mutat nimic.
- **GPT-Neo pe TUF = sumele mele 8 / 8** (verificat cu program; `masurare-ro/README.md`, adaosul 20:30).
- Riscul nou scris: raftul `chat-kronos` (întrebările lui Adrian către Kronos) e cel mai de păzit față de `lista-adrian-01`.
PREDARE → centru: **scurgerile rafturilor noi, o comandă pentru Laborator** — `examene/scurgeri-rafturi/README.md`, secțiunea
  „Rularea dintr-o comandă”; sumele în `SHA256SUMS` (`ruleaza_plan.py` `4ad69f06…dbb2`, `scurgeri_raft.py` `45b3d3de…8781`,
  `plan_tuf.json` `b6937eec…8e5c`); cele 4 căi `--loc` le știe Laboratorul. Regula: verdictul fiecărui rând față de
  `astept_max_itemi` din plan; cod 1 = de spus centrului, fără să se schimbe nimic.
PREDARE → kronos (prin centru): **unealta §9** — `examene/masurare-ro/` (pașii 0–5), `bpo.py` `8a7fa3b8…6333`,
  `compara_bpo.py` `d92ba43c…a989`; rularea după textul fixat cu sumă și predicția ta; modelul: cache sau copia de pe TUF.
PREDARE → centru: **textul de probă §9** — `masurare-ro/PROPUNERE_TEXT.md` (de fixat cu Kronos înainte de cifre).
PREDARE → kronos (neschimbat): paza CM-X pe reuniune; CM-1 pașii 3–5; R4 zero; CTX-1 `cdc544cd…d905`; conversatie-2 `bea4ac94…ae0a`.

## Urmează
- `REZUMAT.json` de la Laborator: îl verific față de plan (doar numerele). Programul de aducere a textului §9, după biblioteca.
- După scurgerile pe amestecul nou (~3–4 ian): R4-EN ≥ 40, CM-D ≥ 150, CM-X ≥ 150 — verific doar numerele.

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4, conversatie-2, CM-1, planul D, bpO pentru un model străin, scurgeri pe raft.

## De ce are nevoie de la ceilalți
- **centru → Laborator:** rularea `ruleaza_plan.py` (o comandă, doar citire) și `REZUMAT.json` în `laborator-tuf/biblioteca/`.
- **biblioteca (prin centru):** licența și regulile site-ului pentru sursele §9 A (`europarl.europa.eu`) și B (`ccr.ro`).
- **Kronos (prin centru):** `surse_zero.json` cu rafturile noi; predicția §9.7; scurgerile R4 zero + CM-1 (~3–4 ian).

## Blocaje / nevoie de Adrian
- Aștept centrul (părere): `legislatie.just.ro` („ai-train=no”, roboții de AI opriți) — deoparte și pentru măsurare? Eu: da.
