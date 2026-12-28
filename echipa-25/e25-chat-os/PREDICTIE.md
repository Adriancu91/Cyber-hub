# PREDICTIE — e25-chat-os (scrisă înaintea probelor)

## Diff 01 — scoaterea discuției într-un fișier (2026-12-28 19:31, înainte de prima rulare a probei)
Proba pe procesor (`proba/t_scoate.rs`: funcțiile luate din fișierul schimbat, cu un disc în memorie). Ce cred că iese:
1. Un istoric cu 3 schimburi → fișierul scos are 3 perechi `Întrebare:` / `Răspuns:`, o linie goală între ele: **DA**.
2. Istoricul rămâne la octet același după scoatere: **DA**.
3. A doua scoatere scrie un fișier nou (`-scoasa-2`), primul rămâne neatins: **DA**.
4. Disc plin în timpul scrierii → eroare spusă, istoricul neatins: **DA**.
5. `stat` care dă altă eroare decât „nu există” → oprire cu eroare, fără buclă: **DA**.
6. Istoric gol sau lipsă → „nimic de scos”, niciun fișier creat: **DA**.
7. Un răspuns gol → `Răspuns:` fără spațiu la capăt: **DA**.
8. Fișierul scos, citit cu regulile din `e25-chat-unelte/FORMA.md` (cititor scris în probă), dă aceleași perechi: **DA**.
9. Construirea programului `kronos` din OS cu diff-ul aplicat (nightly, ținta proprie): **probabil DA**, poate cu un avertisment.
Praguri: toate cele 8 cazuri trebuie să treacă; altfel diff-ul nu e „gata”.
