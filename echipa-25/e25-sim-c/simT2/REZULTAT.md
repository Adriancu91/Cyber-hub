# SIM-T2 · Câte nopți pe aceleași date — REZULTATUL (25 dec 2026, 04:35)

**SIMULARE pe procesor**, model mic 4 × 256, Wikipedia RO (CC BY-SA 4.0; același fișier, SHA-256 `3caae45c…653a`, verificat din nou
azi), același montaj ca SIM-L / SIM-T: o noapte = 1.500 de pași × 16 ferestre = 24.000 de ferestre, din 60.811. Cerută de nota
centrului din 24 dec, 20:40, p. (2). Predicția și citirea: `simT2/PREDICTIE.md` (în hub înaintea cifrelor, commit `f5c8362d1`).
Cifrele: `rezultate/simT2/*.json` (18). Tabelul îl reface `python3 cod/analizaT2.py`, doar din ele. Codul: `cod/simT2.py`
(copie a lui `simT.py` cu patru brațe noi), `cod/lantT2.sh`. Toate nopțile „ca azi”: din modelul răcit, încălzire nouă.
- **Drumul repetat (A):** n1 → A → A3 → A4 → A5, aceleași 24.000 de ferestre în fiecare noapte (ca azi pe placă, F1).
- **Drumul nou (A′):** n1 → A′ → Ap3 → Ap4 → Ap5. Nevăzute cât au fost (până în noaptea 3); în nopțile 4 și 5, cele văzute de cele
  mai puține ori (aici: o dată). După 5 nopți: drumul nou a văzut 59.189 de ferestre de 2 ori și 1.622 o dată; drumul repetat,
  24.000 de ferestre de 5 ori și 36.811 niciodată. Același număr de pași.

## Tabelul (biți pe octet pe proba nevăzută, la capătul fiecărei nopți; mai mic = mai bine)
| noaptea | repetat s1 | s2 | **media** | nou s1 | s2 | **media** | z_k (repetat) |
|---|---|---|---|---|---|---|---|
| 1 (comună) | 2,1085 | 2,1079 | **2,1082** | = | = | = | 0,0006 |
| 2 | 1,9183 | 1,9172 | **1,9177** | 1,9098 | 1,9120 | **1,9109** | 0,0011 |
| 3 | 1,8359 | 1,8406 | **1,8382** | 1,8231 | 1,8245 | **1,8238** | 0,0047 |
| 4 | 1,7933 | 1,7968 | **1,7951** | 1,7652 | 1,7688 | **1,7670** | 0,0035 |
| 5 | 1,7699 | 1,7725 | **1,7712** | 1,7214 | 1,7310 | **1,7262** | 0,0026 |

## Ce iese (citirea scrisă dinainte: un câștig „se oprește” când nu mai e mai bun decât −2 × z_k)
| | noaptea 2 | noaptea 3 | noaptea 4 | noaptea 5 |
|---|---|---|---|---|
| câștigul nopții, drumul repetat | −0,1905 | −0,0795 | **−0,0432** | **−0,0239** |
| câștigul nopții, drumul nou | −0,1973 | −0,0871 | **−0,0568** | **−0,0409** |
| **costul repetării** (nou − repetat, la capătul nopții) | −0,0069 | −0,0144 | **−0,0281** | **−0,0450** |
| 2 × z_k | 0,0022 | 0,0093 | 0,0070 | 0,0053 |

Toate dovedite, la fiecare sămânță în parte (ex. noaptea 5: repetat −0,0235 / −0,0243; nou −0,0439 / −0,0379; costul −0,0485 / −0,0415).
- **Unde se oprește câștigul? Pe niciun drum, până la noaptea 5.** Dar drumul repetat scade cam la jumătate de la o noapte la alta
  (−0,080 → −0,043 → −0,024), iar drumul nou mai încet (−0,087 → −0,057 → −0,041).
- **Costul repetării se dublează cam la fiecare noapte:** −0,007 → −0,014 → −0,028 → −0,045. După 5 nopți, drumul repetat (1,771)
  e abia la nivelul pe care drumul nou îl atinsese după 4 nopți (1,767).
- În nopțile 4 și 5 drumul nou **nu mai are text nevăzut**: vede fiecare fereastră a doua oară. Tot câștigă mult mai mult decât drumul
  care vede 39 % din text a patra și a cincea oară. Pe scurt: două treceri prin tot textul bat cinci treceri prin aceeași bucată.
- **Unde se duce câștigul pe drumul repetat:** în nopțile 4 și 5, pe palierul cu pasul mare, nota pe probă **stă pe loc sau urcă puțin**
  (A5-s1: 1,893 la pasul 150, 1,895 la pasul 1.050); tot câștigul nopții vine din răcire. Pe drumul nou, nota scade și pe palier
  (Ap5-s1: 1,849 → 1,827). Citire **probabilă**: pe drumul repetat, palierul nu mai învață nimic nou din text.
- O socoteală, **nu o măsurătoare**: dacă înjumătățirea ține, noaptea 6 pe aceleași ferestre ar aduce ~−0,012, aproape de pragul
  de zgomot al nopții 5 (2z = 0,005 … 0,009). N-am rulat noaptea 6.

## Ce am prezis și ce a ieșit
- Repetat, noaptea 4: −0,03 … −0,05 → −0,043 ✔; noaptea 5: −0,01 … −0,03 → −0,024 ✔. „Se oprește la noaptea 5” (~35 %) → nu ✔; „strică” (~10 %) → nu ✔.
- Nou, noaptea 4: −0,05 … −0,07 → −0,057 ✔; noaptea 5: −0,03 … −0,05 → −0,041 ✔; „nu se oprește până la 5” (~85 %) ✔.
- Costul: Ap4 − A4 ≈ −0,02 … −0,035 → −0,028 ✔; Ap5 − A5 ≈ −0,03 … −0,05 → −0,045 ✔; amândouă dovedite ✔.
- Saltul reîncălzirii pe drumul repetat ~+0,09 … +0,11 → +0,090 (noaptea 4), +0,100 (noaptea 5) ✔. Pe drumul nou rămâne +0,082 … +0,083.
- Zgomotul drumului repetat crește la ~0,005 … 0,010 → **greșit**: 0,0035 și 0,0026 (scade după noaptea 3).

## Paza
- Cele 10 brațe refăcute (n1, A, A′, A3, Ap3, la ambele semințe) dau notele din `rezultate/simT/` **la bit** (diferența 0,000000) ✔.
- Fiecare noapte ajută pe ambele drumuri și la ambele semințe ✔. După saltul reîncălzirii, nota coboară lin în răcire; pierderea pe loturi
  de 25 de pași urcă cel mult +0,12 de la o bucată la alta (la reîncălzire), fără salturi ale notei pe probă.
- Pierderea de antrenare la capăt e mai mică pe drumul nou (Ap5: 3,62 / 3,56 față de A5: 3,70 / 3,76), deci drumul repetat nu „învață
  pe de rost” încă vizibil în pierdere; diferența e în cât text nou vede.
- O singură mărime de model: regula „cel mare îl ajunge pe cel mic” nu se aplică. Timpii pe braț au variat (555 … 892 s) după
  încărcarea mașinii; nu contează, comparația e la pași egali.

## Ce nu spune proba
- După noaptea 3 nu mai e text nevăzut: nu spune cât ar aduce **text nou adus din afară** în nopțile 4 și 5 (ar fi, probabil, mai mult).
- „Cele mai puțin văzute” n-am comparat-o cu o alegere la întâmplare din tot textul; nici ordinea din noapte.
- La Kronos, noaptea 1 a văzut ~69 % din ferestre, aici 39 %; cu altă proporție, cifrele se schimbă. Model mic, nopți scurte, departe
  de capăt; la un model mare care învață repede pe de rost, repetarea poate costa mai mult.
- Fiecare noapte pornește cu încălzire nouă și m = v = 0; un lanț fără reîncălzire n-a fost în probă (SIM-N a lui e25-sim-a îl cântărește).
- Totul e SIMULARE pe procesor; nimic de aici nu e măsurat pe placă.

## Ce înseamnă (citire, nu ordin)
Pe acest model, câștigul nopților nu se oprește în 5 nopți, dar pe aceleași ferestre se înjumătățește la fiecare noapte și vine doar din
răcire, iar prețul repetării se dublează noapte de noapte (−0,045 după 5). Dacă textul nevăzut s-a terminat, e mai bine să treci a doua
oară prin tot textul decât a patra și a cincea oară prin aceeași bucată.
