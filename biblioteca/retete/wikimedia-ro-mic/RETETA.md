# Rețeta „Wikimedia RO mic” (Î1) — sesiunea `biblioteca`, 24 dec 2026

Aprobarea: `HOTARARI.md` Î1 (16:22) — rețeta și proba de 30 făcute aici; **copia bibliotecii o aduce Laboratorul pe TUF**.
Fișa cu proba și cifrele: `rafturi/wikimedia-ro-mic.md`. Pe TUF sunt deja Wikisource și Wikicitat (B3, `laborator-tuf/biblioteca/b2b3-20261224/`).

## 1. Ce se aduce pe TUF (doar ce a trecut proba sau așteaptă o hotărâre îngustă)
| proiect | se aduce? | de ce |
|---|---|---|
| Wikisource | **deja pe TUF** | B3 |
| Wikicitat | **deja pe TUF** | raftul „proverbe românești” (28 / 30); „proverbe ale altor popoare” **afară** (23 / 30, regula Î3) |
| Wikționar | **NU** | proba Î4: 14 / 30 de intrări fără DEX au definiții identice cu dicționarul cu drepturi → `NU-SE-POATE.md` |
| Wikimanuale | da (2,2 MB) | după Î17 se alege ce rămâne; arhiva e mică, adusă o dată cu celelalte |
| Wikivoyage | da (1,2 MB) | după regula din fișă §7 |
| Wikiștiri | da (2,1 MB) | după Î16 se scot sau nu preluările |

## 2. Aducerea (Laboratorul, pe TUF)
- Fișierele (din `https://dumps.wikimedia.org/<proiect>/20261201/`), **unul câte unul** (politica Wikimedia: cel mult 3
  conexiuni pe adresă; noi 1), viteza limitată la 2 MB/s, User-Agent cu numele proiectului și o adresă de contact:
  - `rowikibooks-20261201-pages-articles-multistream.xml.bz2` — 2.169.579 o., SHA-1 `f9fa53b61a168f9da1a169fd3cc367dff61ed541`,
    SHA-256 `cd550c19e036f87d7786e21967fcc8b6519cb2214bb2855af428f5f421f71fae`
  - `rowikivoyage-20261201-pages-articles-multistream.xml.bz2` — 1.212.533 o., SHA-1 `c26a52f448e41f8e70455978470ddf9c9c6988d0`,
    SHA-256 `1e1410efee31eb5b21879d939614aada8a1cc266ca2057e1c85cfd6c2c4bd4ff`
  - `rowikinews-20261201-pages-articles-multistream.xml.bz2` — 2.135.168 o., SHA-1 `c4837a0e5ff701307cb86e7088796ba2a1358c11`,
    SHA-256 `c3a1629d203d38c2f4f5b4972100c77952d24c2e47a604ac1f324df67130930c`
- SHA-1 verificat față de `…-20261201-sha1sums.txt` de pe același server, SHA-256 față de cel de aici (MĂSURAT în
  sesiunea mea). Altă sumă → se oprește, nu se reia singur.
- Locul: dosarul `biblioteca-kronos` de pe TUF (arhivele, ~5,5 MB). Timp: sub un minut. Memorie: sub 50 MB.

## 3. Prelucrarea (Laboratorul, prioritate mică)
1. `desface <arhiva>` (din `pachet_kronos`) → `articole.jsonl` pe proiect. Timp: sub 5 s pe arhivă (MĂSURAT aici).
2. **Până vin cititoarele noi de la `e25-pachete` (§5), nimic nu trece mai departe de pasul 1.** Ieșirile rămân pe TUF.
3. În hub doar `manifest.json` pe proiect (fișierul, octeții, SHA-256, articolele, ce s-a scos și de ce).

## 4. Regulile de curățare (aceleași la fiecare rulare; prin program)
- **Toate:** dubluri exacte pe text scoase; ş ţ cu sedilă → ș ț; rânduri de categorie / navigare de la coadă scoase
  (ultimele rânduri fără verb, sub 6 cuvinte, care sunt numele unor categorii ale paginii); titlurile de secțiune fără
  text sub ele scoase („Referințe”, „Sursă”, „Vezi și”, „Cu avionul” goale); textul păstrat doar cu cel puțin 300 de
  litere în rânduri de cel puțin 6 cuvinte. Ortografia veche nu se atinge.
- **Wikiștiri:** data din `{{byline|dată=…}}` sau data îngroșată de la început pusă ca **prim rând, așa cum e scrisă**
  (legăturile `[[…]]` desfăcute, nimic adăugat); știrea fără dată → afară; paginile fără `{{publicare}}` / `{{byline}}`
  și fără dată (statistici, vremea, pagina principală) → afară; după Î16, preluările (`{{setimes|…}}` sau numele
  sitului în text) → afară.
- **Wikimanuale:** formulele `<math>…</math>` păstrate ca text (scrierea lor LaTeX), nu șterse; după Î17, grupul de cărți
  ales de centru → afară.
- **Ce rămâne (SOCOTIT, aici):** Wikiștiri 719 știri / 0,85 MB (fără preluări) sau 1.474 / 1,92 MB (cu ele); Wikivoyage
  352 / 1,54 MB; Wikimanuale ≤ 559 de pagini (înainte de Î17).

## 5. Ce trebuie scris de alții (prin centru)
- **`e25-pachete`:** (a) în `desface` (sau un cititor `stiri`): data din `byline` / data îngroșată păstrată ca prim rând;
  (b) formulele `<math>` păstrate ca text; (c) regulile de coadă și de titluri goale din §4, ca opțiune.
- **Cititorii (`CITITOR.md`):** ordinea din fișă §9; totul se citește **întreg** (e puțin: ~4 MB).

## 6. Judecata (scrisă înainte de rularea de pe TUF)
- Sumele la fel ca aici; numărul de articole la fel ca aici (841 / 939 / 1.710). Altfel: rularea e greșită, nu rețeta.
- Proba de 30 repetată de mine după regulile din §4, pe ieșirea de pe TUF (cititorii trimit titlurile, în hub doar
  numărătoarea): **cel puțin 27 / 30 curate** pe fiecare raft, altfel îndrept regula și repet.

## 7. Atribuirea (ce scrie pe raft)
„Text de la contribuitorii Wikimanuale / Wikivoyage în limba română (`ro.wikibooks.org`, `ro.wikivoyage.org`),
CC BY-SA 4.0, copia din 1 dec 2026”; „Text de la contribuitorii Wikiștiri în limba română (`ro.wikinews.org`), CC BY 2.5
(publicat înainte de 25 sep 2005: domeniu public), copia din 1 dec 2026”.
