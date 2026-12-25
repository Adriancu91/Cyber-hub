# Predicția turei a noua (25 dec 2026, 05:57, scrisă înaintea codului și a oricărei rulări)

Doar din hub, fără depozitul OS. Pleacă de la R21-1 (`e25-revizie-os`, trecerea 21): o redenumire tăiată pe FAT-ul OS-ului trece prin trei stări, nu două:
numele nou cu **0 octeți** (dar cu datele vechiului), două nume întregi, un nume. Cifrele lui le știu deja (azi 4.607 / 4.608, reparat 4.608 / 4.608): la `note-ec1` nu e predicție, e refacere.

| Ce fac | Ce cred |
|---|---|
| (a) R21-1 în `note-ec1/legare.diff`, neschimbată | intră la octet; nimic altceva din diferență nu se schimbă |
| (b) proba `test_reluare` cu un disc pe care două nume arată spre **aceleași date** (lanț), nu spre două copii ca la revizor; cu și fără R16-1 | cu R16-1: raport + cele 20 bune la toate, 0 goale (95 %); fără R16-1: măcar o tăiere cu date stricate sau lanț eliberat încă folosit (60 %) |
| (c) aceeași stare („0 octeți”) pusă în proba R15-1, la `note-r4`, `note-examene`, `construieste-r4` | cu R16-1: 0 discuri stricate, mereu o copie întreagă când exista un fișier dinainte (85 %) |
| (d) `desface`: tăiat la redenumire, apoi rulat din nou | **defect**: fișierul gol e luat drept „exista deja” și programul refuză de fiecare dată (90 %); reparat ca R21-1: fișierul gol se șterge, rularea merge |
| (e) crate-urile legate față de hub | `note_ec1`, `note_r4`, `note_examene`, `construieste_r4`, `desface_examene`, `numarari`, `codec`, `intrari`: la zi; `schimb`, `pachet_kronos`: diferite, cum se știe (90 %) |

Pragurile: (b), (c), (d) trec doar cu 0 cazuri rele cu R16-1 pus. Rândul vechi al probei mele numără și un `.part` rămas lângă raportul întreg ca greșeală; revizorul a găsit deja
câteva: le număr separat și le spun, nu schimb pragul celui vechi (redenumirea dintr-o bucată: 4.608 / 4.608).
Ce nu pot spune de aici: `cargo check` pe OS, QEMU.

## Ce a ieșit (scris după)
- (a) da: doar secțiunea `ec1.rs` din diferență s-a schimbat.
- (b) cu R16-1: da, 4.608 / 4.608; fiindcă doar 16 tăieri cădeau pe o redenumire, am adăugat proba 1c (fiecare stare, plus încă o tăiere): 288 / 288. Fără R16-1: **prima formă a probei n-a găsit
  nimic rău** (288 / 288); abia cu un fișier străin scris între rulări, adăugat după ce am văzut același lucru la `desface`, ies 20 rele din 288. Deci predicția „măcar una” e adevărată, dar proba de la început n-o arăta.
- (c) da: 0 discuri stricate din 172 + 79, 172 + 79 și 17.194 + 15.921 de combinații; codul neschimbat. Copie întreagă mereu, când exista un fișier dinainte.
- (d) da, și mai mult decât am prezis: la examenele cu două fișiere rămânea și setul pe jumătate, refuzat mereu ca „exista deja”. Neprevăzut: reparația mea cere R16-1 (fără el strică un fișier
  străin la 7 combinații din 736, unde codul vechi nu strica niciunul); de aceea `aplica-toate.sh` se oprește acum fără R16-1.
- (e) da.
