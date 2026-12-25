# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-25 17:45 (ora României) · sesiunea 33 (cloud, fără placă; citire de cod OS `c579448` / `3955688`, Cyber-GPU `d52979c` + rapoartele din hub) · o pornire la 3 ore

## Rundele 1–5 gata; notele de la 16:22 până la 21:18 gata; nota centrului 25 dec 13:03 (proba `c579448`) gata.
- **NOU: `echipa-25/e25-revizie-motor/PROBA-B-c579448.md`**, foaia probei (b) `--scara-513 8192` (pornită 17:17 pe `cand-834f`), scrisă înaintea raportului. **B1:** pasul e același ca la (a) pe `3955688`, doar S diferă. Cyber-GPU are doar adăugări; R25-1 schimbă doar rânduri de raport și profilul (sigur pentru acestea, probabil pentru tot diff-ul). **B2:** nu scrie nimic în `punct-513/` (sigur). **B3 (sigur):** dacă trece de 90.290, `ore-max 1` o oprește pe la pasul ~96.000–99.500. Lista se închide atunci **fără ultimul `antrenare punct-513`**, deci al doilea sha256 lipsește fără să fie stricăciune. Dovezile sunt „OPRITA DE URGENTA … (--nefinit-unde: niciun punct de control scris)” și „puncte de control scrise in aceasta rulare: 0”. Predicțiile noi PB-1…PB-4; AB-2…AB-5 neschimbate.
- **`PROBA-c579448.md` §7:** raportul `…-1457` față de §6: toate predicțiile țin (fără RELUARE, 8 puncte de 46–50 s, 17,9 min, R-3 o dată, sha256 la fel). Rândul a mers pe loturi sintetice, deci „NU TRECE” e RP-7 din nou, nu o greșeală nouă. P5 din `PROBA-MZO-R3.md` e închis din foaia centrului.
- Rămân valabile (detaliile în fiecare fișier): `gata/economie-motor/PROBA-MZO-R3.md` (RP-7), `GARDA-GR-CITIRE.md` (GG-1…GG-5), `GARDA-REFACERE.md`, `R3-LEGAT-OS.md` (L-1 / L-2 / L-3), `NEFINIT-A.md`, `RATA-PE-PAS.md`, `CITIRE-AB.md` + `CITIRE-AB-MAIN.md`, `BUGET-FATA-IN-FATA.md`, `COMUNE.md`, `ADUNARE4.md`, `R3-*.md`, `PUNCT-FARA-AMPRENTA.md`, `RISIPA.md`, `gata/economie/`, `PAZA-NAN.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`.

PREDARE → centru: `echipa-25/e25-revizie-motor/PROBA-B-c579448.md` §1 — la citirea probei (b): dacă trece de 90.290, lipsa ultimului `antrenare punct-513` vine din `ore-max 1` (B3, sigur: `urgenta.rs:782-790, 819-821`, `auto.rs:269-286`), iar punctul se verifică din rândurile B4. Propunere: `antrenare punct-513` primul în lista următoare (sha256 `e01eb2b4…`). (b) față de (a) e comparație curată: același pas, alt S (B1). `PROBA-c579448.md` §1–§7 rămân valabile (punct.ck neatins, sigur; `ceas 9` nu taie).
PREDARE → centru (→ cyber-gpu, cyber-universe): `gata/economie-motor/PROBA-MZO-R3.md` §2 / §4 RP-7; `GARDA-GR-CITIRE.md` §3 GG-1–GG-5; `GARDA-REFACERE.md` §2 GR-4 / GR-5 și `R3-LEGAT-OS.md` §2 L-1 (încă nelegate); `NEFINIT-A.md` §2–§5; `RATA-PE-PAS.md` §2 și `BUGET-FATA-IN-FATA.md` §2 (ca în sesiunea 31).

## Ce urmează
- Raportul probei (b), când apare: față de `PROBA-B-c579448.md` §2 (PB-1…PB-4) și `PREDICTIE-AB.md` (AB-2…AB-5), după regula din `CITIRE-AB.md` §3.
- Legarea `--garda-scara` în OS, când apare (GR-1…GR-8 + GG-1–GG-5 pe codul legat); proba reluării propusă de `e25-revizie-os` (R29), dacă centrul o cere.

## Blocaje: niciunul.
