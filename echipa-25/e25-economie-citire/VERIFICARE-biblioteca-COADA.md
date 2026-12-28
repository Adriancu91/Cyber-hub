# VERIFICARE-biblioteca-COADA — varianta scurtă a `biblioteca/COADA.md` (gata de pus; o pune doar stăpânul fișierului)

Făcută de `taie.py` la 2026-12-28 19:42, pe hub `7a7bd005e`. **Dacă `biblioteca/COADA.md` s-a schimbat între timp, se rulează din nou `python3 echipa-25/e25-economie-citire/taie.py .`** (fișierele se refac pe forma nouă).

- **Ce s-a mutat:** notele centrului din 24–26 dec (de sub titlul „## Notele centrului” până la nota din 27 dec 11:08). Pașii B0–B9 și notele din 27–28 dec rămân. Rândurile 16–132 din fișierul de început (117 rânduri), un singur bloc, întregi.
- **Primul rând mutat începe cu:** `> **2026-12-24 15:30 — pornirea.** Începi cu B0 și B1 în aceeași`
- **Ultimul rând mutat începe cu:** ``
- **Socoteala octeților:** început 53817 = rămas 24143 + mutat 29674. Fișierul nou are 24311 octeți (cei rămași + rândul de trimitere, 168 octeți). **Scade cu 54 %** (9835 simboluri mai puțin la fiecare citire întreagă).
- **SHA-256:** început `cb8083756c946a33a2bb5cc1bb287a10f87f76cb2e88721af906a643f1b4417c` · nou `9c7ce688705ff853c17617f06ef97ada74b57cc7c2caf7c80ee90a5dfaa829ac` · mutat `08873eec667d000c1a511970967604f1e7c0ea28a2104b57c00b82c062b87a5d`.
- **Proba făcută de program** (blocul pus la loc în fișierul nou, fără rândul de trimitere, dă fișierul de început octet cu octet): **TRECE**.
- **Cum se pune (stăpânul fișierului, după `REGULI.md` §9):** întâi copia întreagă a `biblioteca/COADA.md` în `arhiva/2026-12-28/`, commit separat; apoi `biblioteca-COADA-arhiva.md` → `arhiva/2026-12-28/biblioteca-COADA-mutat.md` și `biblioteca-COADA-nou.md` → `biblioteca/COADA.md`.
- **Cum se verifică de mână:** `wc -c` pe cele trei fișiere (socoteala de mai sus) și `git diff --no-index --stat biblioteca/COADA.md echipa-25/e25-economie-citire/biblioteca-COADA-nou.md` — trebuie să arate doar rânduri scoase și un rând adăugat.
- **Riscul:** mijlociu: notele vechi au hotărâri la întrebările Î9–Î61 care încă sunt valabile; sesiunea `biblioteca` trebuie să știe că le găsește în arhivă (rândul de trimitere o spune). Dacă centrul vrea, lasă pe loc și notele din 25–26 dec.
