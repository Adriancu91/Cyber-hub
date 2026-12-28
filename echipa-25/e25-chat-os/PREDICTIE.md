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

## Diff 02 — răspunsul mai lung, pe mai multe rânduri, cu oprire din tastă (2026-12-28 19:36, înainte de prima rulare a probei)
Proba pe procesor (`proba/t_raspuns.rs`: funcțiile `answer_text`, `answer_ended`, `history_turns`, `export_text` luate din fișierul schimbat). Ce cred că iese:
1. Cu 1 rând, `answer_text` și `answer_ended` dau exact ce dădea codul vechi (primul rând; oprire la primul sfârșit de rând), pe 6 texte: **DA**.
2. Un răspuns de 3 rânduri urmat de linie goală: 3 rânduri păstrate, „terminat” exact la linia goală: **DA**.
3. Modelul continuă singur cu `Intrebare:`: răspunsul se taie înaintea ei și generarea se oprește: **DA**.
4. Limita de rânduri (8): al 9-lea rând nu intră; oprire când s-au închis 8: **DA**.
5. Istoricul cu răspunsuri pe mai multe rânduri se citește înapoi la fel (scris → citit = aceleași perechi); un istoric vechi (un rând pe răspuns) se citește ca înainte: **DA**.
6. Fișierul scos (diff 01) cu un răspuns pe 3 rânduri e citit de `compara_chat` ca o singură pereche cu tot răspunsul: **probabil DA**.
7. Construirea `kronos` cu diff-urile 01 + 02: **probabil DA**; posibil o eroare de împrumut la funcția dintre simboluri (fereastra), de reparat.
Praguri: 1–5 trebuie să treacă toate; 6 e de știut, nu prag. Oprirea din Esc și numărătoarea pe rândul de jos NU se pot proba aici (țin de fereastră): rămân pentru QEMU.
