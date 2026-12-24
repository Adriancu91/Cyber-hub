# Predicția rundei a cincea, trecerea 8 (24 dec 2026, 16:35, înainte de probele pe procesor)

OS `main` s-a mișcat: `fa2e17d0` (P6-604 M-1 / M-2 cu rânduri `pe parcurs`; **P6-605 brațul B L2 + L5**; P6-606 banda pe ecran) și
`8b2923cc` (documente). Am citit diff-ul înaintea probelor; QEMU nu e aici, deci probele sunt doar pe procesor, pe logica izolată
(și, unde se poate, cu bibliotecile Cyber-GPU de la `253b531`, aceleași ca nucleul).

Ce cred că iese:
1. Citirea formei din rețetă (`recipe_arch_513` cu `KronosArgs::from_command` adevărat): 12 → 12, `--straturi 16` → 16; refuzate 20 de
   straturi, alte capete, alt E, alt context, o opțiune necunoscută, lipsa lui `--reteta`. Fără nicio greșeală. 85 %.
2. Rândul „lot 3 x … (--lot-513 3): arena … incap” (P6-208) e socotit pe 12 straturi și la o rulare de 16: arena din rând e mai mică
   decât arena modelului de 16 cu cel puțin 15 %. 75 % (dacă bibliotecile se compilează pe procesor; altfel rămâne „sigur din cod”, fără cifră).
3. Banda P6-606: când cursorul consolei e pe ultimul rând, rândul de jurnal scris chiar după bandă o mută în sus cu 22 px, iar după
   3 rânduri pe ecran titlul mare („PLACA VIDEO LUCREAZĂ”) nu se mai vede deloc. 80 %.
4. Mutarea citirii formei (L2) înaintea verificării `--lot-513` se aplică pe `fa2e17d0` și nucleul se compilează, 0 erori. 70 %
   (depinde de unelte: nightly + `x86_64-unknown-none`).
