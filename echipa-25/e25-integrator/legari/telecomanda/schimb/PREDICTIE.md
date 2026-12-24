# Predicție: legarea textului copiat și a fișierelor (T4) — scrisă la 10:20, 24 dec 2026

**Cinstit:** codul legării era scris și trecut prin `cargo check`; proba nu era scrisă și nimic nu rulase în QEMU.
Baza: `main` la `d6a92c8` + `cec3` + `intrari`. Biblioteca: `telecomanda/schimb/`, suma `84690632…`.

**Ce ating:** `net/telecomanda.rs`, un fișier nou `net/telecomanda_schimb.rs`, `net/mod.rs`, lista din `SAL`, `Cargo.toml` / `Cargo.lock`, dosarul bibliotecii; proba: un scenariu + clientul lui.
Nu ating: `copiaza` / `lipeste` / `primeste` / `trimite` de azi, cine are control, regula numelor care arată a cheie.

| # | Ce cred | Cât de sigur |
|---|---|---|
| S1 | 600 000 de octeți trimiși și luați înapoi: aceeași sumă SHA-256 | 85 % |
| S2 | Al doilea fișier cu același nume stă alături, `… (2)`; primul neatins | 90 % |
| S3 | `vedere` sau legătura ruptă la jumătatea unui fișier: nimic rămas în dosar | 85 % |
| S4 | `COP ` vine doar când copiază OS-ul, nu și după textul pus de pagină | 85 % |
| S5 | Cât merge fișierul mai vin cadre (prag: cel puțin 1) | 90 % |
| S6 | Prima rulare pică din cauza a ceva din nucleu sau din sistemul de fișiere (nume cu ăîșț, dosar lipsă), nu din client | 40 % |

## Ce a ieșit (24 dec 2026, 10:48; rândurile de sus neschimbate)
| # | Rezultatul | Verdict |
|---|---|---|
| S1 | 600 000 de octeți dus-întors, aceeași SHA-256 | DA |
| S2 | `notițe ăîșț (2).bin` alături, primul neatins | DA |
| S3 | după `vedere` și după legătura ruptă: în dosar doar cele trei fișiere întregi | DA |
| S4 | niciun `COP ` după textul paginii; unul când a copiat OS-ul | DA |
| S5 | 2 cadre în 0,6 s la venit, 9 în 1,8 s la plecat | DA |
| S6 | prima rulare **a trecut** | NU |
| — | stricătura făcută dinadins (fără `release` la ieșirea din control): proba pică (rămâne `telecomanda.part`) | prinsă |
| — | celelalte 6 scenarii ale telecomenzii, cu `schimb` legat | trec |

## Adus la zi cu `schimb/` cea nouă (`4e70b6a1…`, T2-b) — predicția, scrisă la 12:41, înainte de cod
Ating: biblioteca, `clipboard_limit()` = 65 536 în `Store`-ul OS-ului, verificarea scrisă de mine iese; proba.
| # | Ce cred | Cât de sigur |
|---|---|---|
| S1 | 65 537 de octeți: `NUA <id> prea mare, cel mult 65536` înainte de prima bucată; 65 536 exact: `GTA` și ajung întregi în OS și înapoi | 85 % |
| S2 | restul celor 31 de verificări trec neschimbate | 90 % |

| # | Rezultatul (24 dec, 12:59) | Verdict |
|---|---|---|
| S1 | `NUA 4 prea mare, cel mult 65536`; 65 536 de octeți: `GTA 5`, înapoi la fel | DA |
| S2 | 33 / 33 (31 vechi + 2 noi) | DA |
