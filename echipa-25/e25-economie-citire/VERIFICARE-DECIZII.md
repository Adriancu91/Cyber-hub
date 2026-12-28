# VERIFICARE-DECIZII — varianta scurtă a `DECIZII.md` (gata de pus; o pune doar stăpânul fișierului)

Făcută de `taie.py` la 2026-12-28 19:42, pe hub `7a7bd005e`. **Dacă `DECIZII.md` s-a schimbat între timp, se rulează din nou `python3 echipa-25/e25-economie-citire/taie.py .`** (fișierele se refac pe forma nouă).

- **Ce s-a mutat:** deciziile din 19–26 dec din „Decizii noi”. „În vigoare acum” rămâne sus, neatins; rămân și deciziile din 27–28 dec. Rândurile 53–191 din fișierul de început (139 rânduri), un singur bloc, întregi.
- **Primul rând mutat începe cu:** `- 2026-12-19 05:21 — Adrian: **DA** pentru `reporneste` din `live/ur`
- **Ultimul rând mutat începe cu:** `- 2026-12-26 20:52 · Adrian · ADRIAN, 26 dec 20:52, în chatul centr`
- **Socoteala octeților:** început 134557 = rămas 31807 + mutat 102750. Fișierul nou are 31967 octeți (cei rămași + rândul de trimitere, 160 octeți). **Scade cu 76 %** (34196 simboluri mai puțin la fiecare citire întreagă).
- **SHA-256:** început `553094d426b0df914c205cb3ffb606e1f8073d8fe59d97a26f58974321189761` · nou `9760debb324151f9046335c03c63f6237095a608dfd8f6e7011d5ba2b8f4e013` · mutat `df151a478e0a3ea655977803bb5c4cdaa0e834ea8857d0799bed66da7bfefcca`.
- **Proba făcută de program** (blocul pus la loc în fișierul nou, fără rândul de trimitere, dă fișierul de început octet cu octet): **TRECE**.
- **Cum se pune (stăpânul fișierului, după `REGULI.md` §9):** întâi copia întreagă a `DECIZII.md` în `arhiva/2026-12-28/`, commit separat; apoi `DECIZII-arhiva.md` → `arhiva/2026-12-28/DECIZII-mutat.md` și `DECIZII-nou.md` → `DECIZII.md`.
- **Cum se verifică de mână:** `wc -c` pe cele trei fișiere (socoteala de mai sus) și `git diff --no-index --stat DECIZII.md echipa-25/e25-economie-citire/DECIZII-nou.md` — trebuie să arate doar rânduri scoase și un rând adăugat.
- **Riscul:** o decizie din 19–26 dec care nu e trecută în „În vigoare acum” nu se mai vede fără arhivă. Înainte de pus: centrul se uită dacă vreo aprobare încă folosită (de ex. cele numite în `centru/PREDARE.md`, „Aprobările în vigoare”: 24 dec 16:30 și 21:21, 25 dec 07:26 / 09:47 / 11:01, 26 dec 20:52) trebuie urcată întâi în „În vigoare acum”.
