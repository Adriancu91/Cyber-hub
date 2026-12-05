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
