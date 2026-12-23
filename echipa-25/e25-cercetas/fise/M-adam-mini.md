# M · Adam-mini: un singur „v” pe bloc în loc de unul pe fiecare greutate
**Ce e:** AdamW ține pentru fiecare greutate două numere în plus (m și v). Adam-mini păstrează m, dar înlocuiește v cu **un
singur număr pe bloc** (un cap al atenției, un neuron de ieșire, un rând al înglobării): media pătratelor gradientului pe bloc.
Eliberează ~4 octeți pe greutate (cât „V în RAM” din M-1), dar fără niciun drum placă ↔ RAM.

**Sursa (deschisă):** Zhang, Chen, Li, Ding, Wu, Kingma, Ye, Luo, Sun — „Adam-mini: Use Fewer Learning Rates To Gain More”
(arXiv 2024, v7 2025; https://arxiv.org/html/2406.16793 și https://arxiv.org/abs/2406.16793v7). Licența: neafișată → doar ideea.
**Raportat:** starea optimizatorului **−50 %** (ex. Llama 2-7B: 53,92 → 26,96 GB); viteză +49,6 % la Llama 2-7B pe 2 plăci A800
(din loturi mai mari, nu din calcul mai puțin). Antrenare de la zero: GPT-2 125 M–1,5 B „la fel ca AdamW”; Llama 39 M–1 B
(număr de simboluri ca la Chinchilla) cu pierderea finală **puțin mai mică** decât AdamW; aceiași hiperparametri ca AdamW.
**Împărțirea contează:** Q și K pe cap; V, proiecția atenției și MLP pe neuron de ieșire; înglobarea și ieșirea pe simbol. Cu
împărțirea implicită (toată matricea un bloc) au văzut instabilitate la 1 B.

**Ce cere de la motor:** programul optimizatorului nou: o sumă a lui g² pe bloc (rând sau cap) + un vector mic de v-uri; m și
restul pasului neschimbate. Rotunjirea și ordinea sumei fixe (biți ficși). Mărirea G-1: blocurile noi pornesc cu v = 0, ca azi.
**Costul (DEDUS):** calcul în plus neglijabil (o sumă pe rând, deja făcută în alte programe); memoria eliberată: 4 B pe greutate
→ la 26 × 768, ~750 MiB. M-1 dă la „V în RAM” ~82 % viteză (DEDUS Cyber-GPU); aici ne așteptăm la ~100 %.
**Riscuri:** **schimbă rețeta** (alți biți, alt drum al învățării) → hotărăsc Kronos și centrul (rețetele noi: Fable, `PROGRAM.md`
§5). Muon a fost încercat și n-a câștigat (S31, S99, S100) — semn că la noi optimizatorul e sensibil. Lucrarea n-are modele sub
20–39 M și nici româna.

**Proba mică pe procesor (propusă, scrisă înainte):** oracolul f32 din `gpu-compute` (procesor), un model mic (4 × 256,
vocabular 16 384), text românesc scris de oameni (pachetul de azi), 2 000 de pași, 3 semințe: AdamW față de Adam-mini (împărțirea
de mai sus), aceeași rată. **Prag:** pierderea pe textul ținut deoparte la Adam-mini ≤ AdamW + max(0,005; 2 × zgomotul dintre
semințe). Dacă trece: aceeași probă la 12 × 768 pe placă, 200 de pași, ±0,01, apoi doar la propunerea lui Kronos.
**Verdict: ÎNCERCĂM — după P comun (fișa `M-recalcul-selectiv`).** Ia locul lui „V în RAM” fără costul de viteză și se adună cu
refacerea: (a) + (c) → 31 de straturi (233 M), (b) + (c) → 48 (353 M) în modelul `probe/memoria.py`. E a doua, fiindcă schimbă
rețeta și cere probă de notă; prima nu.
