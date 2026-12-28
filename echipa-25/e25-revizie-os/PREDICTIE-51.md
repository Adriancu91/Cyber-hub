# Predicția 51 — trecerea 53 (2026-12-28), C-215 (A): fereastra de chat cu Kronos — scrisă ÎNAINTEA probei pe procesor

Proba: `reparatii-5/C215/t_chat.rs` (Rust obișnuit, pe procesor, în afara OS-ului): logica ferestrei copiată din `user/src/bin/kronos.rs`
(`main` `c8d2cb75`) — `save`, `read_text`, `history_turns`, `ask_prompt`, `wrap`, mersul înapoi al bulelor din `draw` — peste un disc
în memorie în care pot face o scriere sau o deschidere să cadă, și un tokenizer de probă (un simbol la 4 octeți). Apoi aceleași cazuri cu reparațiile.

Ce cred că iese (pe codul de azi):
1. **Scrierea istoricului cade** (disc plin la `write`): tot istoricul vechi e pierdut (fișierul rămâne gol sau tăiat), nu doar schimbul nou. — 90 %
2. **Deschiderea istoricului cade o dată** (`open` < 0, `stat` bun): la răspunsul următor fișierul are doar schimbul nou; cele vechi pierdute. — 90 %
3. **Un octet care nu e UTF-8** în istoric (scris din Windows în altă codare): după un răspuns e înlocuit pe disc cu `U+FFFD`. — 95 %
4. **Un răspuns mai lung de ~15 rânduri** (de ex. `--n 400`): fereastra nu mai desenează nicio bulă, deși istoricul are schimburi. — 90 %
5. **`ask_prompt` cu 300 de schimburi** în istoric: ~45.000 de schimburi codate per întrebare (pătratic); varianta care pornește de la cel mai nou: sub 10, același prompt. — 85 %
6. **Răspuns tăiat la buget în mijlocul unei litere** cu diacritic (2 octeți, tăiat după primul): textul salvat se termină în `U+FFFD`. — 90 %
7. Cu reparațiile: 1, 2, 3 nu mai pierd nimic din cele vechi; 4 desenează partea de jos a bulei; 5 același prompt; 6 fără `U+FFFD`. — 85 %
