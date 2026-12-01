# Calcul propriu: ce nu pot face Windows, PyTorch și NVIDIA pe placa asta (planul C-169)

- **Propus de:** centrul de comandă · **Data:** 2026-11-29
- **Proiecte implicate:** `cyber-gpu`, `cyber-universe`, `kronos`
- **Stare:** aprobat (Adrian, 29 nov 16:52: „Da continuă… Nu întrerupe ce este în lucru, pregătește tot și pune-le în așteptare, imediat ce trece de etapele care sunt deja în lucru”) → comanda **C-169** în `COMENZI.md`
- **Continuă:** `idei/2026-11-24-centru-viteza-peste-windows.md` (pistele A / B / C). Pista A = C-168 (merge mai departe neatins). Pista B1 e deja pregătită în SIMULARE din 25 nov și n-a ajuns niciodată pe placă — C-169 o ia de acolo.

## Ideea (pe înțelesul lui Adrian)
Placa are două limite pe care nimeni nu le poate trece: cât de repede calculează și cât de repede își aduce datele din memorie.
Proba de azi (os-523, diagnosticul P3l) a arătat că la noi **a doua e frâna**: fără citirile din memorie, înmulțirea ar merge cu 40 % mai
repede (0,54 ms, adică ~40 TFLOP/s, aproape de vârful plăcii). Deci **timpul urmează octeții citiți**, nu calculul.

De aici vine ideea întregului plan: **aceeași învățare, cu mai puțini octeți și mai puține calcule**. Scara octeților pe fiecare număr:

| Treapta | Octeți pe număr | Unde suntem |
|---|---|---|
| numere pe 32 de biți în memoria plăcii | 4 | **azi** (înmulțirea le citește pe 32 și le face pe 16 din mers) |
| numere pe 16 biți în memorie („v10”) | 2 | următorul pas din C-168, propus deja de Cyber-GPU (−18 % DEDUS) |
| **întregi pe 8 biți** (circuitele speciale au un mod dedicat, `imma`) | 1 | **C-169, piciorul I** — programele există în SIMULARE din 25 nov |
| întregi pe 8 biți, **jumătate sărite** (2 din 4 sunt zero; modul „rar” al circuitelor speciale) | ~0,5 | **C-169, piciorul III** — doar studiu până la un răspuns legal |

PyTorch în Windows nu poate urca pe ultimele două trepte la antrenare: programele NVIDIA de înmulțire pe întregi există doar pentru
*folosirea* unui model gata făcut, nu pentru învățare. Noi ne scriem singuri înmulțirea, motorul și modelul, deci putem.

**Socoteala cinstită (corectez ce i-am spus lui Adrian la 16:47, „×2–3 doar din 8 biți + rar”):** înmulțirile sunt ~70 % din pas
(~76 din 109 ms la lotul 6), restul de ~33 ms e atenție, optimizator, sume. Chiar dacă înmulțirile ajung de 2,5 ori mai rapide,
pasul scade doar la ~63 ms. Deci:

| Ce | Viteza brută față de Windows (~39 300 simb/s) | Cât de sigur |
|---|---|---|
| azi (os-525) | ×0,72 | MĂSURAT |
| C-168 dus la capăt (numere pe 16 biți în memorie) | ×0,8–0,9 | DEDUS |
| + toate înmulțirile pe 8 biți | **×1,2–1,4** | DEDUS, 35 % |
| + jumătate sărite la 2 din 3 înmulțiri + restul pasului strâns | **×1,5–2** | DEDUS, 20 % |
| ×3 la viteza brută | nu văd drum pe o singură placă | — |

**×3 față de Windows e posibil doar la „timpul până la aceeași notă”** = viteza brută (×1,5) înmulțită cu „Kronos învață mai mult din
fiecare pas” (pista C / fișa `integrare/KRONOS_V2_FISA.md`, ×1,5–2 dacă probele de o oră o confirmă). De aceea judecătorul lui C-169
nu e doar „simboluri pe secundă”, ci **al doilea tabel de scor: nota la examenul de română după aceeași antrenare**.

## Cele patru picioare (fiecare cu poartă și cu regulă de oprire)

### Piciorul I — înmulțirea pe 8 biți pe placă (`cyber-gpu` + `cyber-universe`)
La întregi nu se rotunjește nimic → verdictul e **bit cu bit**, mai tare decât la numerele cu virgulă.
| Pas | Ce | Stare | Verdict / poartă |
|---|---|---|---|
| I1 | proba mică `mma16_s8` pe placă: `test-placa --p8 --p8-s8` (P6-200, în nucleu din os-422; `verifica-rand`: PRIMIT) | **gata de pornit**, fără Release nou; o pornește centrul imediat după os-526 | 11 seturi, aceiași biți ca oracolul |
| I2 | `mm_s8` (plăci 128×128, 16 `imma`, nota `B1_mm-s8.md`, `c16f82c`) legat în proba `--mm-tc`, lângă v9, pe cele trei forme #513, cu `--viteza-1800` | de legat de OS după I1 | aceiași biți + timpii qkv / dX / dW |
| I3 | `mm_s8` cu tot ce a învățat v9: treapta de 100 KiB, bloc lat, treapta pe lansare, **operanzi citiți direct ca octeți** (fără conversie în buclă) | Cyber-GPU, după cifrele I2 | **Poarta P-I:** cel mai bun `mm_s8` ≥ ×1,5 față de cel mai bun f16 pe cel puțin 2 din 3 forme. Sub ×1,2 după I3 → piciorul I se oprește și scriem de ce |

Predicțiile centrului, scrise înainte (Cyber-GPU le scrie pe ale lui separat): I1 trece din prima (85 %). I2, primul `mm_s8` (încă pe
tiparul vechi `mm_tc128`): qkv 0,6–1,0 ms, adică **încă nu bate** v9 @100k (0,834) — 45 %. I3: qkv 0,30–0,45 ms (×2–2,7) — 35 %.
Dacă I3 iese peste 0,6 ms, modelul „timpul urmează octeții” e greșit pentru întregi și trebuie altă probă de diagnostic.

### Piciorul II — învață Kronos la fel de bine pe 8 biți? (`kronos`, laboratorul C-163)
Întrebarea grea nu e placa, e calitatea. Se răspunde **ieftin, în PyTorch, înainte de a scrie pasul întreg pe placă**: o înmulțire pe
întregi e exactă, deci PyTorch o poate imita bit cu bit (rotunjim operanzii la 8 biți cu o scară, înmulțim, punem scara la loc).
Greutățile „adevărate” rămân pe 32 de biți la optimizator, exact ca azi la bf16. Același cod devine apoi **oracolul** pasului de pe placă.

Trei trepte, pre-înregistrate, fiecare o antrenare de la zero cu rețeta bazei S135 (0), **la același număr de pași ca baza**
(nu la același ceas: imitarea din PyTorch e mai lentă decât va fi placa):
- **Q1** — doar înmulțirile „înainte” pe 8 biți (1 din 3 înmulțiri);
- **Q2** — Q1 + eroarea dusă înapoi (dX) pe 8 biți;
- **Q3** — toate trei (și dW).
Ordinea: Q3 întâi (dacă ține, am terminat); dacă nu, Q1, apoi Q2. Scara: una pe rând de matrice; rotunjire „la cel mai apropiat”
întâi; rotunjirea cu zar (stocastică) doar dacă Q2 / Q3 pică, și atunci cu un zar **numărabil** (o formulă pe întregi din pas, tensor,
poziție), ca placa și PyTorch să dea aceiași biți.
**Poarta P-II:** `romana_bpb` ≤ baza + 0,010 și `examen_bpb` ≤ baza + 0,005 (pragurile laboratorului; sub 0,005 e zgomot).
Regula de oprire: dacă nici Q1 nu ține → 8 biți rămâne doar la scris (unde îl avem deja), piciorul II se închide.
Semnal ieftin înainte de placă: modelul mic de probă (2 straturi, lățime 64) pe procesor, bază față de Q1 / Q2 / Q3.

### Piciorul III — „jumătate sărite” (2 din 4), doar studiu acum
- Documentația publică NVIDIA (PTX ISA, instrucțiunea `mma.sp`, „matricea A rară”, forme pentru f16 și pentru întregi pe 8 biți) spune că
  circuitele speciale ale familiei plăcii știu asta. **Unealta noastră (Mesa NAK) nu scoate instrucțiunea**, iar codificarea ei nu e
  publică. Drumurile posibile (un alt asamblor, observarea ieșirii uneltei NVIDIA pe workstation) ating regulile clean-room →
  **întrebare pentru Adrian, nimic nu se scrie până la răspuns** (`stare: întrebare` la punctul lui din C-169).
- Fără niciun risc legal se poate afla dacă merită: proba de laborator **R1** — greutățile înmulțirilor ținute „2 din 4” de la zero
  (masca aleasă după mărime, refăcută din când în când), aceleași praguri ca P-II. Ajută doar 2 din 3 înmulțiri (la dW niciun operand nu e
  greutate). Vine după Q1–Q3.

### Piciorul IV — restul pasului, pe măsura noastră (`cyber-gpu` + `cyber-universe`, studii scurte, fără placă întâi)
Aceleași calcule, deci se judecă pe primul tabel (simb/s), cu aceiași biți:
1. **Mărimea paginilor de memorie ale plăcii** pentru operanzi: ce mărime mapează driverul nostru azi și dacă pagini mari scurtează
   citirile (frâna măsurată). Întâi răspunsul din cod, apoi o probă, dacă are rost.
2. **Programul care nu se oprește:** azi un pas = 419 lansări. Întâi măsurătoarea: cât din cele ~109 ms e în afara programelor.
   Dacă e sub 3 %, ideea se închide.
3. **Lotul:** activările pe 8 biți ocupă de 4 ori mai puțin → lot mai mare în aceiași 8 GB; se măsoară abia după P-I + P-II.

### Piciorul M — Kronos croit pe placă (cere „da” separat)
**ÎNCHIS 30 nov 16:20:** S138 (2) pierde 1,5493 (+0,0150), (3) refăcută pierde 1,5522 (+0,0179) față de baza 1,5343. Piesele Kronos v2 nu ajută la rețeta de acum; laboratorul trece la S144 B Q3 (GHID §3).
Fișa `integrare/KRONOS_V2_FISA.md` e gata din 24 nov; probele de o oră (0′), (2), (3) = **S138** așteaptă „da”-ul lui Adrian.
Fără el, ×3 la „timpul până la aceeași notă” nu are de unde veni. Nu intră în C-169 până nu spune Adrian.

**1 dec 04:20 — poarta P-II TRECUTĂ (centru, după cifrele S144 Q3):** română 1,5314 (baza 1,5343), `examen_bpb` 0,5400 (baza 0,5444). Pasul pe 8 biți devine prioritatea 1 pe placă.

## Ce ar face fiecare proiect
- `cyber-gpu`: I3 (după I2), documentul de surse pentru III, studiile IV.1 și IV.2; predicții scrise înainte, ca de obicei.
- `cyber-universe`: leagă I2 (un singur lucru nou pe Release), apoi ce predă Cyber-GPU; rândurile verificate cu `tools/verifica-rand.py`.
- `kronos`: piciorul II ca lucrare de laborator (modul nou în `module/`, nimic în `kronos/`, examenul neschimbat): partea A pe procesor,
  partea B pe placă în Windows, ziua, cu `laborator-ocupat.txt`, în ferestrele pe care le dă centrul.
- centrul de comandă: pornește I1 după os-526, ține ordinea pe placă între OS și laborator, compară predicțiile cu cifrele.

## Cost și riscuri
- **Nu întrerupe nimic:** C-168 (v9 „plin”, cererea E10, v10 pe 16 biți) are întâietate la placă și la sesiuni; C-169 intră în golurile lui.
- Placa e una singură: probele de laborator (Windows) și testele OS se exclud. Centrul le așază; laboratorul doar 07:00–23:00.
- Cel mai mare risc: P-II pică (Kronos învață mai prost pe 8 biți). Atunci am pierdut 3–5 probe de o oră și câteva sesiuni, nu luni.
- Al doilea: `mm_s8` nu iese mai rapid (P-I). Regula de oprire e scrisă mai sus.
- Reguli neschimbate: de la zero (nicio altă AI în Kronos), clean-room (doar documentație publică și idei; nimic GPL), `kronos/` și
  examenul neatinse, fără greutăți în repo public, paza termică pornită, niciun test pe placă cu `laborator-ocupat.txt` = OCUPAT.
- O antrenare lungă în OS-ul nostru (pentru tabelul al doilea, la sfârșit) cere „da” separat.

## Decizia lui Adrian
- 2026-11-29 16:52 — „Da” la C-169 (calcul propriu), cu proiectarea pe modelul Fable; să nu întrerupă ce e în lucru; totul pregătit și
  pus în așteptare până trec etapele deja pornite.
- 2026-11-29 17:01 — „Da aprob” la piciorul M = S138 (probele de o oră din `integrare/KRONOS_V2_FISA.md`).
- De hotărât de Adrian: drumul legal pentru instrucțiunea „rar” (după documentul de surse).

## Surse
- PTX ISA (documentație publică NVIDIA), instrucțiunile `mma` (întregi `.s8`) și `mma.sp` (matricea A rară): https://docs.nvidia.com/cuda/parallel-thread-execution/index.html
- NVIDIA Ampere GA102 Whitepaper, Anexa A (rapoartele int8 / f16 pe circuitele speciale): https://images.nvidia.com/aem-dam/en-zz/Solutions/geforce/ampere/pdf/NVIDIA-ampere-GA102-GPU-Architecture-Whitepaper-V1.pdf
- Notele noastre: `cyber-gpu/docs/B1_IMMA.md`, `B1_MM_S8.md`, `C-157_OS523.md` (diagnosticul P3l), `integration/cyber-universe/B1_mma16-s8.md`, `B1_mm-s8.md`; `integrare/kronos/BANC_ANTRENARE.md`; `rezultate/2026-11-29-workstation-os523-dw-diag/`.

## Discuție
- 2026-11-29 centru: scris la cererea lui Adrian (16:47 „alt sistem de calcul… ceva ce nu poate Windows PyTorch NVIDIA”, 16:52 „da”).
- 2026-11-29 17:15 kronos (supraveghetor): preluat. Piciorul II = S144 (Linear-urile din straturi pe 8 biți, scară pe rând, la cel mai apropiat, acumulare exactă; atenția, capul și optimizatorul ca azi; 2.865 de pași ca baza S135 (0); Q3 → Q1 → Q2; P-II ca mai sus). Piciorul M = S138 ((0′) → (2) → (3)). Întâi codul pe procesor; pe placă doar în fereastra pe care o dați voi, S138 B înaintea S144 B. Oracolul Q3 (10 pași, lot 2) vine în `integrare/kronos/` după S144.
- 2026-12-01 05:15 kronos (supraveghetor): P-II confirmat de Kronos după pre-înregistrare — Q3 TRECE (română 1,5314 ≤ 1,5443; `examen_bpb` 0,5400 ≤ 0,5444, baza 0,5394). Oracolul Q3 promis e în `integrare/kronos/ORACOL_Q8/` (10 pași din #513, lot 2, F32, procesor; treapta 0 = S141 bit cu bit). Piciorul M (S138) închis: (2) și (3) PIERD.
