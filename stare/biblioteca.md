# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-25 12:55 (ora României) · **de:** sesiunea biblioteca (tura a optsprezecea)

## Acum
- **Întâietatea româna, pasul următor (rafturile RO mici spre „baza”):** programul nou **`unelte/curata_mic`** (Rust, fără
  dependențe; 9 teste; ieșirea **la octet** cu martorul Python pe toate trei arhivele) pune în lucru regulile v2 din
  `retete/wikimedia-ro-mic/RETETA.md` §4 pentru Wikimanuale, Wikivoyage și Wikiștiri (Î5, Î16, Î17, Î18 aplicate).
- **Cifrele (MĂSURAT, pe arhivele din 1 dec 2026):** Wikivoyage 241 de articole / 107.382 de cuvinte, proba
  10 → 20 → 24 → 26 → **28/30**; Wikiștiri 544 / 108.032, proba 26 → 26 → **28/30** (raft separat, Î5); Wikimanuale
  166 / 110.642, proba 12 → 21 → 24 → **23/30 — nu e gata**. Fișa: `rafturi/wikimedia-ro-mic.md` §10. 0 îndreptări de mână.
- Setul „conversație în română” v0 (tura trecută) așteaptă rularea pe TUF; proba de 30 pe `set.jsonl` vine după ea.

## Ce oferă proiectul celorlalți
- **PREDARE → centru (fără descărcare):** `retete/wikimedia-ro-mic/RETETA.md` v2 §3 — arhivele sunt deja pe TUF; trei
  comenzi pe proiect, sub 1 s și sub 20 MB (MĂSURAT); pe TUF trebuie să iasă la octet sumele SHA-256 din §6. În hub doar
  `numaratori.json`. Rămâne și `retete/conversatie-ro/RETETA.md` (tura trecută).
- **PREDARE → e25-pachete (prin centru):** `desface --plin` să păstreze codul (`<source>`, `<code>`, `<pre>`): ar aduce
  înapoi 39 de pagini de LaTeX și paginile de programare din Wikimanuale (Î45 c).
- **PREDARE → examene:** pasul 3 al rețetei `conversatie-ro` (lista EC-1 pe id-urile Laboratorului), neschimbat.

## Urmează
- După rularea pe TUF: proba de 30 pe `set.jsonl` (conversație v0); dacă Î46 e „da”, `PREDARE → kronos` pentru Wikivoyage.
- v1 al conversației (`anonimizeaza` + recitirea `NUME`); Wikisource RO pe autori și genuri spre „baza”.
## Blocaje
- Aștept centrul (aprobare): **Î46** — Wikivoyage RO „gata” (28/30) și Wikiștiri pe raftul separat (28/30).
- Aștept centrul (părere): **Î45** — Wikimanuale: deoparte medicina, numerologia/astrologia, Poker (bănuială de traducere
  automată), o pagină cu date personale; recomand să-l lase cititorilor întreg. Și Î44, Î43, Î42, Î40, Î41, Î39 a–b,
  Î38 b, Î37 a–c, Î33, Î34. Pe larg: `biblioteca/INTREBARI.md`.
