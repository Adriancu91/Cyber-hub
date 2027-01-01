# S271 (notele N1 și N2), citit înaintea oricărei note (agentul `examene`, 2 ian 2027, 00:35–01:10)

Citit doar: `cyberspace` la `6a0b4c9` (2 ian 00:16; `plan/coada.md` S271, pus de supraveghetor la 23:15) și cele două
pre-înregistrări în vigoare. Nicio notă N1 / N2 nu există încă; `praguri.json` nu e împins încă. Nu scriu praguri, nu schimb nimic.

## 1. Ce ține (S271 față de pre-înregistrări)
| ce cere pre-înregistrarea | ce scrie S271 | ține? |
|---|---|---|
| CM-1 pe reuniunea scoaterilor; pragurile refăcute pe reuniune **înaintea** notei (linia nouă §3.1) | pasul 2: notarea martorului pe reuniune, `praguri.json` împins înaintea pasului 3 | da |
| reuniunea = `scurgeri_cm_martor.json` + `scurgeri_cm_linia_noua.json` **de dinainte** (`145f160d…ab99`, 7 itemi) (§16.4) | pasul 0 și 2: același fișier, căutat după sumă; nu cel de după (`e86b3928…07a4`) | da |
| crește ≤ martor × 0,97; nu crește ≥ martor × 1,00; paza CM-X ≤ martor × 1,13 (§3.1, §12.1) | aceleași formule, 6 zecimale, la jumătate în sus | da |
| N2: aceeași reuniune ca N1; r = CM-D(N2) / CM-D(N1) (noaptea 2 §3.1) | pasul 3: aceeași `--excluse` pentru N1 și N2 | da |
| paza română: Wikipedia + cărți curate, bucățile `21b6681e…` / `9922ef8e…`, prag 1,124434 (§16.1; noaptea 2 §3.2) | pasul 4: aceleași bucăți și sume, `inceput_de_text(…, 100_000)` ca la S265 | da |
| setul deoparte și semnul „pe de rost” (§3.4; „tocește” la noaptea 2 §3.3) | pasul 5, informativ; dacă dosarele nu se găsesc, „nefăcut” | da — nu schimbă niciun verdict |
| ≥ 150 + 150 de itemi după scoateri (§3.1) | raportul scrie itemii pe fiecare parte | da |

**De știut (nu schimbă nimic):** (1) N2 a avut același `index.json` și aceleași bucăți ca N1 (noaptea 2 §2.2), doar alte treceri —
deci scurgerile CM-1 ale lui N2 sunt aceleași cu ale lui N1, iar reuniunea unică e corectă pentru amândouă. (2) Informativele §3.2 /
§3.5 ale liniei noi (R4 zero, europarl, EC-1, `examen_bpb`) nu sunt în S271; ele nu intră în verdict, dar raportul verdictului ar
trebui să spună că lipsesc.

## 2. Cele trei întrebări de ieri (`VERIFICARE-NOAPTEA-2.md` §2) — încă deschise
S271 nu le atinge (verdictul îl socotește supraveghetorul după cifre). Trebuie lămurite **înaintea** notelor, ca să nu pară alese după ele:
1. alegerea modelului pentru chat (noaptea 2 §4, ultimul rând): la literă „verdictul mai bun” compară verdicte pe scări diferite;
2. paza CM-X a lui N2 = 1,13 × CM-X(N1) (pe lanț); propunerea mea: alături, doar informativ, față de pragul absolut al liniei noi;
3. „tocește” (> 0,005): pe cifre nerotunjite sau rotunjite.

## 3. Programul pentru după note (`examene/s271/`)
`verifica_note.py` reface din cifrele raportului (doar numere): pragurile pe reuniune (și le compară cu `praguri.json` și cu ora lui),
clasele CM-1, pazele, verdictul N1 (față de martor) și N2 (față de N1), semnul „tocește”, alegerea pentru chat în ambele citiri, plus
ce e „la limită” (≤ 0,000001 de un prag). 12 teste pe cifre inventate; Python standard. Sumele: `examene/s271/SHA256SUMS`
(`verifica_note.py` `eb2cc0bf…1097`). Când vine raportul S271, îl rulez și scriu rezultatul aici, lângă verdictul lui Kronos.
