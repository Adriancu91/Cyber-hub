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

## Diff 03 — alegerea modelului din fereastră (2026-12-28 19:39, înainte de prima rulare a probei)
Proba pe procesor (`proba/t_modele.rs`: `list_names`, `model_list`, `model_history`, `default_model` luate din fișierul schimbat, peste dosare în memorie). Ce cred că iese:
1. Lista are modelele din dosarul în folosință, din `/disk/kronos`, `/usb/kronos` și din fiecare dosar de sub `/disk/antrenare` (modelul nopții 2), fără dubluri: **DA**.
2. `default_model` alege tot `kronos_513_q8_0.kgr` → `_477` → `_459` → primul `.kgr`, la fel ca înainte, și cu modele antrenate pe disc: **DA** (funcția nu e atinsă).
3. Fără niciun model pe disc: listă goală, fără eroare: **DA**.
4. Istoricul unui model ales din listă are numele modelului (`conversatie-<model>.txt`): **DA**.
5. Construirea `kronos` cu 01 + 02 + 03: **probabil DA**, cu 1–2 erori de împrumut de reparat la prima încercare.
Praguri: 1–4 trebuie să treacă. Lista desenată, tastele (Ctrl+L, Sus / Jos, Enter) și pornirea ferestrei noi NU se pot proba aici: rămân pentru QEMU.

## Diff 04 — C215-2, fereastra goală la o bulă prea înaltă (2026-12-28 19:42, înainte de prima rulare a probei)
Proba pe procesor (`proba/t_bula.rs`: `bubble_skip` și `wrap` luate din fișierul schimbat; bucla de desenare copiată în probă, fără ecran). Ce cred că iese:
1. Un răspuns de ~980 de caractere (peste 15 rânduri de bulă): cu regula veche 0 bule desenate; cu cea nouă 1 bulă cu ultimele 14 rânduri: **DA**.
2. Istorice obișnuite (bule care încap): aceleași bule desenate ca înainte, pe 200 de istorice făcute de probă: **DA**.
3. Construirea cu 01–04: **DA**.
Praguri: 1 și 2 trebuie să treacă. Desenul adevărat (captura din QEMU) rămâne OS-ului.

## Diff 05 — C215-3, promptul căutat de la cel mai nou schimb (2026-12-28 19:43, înainte de prima rulare a probei)
Proba pe procesor (`proba/t_prompt.rs`: `ask_prompt` luată din fișierul schimbat; funcția veche copiată în probă; un tokenizer de probă care numără cuvinte și semne — NU cel adevărat). Ce cred că iese:
1. Același prompt și același număr de schimburi folosite ca funcția veche, pe 300 de istorice făcute de probă (0–60 de schimburi, contexte 64–1024): **DA**.
2. Istoric de 300 de schimburi, context 1024: funcția veche codează de peste 250 de ori, cea nouă de sub 30 de ori; octeții codați scad de peste 100 de ori: **DA**.
3. Fără istoric / întrebare care nu încape singură: la fel ca înainte (promptul = doar întrebarea, 0 folosite): **DA**.
4. Construirea cu 01–05: **DA**.
Praguri: 1 și 3 trebuie să treacă (altfel diff-ul schimbă promptul și nu se predă); 2 e câștigul, numărat, nu măsurat în timp.

## Diff 06 — C215-1, istoricul scris prin adăugare (2026-12-28 19:45, înainte de prima rulare a probei)
Proba pe procesor (`proba/t_istoric.rs`: `append`, `write_new`, `read_text`, `history_turns` luate din fișierul schimbat; discul în memorie din `t_scoate.rs`; salvarea veche copiată în probă). Ce cred că iese:
1. Istoric cu 3 schimburi, discul plin la al 4-lea: cu salvarea veche rămân 0 octeți din istoric; cu `append` rămân toți octeții vechi: **DA**.
2. Fără erori: fișierul după 3 adăugări e la octet același cu cel scris de salvarea veche: **DA**.
3. Istoric care nu există: se creează și primește schimbul: **DA**.
4. Istoric tăiat la mijlocul unui rând (o scriere oprită mai demult): schimbul nou începe pe rând propriu și se citește înapoi: **DA**.
5. Octeți care nu sunt UTF-8 în istoricul vechi rămân neschimbați pe disc: **DA**.
6. Proba diff-ului 01 (care folosește `write_new`, acum peste `append`) trece în continuare 9 / 9: **DA**.
Praguri: 1–6 trebuie să treacă toate.

## Diff 07 — C215-4, pătrățelul de la capătul unui răspuns tăiat (2026-12-28 19:47, înainte de schimbare și de probă)
Proba (`proba/t_litera.rs`, `answer_text` luată din fișierul schimbat): 1. un răspuns care se termină în semnul „literă stricată” (U+FFFD) îl pierde, restul rămâne: **DA**; 2. un răspuns fără acel semn e neschimbat (și proba diff-ului 02 trece în continuare 6 / 6): **DA**; 3. semnul din mijlocul textului rămâne (nu e treaba acestui diff): **DA**. Prag: toate trei.
