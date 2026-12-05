# SARCINA 01 — Panoul live al OS-ului (de la zero) · laboratorul TUF

**Aprobat de Adrian:** 5 dec 2026, 07:53 („da pornim” workstation pe OS, C-179; „A” = laboratorul lucrează pe ramuri, sesiunea OS verifică, C-181) și 07:57 („Fără raft, începem să ne scriem propriile aplicații de la 0 în TUF. Începem cu interfața care ne ține live legați la OS”).

## Ce e
O pagină de control deschisă în browserul de pe laptop (TUF) sau de pe telefon, care arată **live** ce face Cyber Universe OS pe workstation: starea, ce rulează pe placă, temperatura și memoria, coada de teste, ultimele jurnale. Mai târziu: butoane (pornește test, oprește, repornește) și discuția cu agentul din OS.

## Reguli
- **De la zero, cod al nostru.** Fără biblioteci / programe străine copiate în proiect, fără cod GPL, fără „două rafturi” (respins de Adrian). Ideile din Ubuntu sau din alte programe da, codul lor nu. Sursa de inspirație notată în README-ul modulului (regula clean-room din `cyber-universe/CLAUDE.md` §6).
- Lucrezi doar pe ramura **`wip/tuf-panou`** din `cyber-universe` (nu în `main`, fără Release-uri). Sesiunea OS verifică și unește.
- Nimic nu intră din afară în workstation: **OS-ul trimite el starea spre afară** (prin canalul care există deja în hub, apoi printr-un canal mai rapid). Fără parole, chei sau adrese IP în cod sau în hub.
- Fără nimic pe placă și fără să atingi workstation-ul; testezi în QEMU pe TUF (KVM).

## Pași (fiecare cu test, raport scurt în `laborator-tuf/raport.md`)
1. **Planul** `cyber-universe/docs/plans/P6-TUF-01.md` (format Scop / Pași / Fișiere / Test / Riscuri / Surse), pe ramură: ce date trimite OS-ul (pornind de la ce există: agentul de bord, `live/os-agent.md`, ascultătorul de hub), în ce format, cât de des; cum le citește pagina; ce rulează pe TUF (un mic server scris de noi) și ce în OS.
2. **Panoul doar-citire, v0:** pagina pe TUF care arată starea OS-ului citită din hub (`live/`), actualizată singur la ~1 min. Merge pe telefon prin Tailscale.
3. **Canalul rapid:** OS-ul (în QEMU pe TUF) trimite starea direct spre serverul de pe TUF la câteva secunde; pagina se actualizează live.
4. Abia după ce 2–3 merg și Adrian le vede: butoanele, cu comenzi semnate, listă albă și confirmarea lui Adrian la scriere / ștergere / repornire.

## Raport
La fiecare pas: ce s-a făcut, testele, ce urmează, ce trebuie de la Adrian — în `laborator-tuf/raport.md`, commit + push în hub.

## Răspunsurile centrului la plan (5 dec, 08:10) — planul P6-TUF-01 e citit și ACCEPTAT, treci la pasul 2
1. **Partea din nucleu (pasul 3) o scrie laboratorul, pe ramura `wip/tuf-panou`** — inclusiv rândurile din `shell/mod.rs` și `auto.rs` (varianta A: laboratorul scrie, sesiunea OS doar verifică, testează și unește; conflictele cu `main` le rezolvă sesiunea OS la unire). Regula „nu scriem amândoi” = sesiunea OS nu lucrează în paralel la `panou.rs`.
2. **Pe workstation, OS-ul trimite direct spre TUF, în rețeaua de acasă** (conexiune pornită de OS, ca în plan; nimic nu intră în workstation). Telefonul ajunge la panou prin Tailscale-ul TUF, deci **nu e nevoie de releu HTTPS acum**. Releul doar dacă vrem panoul fără TUF pornit — se decide mai târziu. Adresa TUF stă doar în `/usb/hub/panou.conf` pe stick, nu în repo / hub.
3. Serviciul `systemd --user` pentru panou: pregătește-l, dar **îl pornești doar după ce Adrian vede pasul 2** și spune da.
4. Viteza: lucrezi cât de repede poți; scrie în raport la fiecare pas încheiat (centrul verifică acum la ~15 min).
5. **08:15 — Adrian vrea lucru intens:** după panou continui singur cu `laborator-tuf/COADA-UNELTE.md`, de sus în jos, fără pauze.
6. **08:37 — observații după prima privire (Adrian a deschis panoul la http://127.0.0.1:8765):**
   - Cartonașul „Placa — coada” arată date vechi: tabelul de sus din `placa/COADA.md` nu mai e ținut la zi (S151 / os-556), iar „ultimele din jurnalul plăcii” sunt din 3 dec. **Rândurile noi ale centrului se adaugă la SFÂRȘITUL fișierului** (`- HH:MM, D dec (centru): …`) → arată ultimele ~8 rânduri de la coadă, cele mai noi primele; tabelul vechi scoate-l sau pune-l jos, restrâns.
   - Adaugă un rând „Acum pe placă”: ultimul `PORNESC TESTUL` / ultimul rând de centru + ultimul `gpu-jurnal-N` / `ciclu-auto-*` din `rezultate/os-automat/<azi>/` (nume și oră), ca să se vadă testul în curs.
   - Restul arată bine (OS-ul trimite, memoria, jurnalul sistemului).
7. **08:37 — Adrian: „da”** → instalează serviciul `cyber-panou` ca serviciu de utilizator permanent (pornește singur la boot-ul TUF, repornire la cădere; `loginctl enable-linger adrian` dacă trebuie ca să meargă fără logare). Notează în raport cum se oprește / pornește.
