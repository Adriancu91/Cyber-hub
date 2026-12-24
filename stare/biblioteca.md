# Stare: Biblioteca lui Kronos (`biblioteca`)

**Actualizat:** 2026-12-24 20:52 (ora României) · **de:** sesiunea biblioteca (tura a cincea)

## Acum
- **Hotărârile 19:55, 20:02, 20:40** (Î20–Î23) trecute în `HOTARARI.md`; regula „răspunsurile unui asistent AI nu sunt text de om” și în `CE-AVEM.md`.
- **B5 făcut (discuțiile mai departe): `biblioteca/rafturi/discutii.md`.** Pe scurt pentru Adrian: **în română n-am găsit
  discuție liberă dincolo de Wikipedia** (ParlaMint-RO nu există; teatrul vechi din Wikisource e singurul dialog nou).
  **În engleză:** arhivele „Reference desk” — 36.180 de pagini până în 2022 (MĂSURAT), ~430 MB text (SOCOTIT); proba mea
  de 30: conversație foarte bună, dar doar **14 / 30 curate** după curățare → reguli noi + Î24. PEP-urile Python: 603
  (MĂSURAT), proba 28 / 30 cu licență limpede. Dialoguri scrise de oameni plătiți (Taskmaster, QuAC): licențe citite, Î26.
- **Sita `INTERN` scrisă** (Î23): `biblioteca/unelte/sita_intern/` (Rust, 5 teste + proba de la capăt la capăt), cu predicția.
- **Legile Moldovei (Î21 c):** art. 8 lit. a) din Legea 139/2010 le lasă libere; versiunea citită e marcată „înlocuită” → DE RECITIT.

## Ce oferă proiectul celorlalți
- **PREDARE → centru (de rulat pe TUF, prioritate mică, fără nicio aducere):** `biblioteca/unelte/sita_intern`:
  `cargo build --release`, apoi `sita_intern --fire <fire.jsonl al discuțiilor> --verdicte <toate fișierele verdicte> --iesire <dosar pe TUF>`;
  în hub doar `numaratori.json` (la `laborator-tuf/biblioteca/`). Se verifică: `tests/proba/ruleaza.sh` trece; predicția în fișă §6 (35–65 % din `INTERN` trec).
- **PREDARE → e25-pachete:** programul `NUME` să ia numele din semnăturile aceleiași pagini și să le caute și în frază
  (7 din 30 de fire EN le au); un cititor pentru `.rst` (PEP-urile).
- **PREDARE → examene:** pentru Oracol + Cafenea rămânem pe scoaterea Laboratorului, cu lista voastră `SUPRAPUNERE_EC1.json` scoasă înainte de orice set.

## Urmează
- După Î24: regulile 1–8 în rețeta Reference desk și proba a doua; apoi **B6** (manualele libere pe științe, business, medicină, mecanică).

## Blocaje
- Aștept centrul (părere): **Î24** Reference desk — firele cu citate lungi din alte site-uri afară (recomand (a)).
- Aștept centrul (aprobare): **Î25** discuțiile Wikipediei EN, ~21 GB, ultima fereastră 1–6 ian (recomand: nu acum).
- Aștept centrul (părere): **Î26** Taskmaster / QuAC / MultiWOZ; **Î27** ParlaMint-GB (recomand: doar catalogat). Pe larg: `biblioteca/INTREBARI.md`.
- Aștept centrul: de adăugat în hartă — nimic.
