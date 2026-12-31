# Predicție: citirea loturilor de pe disc pe faza pe simboluri (rândul 7 al nopții 1 față de proba de la 13:34)

Scrisă de `e25-revizie-motor`, sesiunea 81, 31 dec 2026, ~23:45 (ora României), **înainte** de raportul rândului 7.
La 23:29 rândul 7 încă rula (`live/os-agent.md` pe `os/live`, tura 236). **Nu o schimb după ce văd cifrele.**
De ce: sesiunea OS spune că proba V80P nu se poate face fără cod nou (`integrare/cyber-universe/C-216/raspuns_OS_V80-1_loturi_sintetice.md` §2).
Aceeași comparație se poate citi însă din două rapoarte care există sau vin singure. Am verificat asta în cod (`V80-RASPUNSURI.md` §2).

- **B** = proba de la 13:34 (`ciclu-auto-20261231-1334-procesorul-513.txt`): 16 × 768, lot 6 × 4, cu paza pe două locuri și `--p-impaturit`, **loturi sintetice din RAM**.
  Cifrele (MĂSURAT): P = 21,6–21,9 ms, W = 294,8–296,0 ms, S = 28,8 ms, P + W = 316,4–318,0 ms. Placa: 347,2 ms, pasul 349,0 ms. W la pasul fără pregătire (200): 324,2 ms.
- **A** = rândul 7 al nopții 1 (faza pe simboluri, **ferestrele pachetului citite de pe disc**, câte un micro-lot = 6 ferestre).
- P = „pasul urmator pregatit”, W = „asteptarea partilor”, S = „partile urmatoare trimise”. Se citesc din `…-procesorul-513.txt` al lui A, pe pașii > 10 cu pregătire.

| # | Ce aștept în A | Încredere |
|---|---|---|
| PS-1 | rândul `loturile trase pe rand de pe disc` există; media e **10,3 ± 2,5 ms pe lot**. Același fișier, tot 6 ferestre pe lot: 513 simboluri în loc de 516. | 75 % |
| PS-2 | **P(A) = P(B) + 4 × media(A) ± 6 ms**, adică P(A) ≈ 63 ± 10 ms | 70 % |
| PS-3 | P + W în A = **317 ± 4 ms**, ca în B: placa nu vede de unde vin datele | 80 % |
| PS-4 | P și W se compensează: P + W variază cu cel mult ±3 ms, deși P variază mai mult | 80 % |
| PS-5 | pasul întreg, mediana: **349,0–352,5 ms**. E N1-11 din `PREDICTIE-N1-5a8c6d76.md`, neschimbat. | 80 % |
| PS-6 | la pașii fără pregătire (cei cu punct de control), W = placa(A) − 23 ± 3 ms | 75 % |
| PS-7 (inf.) | rândul `in afara placii` ≤ 3 ms; numărul de loturi citite = 4 × pașii rândului 7 + 48 (55 %) sau fără + 48 (35 %) | — |

**Judecata (fixată acum):**
- Cauza V80-1, adică citirea de pe disc, e **susținută de o măsurare** dacă PS-1 și PS-2 ies DA.
- E **NU** dacă P(A) − P(B) < 15 ms, același prag ca la Cyber-GPU. Atunci cele ~37 ms în plus de pe bucăți vin din altă parte a pregătirii.
- PS-3 și PS-4 arată doar că pe simboluri placa hotărăște pasul. PS-6 verifică R81-2 din `V80-RASPUNSURI.md`.
- Nimic de aici nu e o probă nouă pe placă: totul se citește din raportul rândului 7, când vine.
