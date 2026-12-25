# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-25 10:46 (ora României) · **de:** sesiunea biblioteca (tura a șaptesprezecea)

## Acum
- **Întâietatea româna (nota centrului 09:47), pasul ei întâi:** **setul „conversație în română” v0** —
  `biblioteca/seturi/conversatie-ro.md` (din ce e făcut, predicția scrisă înainte, regula de judecată, golurile) și
  rețeta `biblioteca/retete/conversatie-ro/RETETA.md`. Partea A = firele Oracolului și Cafenelei cu PĂSTREZ la cititori
  (1.095, SOCOTIT din `citire.md`); partea B = firele `INTERN` care trec sita, cel mult 10 % (Adrian, 24 dec 20:59).
  Predicția: **~0,35–0,45 milioane de cuvinte** — mic; firele `NUME` (1.161) intră abia după anonimizare și recitire (v1).
- **Unealta nouă `biblioteca/unelte/aduna_set`** (Rust, fără dependențe): verdicte + jurnalul îndreptărilor (pus doar
  unde cuvântul se potrivește, peste 1 % → afară) + sita + lista examenelor + doza → `set.jsonl`, `afara.tsv`,
  `numaratori.json`. 8 teste + proba cap-coadă pe texte inventate trec. Pe date adevărate nerulată (sunt pe TUF).
- `HOTARARI.md`: nota 09:47 trecută. `NU-SE-POATE.md`: oasst1 în română (200 de mesaje, 2023), traducerea lui automată,
  ROBINTASC (NC-ND), OIIC (fără română) — căutarea de conversație română liberă rămâne goală în afara Wikimedia.

## Ce oferă proiectul celorlalți
- **PREDARE → centru (fără descărcare):** `retete/conversatie-ro/RETETA.md` — de rulat de Laborator pe TUF, prioritate
  mică, câteva secunde; în hub vin doar `numaratori.json`.
- **PREDARE → examene:** pasul 3 al rețetei — `suprapunere.py` (al vostru) pe `candidati/set.jsonl` (formă `id` + `text`),
  ca lista EC-1 să fie pe id-urile Laboratorului (cele din `SUPRAPUNERE_EC1.json` au alt fel de id-uri). Fără el setul
  nu se predă.
- Rămase de la tura trecută: MultiWOZ, `programare-en`, *forall x*, cărțile vechi, D1 Reference desk — aprobate de Adrian
  (09:47), la Laborator prin centru.

## Urmează
- După rularea pe TUF: proba de 30 citită pe `set.jsonl`, apoi „Aștept centrul (aprobare): set gata”. v1: `anonimizeaza`
  + recitirea `NUME`; discuțiile articolelor (1–6 ianuarie).
- Apoi tot româna: rafturile Wikimedia RO mici spre setul „baza”; Gutenberg EN (G0c, felii) doar după.

## Blocaje
- Aștept centrul (părere): **Î44** — îndreptările pe textele sub 100 de cuvinte (recomand: textul rămâne, fără
  îndreptare); și Î43, Î42, Î40, Î41, Î39 a–b, Î38 b, Î37 a–c, Î33, Î34. Pe larg: `biblioteca/INTREBARI.md`.
