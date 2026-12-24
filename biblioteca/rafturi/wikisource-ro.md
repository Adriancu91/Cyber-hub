# Fișa „Wikisource RO” — textele vechi în română (pasul B3) — sesiunea `biblioteca`, 24 dec 2026

**Starea: împărțit și verificat pe probă; NU e „gata”** (declararea o cere centrului, punctul 8, după Î19 și după citirea
cuvânt cu cuvânt). Arhiva e deja pe TUF (`laborator-tuf/biblioteca/b2b3-20261224/`). Niciun text în hub.

## 1. Sursa și licența
- `rowikisource-20261201-pages-articles-multistream.xml.bz2`, 53.322.417 o., SHA-1 `0c985df9…` = lista publică, SHA-256
  `485baae8…` (MĂSURAT aici și pe TUF); plus tabelele categoriilor `…-categorylinks.sql.gz` (808.239 o., SHA-1 `7a3bbab0…`)
  și `…-linktarget.sql.gz` (589.988 o., SHA-1 `df21a1a3…`), sume la fel cu lista publică (MĂSURAT 24 dec 18:46).
- Paginile: CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citit 24 dec 18:44). **Operele:** regula centrului
  (18:01) — autorul **și** traducătorul morți de peste 70 de ani (până în 1955 inclusiv), sau publicate fără nume acum
  peste 70 de ani; „neclar” = nu intră. Program: `texte_vechi` cu `pachet_kronos::drepturi` (`e25-pachete`, `TEXTE-VECHI.md` §5).

## 2. Ce iese (MĂSURAT aici, la fel ca la `e25-pachete`)
| verdict | texte | MB |
|---|---|---|
| luate de cititor (fără cuprinsuri, pagini scanate necorectate, prea scurte, autori `Copyvio`) | 12.689 | 138,9 |
| **intră (regula celor 70 de ani)** | **9.112** | **101,7** |
| nu intră (Biblia 1982: 1.203; traducere fără traducător: 148; altele: 18) | 1.369 | 5,6 |
| neclar = nu intră (fără nume și fără an: 1.265; autor străin fără traducător: 782; fără anul morții: 161) | 2.208 | 31,6 |

## 3. Ce e deja în datele lui Kronos (copia din 1 dec 2023) și ce e nou
Am adus aici lista copiei din 2023 pe care a folosit-o W2 (`wikimedia/wikisource`, `20231201.ro`, 81.375.524 o., SHA-256
`eb52fd71…` = cel scris de server; 12.921 de rânduri) și am pus alături doar **id-ul și titlul** (MĂSURAT):
- din cele 9.112 care intră: **8.130 (92,1 MB) erau și în 2023**, **982 (9,5 MB) sunt noi**;
- din toate cele 12.689: 11.449 (117,7 MB) erau, 1.240 (21,2 MB) sunt noi.
- **Ce e nou cu adevărat nu e textul, ci curățenia:** în 2023 au intrat **toate** paginile, fără regula celor 70 de ani
  (deci și Biblia 1982, traducerile nesemnate, autorii sub drepturi). Asta e de spus lui Kronos (`PREDARE → kronos`).

## 4. Împărțirea pe autori și pe fel (din cele 9.112 care intră)
- **434 de autori.** Cei mai mulți: Eminescu 528, Macedonski 419, Caragiale 378, Traian Demetrescu 315, Ion Pillat 298,
  Alecsandri 293, Coșbuc 287, Cincinat Pavelescu 260, Goga 243, Ilarie Voronca 228, Topîrceanu 223, Bolintineanu 222.
  303 texte au traducător (toți traducătorii morți până în 1955, MĂSURAT din tabel; anul unuia l-am verificat și pe web:
  Petre Grimm, 1881–1944).
- **Fel (SOCOTIT după forma textului: versuri = cel puțin 4 rânduri, cu mediana sub 70 de caractere):** versuri 6.726 de
  texte / 27,0 MB · proză sub 20 KB 1.686 / 13,1 MB · proză 20–200 KB 634 / 37,2 MB · proză peste 200 KB 66 / 24,3 MB.
- **Genul după categorii** e scris doar la puține pagini (cele mai multe au doar categoria autorului): basme, povești și
  legende 202 (3,2 MB), fabule 101, romane 32 (9,9 MB), teatru 28, eseuri / critică / filosofie 7 (1,6 MB) ș.a. **Rafturile
  pe gen (povești, fabule, filosofie) nu se pot face din categorii**; propun raftul „literatură veche” întreg, cu genul
  ca etichetă doar unde e scris, iar filosofia (catalog 9.5) prin listă de autori (de ex. eseiștii), după citire.

## 5. Proba: 30 de texte „intră” luate la întâmplare (sămânța 20261224), citite de mine (începutul și sfârșitul)
**28 curate** (2 dintre ele în ortografia veche cu `ĭ ŭ`, păstrată după regulă) · **1 în altă limbă** (un cântec francez
copiat de un autor român) · **1 cu un rest de scanare** („stă+n”, îndreptabil cu mâna, 1 cuvânt) · 0 bănuieli de text
generat · 0 dubluri · 0 autori sau traducători greșit judecați. **28 / 30 (93 %).** Proba lui `e25-pachete` (pe toate
cele 12.689, sămânța 1524): 26 / 30, cu 3 texte cu rânduri rupte în mijlocul frazei (570 de texte au peste 5 asemenea
rânduri, SOCOTIT de ei) → regula „lipirea rândurilor” de la `e25-note` trebuie trecută înainte.
Subiecte delicate prezente (punctul 3, doar le pomenesc): scrieri politice vechi, unele despre etnii; texte religioase.

## 6. Ce cer
- Centrului: **Î19** (folclorul fără an, Biblia de la București din 1688, legile din 1968).
- `e25-note`: ghicirea limbii pe text (franceza) și lipirea rândurilor rupte, apoi rularea pe TUF.
- Ordinea de citire (`CITITOR.md`): întâi cele 982 de texte noi (9,5 MB), apoi proza scurtă, apoi versurile, apoi romanele;
  **totul întreg** (e literatură: textele lungi sunt curate, dar rândurile rupte se văd doar citind).
