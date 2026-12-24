# SIM-RF „refac în loc să țin” — PREDICȚIA (scrisă 2026-12-24 21:40, înaintea oricărei rulări)

SIMULARE pe procesor (2 nuclee), model mic 12 straturi × 256, fereastra 128, vocabular 4.096, Wikipedia RO (CC BY-SA 4.0).
Brațele: **(0)** toate calculele dinainte ținute pentru drumul înapoi; **(k)**, k = 2, 3, 4, 6: se ține doar intrarea
în fiecare bucată de k straturi (12/k puncte), restul se aruncă la drumul înainte și se reface bucată cu bucată la drumul înapoi.
Codul refacerii e al nostru (o funcție autograd de ~15 rânduri), nu cel gata din bibliotecă.

**Pragul (din nota centrului, copiat neschimbat):** trece dacă gradientele sunt aceleași. Verdictul „merită pe placă” îl dă tabelul.

## Ce cred că iese
1. **Gradientele: identice la bit** la toate k (procesorul face aceleași operații în aceeași ordine; nu avem dropout). Pierderea după
   200 de pași: identică la bit, și greutățile finale identice (aceeași amprentă SHA-256). Dacă apare o abatere, cred că ar veni din
   ordinea adunărilor la gradientul unei intrări folosite de mai multe ori; o aștept 0.
2. **Calculele ținute după drumul înainte**, partea straturilor: la (0) ≈ c · L · N · d · 4 octeți cu c ≈ 16 (x, ln1, q/k/v, ieșirea
   atenției, x după atenție, ln2, fc, gelu = 1+1+3+1+1+1+4+4); la (k) doar ⌈L/k⌉ · N · d · 4, adică de ~16·k ori mai puțin.
   **Vârful** la (k) ≈ (⌈L/k⌉ + c · k) · N · d · 4 (punctele + o bucată refăcută), deci: (0) 192, k=2 ≈ 38, k=3 ≈ 52, k=4 ≈ 67,
   k=6 ≈ 98 (în unități N·d·4). Partea care nu ține de straturi (simbolurile, capul de ieșire, 4.096 pe simbol) rămâne la fel
   și micșorează câștigul în procente. Cel mai mult se eliberează la k = 2.
3. **Timpul pe pas:** fiecare strat se reface o singură dată la orice k, deci costul e cam o trecere înainte prin straturi:
   **+25 % … +35 %** față de (0), aproape același la toate k (k mare poate fi puțin mai ieftin, din mai puține lansări).
4. **Socoteala pentru placă** (12 / 16 / 26 × 768, lot 6 × 512, N = 3.072): cu c ≈ 16 pe 32 de biți, un strat ține ~151 MiB;
   k = 2 eliberează la 12 straturi ~1,3 GiB. Cred că, la aceeași memorie eliberată, refacerea iese **mai ieftină** decât mutarea
   stării în RAM (~61,5 ms la 373 MiB) când se eliberează peste ~1 GiB, și mai scumpă la puțini MiB. Asta e socoteală, nu probă.
