# Predicție: legarea codorului `CEC3` (scrisă la 08:33, după cod și înainte de prima rulare; 24 dec 2026)

Baza: `Adriancu91/cyber-universe` `main` la `bb77acc6`. Codorul: `telecomanda/codec/`, suma `a34f52d1…`.
**Cinstit:** codul legării era deja scris și trecut prin `cargo check` când am scris rândurile de mai jos; nicio probă din QEMU nu rulase.

**Ce ating:** `kernel/src/net/telecomanda.rs` (bucla sesiunii), un fișier nou `kernel/src/net/telecomanda_cadre.rs`, `net/mod.rs`,
`kernel/Cargo.toml` + `Cargo.lock`, dosarul nou al codorului; pentru probă: un scenariu, un client Python, două scripturi.
Nu ating: salutul `CYBER-ECRAN 1`, cheia, recordurile, parola unică, regula „cine are control”.

| # | Ce cred | Cât de sigur |
|---|---|---|
| C1 | Copia refăcută de un cititor scris separat (Python, după `PROTOCOL.md` §3) = ecranul OS-ului, la fiecare `verifica` (prag: toate) | 85 % |
| C2 | Pagina veche nu simte nimic în afară de cel mult 1 s până la primul cadru; scenariul `telecomanda` de azi trece neschimbat | 85 % |
| C3 | Fără `primit`: exact 2 cadre, apoi nimic | 90 % |
| C4 | Primul cadru întreg al consolei în `CEC3` e cel puțin de 2 ori mai mic decât în `CEC2` | 80 % |
| C5 | Prima rulare a scenariului pică din cauza clientului de probă (timpi), nu a nucleului | 60 % |

## Ce a ieșit (24 dec 2026, 09:05; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| C1 | toate comparațiile egale (4 pe sesiunea nouă, și în mijlocul unui ecran tăiat de buget) | DA |
| C2 | scenariul `telecomanda`, neschimbat: trece; la fel `-reporneste`, `-releu`, `-fereastra` | DA |
| C3 | 2 cadre în 6 s | DA |
| C4 | consola 1280 × 800: 24–37 KB în `CEC3`, ~187 KB în `CEC2` (ecrane asemănătoare, nu același) | DA |
| C5 | prima rulare a picat: numărătoarea sesiunilor din proba mea pierdea o sesiune mai scurtă de 50 ms între două; clientul trecuse tot | DA |
