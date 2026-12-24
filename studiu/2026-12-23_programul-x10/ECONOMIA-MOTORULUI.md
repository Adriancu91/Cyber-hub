# Economia motorului — „bucle și refolosire de calcule” (Adrian, 24 dec 2026, 21:14)

**Vorbele lui Adrian:** „Poți să faci ceva să faci calculele să ocupe mai puțin și să ruleze mai eficient și mai rapid / Acum ca mă gândesc nu cred ca am încercat calcule în bucle și refolosire de calcule pt economie și viteze …. / Adică să optimizam puțin motorul puțin calculele pe placa parametri și ce se mai poate apoi abia după ce scoatem bun din asta să încercăm și ideea adusă din proiect …”

**Ordinea hotărâtă de el:** întâi economia motorului; ideea „bucla” (SIM-B) abia după ce iese ceva bun de aici.

Ține de Programul ×10 (pârghiile V și M). Ce e nou: până acum am grăbit calculele (programe lipite, 8 biți) și am mutat starea în RAM; **nu am căutat ce se calculează sau se ține de două ori.**

## 1. De unde pornim — memoria plăcii la forma nopții (12 × 768, lot 6 × 4)
Socoteala centrului din rândurile raportului `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-2102.txt` (Cyber-GPU o confirmă sau o corectează):

| Ce | MiB |
|---|---|
| liber la pornire | 7.474 |
| arena (greutăți, gradient, m, v, calculele lotului 6, `acc` 373) | −5.064 |
| zona pasului pe 8 biți (din care copiile greutăților 162) | −181 |
| copiile pe 16 biți (28 + 96) | −124 |
| tabelele wq / wqa / cst / pmax | −67 |
| **adunarea de 4: 3 copii ale zonelor lanțului × 372** | **−1.117** |
| rămâne liber | ≈ 907 |

Timpul pe feluri de lansări (853 de lansări pe pas): **nu avem încă tabelul** — îl cer la pct. 5.

## 2. Ce am făcut deja (nu repetăm)
- Viteza: programele lipite (C-168 P3–P5), pasul pe 8 biți; record 46.016 simboluri/s (×1,176).
- Starea optimizatorului în RAM (M-1, 24 dec): merge, aceleași numere; costă ~61,5 ms pe pas la fiecare 373 MiB mutați.
- Adam-mini (SIM-A, pe procesor): trece, starea 56,4 → 28,3 MiB. Pe placă încă nu.
- Calcule sărite: harta greutății, ieșirea ieftină, straturile sărite — **nu trec**.
- Probabil: intrarea și ieșirea folosesc deja aceeași matrice de vocabular (98.032.128 = 12 × 7.087.872 + 12.582.912 + 393.216 + 1.536). De confirmat de Cyber-GPU.

## 3. Candidații (R = refolosire). Fiecare cu predicția scrisă înainte.
| | Ce | Câștig așteptat | Cine | Trece dacă |
|---|---|---|---|---|
| **R-1** | **Cele 4 loturi mici rulate pe aceleași zone** (`--zone-comune`, P6-600; scris de sesiunea OS și de Cyber-GPU) | **MĂSURAT pe placă, 24 dec 21:33–21:51: 1.117 MiB eliberați**; pasul +0,8 %, iar cu „greutățile o dată” −1,3 % | `rezultate/2026-12-24-workstation-v4/REZULTAT.md` | memoria: DA. „Aceleași numere pe 200 de pași”: **încă nedovedit** (rata după ceas); pașii 1–2 identici. Rămâne: proba cu rată fixă, apoi intrarea în rândul nopții |
| **R-2** | **v fără loc** (Adam-mini pe placă) | −373 MiB la 12 × 768, −752 la 26 × 768, fără cei 61,5 ms | e25-sim-d (SIM-A2, SIM-A3, deja date) → Cyber-GPU | regula din SIM-A, apoi A/B la Kronos (schimbă numerele) |
| **R-3** | **Zone refolosite între straturi**: ce zone din arenă sunt vii în același timp; cele care nu se întâlnesc stau în același loc | de măsurat | Cyber-GPU (tabelul zonelor: nume, MiB, de la ce lansare până la ce lansare e vie) + e25-revizie-motor (citire independentă) | aceleași numere; MiB eliberați raportați |
| **R-4** | **Refac în loc să țin**: calculele dinainte, ținute pentru drumul înapoi, doar din k în k straturi | memorie contra timp (cam o trecere înainte în plus) | socoteala pe hârtie din tabelul R-3 (Cyber-GPU) + măsurătoare mică pe procesor (e25-sim-c, SIM-RF) | probă doar dacă e mai ieftin decât mutarea în RAM la aceeași memorie eliberată |
| **R-5** | **La răspuns, calculele simbolurilor deja scrise se țin, nu se refac** | presupunere: mare la răspunsuri lungi; de măsurat | Kronos și Cyber-GPU / OS spun dacă azi se reface tot contextul la fiecare simbol; cât aduce, pe model mic: e25-sim-a (SIM-K) | aceleași simboluri; ≥ ×3 la un răspuns de 200 de simboluri |
| **R-6** | **Lansările în buclă**: pasul într-un singur program în loc de 853 de lansări | pârghia V, proba V4 (există) | Cyber-GPU + OS | rămâne în coada plăcii, cu regula ei |
| **R-7** | **Starea pe 16 biți** (m și `acc`) | −187 MiB fiecare la 12 × 768 | e25-sim-b, SIMULARE întâi (schimbă numerele) | diferența de pierdere față de 32 de biți sub zgomotul dintre semințe, pe 3 semințe |

**Adăugate la 22:07 din „vânătoarea de risipă” (`echipa-25/e25-revizie-motor/gata/economie-motor/RISIPA.md`; doar citire de cod, „probabil” până la probă):**

| | Ce | Câștig așteptat | Cine | Trece dacă |
|---|---|---|---|---|
| **R-3a** | `dlogits` pe 32 de biți are loc rezervat în arenă, dar pe drumul nopții nu-l scrie și nu-l citește nimeni | −192 MiB | Cyber-GPU confirmă, sesiunea OS scoate | aceleași pierderi la bit pe 200 de pași |
| **R-3b** | Ciornele drumului înapoi puse în calculele stratului de deasupra, care atunci nu mai sunt vii | −~180 MiB | Cyber-GPU (cod greu) | SIMULARE la bit, apoi placa |
| **R-3c** | dY pe 16 biți în locul lui `dlogits` (doar dacă nu se face R-3a) | −96 MiB | Cyber-GPU | ca la R-3a |
| **D-1** | Copiile greutăților făcute o dată pe pas, nu la fiecare lot mic (`--greutati-o-data`) | **MĂSURAT 24 dec: −5,7 ms pe pas** față de zonele comune | proba V4 | „la bit” încă nedovedit (rata după ceas) |

**R-5, răspunsul reviziei (sigur, din cod):** pe placă, OS-ul ține deja calculele simbolurilor scrise. La Kronos, `unelte/inferenta_bruta.py` le ține până la 512 simboluri, apoi reface tot contextul la fiecare simbol; `ModelGPT.genereaza` reface tot contextul mereu. Unealta cu memorie există (`unelte/viteza_scris_kv.py`, S142). Câștigul e la Kronos, în Windows, la mostre și examene.

## 4. Ținte de lucru („scoatem bun” = cel puțin una atinsă pe placă)
- **Memorie:** ≥ 1.000 MiB eliberați la 12 × 768, 6 × 4, cu aceleași numere → 26 × 768 încape cu starea pe placă (îi lipseau 282 MiB).
- **Viteză la învățat:** 46.016 → ≥ 50.600 simboluri/s (+10 %), cu aceleași numere.
- **Viteză la răspuns:** ≥ ×3 la un răspuns de 200 de simboluri.

## 5. Ordinea
1. **Cyber-GPU, fără placă:** tabelul bugetului la forma nopții — memoria zonă cu zonă (cu duratele de viață) și timpul pe feluri de lansări, din raportul nopții A; răspunsurile la R-1, R-3, R-5 cu „sigur / probabil” și predicții. Fișier: `PENTRU-CENTRU/BUGETUL-PASULUI.md` sau unde ține el astfel de note; pomenit în `stare/cyber-gpu.md`.
2. **În paralel:** e25-revizie-motor citește independent („vânătoarea de risipă”); e25-sim-b face R-7; e25-sim-d continuă R-2.
3. **Sesiunea OS:** R-1 când răspunsul e „se poate”: cod, QEMU, apoi „CERERE DE PROBĂ” cu rând și ceas. Pornirile pe placă: prin centru, cu „da”-ul lui Adrian.
4. **Abia apoi:** SIM-B „bucla” (`idei/2026-12-24-adrian-bucla-parametri-refolositi.md`).

**Paze:** R-1, R-3, R-4, R-5, R-6 nu au voie să schimbe niciun număr. R-2 și R-7 schimbă numerele: intră la Kronos doar prin A/B, cu regula lui. Nimic nu atinge punctul 88.000 și nicio sarcină Kronos în lucru.
