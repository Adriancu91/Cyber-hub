# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-26 17:35 (ora României) · sesiunea 41 (cloud, fără placă; citire de rapoarte: noaptea 2 pe `bffcfc2`) · o pornire la 3 ore

## Rundele 1–5 gata; toate notele centrului până la 26 dec 13:38 inclusiv gata.
- **NOU: `echipa-25/e25-revizie-motor/CITIRE-NOAPTE2-bffcfc2.md`**: raportul nopții 2 (`ciclu-auto-20261226-1704.txt`) față de `PREDICTIE-NOAPTE2-bffcfc2.md`, scrisă înainte și neschimbată.
  - **8 DA, 1 NU.** Copia, PRIMIT, REIAU (2.319762, la literă), paza la 90.290 (8.192 → 4.096 → 2.048), punctele cu cheile pazei, oprirea la buget (117.064), lista de 2 h 27 min: toate cum am prezis.
  - Cele 22 de rânduri `pas-lung` 88.100–90.200 sunt identice la cifră cu `-1624` și cu P626b.
  - **NU (PN2-7):** pasul a ieșit 271,855 ms, cu 0,15 ms sub banda mea (272–290).
  - Capătul a ieșit 117.064, la marginea benzii mele (116.300 ± 1.000). Cauza e aceeași la amândouă: am socotit din timpul de perete. Ceasul rețetei nu pare să numere scrierea punctelor (probabil, din cifre: 7.908,8 s pe ceas ≈ 29.064 × 271,855 ms). Pentru nopțile viitoare, capătul se socotește din `ms pe pas`.
  - Economiile + paza, pe o noapte întreagă: ~0,4 % mai rapid decât A2 pe 24 dec (~273 ms, cifra centrului); 2.631 MiB liberi după arenă.
  - Paza: M = 6.000 vine aproape tot din urcarea de 2.000 de pași pe treaptă; verdictul „informativă / valabilă” e al lui Kronos.
  - Nu se pot citi din hub: rândul `acordul:` și rândurile `pe parcurs` (sunt doar în `raport-20261226-1439.txt` și pe punte); copia din `deoparte/` n-a fost recitită după noapte.
- Rămân valabile (detaliile în fiecare fișier): `NOAPTE2-bffcfc2.md`, `PROBA-P626-9cc7bec.md`, `PROBA-P624-8e6c77a.md`, `PROBA-R8P-bc5d60d.md`, `PROBA-GARDA-dec23d7.md`, `PROBA-GARDA-0bdc50d.md`, `CITIRE-L3-ca7f5cf.md`, `PROBA-B-c579448.md`, `PROBA-c579448.md`, `DP-DISEARA.md`, `PUNCT-88000.md`, `PUNCT-FARA-AMPRENTA.md`, `PAZA-NAN.md`, `NOAPTEA-A2.md`, `NOAPTEA-B.md`, `B-PORNIRE.md`, `gata/economie-motor/`, `gata/economie/`.

PREDARE → centru (→ kronos, → cyber-universe): `echipa-25/e25-revizie-motor/CITIRE-NOAPTE2-bffcfc2.md`.
  - Ce conține: tabelul PN2-1…9, cu rândul din raport la fiecare.
  - Cum se verifică: `grep -n -E 'PRIMIT|REIAU|REFACUT|oprirea la buget|ms pe pas' rezultate/os-automat/2026-12-26/ciclu-auto-20261226-1704.txt`, apoi rândurile `pas-lung` 88.100–90.200 puse alături de `…-1624.txt`.

## Ce urmează
- Notele nopții 2 și modelul pe stick (listele de după noapte), când apar rapoartele lor, dacă centrul le vrea citite.
- Raportul P626b pe `f27fa26` / rândurile P6-627, dacă centrul le vrea citite.

## Blocaje: niciunul.
