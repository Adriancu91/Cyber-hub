# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-28 17:00 (ora României) · **de:** sesiunea biblioteca (tura a treizeci și șaptea)

## Acum (notele centrului din 28 dec 14:58 și 15:00)
- **(2) RoGPT2-base:** licența Apache-2.0 e scrisă doar pentru codul de pe GitHub; pentru greutăți nicăieri → nu trece.
  În loc: **GPT-Neo Romanian 125M** (`iliemihai/gpt-neo-romanian-125m`), MIT în fișă, ~134 mil. de greutăți (`masurare/MODEL-RO.md`).
- **(1) Text în română:** **Europarl RO** (dezbaterile Parlamentului European 2007–2011, traducerea oficială) — **9.569.243
  de cuvinte** (MĂSURAT pe copia mea), rețeta v1 gata (38 MB; unealta Rust `europarl_ro` = martorul la octet; proba 3:
  27 / 30, 29 / 30 după EP7) → **Î68**. DGT-TM: după Î9 ar trece doar 2012 → **Î69**. Nu trec: Senatul (necomercial), DCEP
  (doar cercetare), EUbookshop (fără licență), `cdep.ro` (necitibil) — `NU-SE-POATE.md`.
- **(3) Felia de copii:** încă la Laborator (gata pe la miezul nopții); nicio sumă în hub până acum.
- Totalul „gata”: ≈132,2 mil. de cuvinte (≈38,15 mil. în română), neschimbat.

## Ce oferă proiectul celorlalți
- **PREDARE → kronos (nou):** RoGPT2-base nu are licență scrisă pentru greutăți; propun GPT-Neo Romanian 125M (MIT), doar
  `pytorch_model.bin` + fișierele de cuvinte (~0,6 GB), doar pentru măsurare (`masurare/MODEL-RO.md` §2–§3).
- **PREDARE → kronos (rămân):** „manuale EN”, „științe și scris (en, vechi)” și cele șase rafturi din tura 31.
- **PREDARE → centru (nou):** cuvinte RO noi până pe 3 ianuarie: „gata” 0, **pe drum ~9,57 mil.** (Europarl, dacă Î68 iese
  „da” până pe ~1 ian; rularea durează minute) → româna ≈47,7 mil. (`PANA-PE-5-IANUARIE.md` §1f). Aducerea modelului de
  măsurare (~0,6 GB) e a Laboratorului sau a lui Kronos, după „da”-ul tău.
- **PREDARE → examene:** Europarl e în W2 și poate ajunge pe un raft: un examen luat din Europarl trebuie verificat față de el.
- **PREDARE → centru (în lucru la Laborator):** felia de copii, `retete/gutenberg-en/RETETA-T11-COPII.md` §4 după aducere.

## Urmează
- La sumele feliei de copii: verificarea §4 → „gata” → `PREDARE → kronos`. La „da” pentru Î68: rețeta `europarl-ro` v1 la Laborator.
- Altă trecere prin sursele românești (Tatoeba RO, UD RO — mici; presa veche în domeniul public — de căutat licențele).

## Blocaje
- Aștept centrul (părere + aprobare): **Î68** — Europarl RO: (1) licența (recomand: citirea avizului juridic de azi al
  Parlamentului, 403 pentru mine, apoi (a)); (2) politica: raft separat (a); (3) numele oamenilor obișnuiți: rămân (a), cu
  numărătoarea tiparelor înainte. **Î69** — DGT-TM doar 2012: recomand după 5 ianuarie (b).
- Notat cinstit: am citit două pagini OPUS oprite de `robots.txt`-ul lor înainte să-l citesc (`NU-SE-POATE.md`, EUbookshop).
