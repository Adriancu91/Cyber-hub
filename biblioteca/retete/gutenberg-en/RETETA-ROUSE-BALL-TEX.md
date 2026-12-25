# Rețeta `gutenberg-en` G3: Rouse Ball, *Mathematical Recreations and Essays*, din sursa LaTeX a voluntarilor (engleză)

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 03:57–04:10 (pasul B8, treapta 5 din `HARTA.md`; ultima din cele 4 cărți
rămase la G1). Fișa: `rafturi/rationament-fapte.md` §4e. În hub nu e niciun text din carte: doar adrese, sume,
numărători, titlul și autorul. **Aprobarea aducerii e a lui Adrian** (sursă nouă, punctul 7; **1,04 MB**). **„Gata” e a
centrului** (punctul 8). Întrebarea deschisă: **Î38** (`INTREBARI.md`).

## Sursa, licența, regulile site-ului (citite azi, 25 dec)
- **Ce e:** cartea de probleme și jocuri matematice a lui W. W. Rouse Ball (ediția a 4-a, 1905: pe pagina de titlu „Second
  Edition, 1896. Reprinted, 1905”, citită în fișier), transcrisă de voluntari în LaTeX. Partea I: jocuri și probleme
  (aritmetică, geometrie, mecanică, pătrate magice, drumuri pe tablă, cărți de joc); partea a II-a: eseuri (cele trei
  probleme clasice ale geometriei, astrologia, cifrurile, istoria examenului de matematică de la Cambridge, spațiul cu
  mai multe dimensiuni, măsurarea timpului, ipotezele despre materie).
- **Licența:** ca la G1 și G2 (§1.C, §1.E.2 din licența din fișier, citită azi): se scot trimiterile la numele site-ului.
  **Regula celor 70 de ani:** Rouse Ball, **1850–1925** (SCRIS DE SURSĂ, catalogul `pg_catalog.csv.gz`, recitit azi);
  ediția e a lui singur (fără editor). Pusă pe site pe 8 oct 2008 (catalogul) — înainte de 31 dec 2022.
- **Regulile site-ului:** ca la G2 (din oglinda `gutenberg.pglaf.org`, o cerere la 2 secunde).
- **Text de model sau tradus automat:** nu. Citatele în franceză, latină și germană (titluri de lucrări, mnemonice vechi)
  sunt ale autorului; citatele grecești ies prin R10.

## Ce se aduce (1 fișier, 1.041.801 o. — MĂSURAT, adus aici pe 25 dec din oglindă)
Adresa: `https://gutenberg.pglaf.org/2/6/8/3/26839/26839-t/26839-t.tex`.
| fișier | octeți | SHA-256 | cartea — autorul (anii) | cuvinte păstrate |
|---|---|---|---|---|
| 26839-t.tex | 1.041.801 | `756c6b75186f4bafac57b169e7455bb832624b5adbc614d311895d6c291b7e1a` | Mathematical Recreations and Essays (ed. 4, 1905) — Ball, W. W. Rouse, 1850-1925 | 117.022 |
Dacă suma diferă, fișierul s-a schimbat de azi încoace → nu intră și se scrie în manifest.

## Cum se curăță (pe TUF, fără nicio descărcare în plus)
```
cd biblioteca/unelte/latex_text && cargo build --release && cargo test --release
F=equation,equation*,align,align*,alignat,alignat*,gather,gather*,multline,multline*,eqnarray,eqnarray*
./target/release/latex_text --iesire <biblioteca-kronos>/rouse-ball --min-cuvinte 300 --gutenberg \
  --macrouri ../../retete/logica-en/rouse-macrouri.tsv \
  --medii-afara PGtext,MagicSquare,LRalign,tabularx,longtable,wrapfigure,minipage \
  --paragraf-dupa-lista center,verse,Quotation,ExamQuestions --medii-formula "$F" --sursa gutenberg-rouse-ball \
  --licenta "domeniu public (W. W. Rouse Ball, 1850-1925); transcriere de voluntari, fara antetul si licenta site-ului" \
  <dosar>/26839-t.tex
```
**Ales (criteriu scris, aplicat de program):** ies pătratele magice, desenele, tabelele (și cele așezate în formule,
R4e), derivațiile scrise ca tabel (`LRalign`), paragrafele care trimit la o diagramă scoasă (R10), reclamele editurii de
la sfârșit (capitolul „Advertisements”, R1); rămân textul, notele autorului și formulele în LaTeX.
**Așteptat (MĂSURAT aici, `latex_text` din commitul acestei rețete):** 1 carte, **117.022 de cuvinte**, 1.892 de
paragrafe; 49.360 o. scoși la tăierea dintre semne; 419 rânduri de pagină ale corectorilor; 69 de condiții `\ifPaper`
rezolvate (cartea e scrisă pentru tipar: `\Papertrue`); 1.105 macrouri desfăcute; 5.217 formule păstrate; 92 de medii
scoase (din ele 43 de desene din mijlocul unui paragraf, fără să-l rupă — R4d — și 15 tabele din formule — R4e); 6
paragrafe care anunțau un desen (R5); 30 de paragrafe care trimiteau la o diagramă (R10); 6 paragrafe cu greacă; 1
capitol scos (reclamele); `texte.jsonl` 705.208 o. Altă cifră → mă uit înainte de orice. În hub vine doar
`numaratori.json`, ca `biblioteca/manifeste/gutenberg-rouse-ball.json`.

## Proba (citită de mine; `rafturi/rationament-fapte.md` §4e)
Paragrafe de cel puțin 25 de cuvinte, la întâmplare, fiecare probă fără paragrafele celor de dinainte (dublurile
înlocuite cu câte o tragere nouă, scrisă în fișă). Proba 1: **24 / 30**; proba 2: **28 / 30**; proba 3 (predicția „cel
puțin 27”, 04:01): **27 / 30**; **proba 4 (predicția „cel puțin 27”, 04:02, după ultima regulă): 30 / 30**. Paragrafele
scurte (sub 25 de cuvinte, 676 de paragrafe, ~6 % din cuvinte): **29 / 30**.
