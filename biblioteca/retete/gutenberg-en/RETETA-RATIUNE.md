# Rețeta `gutenberg-en` G1: cărți vechi de logică, gândire, probleme de perspicacitate și organizarea muncii (engleză)

Scrisă de sesiunea `biblioteca`, 25 dec 2026, 02:37–03:00 (pasul B8, treapta 5 din `HARTA.md`). Fișa:
`rafturi/rationament-fapte.md` §4. În hub nu e niciun text din cărți: doar adrese, sume, numărători, titluri și autori.
**Aprobarea aducerii e a lui Adrian** (sursă nouă, punctul 7; e mică: **21,8 MB**, cărți scrise de oameni, toate
dinainte de 1956). **„Gata” e a centrului** (punctul 8). Întrebările deschise: **Î36** (`INTREBARI.md`).

## Sursa, licența, regulile site-ului (citite azi, 25 dec)
- **Ce e:** cărți din domeniul public transcrise de voluntari (Project Gutenberg). Fiecare fișier are un antet și, la
  sfârșit, licența site-ului; cartea e între cele două semne `*** START OF …` / `*** END OF …`.
- **Licența (citită în chiar fișierele aduse, §1.C și §1.E.2 ale licenței lor):** aproape toate operele sunt în domeniul
  public în SUA; site-ul nu oprește copierea și lucrările derivate **dacă se scot toate trimiterile la numele lui**
  (de aceea programul păstrează doar textul dintre semne și scoate rândurile voluntarilor). Tot acolo: „dacă ești în afara
  SUA, verifică legile țării tale”. **Regula noastră pentru România** (centrul, 24 dec 18:01): intră doar cărțile la care
  **autorul și traducătorul** (și editorul sau autorul introducerii, dacă au scris text) au murit **înainte de 1956**
  (peste 70 de ani). Anii se iau din catalogul lor (SCRIS DE SURSĂ). O carte cu semnul „posted with permission” în antet
  ar fi sub drepturi: n-a ieșit niciuna (doar 59590, care oricum nu are text).
- **Regulile site-ului:** pagina `gutenberg.org/policy/robot_access.html` (citită azi): situl e pentru oameni; programele
  au voie doar prin **oglinzi** și prin `robot/harvest` cu `wget -w 2`; **catalogul e dat în domeniul public**, în formă
  pentru programe. De aceea: catalogul l-am luat de la adresa lor de catalog, iar cărțile **din oglinda oficială
  `gutenberg.pglaf.org`** (a fundației lor; `robots.txt` lipsă — 404, nicio oprire), câte una la 2 secunde.
- **Text de model sau tradus automat:** nu (cărți ale unor oameni morți înainte de 1956, transcrise de oameni; traducerile au
  traducătorul scris, mort și el în secolul XIX sau înainte de 1956).

## Ales (criteriu scris înainte de aducere; programul-martor `alege_pg.py`, rulat o dată peste catalog)
Catalogul `pg_catalog.csv.gz` (5.606.223 o., SHA-256 `e33e83b15ddd77a83557796384b6d4b1720827c4581c9b8b35cfa7f37cd125ea`,
din 20 dec 2026; 79.823 de rânduri, MĂSURAT). Intră o carte dacă: limba `en`, felul `Text`; are un subiect (al
bibliotecarilor, LoCC/LCSH) care începe cu *Logic, Reasoning, Judgment (Logic), Induction (Logic), Thought and thinking,
Critical thinking, Problem solving, Decision making, Puzzles, Mathematical recreations, Management, Industrial management*
(fără *fiction, Drama, Theosophy, Religious aspects*); toți oamenii scriși la carte (afară de ilustratori) au anul morții
scris și ≤ 1955; cartea e pusă pe site **până la 31 dec 2022** (aceeași tăietură ca la Î10, Î12, Î28 — vezi Î36).
**Rezultat (MĂSURAT):** 43 alese, 26 afară (6 cu anul morții necunoscut, 6 fără ani, 10 cu un om mort după 1955, 1 anonimă,
3 puse după 2022 — lista în fișă). Din cele 43, **4 n-au text simplu** (doar TeX / PDF: Boole *Laws of Thought* 15114,
Rouse Ball 26839, Boole 36884 și 69512) — rămân pentru `latex_text`, mai târziu. Se aduc **39 de fișiere**.

## Ce se aduce (39 de fișiere, 21.782.352 o. — MĂSURAT, aduse aici pe 25 dec; în ordinea de întâietate pentru G9)
Adresa: `https://gutenberg.pglaf.org/<cifrele numărului, fără ultima, ca dosare>/<număr>/<fișier>` (de ex. 37423 →
`3/7/4/2/37423/37423.txt`), câte o cerere la 2 secunde. Fișierul: `<n>-0.txt` (UTF-8) dacă există, altfel `<n>.txt`.
| fișier | octeți | SHA-256 | cartea — autorul (anii) | cuvinte păstrate |
|---|---|---|---|---|
| 35420-0.txt | 1.247.940 | `68f1c9aac60c6f1e3762240386a76383b9e234992ace51753cb8b6db09d4e569` | A System of Logic: Ratiocinative and Inductive,  — Mill, John Stuart, 1806-1873 | 189.397 |
| 35421-0.txt | 1.214.993 | `856e9c943dc1dbfd02e73227c8ab844027df31357f6de9dfb05415276e106db3` | A System of Logic: Ratiocinative and Inductive,  — Mill, John Stuart, 1806-1873 | 180.315 |
| 1319.txt | 379.865 | `1acba4924e4b20cdd043be13b819c039518a08de2cb76ea7e0330affbfd3c6c1` | Increasing Human Efficiency in Business A Contri — Scott, Walter Dill, 1869-1955 | 56.737 |
| 1598.txt | 136.564 | `c1192eb68de69b261ea23d060e45014811cff12d7866e1d2de2e3e1d3582298d` | Euthydemus — Plato, 428? BCE-348? BCE / trad. Jowett 1817-1893 | 20.623 |
| 1687-0.txt | 202.187 | `99b642a606455e74c179727a69f03774fed552cdce42f26475d85496bb89427c` | Parmenides — Plato, 428? BCE-348? BCE / trad. Jowett 1817-1893 | 35.556 |
| 1735.txt | 286.556 | `12d7e2862d37d407455656ed5975fc75e8d8cbdcf99b0bc6f6b492c1ec467325` | Sophist — Plato, 428? BCE-348? BCE / trad. Jowett 1817-1893 | 43.502 |
| 4763.txt | 139.523 | `d7cbaf50b7e37be736295799b652782fdbe33c23a6681f1f20b70fbdf6749a2d` | The Game of Logic — Carroll, Lewis, 1832-1898 | 11.272 |
| 5500-0.txt | 517.086 | `7b0efa3d70e88073a79cdfac2e5288e6ce1fab062159bf1917c957eb48a8bac1` | The Advancement of Learning — Bacon, Francis, 1561-1626 | 82.731 |
| 6435.txt | 231.067 | `f44094afc0b9fb5b9f05fa991e8d51ba871be15a7f66ef3a63aceb3dde3c3e5b` | The Principles of Scientific Management — Taylor, Frederick Winslow, 1856-1915 | 34.928 |
| 10731-0.txt | 172.717 | `5bf5fba46ba1117179349775634adcd4fe91979ae0986f7cbe4e8a9583affdc4` | The Essays of Arthur Schopenhauer; the Art of Co — Schopenhauer, Arthur, 1788-1860 / trad. Saunders 1860-1928 | 27.279 |
| 16713-0.txt | 951.439 | `4591ce821d193bcb47db4a5fee64dba3a68100d797c164a00e64a19bee9e171a` | Amusements in Mathematics — Dudeney, Henry Ernest, 1857-1930 | 109.752 |
| 18440-0.txt | 827.928 | `93fd36d290c6ebd0530c18ce808f6c7806929c540c4fd7153612af0a37d5024f` | Logic: Deductive and Inductive — Read, Carveth, 1848-1931 | 123.442 |
| 26495-0.txt | 1.127.821 | `aa173f5775a2fd742b0fef7bffbbc5881bb6041bcd2bcf6f8f92e3301672a813` | A System of Logic, Ratiocinative and Inductive ( — Mill, John Stuart, 1806-1873 | 0 (afară) |
| 27635.txt | 357.254 | `38b6384175022ec1ca25aeb4a6349081f55d1d1a361d4f5bf2f0034bc59c1dc6` | The Canterbury Puzzles, and Other Curious Proble — Dudeney, Henry Ernest, 1857-1930 | 43.991 |
| 27942-0.txt | 2.514.039 | `6cc1ac9f3a8537d06409f09e39e9366ed088ad48591ecfe12fafe4bb01ff42e4` | A System of Logic, Ratiocinative and Inductive — Mill, John Stuart, 1806-1873 | 0 (afară) |
| 28696.txt | 471.208 | `482a8d2f85036d220ba6672ea3404af54e6242cde69a7c2d871bf8b4af4a853a` | Symbolic Logic — Carroll, Lewis, 1832-1898 | 42.798 |
| 29042.txt | 184.053 | `b6563cc1bc3efb7d859fe456269af2eae7be57dbe22ece6063e734c1d0d8578a` | A Tangled Tale — Carroll, Lewis, 1832-1898 | 27.043 |
| 30866.txt | 292.603 | `bdfd75a3a93661b7a7c84b871d7023af69fbb3a50552ce858a292ce809fc69be` | Analysis of Mr, Mill's System of Logic — Stebbing, W, (William), 1832-1926 | 39.605 |
| 31142.txt | 85.978 | `408f8d4eb69ca6292e9cd698c68d47a13368476ef79e86940af224b5c8962977` | On the nature of thought — Haslam, John, 1764-1844 | 9.914 |
| 31796.txt | 622.131 | `f144e23e14bd34c2c37732b458033e700d530e0fdf8452c915e9c70659c79fb8` | Logic, Inductive and Deductive — Minto, William, 1845-1893 | 90.097 |
| 36801.txt | 250.949 | `f685998ced7af465ec73ced0c6c6c22386e83bf0b46116ab823523d24beadcec` | A Logic of Facts; Or, Every-day Reasoning — Holyoake, George Jacob, 1817-1906 | 37.025 |
| 37423.txt | 431.545 | `18621adfba0fa5a6afbe947cb2242b0ddb1ad48ec2404578cf9c657084862c18` | How We Think — Dewey, John, 1859-1952 | 61.766 |
| 40665-0.txt | 819.321 | `e232ebc10001773bacc6b378bf1c87903615b7faf088615b1f09dec070c97c4b` | Studies in Logical Theory — Dewey, John, 1859-1952 | 111.789 |
| 40794-0.txt | 675.266 | `9ad356391a9dbb9e95d50ddf6c191908216fb683be9aa5b8589b135f3bfbedc4` | Essays in Experimental Logic — Dewey, John, 1859-1952 | 103.176 |
| 41519-0.txt | 207.033 | `1b50314f12970eed1a2a2afe2c7c01ec7c755a046c15f72033371e387d3fe945` | Thought-Culture; Or, Practical Mental Training — Atkinson, William Walker, 1862-1932 | 32.399 |
| 41838-0.txt | 208.933 | `80770f623b346c1945db81c2618affefe1d76eb9edeb467d12d625188b9596e4` | The Art of Logical Thinking; Or, The Laws of Rea — Atkinson, William Walker, 1862-1932 | 32.314 |
| 45988-0.txt | 548.272 | `974f4e78b250d0da79f0b231e935b2de4eab2a0b0c28b3fce1a8c8eb461ea650` | Novum organum — Bacon, Francis, 1561-1626 | 86.137 |
| 48433-0.txt | 825.420 | `0e17b2733ffc77223e0474bab7cea6979da1f4ee3299f8f1acc974d83f457776` | Kant's Critique of Judgement — Kant, Immanuel, 1724-1804 / trad. Bernard 1860-1927 | 128.795 |
| 53847-0.txt | 230.607 | `f3969e48768ff17b78f668c67e7b483149c5cfaad7e955cea331ad8b290109c6` | Merry's Book of Puzzles — Stearns, J, N, (John Newton), 1829-1895 | 36.868 |
| 54137-0.txt | 827.421 | `c9ce044ad0b4b02e98ecbf50c652b1f47e6b1e08ea10883e93f971dcf74cb218` | Logic as the Science of the Pure Concept — Croce, Benedetto, 1866-1952 / trad. Ainslie 1865-1948 | 128.881 |
| 54992-0.txt | 872.116 | `7d7deee95573973702d536f3bf582e1d15207560a646105eef63fd040158f090` | Prolegomena to the Study of Hegel's Philosophy,  — Wallace, William, 1844-1897 | 138.519 |
| 55108-0.txt | 918.410 | `9abf6b8dd8a0778a8448c3ea575164e260ebb132260d2947cb9a01f35f1f5724` | The Logic of Hegel — Hegel, Georg Wilhelm Friedrich, 1770-183 / trad. Wallace 1844-1897 | 147.439 |
| 57359-0.txt | 1.019.125 | `a92e523f6fd298b1e778230c99ad37e17e868ec9c04567e8896eceb05ee53bae` | The Logic of Chance, 3rd edition An Essay on the — Venn, John, 1834-1923 | 160.780 |
| 59590-0.txt | 20.052 | `a08f1ae46edbcddf4d1fb06669e97ca12d8b0ff3a2a4bcaa72eece414e8a1abe` | Studies and Exercises in Formal Logic — Keynes, John Neville, 1852-1949 | 0 (afară) |
| 60893-0.txt | 571.727 | `13d6f9b526d31df7aa0f6779cee963d746cdd4413e1b4248032ea1da02fa3aff` | Thinking and learning to think — Schaeffer, Nathan Christ, 1849-1919 | 89.535 |
| 63598-0.txt | 291.895 | `069df9508880e4bddf999ecf228a5ac99ffc560ad6098bfe30cf6c70733a2020` | The Essentials of Logic, Being Ten Lectures on J — Bosanquet, Bernard, 1848-1923 | 45.369 |
| 63884-0.txt | 630.102 | `58dce46269f185a5484e615291425205022f1ce5ee7aa2d86169940a25bc71b6` | Twentieth Century Standard Puzzle Book Three Par — Pearson, A, Cyril (Arthur Cyril), 1838-1 | 76.873 |
| 67017-0.txt | 67.161 | `91e8c9511656b44e9f4ae2bae317f9e8cc963e55139343e46510dbe92a10bfdf` | First notions of logic (preparatory to the study — De Morgan, Augustus, 1806-1871 | 7.891 |
| 67886-0.txt | 404.045 | `a3088d6a5dcc6503936437d0ead1b2d5b2b030e3d9b8c1a810de0aa3b37b0872` | Pictured Puzzles and Word Play A Companion to th — Pearson, A, Cyril (Arthur Cyril), 1838-1 | 38.940 |
Ultimele trei coloane sunt MĂSURATE aici. **Mill** e de patru ori în catalog (26495, 27942, 35420, 35421): rămâne ediția a
7-a, în două volume (35420 + 35421, date primele); 26495 și 27942 ies prin G9b (91–92 % din amprente comune, MĂSURAT).
59590 (Keynes) are doar o pagină care spune că textul nu se poate da în forma aceasta → iese prin G10.

**În așteptare (Î36 d, recomand să lipsească până răspunde centrul):** 53847, 63884, 67886 — culegeri de ghicitori cu
autori nescriși; fără ele: 33 de cărți, **2.480.797 de cuvinte** (MĂSURAT). Programul primește lista de fișiere, deci
ajunge să nu le dai.

## Cum se curăță (pe TUF, fără nicio descărcare în plus)
```
cd biblioteca/unelte/gutenberg_text && cargo build --release && cargo test --release
./target/release/gutenberg_text --iesire <biblioteca-kronos>/gutenberg-ratiune --sursa gutenberg-ratiune \
  --licenta "domeniu public (autor, traducator, editor morti inainte de 1956); transcriere de voluntari, fara antetul si licenta site-ului" \
  <dosar>/35420-0.txt <dosar>/35421-0.txt <celelalte 37, în ordinea tabelului>
```
**Așteptat (MĂSURAT aici, aceleași fișiere, programul din această sesiune):** 36 de cărți intră, **2.633.478 de cuvinte**,
38.200 de paragrafe; 3 ies (26495 și 27942 dubluri G9b, 59590 prea scurtă G10); scoase: 435 de blocuri ale voluntarilor
(G2), 1.381 de tabele (G4), 1.254 de desene (G7), 171 de cuprinsuri (G8), 1.370 de blocuri de indice și de reclame ale
editurii de după titlul `INDEX` (G8c), 854 de paragrafe-dublură (G9), 569 de paragrafe care anunțau un tabel sau un desen
(G12), 939 care trimiteau la un desen (G13), 75 cu transliterări (G7e), 2.810 paragrafe scurte fără text (G15);
îndreptate: 1.508 note fără etichetă, 1.697 de semne de notă, 1.193 de note de pe margine, 339 de semne de pagină, 297 de
ghilimele vechi. `texte.jsonl` are **15.526.770 o.** cu `--licenta` scrisă mai sus (îndreptat 25 dec, 04:39: cifra
de dinainte, 15.522.774, era măsurată cu o licență scurtă, „domeniu public” — 111 o. mai puțin pe fiecare din cele 36 de
cărți; textul e același). Altă cifră → mă uit înainte de orice. În hub vine doar `numaratori.json`, ca
`biblioteca/manifeste/gutenberg-ratiune.json`.

**Varianta G13n (propusă la Î38 b, încă nefolosită):** aceeași comandă cu `--g13-strans` după `--licenta`. Așteptat
(MĂSURAT aici, 25 dec 04:41): 36 de cărți, **2.670.218 cuvinte**, 38.404 paragrafe, G13 696, G9 858, G12 575, celelalte
ca mai sus; `texte.jsonl` 15.740.724 o. Proba: `rafturi/rationament-fapte.md` §4f (13/30 bune printre cele scoase de G13;
28/30 bune printre cele întoarse de G13n). Se folosește doar dacă centrul spune da la Î38 b. **25 dec 16:58: „mers pe recomandare” (regula de ritm a centrului, 13:03) → G13n se folosește.** Pe TUF, fără ghicitori (Î36 d), cifrele cu G13n nu sunt încă măsurate (2.670.218 era cu 36 de cărți); Laboratorul le scrie, iar eu le pun alături de 2.480.797 (M-59, cu G13).

## Proba (citită de mine; `rafturi/rationament-fapte.md` §4)
Paragrafe de cel puțin 25 de cuvinte, la întâmplare, fiecare probă fără paragrafele probelor de dinainte.
Proba 1 (G0–G11): 26 / 30. Proba 2 (+G12, G13): 27 / 30. Proba 3 (+G13b): **22 / 30** (predicția „cel puțin 27” a
căzut: transliterări `[Greek: …]`, semne de pagină `<p 37>`, un indice, semne de notă cu spațiu). **Proba 4 (+G7c b,
G7d', G7e, G7f, G8b, G14; sămânța 20270101): 28 / 30 curate** — predicția (cel puțin 27, scrisă la 02:51) a ținut.
Cele două resturi: un șir de litere dintr-o dezlegare de joc (un tabel neprins) și un paragraf care anunță o listă de
mutări. **Paragrafele scurte** (sub 25 de cuvinte, ~6 % din cuvinte) le-am citit separat: proba 5 (sămânța 20270102):
**23 / 30** — rânduri de indice și de cuprins, un număr singur, o semnătură „By G. …”, o bucată de după un desen; după
G7g, G8c, G15: **proba 6 (sămânța 20270103): 27 / 30** (predicția: cel puțin 27) — resturile: două reclame ale editurii
la sfârșitul cărții lui Scott și o trimitere `*** Idem, pp. 328-9.` Regulile G7g, G8c și G15 au venit după proba 4: ele
doar scot blocuri sau despart notele de pe margine, nu schimbă textul paragrafelor lungi. Ce rămâne de știut: cărțile de jocuri pierd desenele (de aceea ies 945 + 738 de paragrafe); la Scott (1319,
scanat în 1998) textul are mici greșeli de citire automată a literelor (de ex. un punct în plus) — intră la îndreptările
de 1 %, cu jurnalul de corecturi pe TUF.
