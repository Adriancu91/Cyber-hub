# Predicție: legarea `desface_examene` și programul `desface` (pasul 4) — scrisă la 11:58, înainte de cod, 24 dec 2026

Baza: `main` la `d6a92c8`. Crate-ul: `echipa-25/e25-note/desface_examene/` (doar `src/` fără `bin/`, și `Cargo.toml`), surse neschimbate.

**Ce ating:** `user/desface_examene/` (nou), `user/Cargo.toml` + `Cargo.lock`, `office/kgb-proba/Cargo.lock`, `user/src/programe.rs` (un nume ascuns), `user/src/bin/desface.rs` (nou), scenariul și datele lui (examene inventate de program, fără texte de examen). Nucleul: doar proba din `tests/`.
**Comanda:** `run desface <rationament|planificare|context|cod> <dosarul EXAMEN> <dosarul de iesire> [--texte <id-text.jsonl>]`.

| # | Ce cred | Cât de sigur |
|---|---|---|
| P1 | Crate-ul se construiește ca dependență a programelor OS-ului fără nicio schimbare | 90 % |
| P2 | Pe examenele inventate, fișierele scrise în QEMU sunt identice la octet cu ale lui `construieste.py` rulat aici | 90 % |
| P3 | Pe examenele adevărate (doar aici, nu în scenariu) toate cele 5 fișiere fără FineWeb au sumele din `MANIFEST.json`, și C1 (113 MB) | 80 % |
| P4 | Refuzurile (fișier de examen schimbat, sumă greșită a rezultatului, dosar lipsă, fișier care există) nu lasă niciun fișier desfăcut pe disc | 85 % |
| P5 | Avertismentele rămân 44 / 116 / 108 (nucleul) și 12 (programele) | 75 % |
| P6 | Memoria programului sub 64 MiB la fiecare examen adevărat | 75 % |

## Ce a ieșit (24 dec 2026, 12:30; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| P1 | sursele neschimbate (din `Cargo.toml` scos doar programul `desface` de Linux) | DA |
| P2 | 6 fișiere din patru examene inventate: identice | DA |
| P3 | toate cinci, și C1 de 113 719 278 de octeți | DA |
| P4 | nouă refuzuri, plus discul umplut pe drum: niciun fișier rămas | DA |
| P5 | 44 / 116 / 108 și 12 | DA |
| P6 | cel mult 20 MiB | DA |
| — | neprevăzut: un refuz al lui Python citează începutul enunțului; programul OS-ului îl taie | — |
| — | neprevăzut: crate-ul `pachet_kronos` s-a schimbat de la pasul 3; `aduce.sh` s-a oprit cum trebuia, suma e adusă la zi | — |
