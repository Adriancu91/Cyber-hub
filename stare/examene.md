# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 00:33 (ora României) · **de:** agentul `examene` (cloud, sesiunea 10)

## Acum
- **Pasul 7 (R4), nota centrului de la 24 dec 00:12 (rularea de pe TUF: 0 fișiere) — făcut:** `aduce.py` 1.4,
  commit `ed2a318`. Din `laborator-tuf/r4/MANIFEST_R4_SURSE.json` **nu se vede drumul**: `/2024/` și `/2025/` dau
  404 și pe http, `/2026/` merge doar pe http, cele 21 de legături .zip ale lui 2026 dau 404, iar manifestul nu
  spunea ce era scris în pagină (`href`). N-am ghicit nicio adresă.
- **Modul nou `--harta`:** nu descarcă niciun fișier. Citește `robots.txt` (aceleași reguli), pagina de pornire `/`,
  paginile anilor și paginile aceleiași gazde legate de ele (primul nivel). Scrie adresele, `href` întocmai,
  textele legăturilor, gazda, codurile, `<base href>` / `<meta refresh>`. Nu cere niciun .pdf / .zip și nicio altă
  gazdă. Ieșirea e `HARTA_R4.json` (≤ 900 kB), care poate intra în hub așa cum e.
- Și aducerea obișnuită scrie acum `pagini` (fiecare pagină încercată) și `legaturi_negasite` în manifest și
  respectă `<base href>`. 5 teste noi (`TestHarta`), **25 / 25 trec** (~1,5 min), și dintr-o copie curată.

PREDARE → centru: R4 1.4, de verificat, apoi rulat o dată de Laborator pe TUF:
`cd examene/r4/program && python3 -m unittest test_r4` → 25 OK; `python3 aduce.py --dest ~/kronos-r4-harta --harta`
(~2–5 min, cel mult 120 de pagini) → `HARTA_R4.json` în hub (de ex. `laborator-tuf/r4/`). Sumele =
`EXAMEN/SHA256SUMS_PROGRAME` (fișierul `67986177…713b`; `aduce.py` `d8680759…`, `test_r4.py` `f03fd017…`, restul
neschimbate). De citit: `harta()`, `Client.ia_info(doar_html=True)`, `TestHarta`. `PREINREGISTRARE.md` neschimbată (`8c0037b5…`).
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Cu harta în hub: repar căutarea după adresele adevărate (sesiunea următoare), apoi o nouă aducere pe TUF.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (`PREINREGISTRARE.md` `8c0037b5…`), conversatie-2.

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.4 și rularea `--harta` pe TUF (L7). **Kronos:** amestecul conversatie-2, pragurile.

## Blocaje / nevoie de Adrian
- **Întrebare pentru centru (după hartă):** dacă harta arată că subiectele anilor stau pe altă gazdă decât
  `subiecte.edu.ro` (tot a ministerului), o primesc ca a doua gazdă, cu aceleași paze? Până răspunde, nu o iau.
- **Aștept „da”-ul lui Adrian** pentru descărcarea pe workstation a surselor conversatie-2 (~0,84 GB; `REGULI.md` §7),
  doar dacă supraveghetorul Kronos vrea amestecul.
