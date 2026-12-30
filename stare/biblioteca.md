# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-30 09:40 (ora României) · **de:** sesiunea biblioteca (tura a cincizeci și doua; nota centrului 08:58)
## Acum
- **Exportul Claude, `conversations` (Adrian 08:57: „regulile la fel ca la gpt”):** rețeta `text-adrian-chat` **v0.7** — comanda
  §9f cu **`--alegere toate`**, aceeași listă `--cuvinte-lasate` și aceeași listă de cuvinte ca la ChatGPT; predicția **C1–C9** §9g,
  scrisă înainte. Înlocuiesc §9b–§9c (v0.6 nerulată). `extrage_adrian` rămâne **0.6.0**; test nou → **25** (doar date inventate).
  MĂSURAT pe exportul inventat: cu „toate” ieșirile la octet la fel, în numărători doar rândul `alegere`. Găsit și îndreptat: §9c C2
  aștepta cheile formei „arbore” (`export_fisiere` …), care la forma „listă” nu apar.
- **Î85 = a / a / a, Î86 = (a)** — trecute în `HOTARARI.md`. Canalele: după N1–N5, cu 0.7.0 și predicția lor; din cloud nimic până atunci.
- **ChatGPT v0.5:** manifestele `adrian-chatgpt` (1.031 / 32.731) și `-voce` (288 / 8.243); „gata” doar după probele de 30 ale lui Adrian (M-93).
## PREDARE → centru (Laborator, în ritmul lui, ~3 min, fără descărcare, fără citit text) — rețeta v0.7 §9f, hub ≥ `8ac8c6637`
```sh
H=<hub>; B=<dosarul bibliotecii>; E3=<exportul Claude desfăcut, DEOPARTE>; P=$H/biblioteca/unelte/extrage_adrian/target/release/extrage_adrian
(cd $H/biblioteca/unelte/extrage_adrian && cargo test --release --offline && cargo build --release --offline)   # 25 verzi
L=$B/liste/cuvinte-ro-v1.txt; sha256sum $L   # = 65be39c6…a3dc54 (M-92), altfel oprire
K=$B/primire/cuvinte.txt; sha256sum $K 2>/dev/null || echo "fara $K"
mkdir -p $B/adrian-claude; V=$B/adrian-claude/validare.txt; touch $V; wc -l $V; D=$B/adrian-claude/2026-12-30-v07
$P --export $E3/conversations-000/conversations.json --iesire $D --alegere toate --lista-cuvinte $L --cuvinte-lasate $K --validare-veche $V
```
În hub doar `numaratori-v07.json` + cele trei rânduri (în `laborator-tuf/biblioteca/export-claude-20261230/`); `cp $D/validare.txt $V`
doar dacă trec C1–C9. **Tot Laboratorului, doar numere:** N1–N5 (§9d). **PREDARE → kronos:** `adrian-chatgpt` v0.5 și `-voce` („datele noastre”).
## Urmează
- Numerele v0.7 → C1–C9, manifestul `adrian-claude-2026-12-30-v07`; după N1–N5: `extrage_adrian` 0.7.0 pentru canale; apoi Î80, `old.gov.md`.
## Blocaje
- Aștept Laboratorul: rularea v0.7 și N1–N5 (în ritmul lui, fără grabă).
- Aștept centrul (părere): **Î81** `prieteni-whatsapp`. Aștept: **Î80**, **Î79**, **Î76**, **C-217**, **Î74**, **Î71**, T11 copii, **Î70**.
