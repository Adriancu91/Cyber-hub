# Rețeta `rodracor` v0 — teatrul românesc 1849–1944 (RoDraCor) — **NU SE RULEAZĂ ÎNCĂ** (Î76)
Sesiunea `biblioteca`, tura a patruzeci și doua, 29 dec 2026. Fișa: `rafturi/rodracor.md`. Licența: CC0 1.0 (`LICENSE` din
depozit, citit), scanările bibliotecilor CC BY 3.0 / CC0 (scrise în fiecare fișier), operele în domeniul public, autor cu autor
(`ani.tsv`). Mic (12 MB), de pe GitHub — se aduce ca ELTeC, doar după răspunsul centrului.

## 1. Aducerea (Laboratorul, pe TUF; după Î76)
`git clone https://github.com/dracor-org/rodracor <biblioteca>/deoparte/rodracor` și
`git -C <…>/rodracor checkout --detach 973767c79485fc66d27c13cb0b87b798c6481dfc`; verificarea: `ls tei/*.xml | wc -l` = 93.

## 2. Prelucrarea (fără rețea)
```sh
python3 -I $H/biblioteca/retete/rodracor/martor/dracor_martor.py <…>/rodracor/tei $H/biblioteca/retete/rodracor/ani.tsv $D/dr
# apoi, cu titlurile raftului Wikisource (câmpul `title` din raft/curat.jsonl, unul pe rând, în $D/ws-titluri.txt):
python3 -I $H/biblioteca/retete/rodracor/martor/dracor_martor.py <…>/rodracor/tei $H/biblioteca/retete/rodracor/ani.tsv $D/dr-f $D/ws-titluri.txt
```
**Fără lista de titluri trebuie să iasă (MĂSURAT aici, de două ori la fel):** `texte.jsonl`
`eb9bb546d8e6935d6b03698c5aa27b9df2bf0cd1a81b3203df2b6af011a23456`, `numaratori.json`
`a786b17ec49b124d5b1dd691224f7c84de22e8bc3706d5e9c90772ed377f8097`, `piese.tsv`
`da7a13957df188c94bdbbe5734e1cd4d2772fb023ee1dfd1ae81841894d699a5` (29 de piese, 321.875 de cuvinte). Altă sumă → oprire.
Cu lista: câte piese ies `DUBLURA_TITLU` (predicție: 0–3; cele 29 nu vin din Wikisource). În hub: doar numerele.
Lângă date, `SURSA.txt`: „RoDraCor (METRA, Universitatea «Lucian Blaga» din Sibiu), CC0 1.0; scanările: BCU București și
Biblioteca Metropolitană București (CC BY 3.0), BCU Iași, BCUB (CC0)”.
