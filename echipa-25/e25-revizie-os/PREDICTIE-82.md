# Predicția 82 (trecerea 84) — scrisă 2027-01-01 între 05:12 și 05:20 (ora exactă nenotată), după prima citire a lui P6-735 și a șablonului P6-736, înaintea probei pe procesor

Proba: `reparatii-5/T84/` (Rust, `cargo test`, în afara nucleului): logica izolată, copiată ca formă (nu ca fișier) din
`user/src/bin/kronos.rs` la `3e33d25` (`shift_hours`, `DayFiles::path`) și din `kernel/src/shell/auto.rs` la `cc24ac5`
(cum hotărăște lista dacă un rând care citește pachetul rulează, după `punct-deoparte` NU).

Ce cred că iese:
1. `shift_hours`: 31 dec 23:30 (ceas UTC) + 2 = 1 ian 01:30 anul următor; 1 mar 00:30 − 2 = 29 feb în an bisect, 28 feb în rest. Codul de azi trece.
2. Un răspuns dat la 23:58 (ora României) și „lasat” la 00:02: pe codul de azi perechea ajunge în fișierul îndreptat al zilei **următoare**
   (alt `N` decât originalul ei) — testul pică pe codul de azi.
3. Cu reparația (fișierul îndreptat ales după originalul răspunsului), perechea ajunge în `…-indreptat.txt` al aceleiași zile ca originalul — testul trece.
4. Lista de pe `cc24ac5`: după `antrenare punct-deoparte` cu NU, rândul lung (cu `--start-pachet`) **rulează** când lista nu are `punct-nou` — testul pică pe codul de azi.
5. Cu reparația, același rând e refuzat („NU A RULAT”); o listă fără `punct.ck` pe disc (NU = „niciun punct de copiat”) rulează ca înainte; o copie GATA sau „deja deoparte” nu oprește nimic.
6. „Scoate” de azi nu scrie nimic în fișierul îndreptat (ca un răspuns neatins); cu reparația (b) scrie perechea cu `Răspuns:` gol.
