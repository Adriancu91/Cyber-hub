# SIM-T2 · Câte nopți pe aceleași date — PREDICȚIA (scrisă 2026-12-25 00:45, înaintea oricărei cifre)

**SIMULARE pe procesor**, model 4 × 256, același montaj ca SIM-L / SIM-T (o noapte = 1.500 de pași × 16 ferestre = 24.000 de
ferestre; în total 60.811 ferestre de antrenare; Wikipedia RO, CC BY-SA 4.0). Cerută de nota centrului din 24 dec, 20:40, p. (2):
„curba nopților 3, 4, 5 pe ferestre repetate față de ferestre noi cât mai sunt; unde se oprește câștigul?”
Codul: `cod/simT2.py` (copie a lui `simT.py`, cu brațele noi), `cod/lantT2.sh`; tabelul îl va reface `cod/analizaT2.py`.

## Cele două drumuri (toate nopțile „ca azi”: din modelul răcit al nopții de dinainte, doar greutățile, încălzire nouă)
- **Drumul repetat (A):** n1 → A → A3 → **A4 → A5**: aceleași 24.000 de ferestre în fiecare noapte, în aceeași ordine (ca azi pe placă, F1).
- **Drumul nou (A′):** n1 → A′ → Ap3 → **Ap4 → Ap5**. Noi: n1 = ferestrele 0–24.000, A′ = 24.000–48.000, Ap3 = cele 12.811 rămase
  + 11.189 văzute o dată (exact ca în SIM-T). După noaptea 3 **nu mai sunt ferestre nevăzute**, așa că nopțile 4 și 5 iau
  ferestrele văzute de cele mai puține ori, la întâmplare (sămânța [s, 12] / [s, 13]). Socotit dinainte de program:
  Ap4 = 24.000 văzute o dată; Ap5 = 24.000 văzute o dată. După 5 nopți, drumul nou a văzut 1.622 de ferestre o dată și
  59.189 de două ori; drumul repetat, 24.000 de ferestre de 5 ori și 36.811 niciodată. Același număr de pași la amândouă.
- Cum citesc „ferestre noi cât mai sunt” (alegerea mea, scrisă dinainte): după ce se termină cele nevăzute, „cele mai puțin văzute”.

## Măsura și citirea (fixate acum)
- Biți pe octet pe proba nevăzută, la capătul fiecărei nopți; 2 semințe (1, 2).
- **Zgomotul la noaptea k:** z_k = |Ak-s1 − Ak-s2| (linia de bază, drumul „ca azi”), ca la SIM-T; o diferență sub 2 × z_k = „nedovedit”.
- **Câștigul nopții k** pe un drum = nota(k) − nota(k − 1). **„Câștigul se oprește”** la prima noapte în care câștigul mediu nu e mai
  bun decât −2 × z_k (e mai mic în mărime sau e pozitiv). Dacă e pozitiv peste 2 × z_k: „noaptea strică”.
- **Costul repetării la noaptea k:** Ap_k − A_k (după 2 nopți −0,007, după 3 −0,014, din SIM-T), cu verdictul față de 2 × z_k.
- **Paza:** n1, A, A′, A3, Ap3 refăcute trebuie să dea notele din `rezultate/simT/` la cel mult 0,002 (aștept: la bit); altfel mă opresc.
  Pierderea scade lin după saltul reîncălzirii; o singură mărime de model, deci regula „cel mare îl ajunge pe cel mic” nu se aplică.

## Ce cred că iese
- Drumul repetat: noaptea 4 aduce −0,03 … −0,05, noaptea 5 −0,01 … −0,03. Probabilitatea ca A5 să se oprească (câștig sub 2z): ~35 %;
  ca A5 să strice (nota urcă peste 2z): ~10 %.
- Drumul nou: noaptea 4 aduce −0,05 … −0,07, noaptea 5 −0,03 … −0,05; nu se oprește până la noaptea 5 (~85 %).
- Costul repetării crește mai departe: Ap4 − A4 ≈ −0,02 … −0,035; Ap5 − A5 ≈ −0,03 … −0,05; amândouă dovedite (~85 %).
- Saltul de la reîncălzire crește de la noapte la noapte pe drumul repetat (+0,06 în noaptea 2, +0,08 în noaptea 3 → ~+0,09 … +0,11).
- Zgomotul drumului repetat crește (0,0011 → 0,0047 → ~0,005 … 0,010).
