# Predicția: R20-1 și R20-2 în `note-ec1` (tura a opta, 25 dec 2026, 04:57, scrisă înaintea codului)

Ce fac, doar din hub (fără depozitul OS): pun în `legare.diff` reparația R20-1 a lui `e25-revizie-os`, neschimbată (motorul intră în cheia jurnalului), și
R20-2 (rândul de la „exista deja” spune ce sunt fișierele `.partial` rămase). Proba: codul adevărat din diferență (`ec1.rs`, `ec1_date.rs`, `ec1_reluare.rs`,
crate-ul `note_ec1`), compilat pe Linux peste un înlocuitor mic al bibliotecii programelor și un motor inventat, tăiat din drum în locuri diferite.

| Ce | Ce cred |
|---|---|
| fișiere atinse în plus | `user/build.rs` (nou în legare), `user/src/ec1.rs` (două locuri); proba din nucleu neschimbată |
| rulare tăiată la orice scriere pe disc, reluată cu același motor | raportul = cel neîntrerupt, în afară de `dispozitiv` și secunde (95 %) |
| motor schimbat între tăiere și reluare | forma veche: notă amestecată; forma nouă: raportul = al motorului nou (95 %) |
| tăiere între redenumirea raportului și ștergerea jurnalului | rămân `.partial`; a doua rulare iese cu 2 și le numește (95 %) |
| ce nu pot spune de aici | `cargo check` al `user/` și QEMU pe forma unită: depozitul OS nu e la îndemâna sesiunii |

## Ce a ieșit (scris după)
- Tăiere + același motor: **predicția a picat** la prima rulare, 4.574 / 4.596. Cele 22 erau un defect adevărat: fișierul celor 20 scris direct sub numele lui, rupt de pană.
  L-am reparat (`write_whole`, a treia schimbare în `ec1.rs`, neprevăzută), apoi 4.608 / 4.608.
- Motor schimbat: da (cheia veche 3 / 633 bune, cheia nouă 633 / 633). La 4 raportul nu numește cele 20, scrise deja de motorul vechi (regula EC1-2).
- Tăiere după numele raportului: da, 36 de cazuri, toate refuzate cu rândul nou.
- Prima formă a probei era prea lentă (peste 2 minute): `--examen-verifica` e tăiat doar la fiecare a cincea schimbare. Pragul (toate egale) nu s-a schimbat.
