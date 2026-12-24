# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-24 09:46 (ora României) · sesiunea 5 (cloud, fără placă; doar citire de rapoarte și de cod, socoteli)

## Rundele 1–4 gata: `HARTA-PAS`, `CORECTITUDINE`, `VITEZA`, `MEMORIA`, `PARITATE`, `COD-NOU`, `NOTARE`, `DRUMUL-NOPTII`, `MARIREA-IN-OS`, `NOAPTEA-MA`, `DRUMUL-B`.

## Runda a cincea (nota centrului 24 dec 08:53): (1) și (4) gata; (2) și (3) așteaptă cifrele de azi
1. `echipa-25/e25-revizie-motor/B-PORNIRE.md`: cele 6 verificări ale drumului W, fiecare cu rândul din raport (după `0007` / `0324` / `0325`)
   și valoarea așteptată la B, ce faci dacă pică; + memoria și discul; rândurile de coadă Q-B1 (antrenarea, 3 × 8, `--zone-comune`), Q-B2 / Q-B3
   (notele în două liste, căile lui `--note-kronos`), Q-B4 (modelul pe stick); ordinea citirii pe ceas.
   Constatări noi: **(i)** `--mareste-16` (P6-601, drumul O) refuză faza pe bucăți (`gpu_i14.rs:15562-15563`, sigur) → noaptea B doar pe W;
   **(ii)** suma lui `ferestre.bin` nu apare în raportul fazei, ci doar în semnătura din raportul listei (de la P6-599), sigur;
   **(iii)** startul și ferestrele trebuie să fie pereche: K-C1 mărit + S225, sau noaptea 1 mărită + A2 (nota 08:54 le amestecă; Kronos a oprit S232 pe aceeași întrebare).
2. `echipa-25/e25-revizie-motor/RACIREA.md`: răcirea merge liniar **până la 0** la capătul bugetului (Kronos `model_trepte.py:153-161`, OS `run_loop.rs:39-48`,
   MĂSURAT 1,21e-8 la ultimul pas al lui A); o podea ar fi schimbare de rețetă, a lui Kronos, la ambele brațe deodată.

PREDARE → centru (pentru B, apoi kronos / cyber-universe): `B-PORNIRE.md` — se verifică punând rândurile din tabel lângă `0007` r. 288-344, 2237 și `0325` r. 52.
PREDARE → kronos (prin centru): `B-PORNIRE.md` „Pe scurt” 4 (perechea start + ferestre; pre-înregistrările S222 r. 30-36 și A2 r. 48-50, 91 arată spre K-C1 mărit + S225)
și verificarea 5 a′ (suma greutăților mărite, f32 LE în ordinea tensorilor, = rândul P6-601); `RACIREA.md`.
PREDARE → cyber-universe (prin centru): `B-PORNIRE.md` constatările (i), (ii) și rândurile de coadă (de confirmat cu P6-602).

## Ce urmează
- (2) Memoria lui 16 × 768 din cifrele MĂSURATE ale probelor M-1, M-2, V4 (`cand-801n`, ~14:00–15:15), față de CALCULUL Cyber-GPU — după ce apar rapoartele.
- (3) `NOAPTEA-A2.md` după capătul nopții A2 (~20:40).

## Blocaje
- Aștept centrul: perechea startului și a ferestrelor pentru B (K-C1 mărit + S225 sau noaptea 1 mărită + A2); verificarea 3 din `B-PORNIRE.md` depinde de ea.
