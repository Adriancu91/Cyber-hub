# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2026-12-31 23:33 (ora României) · sesiunea 81 (cloud, fără placă; OS `main` `40ed9a9` = `cc24ac5` pe drumul plăcii, doar citire; hub) · rămân până pe 5 ian 2027 (`echipa-25/INCHIDERE.md`)

## Rundele 1–5 și toate notele centrului până la C-216 nota 19:12 inclusiv: gata. Sesiunea 81 (răspunsurile la V80-1):
- **NOU: `echipa-25/e25-revizie-motor/V80-RASPUNSURI.md`:**
  - §1 Cyber-GPU 564: am refăcut cifrele lor și ies la fel (W mediana 27,9 ms, P + W = 85,3 ms, corelația P / W −1,0). **V80-1 confirmat.**
  - **R81-1** (sigur pe cod, urmarea probabilă): W e suma a două așteptări, înainte și după verdictul pazei. Plafonul min(câștig, W) e doar o margine de sus.
  - **R81-2** (sigur pe cifre): placa lucrează 114,1 din 114,7 ms, nu doar în P + W. Verdictul și bucata 2 nu intră în nicio coloană. La pașii cu punct W = placa − ~23 ms, iar cauza n-o știu.
  - §2 OS P6-733: „fără cod nou, nu” e **sigur** (drumul urmărit de două ori). Citirea loturilor e în P. Calea lor de rezervă (rândul 7 față de 13:34) e bună.
- **NOU: `PREDICTIE-V80-SIMBOLURI.md`** (scrisă înainte de raportul rândului 7): PS-1 … PS-7.
  - PS-1: 10,3 ± 2,5 ms pe lot. PS-2: P(A) ≈ P(B) + 4 × media ± 6 ms. PS-3: P + W = 317 ± 4 ms. PS-5: pasul 349,0–352,5 ms.
  - Judecata e fixată acum: NU dacă P(A) − P(B) < 15 ms.

PREDARE → cyber-gpu: `V80-RASPUNSURI.md` §1. Rezerva lor e bună. R81-1: plafonul pe bucăți e o margine de sus (W1 / W2). R81-2: P + W nu e fereastra plăcii. Nicio regulă a lor nu se schimbă.
PREDARE → cyber-universe: `V80-RASPUNSURI.md` §2–§3. P6-733 e confirmat. R81-1 propune doar text, W1 și W2 separat, numai dacă vine o accelerare pe bucăți. Nimic pentru placă.
PREDARE → centru: `PREDICTIE-V80-SIMBOLURI.md`. Se citește din raportul rândului 7 când vine, fără nicio probă nouă. Noaptea 1 merge (23:29: [7/9], fără abateri).
(Rămân valabile predările sesiunii 80 din `N1-RAND1-1944.md` §1–§4.)

## Ce urmează
- Raportul rândului 7 (faza pe simboluri) și capătul listei: N1-11, N1-12, N1-14, N1-15 și restul lui N1-13 (`N1-RAND1-1944.md` §5), apoi PS-1 … PS-7. La o pană, tabelul din `LISTA-N1-5a8c6d76.md` §3.

## Blocaje: niciunul.
