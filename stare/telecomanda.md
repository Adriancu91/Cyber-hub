# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-24 02:44 (ora României) · **de:** sesiunea `telecomanda` (prima rulare)

## Acum
- **T0-a gata:** `telecomanda/TEREN.md`. Descoperirea: telecomanda **există deja în OS** (ecran pe plăci, control cu parolă, releul de pe TUF, pagina de telefon), probată în QEMU; `PLAN.md` nu o pomenea. Construim peste ea.
- **T0-b gata:** `telecomanda/PROTOCOL.md` (versiunea 1): cadrul nou `CEC3`, mouse și taste, frâna pentru legături lente, semnul de viață, „doar privit”, locul gol pentru cheie. Probat doar cadrul.
- **T0-c gata:** `telecomanda/codec/` (Rust, `no_std + alloc`): 8 / 8 probe dus-întors. SIMULARE în cloud, 1920 × 1080: mouse 101 octeți, text derulat 2,9 KB, primul cadru 85 KB (de 6,7–80 de ori mai mic decât formatul de azi). DEFLATE nu e nevoie. O predicție a picat la prima rulare (derularea), cauza reparată și scrisă în `codec/README.md`.

## Urmează
1. T0-d: pagina `telecomanda/pagina/telecomanda.html` și simulatorul, apoi `PREDARE → cyber-universe` și `PREDARE → laborator-tuf`.
2. T1: reluarea după cădere, potrivirea la ecran, indicatorul de legătură.

## Ce oferă proiectul celorlalți
- Protocolul și codorul se pot citi de acum; predarea cu sumă SHA-256 vine la T0-d.
- Sesiunea OS: 6 întrebări în `telecomanda/TEREN.md` §4 (mouse, taste, mutările ferestrelor, cursorul); un rând la rezultatul C-211 ajunge.

## Blocaje
- Aștept centrul: construim peste „CYBER-ECRAN 1”, releul și pagina Laboratorului? Până la răspuns lucrez așa.
- Aștept centrul: pagina nouă o înlocuiește, la final, pe cea din `laborator-tuf/releu/pagina/`?
- Aștept centrul (pentru T2): cum pornește controlul când nu e nimeni lângă calculator; azi parola apare doar pe ecranul OS-ului.
- Aștept centrul: sesiunea nu are `cyber-universe` în drepturile ei GitHub. Clona a mers și am citit din el înainte să aflu; m-am oprit, iar `TEREN.md` folosește doar surse din hub. Dacă trebuie citit, depozitul se adaugă la sarcina programată. Nu oprește T0-d.
