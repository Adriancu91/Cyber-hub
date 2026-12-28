# VERIFICARE-COMENZI — varianta scurtă a `COMENZI.md` (gata de pus; o pune doar stăpânul fișierului)

Făcută de `taie.py` la 2026-12-28 19:42, pe hub `7a7bd005e`. **Dacă `COMENZI.md` s-a schimbat între timp, se rulează din nou `python3 echipa-25/e25-economie-citire/taie.py .`** (fișierele se refac pe forma nouă).

- **Ce s-a mutat:** cele două liste de la sfârșit („Închise pe 23 dec” și „Mutate pe 24 dec”) — sunt doar trimiteri la arhivă, nicio comandă. **Nicio comandă nu are azi `- stare: gata` / `închis` pe rândul ei, deci după stare nu e nicio comandă închisă de mutat** (rezultat negativ, vezi `MASURA.md` și `PROPUNERI.md`). Rândurile 248–271 din fișierul de început (24 rânduri), un singur bloc, întregi.
- **Primul rând mutat începe cu:** `## Închise pe 23 dec 2026 (întregi în `arhiva/2026-12-23/COMENZI.md`
- **Ultimul rând mutat începe cu:** ``
- **Socoteala octeților:** început 119864 = rămas 116447 + mutat 3417. Fișierul nou are 116604 octeți (cei rămași + rândul de trimitere, 157 octeți). **Scade cu 2 %** (1086 simboluri mai puțin la fiecare citire întreagă).
- **SHA-256:** început `8c63f842336e5332a3028ed876292b6a6a0401a34eea2731fc98894c571fb14c` · nou `f88d9a970dcd6581466503994747e72aebaed14f652a5d1ed0217c7a5fbf7eb1` · mutat `5045c68c111a6de71800abab86e3736aea3d3aed9a009d86d89b49e4b01f8032`.
- **Proba făcută de program** (blocul pus la loc în fișierul nou, fără rândul de trimitere, dă fișierul de început octet cu octet): **TRECE**.
- **Cum se pune (stăpânul fișierului, după `REGULI.md` §9):** întâi copia întreagă a `COMENZI.md` în `arhiva/2026-12-28/`, commit separat; apoi `COMENZI-arhiva.md` → `arhiva/2026-12-28/COMENZI-mutat.md` și `COMENZI-nou.md` → `COMENZI.md`.
- **Cum se verifică de mână:** `wc -c` pe cele trei fișiere (socoteala de mai sus) și `git diff --no-index --stat COMENZI.md echipa-25/e25-economie-citire/COMENZI-nou.md` — trebuie să arate doar rânduri scoase și un rând adăugat.
- **Riscul:** mic: listele spun doar unde sunt lucrurile mutate pe 23–24 dec; aceleași trimiteri sunt și în capul fișierului. Greutatea adevărată a `COMENZI.md` stă în notele centrului de la comenzile deschise — pe acelea nu le-am atins (sarcina: „nicio comandă deschisă atinsă”).
