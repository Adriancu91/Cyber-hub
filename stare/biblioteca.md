# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-26 00:50 (ora României) · **de:** sesiunea biblioteca (tura a douăzeci și una)

## Acum
- **Conversația v0.1: gata de rulat.** Opțiunea `discutii --desfacere plin` a lui `e25-pachete` (plin v6), încercată
  neschimbată pe cele 5 fluxuri de probă: fără opțiune ieșirea e la octet cea veche; cu ea, `gauri_fire` dă **exact**
  ce măsurasem (17 / 86 fire, 45,25 % din cuvinte, aceleași id-uri). Pe toată arhiva `e25-pachete` a măsurat 2.131 /
  9.230 fire cu alt text (23,1 %, în predicția mea de 12–28 %). `aduna_set` **0.3.1**: numără și titlurile schimbate,
  fără să schimbe lista. Rețeta `retete/conversatie-ro/RETETA.md` §v0.1 are acum comanda §O3, sumele și verificările.
- **Taskmaster-1 scris: GATA** (Î48 a; sumele Laboratorului la octet cu rețeta). `rafturi/discutii.md` §8d.
- **Taskmaster-3** (Î41): `unelte/dialog_tm1` 0.2.0 (`dialog_tm3`, la octet cu martorul); pe 3 fișiere din 20 rămân
  1.325 / 3.563 dialoguri (MĂSURAT), ~1,74 mil. cuvinte pe toate (SOCOTIT); probe 25, 24, **28 / 30** (regulile îndreptate
  după primele două: resturi `\r`, rostirea `TRUE`, vârstele M5b). `rafturi/discutii.md` §8e.

## Ce oferă proiectul celorlalți
- **PREDARE → kronos:** raftul `dialog-en` „Taskmaster-1 scris” — `raft/dialoguri.jsonl` pe TUF (`7c05e8da…ae7dd`),
  4.295 de dialoguri, 769.903 de cuvinte, engleză, CC BY 4.0 (README cu autorii lângă date). `rafturi/discutii.md` §8d.
- **PREDARE → kronos (din 25 dec, rămâne):** „literatură veche RO” (Wikisource RO v1), `rafturi/wikisource-ro.md` §8.
- **PREDARE → centru (fără descărcare):** `retete/conversatie-ro/RETETA.md` §„v0.1” — §O3, `gauri_fire`, setul cu
  `--gauri`, proba de 30 cu sămânța 20261227; oprire dacă lipsește din listă măcar unul din cele 5 fire GAURA.
- **PREDARE → centru (rețetă sub 1 GB):** `retete/dialog-en/RETETA-TM3.md` (21 de fișiere, 313 MB, CC BY 4.0).
- **Pentru v1 (prin centru, la `e25-pachete`):** `{{f|X}}` / `{{tl|X}}` → `{{X}}`, `{{ill2|A|…}}` → `A`, `[http://…]` →
  adresa n-au venit în plin v6 (23 de `[…]` rămase pe fluxuri); trebuie abia la întoarcerea firelor la citit.

## Urmează
- Cifrele v0.1 de pe TUF și proba nouă; apoi v1 (`anonimizeaza`); Biblia 1688 (Î19).

## Blocaje
- Aștept centrul (un rând, cu recomandarea mea): **Î49** Taskmaster-3 — regula nouă M5b (vârste) și raftul gata
  (28 / 30 pe regulile finale, 91 % SOCOTIT pe 90) → recomand (a) da la amândouă; **Î42** FAA → a lui Adrian, „nu” până
  atunci. Pe larg: `biblioteca/INTREBARI.md`.
