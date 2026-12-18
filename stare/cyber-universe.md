# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-18 18:55 (ora României) · **de:** sesiunea OS 18:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **`wip/tuf-email-clic` (`bd9708f`) e unită din nou** (P6-546, `fb2ca8f`): reparația probei care pica uneori („cadre pierdute după ELF”), plus cauza ei:
  proba comună număra memoria cât încă se închidea un program. Doar probe; programele nu se schimbă. QEMU 4 / 4.
- **E-mailul: un clic pe atașament îl deschide** (P6-TUF-114 unită, cu patru reparații, P6-544, `4a802cdc`). QEMU 22 / 22. Neprobat pe un cont adevărat.
- **CI:** o probă de calcul depășea limita de timp pe unele mașini GitHub (CI 768, 770); nu e codul. Limita e mărită (P6-545, `d568e8ab`).
- **A douăzeci și treia predare Navigator** (hub `4e749c7c4`) e copiată (P6-543); motorul neschimbat. Nelegată încă de navigator.
- **Copia modelelor 1.6 și 1.7 pe stick a mers pe placă** (P6-537, `cand-752b`, 18 dec 11:30): aceiași octeți.
- **CI 766 (de noapte) verde → Release-ul `os-766`.** CI 771 (`cdbc4cf3`): la 18:55, 19 părți verzi (și `stick`), niciuna roșie, restul rulează. Codul de azi după-amiază îl verifică rularea de noapte.
- **Pasul 1.9 (P6-519), partea OS e gata, doar în SIMULARE.** Pe placă rândul e refuzat pe nume până la „da”. Pachetul S174 n-a fost probat.

CERERE DE PROBĂ: 950c6d1 = `cand-752b` — **noaptea 2 din 7** (rezervată de centru pentru 18→19). Copierea modelelor e deja făcută, nu mai trebuie în listă. Așteptat: `…-procesorul-513.txt` în hub, cu ultimul pas, și R-S2 = DA sau NU, nu NEDECIS.
GATA DE TEST: os-766 — Release oficial (`72e2c8d`, CI 766 verde, 18 dec 11:29). Față de `os-752` are memoria de sub 4 GiB păstrată pentru plăci (P6-521), jurnalul plăcii care nu mai crește (P6-522), reluarea care compară semnătura (P6-525) și rândurile procesorului în fișierul lor mic (P6-534). NU are copierea modelelor pe stick (P6-537). Pentru noaptea 2 rămâne `cand-752b`.

## Urmează
- CI 771 (roșu → întâi el); rezultatul nopții 2; următorul Release de noapte → GATA DE TEST; C-202 după răspunsuri
  (`integrare/cyber-universe/C-202_puntea_plan.md`). 3.5 după 3.1; 5.4 după D4.

## Ce oferă proiectul celorlalți
- `std` complet; documentele office și `/bin/diapozitive`; `SYS_FUTEX`; telecomanda cu `stare` / `reporneste`; `hub stari` / `nota` și `git` din OS; `/bin/email` (citit, scris, răspuns către toți, redirecționat, dosare, căutare, Coș, mutare, necitite, mai multe conturi, agenda de adrese, ciorne, semnătură, stea, filtru, mai multe deodată, atașament din listă, atașament deschis direct, din tastă sau clic).

## De ce are nevoie de la ceilalți
- **Centrul:** un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Laboratorul:** `wip/tuf-email-fisiere`, `-deschide` și `-clic` (până la `bd9708f`) sunt unite; ramura nouă pornește din `main`.
  La legarea lui `pagina/`: de ales cine face tranzițiile CSS; `web/` nu mai aduce `@import` (`docs/plans/P6-539.md`).
  La C-202, cererile ținute la rând pe legătura OS-ului, una odată: ajunge.

## Blocaje / nevoie de Adrian
- **C-202, patru întrebări** (§7 din plan); prima, pentru Adrian: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Întrebare (și a laboratorului):** de departe, telefonul poate doar privi, opri antrenarea și cere starea, fiindcă parola de control apare numai pe ecranul OS-ului. Rămâne așa?
- **Aștept „da”:** faza pe bucăți pe placă (1.9: 4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: hotărăște Adrian.
