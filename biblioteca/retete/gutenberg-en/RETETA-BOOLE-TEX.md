# Rețeta `gutenberg-en` G2: cele două cărți de logică ale lui George Boole, din sursa LaTeX a voluntarilor (engleză)

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 03:36–04:00 (pasul B8, treapta 5 din `HARTA.md`; urmarea lui G1,
`RETETA-RATIUNE.md`). Fișa: `rafturi/rationament-fapte.md` §4d. În hub nu e niciun text din cărți: doar adrese, sume,
numărători, titluri și autori. **Aprobarea aducerii e a lui Adrian** (sursă nouă, punctul 7; e foarte mică: **1,16 MB**,
scrisă de un om mort în 1864). **„Gata” e a centrului** (punctul 8). Întrebarea deschisă: **Î37** (`INTREBARI.md`).

## Sursa, licența, regulile site-ului (citite azi, 25 dec)
- **Ce e:** două cărți din 1847 și 1854, transcrise de voluntari (Project Gutenberg) **în LaTeX**, fiindcă sunt pline de
  formule — de aceea n-aveau text simplu și n-au intrat în G1. Fișierul are antetul site-ului, apoi cartea, apoi licența
  site-ului și (la 36884) jurnalul compilării; cartea e între rândurile `*** START OF …` și `*** END OF …`.
- **Licența (citită azi în chiar fișierele aduse, §1.C și §1.E.2):** aceeași ca la G1 — opera e în domeniul public în SUA;
  copierea și lucrările derivate sunt libere **dacă se scot trimiterile la numele site-ului** (de aceea programul ia doar
  textul dintre semne și scoate notele voluntarilor). În fișiere nu e semnul „posted with permission” (singura potrivire e
  chiar textul licenței care îl pomenește). **Regula noastră pentru România** (centrul, 24 dec 18:01): autorul a murit de
  peste 70 de ani — **George Boole, 1815–1864** (SCRIS DE SURSĂ, catalogul lor, ca la G1). Puse pe site: 15114 pe
  16 feb 2005 (catalogul; antetul fișierului LaTeX scrie 19 iul 2017), 36884 pe 28 iul 2011 (SCRIS DE SURSĂ) — înainte
  de tăietura din 31 dec 2022.
- **Regulile site-ului:** `gutenberg.org/policy/robot_access.html` (recitită azi): situl e doar pentru oameni, programele
  doar prin oglinzi. Cele două fișiere le-am luat **din oglinda fundației lor, `gutenberg.pglaf.org`** (`robots.txt`
  lipsă — 404, recitit azi), câte o cerere la 2 secunde, ca la G1.
- **Text de model sau tradus automat:** nu (cărți din secolul XIX, transcrise de oameni; Boole a scris în engleză).

## Ales (criteriu scris înainte)
Din cele 4 cărți rămase la G1 fără text simplu (lista în `RETETA-RATIUNE.md`, „Ales”) intră aici **cele două cu sursă
LaTeX și autor scriitor de logică**: 36884 (*The Mathematical Analysis of Logic*, 1847) și 15114 (*An Investigation of
the Laws of Thought*, 1854). **Afară, cu motivul (MĂSURAT azi):**
- **69512** (Boole, *The Calculus of Logic*, articol din 1848): are doar HTML, iar **formulele sunt imagini** — `doc_text`
  scoate 295 de imagini și lasă 64 de paragrafe cu goluri în 4.868 de cuvinte; în plus pagina scrie „Most recently updated:
  April 1, 2023”. Nu se aduce.
- **26839** (Rouse Ball, *Mathematical Recreations and Essays*, ed. a 4-a, 1905; autorul mort în 1925 — trece regula): se
  poate, dar sursa e scrisă cu trucuri adânci de TeX (condiții `\ifPaper … \fi`, macrouri cu argumente între paranteze
  `\Cube(f; c; …)`, pătrate magice cu `&` schimbat, 162 de definiții) — de aceea are rețeta și proba ei, G3:
  `RETETA-ROUSE-BALL-TEX.md` (scrisă în aceeași tură, după reguli noi în `latex_text`).

## Ce se aduce (2 fișiere, 1.160.864 o. — MĂSURAT, aduse aici pe 25 dec din oglindă)
Adresa: `https://gutenberg.pglaf.org/<cifrele numărului, fără ultima, ca dosare>/<număr>/<număr>-t/<număr>-t.tex`
(de ex. `1/5/1/1/15114/15114-t/15114-t.tex`), câte o cerere la 2 secunde.
| fișier | octeți | SHA-256 | cartea — autorul (anii) | cuvinte păstrate |
|---|---|---|---|---|
| 36884-t.tex | 221.229 | `dc371fba028eb91000162ec3379ef5573efb886d19b1bc64a207b5caaf967a4e` | The Mathematical Analysis of Logic (1847) — Boole, George, 1815-1864 | 21.423 |
| 15114-t.tex | 939.635 | `79868898c24ed3a9cc05ce3c602ff0e84eb763735e0bed4c55675838c224c641` | An Investigation of the Laws of Thought (1854) — Boole, George, 1815-1864 | 126.705 |
Dacă o sumă diferă, fișierul s-a schimbat de azi încoace → nu intră și se scrie în manifest.

## Cum se curăță (pe TUF, fără nicio descărcare în plus)
Programul nostru `unelte/latex_text`, cu regula nouă **R10** (`--gutenberg`) și cu câte un tabel de macrouri scris de
mână din capul fiecărui fișier (`retete/logica-en/boole-mal-macrouri.tsv`, `boole-legi-macrouri.tsv`).
```
cd biblioteca/unelte/latex_text && cargo build --release && cargo test --release
F=equation,equation*,align,align*,alignat,alignat*,gather,gather*,multline,multline*,eqnarray,eqnarray*
L="domeniu public (George Boole, 1815-1864); transcriere de voluntari, fara antetul si licenta site-ului"
./target/release/latex_text --iesire <biblioteca-kronos>/boole-mal --min-cuvinte 300 --gutenberg \
  --macrouri ../../retete/logica-en/boole-mal-macrouri.tsv --medii-afara Quote,PGtext --paragraf-dupa-lista center \
  --medii-formula "$F" --sursa gutenberg-boole-mal --licenta "$L" <dosar>/36884-t.tex
./target/release/latex_text --iesire <biblioteca-kronos>/boole-legi --min-cuvinte 300 --gutenberg \
  --macrouri ../../retete/logica-en/boole-legi-macrouri.tsv --medii-afara PGtext,tabbing --paragraf-dupa-lista center,verse \
  --medii-formula "$F" --sursa gutenberg-boole-legi --licenta "$L" <dosar>/15114-t.tex
```
**Așteptat (MĂSURAT aici, aceleași fișiere, `latex_text` din commitul acestei rețete):**
- 36884: 1 carte, **21.423 de cuvinte**, 405 paragrafe; 48.172 o. scoși la tăierea dintre semne (antetul, licența,
  jurnalul compilării), 536 de macrouri desfăcute, 1.250 de formule păstrate în LaTeX, 4 medii scoase (motto-ul grecesc,
  tabelul, blocurile site-ului), 3 paragrafe cu greacă scoase; `texte.jsonl` 145.943 o.
- 15114: 1 carte, **126.705 de cuvinte**, 1.994 de paragrafe; 19.671 o. scoși la tăiere, cuprinsul scos (R1), 93 de
  macrouri desfăcute, 5.672 de formule păstrate, 22 de medii scoase (tabele), 7 paragrafe care anunțau un tabel scos
  (R5), 16 paragrafe cu greacă scoase (citatele din Aristotel, Diogene Laertios, Sextus Empiricus), 4 note ale
  voluntarilor scoase; `texte.jsonl` 839.676 o.
- **Împreună: 148.128 de cuvinte** (MĂSURAT). Altă cifră → mă uit înainte de orice. În hub vin doar cele două
  `numaratori.json`, ca `biblioteca/manifeste/gutenberg-boole.json`.

## Proba (citită de mine; `rafturi/rationament-fapte.md` §4d)
Paragrafe de cel puțin 25 de cuvinte din amândouă cărțile (1.499 eligibile), la întâmplare, fiecare probă fără
paragrafele celor de dinainte. Proba 1 (sămânța 20270104): **27 / 30** — un citat grecesc scris cu literele formulelor,
un `0` rămas din `\setcounter{equation}{0}`, un paragraf rupt de semnul de pagină `\PageSep{2}`. Proba 2 (sămânța
20270105, după îndreptări): **29 / 30** — o literă `æ` pierdută („phnomena”). **Proba 3 (sămânța 20270106, înlocuitorul
din 20270107; predicția „cel puțin 28”, scrisă la 03:52 înainte de tragere): 30 / 30.** Paragrafele scurte (sub 25 de
cuvinte, 900 de paragrafe, ~7 % din cuvinte): proba 4 (sămânța 20270108): **30 / 30** (titluri, formule singure pe rând,
fraze scurte ale autorului).
