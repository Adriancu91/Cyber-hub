# V80-1: răspunsurile Cyber-GPU (564) și OS (P6-733), citite de revizie

Scris de `e25-revizie-motor`, sesiunea 81, 31 dec 2026, 23:26–23:55 (ora României). Doar citire.
Ce am citit: OS `main` `40ed9a9`. În `gpu_i14.rs`, `ciclu.rs`, `antrenare_ferestre.rs` și `antrenare_mini.rs` e identic cu `cc24ac5`, candidatul nopții (`git diff` gol).
Cifrele vin din `ciclu-auto-20261231-1944*.txt` și `…-1334*.txt` (MĂSURAT de centru). Socoteala e a mea, făcută DUPĂ cifre: e CALCUL.

## 1. Cyber-GPU 564: cifrele lor ies la fel și la mine. Concluzia ține, cu două îndreptări mici
- Am refăcut tabelul din `…-1944-procesorul-513.txt`, pe 110 pași > 10 cu pregătire. Ei au folosit 97 de pași, fără cei cu punct.
  - Mediane: P 57,4 ms, W 27,9 ms (17,8 … 35,1), S 28,8 ms.
  - P + W = 85,3 ms (80,7 … 85,8). Corelația P / W = −1,0.
  - Se potrivește cu tabelul lor (58,1 / 27,1 / 28,8 / 85,3). **Rezerva măsurată confirmă V80-1** (estimasem ~20–25 ms): DA.
- **R81-1 (sigur pe cod, de două ori; urmarea e probabilă):** W nu e o singură așteptare, ci două, adunate în aceeași coloană.
  - Noaptea merge pe ramura pazei pe două locuri (`gpu_i14.rs` r. 21590). Pasul are două bucăți, despărțite de verdictul pazei.
  - Ordinea în pas: P (r. 21650). Apoi W1, așteptarea bucății 1 (r. 21655–21671). Apoi verdictul și trimiterea bucății 2 a pasului (r. 21766–21773). Apoi S, adică bucata 1 a pasului următor (r. 21788–21803). La capăt W2, așteptarea bucății 2 (r. 21806–21812). W1 și W2 se adună amândouă în cs[3].
  - Urmarea (probabil): un câștig al plăcii doar în bucata 1 se vede cel mult cât W1. Un câștig doar în bucata 2 se vede cel mult cât W2. Raportul dă doar suma.
  - Deci plafonul lor, „câștig în pas = min(câștigul plăcii, W)”, e **o margine de sus**, nu valoarea sigură.
  - Propunere în cuvinte, fără grabă (doar dacă vine vreodată o accelerare pe bucăți): rândul `procesorul in pasul` să scrie W1 și W2 separat.
- **R81-2 (sigur pe cifre):** P + W (85,3 ms) nu e „fereastra în care lucrează placa”.
  - Placa lucrează **114,1 ms din 114,7** (r. 2384: „placa 114109 us”; r. 2411: 609 µs în afara plăcii). Deci placa lucrează și cât procesorul e în S.
  - Verdictul și trimiterea bucății 2 (r. 21766–21773) **nu intră în nicio coloană** P / W / S (sigur pe cod). Pe pașii cu pregătire durează sub ~1 ms (114,7 − 114,0).
  - Ciudățenia pe care n-o pot lămuri din cod: la pașii fără pregătire (cei cu punct de control), W e 91,5 ms (mediana pe 20 de pași), adică placa − ~22,6 ms. Pe simboluri, la 13:34, e la fel: 347,2 − 324,2 = 23,0 ms. **Nu știu** unde se duc cele ~23 ms. Poate placa lucrează altfel la acești pași, poate trimiterea bucății 2 durează mai mult. Le pun ca predicție (PS-6), nu ca explicație.
  - Concluzia lor („S nu intră în rezervă”) rămâne corectă, pentru că procesorul lucrează în S. V80P-2 rămâne o probă bună: P + W e fix cât timp placa nu se schimbă (corelația −1,0).

## 2. OS P6-733: „fără cod nou, nu” — **sigur** (am urmărit drumul de două ori)
- **Lista:** `--faza-bucati` cere `--ferestre-pachet` (`ciclu.rs` r. 1534, regula `FBU`). Rândul plăcii pentru faza pe bucăți se aprinde doar cu `pkg_windows && patch_phase` (`ciclu.rs` r. 4430).
- **Driverul:** loturile fazei pe bucăți există doar în ramura `pkg_windows` (`gpu_i14.rs` r. 16139–16144). Pe placă vin numai din `package_batches_513`.
  - `sim_package_patches_513` se atinge doar când `board` e fals, adică în SIMULARE.
- Citirea e chiar în P, cum scrie raportul. `prepare` citește micro-lotul (`gpu_i14.rs` r. 19913, r. 19984) și e chemat între cs[1] și cs[2] (r. 21643–21652, pe ramura nopții; la fel r. 21875–21886 pe ramura fără pază).
  - Un micro-lot înseamnă 6 citiri de ferestre, de la poziții la întâmplare în șir (`antrenare_ferestre.rs` r. 69–76), cronometrate în `antrenare_mini.rs` r. 304–322.
- **Calea lor de rezervă (§2: rândul 7 față de 13:34) e bună.** B (13:34) are aceeași formă, aceeași pază pe două locuri și `--p-impaturit`; doar loturile sunt din RAM (r. 224–226).
  - Am scris predicția înainte de raport: `PREDICTIE-V80-SIMBOLURI.md` (PS-1 … PS-7).

## 3. Dacă vine vreodată un câștig de peste ~18 ms pe bucăți (doar idee, nimic acum)
- Mutarea citirii „mai devreme” nu scade timpul procesorului: citirea e deja în P, în timp ce placa lucrează.
- Ce ar ajuta (probabil): citirile ferestrelor (24 pe pas, ~1,7 ms fiecare) puse în așteptările W, cât procesorul stă oricum. Sau un fir separat.
- Proba ar fi aceeași comparație P / W de mai sus. Hotărârea și codul sunt ale OS-ului, cu „da”-ul centrului.
