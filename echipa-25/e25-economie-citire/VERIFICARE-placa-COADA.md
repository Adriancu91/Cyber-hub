# VERIFICARE-placa-COADA — varianta scurtă a `placa/COADA.md` (gata de pus; o pune doar stăpânul fișierului)

Făcută de `taie.py` la 2026-12-28 19:40, pe hub `1f9ff8192`. **Dacă `placa/COADA.md` s-a schimbat între timp, se rulează din nou `python3 echipa-25/e25-economie-citire/taie.py .`** (fișierele se refac pe forma nouă).

- **Ce s-a mutat:** rândurile din jurnalul plăcii de dinainte de 27 dec. Rândurile 18–74 din fișierul de început (57 rânduri), un singur bloc, întregi.
- **Primul rând mutat începe cu:** `- 2026-12-24 00:15 · centru · 00:15 · **M-A, faza întâi GATA la 0`
- **Ultimul rând mutat începe cu:** `- 2026-12-26 19:15 · centru · NOTELE NOPȚII 2 GATA (17:14–18:54):`
- **Socoteala octeților:** început 38525 = rămas 6442 + mutat 32083. Fișierul nou are 6604 octeți (cei rămași + rândul de trimitere, 162 octeți). **Scade cu 82 %** (10640 simboluri mai puțin la fiecare citire întreagă).
- **SHA-256:** început `8be6ff29e6537bd9a288ab1e4b1d27b58188391bdb1097f4895e1dbc520817a9` · nou `2a49e5e6b30641cf891ab771f65b593554e712f2a240337656e5324438f8ee4e` · mutat `41647209841356d6c35ba69f6a18ec5f8ed3363ad8c382ef2fc002428c9d6b94`.
- **Proba făcută de program** (blocul pus la loc în fișierul nou, fără rândul de trimitere, dă fișierul de început octet cu octet): **TRECE**.
- **Cum se pune (stăpânul fișierului, după `REGULI.md` §9):** întâi copia întreagă a `placa/COADA.md` în `arhiva/2026-12-28/`, commit separat; apoi `placa-COADA-arhiva.md` → `arhiva/2026-12-28/placa-COADA-mutat.md` și `placa-COADA-nou.md` → `placa/COADA.md`.
- **Cum se verifică de mână:** `wc -c` pe cele trei fișiere (socoteala de mai sus) și `git diff --no-index --stat placa/COADA.md echipa-25/e25-economie-citire/placa-COADA-nou.md` — trebuie să arate doar rânduri scoase și un rând adăugat.
- **Riscul:** mic: e jurnal, nu loc de ordine (`centru/PREDARE.md`). Tabelul „Acum (24 dec, 16:46 …)” de sus e vechi, dar e al centrului — nu l-am atins.
