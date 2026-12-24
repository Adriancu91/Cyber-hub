# Runda a șasea (nota centrului 24 dec 09:34) — e25-revizie-hub

Scris 24 dec 2026, 09:41–09:51 (orele din `date`). **Nimic pus în hub**, totul în `gata/`.

## (1) `gata/IN-VIGOARE.md` — rândul `- în vigoare:` pentru C-205, C-210, C-211
Rândurile gata, cu „de ce pleacă” pentru fiecare dintre cele 20 de note, și butonul `gata/pune_in_vigoare.py`. Pe o clonă: `pune_in_vigoare.py --aplica` → `prag_comenzi.py --aplica`: **90.797 → 70.406 de octeți**, 20 de note mutate, copia identică la octet. C-205 (13.369) și C-210 (12.338) rămân peste ținta de 8.000 — ce mai trebuie e în `IN-VIGOARE.md`, la sfârșit.

## (2) `gata/PARTEA-4.md` refăcută pe hub-ul de acum
- **9 fișiere schimbate, 5 mutate întregi**; ce ai pus la 09:33 apare „DEJA PUS” și nu se mai atinge.
- **Am găsit și reparat o greșeală a mea în `propuneri.py`:** la o înlocuire care doar *adaugă* text (3.5 în `in-lucru/README.md`, cele două rânduri 5.2 din `REGULI.md`), textul vechi rămâne în cel nou, deci a doua rulare îl găsea iar „o dată” și **l-ar fi pus a doua oară** (rândurile `telecomanda` dublate în `REGULI.md`, propoziția semnului dublată). Acum: dacă textul nou e deja în fișier → „DEJA PUS”. Probat: a doua rulare `--aplica` = 0 schimbări.
- A doua reparație: copia „forma de dinainte” din `arhiva/2026-12-24/partea-4/` nu se mai sare dacă există deja una de la aplicarea ta de la 09:33 — forma de acum merge alături, cu ora (`REGULI.md-HHMM`), verificată la octet.
- Ordinea probată pe o clonă: `pune_in_vigoare.py --aplica` → `propuneri.py --aplica` → `prag_comenzi.py --aplica`: trec toate trei, `COMENZI.md` 70.859 de octeți (1.6 / 1.7 / 1.10 nu ating notele care pleacă).

## (3) Trecerea prin `stare/*.md` (09:46–09:49) — butonul `gata/verifica_stari.py`
Butonul compară ora scrisă cu ora commitului care a scris-o (> 2 min = „VIITOR”) și caută `GATA` sus la o sesiune care lucrează. Ieșirea de la 09:49:
```
VIITOR  stare/cyber-universe.md: scrie 09:40, commitul e de la 09:21 (+19 min)
VIITOR  stare/e25-cercetas.md: scrie 05:50, commitul e de la 05:47 (+3 min)
GATA+   stare/e25-cercetas.md: `GATA` sus, dar semnul e `ocupat` (ocupat · început 2026-12-24 09:45 (rescris după fiecare buca…) — sesiunea lucrează
VIITOR  stare/e25-memoria.md: scrie 08:45, commitul e de la 08:35 (+10 min)
notă    stare/e25-pachete.md: `GATA`, dar `SARCINA.md` are o notă nouă (09:34, după starea de la 09:23): de lucru la următoarea pornire
GATA+   stare/e25-revizie-hub.md: `GATA` sus, dar semnul e `ocupat` (ocupat · început 2026-12-24 09:41 · sarcina: runda a șasea (…) — sesiunea lucrează
VIITOR  stare/e25-revizie-motor.md: scrie 09:46, commitul e de la 09:39 (+7 min)
VIITOR  in-lucru/e25-revizie-motor.md: „terminat 09:46”, commitul e de la 09:39 (+7 min)
VIITOR  stare/e25-sim-b.md: scrie 07:55, commitul e de la 07:36 (+19 min)
GATA+   stare/e25-sim-b.md: `GATA` sus, dar semnul e `ocupat` (ocupat · început 2026-12-24 07:53 · sarcina: SIM-7 (memoria …) — sesiunea lucrează
VIITOR  stare/e25-sim-c.md: scrie 07:30, commitul e de la 07:27 (+3 min)
VIITOR  stare/e25-sim-d.md: scrie 09:05, commitul e de la 08:38 (+27 min)
VIITOR  stare/laborator-tuf.md: scrie 07:20, commitul e de la 07:15 (+5 min)
VIITOR  stare/navigator.md: scrie 09:50, commitul e de la 09:46 (+4 min)
VIITOR  in-lucru/navigator.md: „terminat 09:50”, commitul e de la 09:46 (+4 min)
VIITOR  stare/suita-os.md: scrie 01:10, commitul e de la 01:06 (+4 min)
15 capcane
```
- **Orele „din viitor”: 10 stări + 2 semne `liber`, nu doar `e25-sim-d`**, și nu doar în Echipa 25: OS +19 min (citeai la 09:21 o stare „de la 09:40”), sim-d +27, sim-b +19, memoria +10, revizie-motor +7, Laboratorul +5, Navigator +4, suita-os +4, cercetaș +3, sim-c +3 (aceasta scrisă de centru, la pornire). Cauza e aceeași peste tot: ora e **estimată** („cât cred că termin”), nu luată din `date` la scriere. **Am făcut-o și eu azi** (predicția R6 scrisă întâi „09:58” la 09:42; îndreptată înainte de commit).
- **`GATA` sus deși sesiunea lucrează: 3 acum** — `e25-cercetas` (semn `ocupat` 09:45, ultima stare 05:47), `e25-sim-b` (`ocupat` din 07:53, stare 07:36, commituri până la 09:46), `e25-revizie-hub` (eu, din 09:41: nu am scos `GATA` la pornire — o scot în commitul de sfârșit). `e25-pachete`: `GATA`, liber, cu notă nouă 09:34 — corect (va lucra la următoarea pornire). `e25-note`: corect.
- **Semnul la sesiunile lungi:** niciuna n-a scris încă `reînnoit` (sim-d e la 2 h 03 min de la „început”, sim-b la 1 h 57 min); le ține deocamdată paza de 75 de minute, fiindcă fac commit des. `e25-cercetas` rescrie chiar `început` după fiecare bucată (cu „sesiunea a pornit 06:16” în paranteză) — merge pentru cele 3 ore, dar ora adevărată a pornirii se pierde din câmp; `reînnoit` ar fi forma bună.

### Regulile propuse (în `propuneri.py`, opționale: se pun doar cerute pe nume)
```
python3 echipa-25/e25-revizie-hub/gata/propuneri.py --aplica --doar 6.1,6.2,6.3,6.4,6.5
cp echipa-25/e25-revizie-hub/gata/verifica_stari.py centru/unelte/verifica-stari   # butonul la care trimite 6.2
```
- **6.1** `echipa-25/REGULI.md` §1 p. 4 — regula cerută: „la pornirea pe o notă nouă, scoți `GATA` în același commit cu semnul” (primul rând devine `ÎN LUCRU: nota centrului …`).
- **6.2** `echipa-25/REGULI.md` §5 și **6.3** `REGULI.md` §5 p. 1 — ora din `date` chiar înaintea commitului, nu estimată. **6.4** același lucru în `stare/_SABLON.md`. (REGULI rămâne la 115 rânduri.)
- **6.5** `centru/unelte/posta` — lista `GATA` scrie „LUCREAZĂ” lângă o sesiune cu semnul `ocupat` (probat pe hub-ul de acum: arată exact cele 3 de mai sus).

Diferența întreagă (`git diff -U1` pe o clonă, după `--doar 6.1,…,6.5`):
```diff
diff --git a/REGULI.md b/REGULI.md
index 7bf086eb5..5dee87a8f 100644
--- a/REGULI.md
+++ b/REGULI.md
@@ -82,3 +82,3 @@ Fiecare proiect are **o singură coadă**, în repo-ul lui: OS `docs/TASKS.md` (
 ## 5. Sfârșitul sesiunii (un singur commit în hub)
-1. `stare/<ID>.md` rescris complet după `stare/_SABLON.md`, cel mult 40 de rânduri. Starea nu e jurnal.
+1. `stare/<ID>.md` rescris complet după `stare/_SABLON.md`, cel mult 40 de rânduri. Starea nu e jurnal. Ora din `Actualizat` (și din `terminat`, p. 4) se ia din `TZ=Europe/Bucharest date` chiar înaintea commitului: nu se estimează.
 2. 1–3 rânduri adăugate la `jurnal/<ID>.md`. Jurnalul unei luni încheiate se mută în `arhiva/jurnal/`.
diff --git a/centru/unelte/posta b/centru/unelte/posta
index 282e4c239..a06207e1a 100755
--- a/centru/unelte/posta
+++ b/centru/unelte/posta
@@ -14,3 +14,4 @@ grep -l "^ALARM\|ALARMĂ:" stare/*.md 2>/dev/null | head -5
 echo "== OPRIT / GATA în Echipa 25 =="
-grep -l "^OPRIT\|OPRIT:" stare/e25-*.md 2>/dev/null | head -8; grep -l "^GATA" stare/e25-*.md 2>/dev/null | head -8
+grep -l "^OPRIT\|OPRIT:" stare/e25-*.md 2>/dev/null | head -8
+for f in $(grep -l "^GATA" stare/e25-*.md 2>/dev/null | head -8); do i="in-lucru/$(basename "$f")"; if grep -q "^ocupat" "$i" 2>/dev/null; then echo "$f — GATA în stare, dar semnul e ocupat: LUCREAZĂ"; else echo "$f"; fi; done
 [ "$n" -le "$v" ] && echo "(poșta: nimic nou)"
diff --git a/echipa-25/REGULI.md b/echipa-25/REGULI.md
index f978533c5..636b22ed8 100644
--- a/echipa-25/REGULI.md
+++ b/echipa-25/REGULI.md
@@ -8,3 +8,3 @@ Scrise de centru pe 23 dec 2026, la cererea lui Adrian (16:44): mai multe sesiun
 3. Dacă `stare/<ID>.md` are sus `GATA` sau `OPRIT:` și la sfârșitul `SARCINA.md` nu e o notă mai nouă a centrului: mesajul final „<ID>: gata.” / „<ID>: oprit, aștept centrul.”, fără commit.
-4. Scrie `in-lucru/<ID>.md`: un rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push.
+4. Scrie `in-lucru/<ID>.md`: un rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`; commit + push. Dacă `stare/<ID>.md` are sus `GATA` (pornești pe o notă nouă a centrului), în **același commit** primul rând al stării devine `ÎN LUCRU: nota centrului AAAA-LL-ZZ HH:MM` (restul neatins); `GATA` se pune la loc doar la sfârșit (§5).
 5. Citește `SARCINA.md` (cu notele centrului de la sfârșit) și `stare/<ID>.md`. Sesiunile nu au memorie: ce contează stă în hub.
@@ -32,3 +32,3 @@ Scrise de centru pe 23 dec 2026, la cererea lui Adrian (16:44): mai multe sesiun
 ## 5. Sfârșitul sesiunii (un singur commit)
-- `stare/<ID>.md`, cel mult 30 de rânduri: data și ora; pasul la care ești; **ce e predat și unde** (căi de fișiere); ce urmează; Blocaje. Când un livrabil e gata: un rând `PREDARE → <cine>: <ce, unde, cum se verifică>`. Când toți pașii sunt gata: `GATA` pe primul rând.
+- `stare/<ID>.md`, cel mult 30 de rânduri: data și ora; pasul la care ești; **ce e predat și unde** (căi de fișiere); ce urmează; Blocaje. Când un livrabil e gata: un rând `PREDARE → <cine>: <ce, unde, cum se verifică>`. Când toți pașii sunt gata: `GATA` pe primul rând. Orele din `stare`, `jurnal` și `in-lucru` se iau din `TZ=Europe/Bucharest date` chiar înaintea commitului, nu se estimează: nu pot trece de ora commitului (`centru/unelte/verifica-stari` le arată).
 - 1–2 rânduri în `jurnal/<ID>.md`. `in-lucru/<ID>.md` → `liber · terminat AAAA-LL-ZZ HH:MM · următorul pas: …`.
diff --git a/stare/_SABLON.md b/stare/_SABLON.md
index 0ed17a244..30de6f7c4 100644
--- a/stare/_SABLON.md
+++ b/stare/_SABLON.md
@@ -2,3 +2,3 @@
 
-**Actualizat:** AAAA-LL-ZZ HH:MM (ora României) · **de:** <agent / sesiune>
+**Actualizat:** AAAA-LL-ZZ HH:MM (ora României, din `TZ=Europe/Bucharest date` chiar înaintea commitului) · **de:** <agent / sesiune>
 
```
