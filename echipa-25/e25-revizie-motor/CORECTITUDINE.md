# Pasul 2 — Corectitudine: unde o greșeală ar strica învățarea fără nicio eroare vizibilă

**e25-revizie-motor · 23 dec 2026 · doar citire de cod.** „Sigur” = drumul urmărit de două ori, cap la cap (OS → Cyber-GPU);
„probabil” = citit o dată sau mecanism dedus. Codul citit: OS `Adriancu91/cyber-universe` (`main`, clonă din 23 dec), care trage
cyber-gpu la `rev = "1599999"` (`kernel/Cargo.toml:26-28`); Cyber-GPU `g0-g2-fundatie` (`6fd4dce`) și, pentru ce folosește OS-ul,
`git show 1599999:…`. Referința lui Kronos: `Adriancu91/cyberspace`, `module/model_gpt.py`.

## K1 — SIGUR: la adunarea pe 4 micro-loturi, tăierea normei se face la 0,5, nu la 1,0

- **Unde:** `kernel/src/drivers/gpu_i14.rs:17856` (și 17854, varianta F7) construiește lista fiecărui pas cu
  `step_mixed_accum(…, step, scale, 2)`: un **2 scris de mână**, oricare ar fi numărul de micro-loturi. Numărul real e
  `acc_n` (`gpu_i14.rs:14893`, = 4 cu `--adunare-loturi-4`), iar `Accum::new(&plan0, acc_n)` (15345) și `acc.mixed_uploads`
  (17436-17437) scriu la `res + 16` valoarea **1/(S·4)**.
- **Drumul în Cyber-GPU (rev 1599999):** `train_step.rs:4308` dă optimizatorului `S · n` = 2S; `train_step.rs:3447`
  `max_norm = MAX_NORM * loss_scale` = **2S**; `gnorm.comp:60` calculează `c = max_norm / (normă + 1e-6)`. Norma e luată pe
  suma celor 4 micro-loturi, adică **4S × media**; apoi `c` se înmulțește cu 1/(S·4) (`opt:descalare`, 3487-3505).
- **Ce iese:** `c = min(1; 0,5 / ‖media‖)`, deci **tăierea pornește la normă 0,5**. Kronos taie media la **1,0**
  (`model_gpt.py:412`, `clip_grad_norm_(…, 1.0)`; la fel cu adunare, `model_trepte.py:145-147`). Raportul scrie „tăiere 1,0”
  (rândul 303 din `ciclu-auto-20261223-1114.txt`), iar norma raportată e corectă (`gpu_i14.rs:19110`, împărțită la `acc_n`). Așa că
  nimic nu arată diferența.
- **Cât strică:** AdamW nu simte un factor constant. Dacă **toți** pașii sunt tăiați (începutul, normele 2–5), nu se schimbă aproape
  nimic. Strică pașii cu norma între 0,5 și 1,0: sunt micșorați față de vecinii netăiați. Pe 23 dec, normele de la pașii
  78 000–117 000 au fost 0,35–0,44 (sub prag), dar orice vârf între 0,5 și 1,0 e tăiat de până la 2 ori, altfel decât la Kronos.
  **Probabil** la fel și mai rău la forma 3 × 8 din proba DP / M-1 (același rând 17856: prag 2/8 = 0,25).
- **De ce nu l-a prins nimic:** oracolul de SIMULARE rulează cel mult 4 pași (`gpu_i14.rs:20719`), iar comentariile (17844, 17851)
  descriu încă forma N = 2.
- **Propunerea:** `acc_n` în loc de 2 pe ambele rânduri. O verificare înainte de trimitere: `max_norm` din lista pasului
  = `MAX_NORM · S · acc_n` (altfel „NU A RULAT”). Un test de SIMULARE cu 4 micro-loturi și norma mediei între 0,5 și 1,0: coeficientul
  `c` citit din `res` trebuie să fie 1. Predicția noastră pentru codul de azi: testul **pică** (c ≈ 0,5–0,7).
  Nu schimbă viteza.

## K2 — SIGUR: un punct de control cu valori stricate (NaN / infinit) se scrie oricum peste cel bun

- `gpu_i14.rs:19210` numără valorile nefinite din w, m, v (`bad_n`), dar `ckpt_513_checkpoint` + `save_with` (19231-19232) scriu
  punctul **și când `bad_n > 0`**. Doar modelul de la capăt e oprit (19218). La reluare, `ckpt_513_find` verifică finitudinea doar
  pentru pierderi, norme și **w** (≈21362), nu și pentru **m, v**.
- **Ce se poate întâmpla (probabil):** un NaN apărut în m sau v trece în punct. Reluarea îl acceptă, iar la primul pas greutățile
  se strică. Vezi și K3: pe drumul pe 8 biți, NaN-ul poate să nu ajungă în pierdere.
- **Propunerea:** dacă `bad_n > 0`, punctul se scrie sub alt nume și cel vechi rămâne; la reluare se verifică și m, v.

## K3 — PROBABIL: rotunjirea pe 8 biți transformă NaN și infinit în numere obișnuite

- `tools/nak/q8_div.glsl:28-30`: `int(clamp(roundEven(v), -127.0, 127.0))`. Pe placă, un NaN care trece prin `clamp` iese ca un număr
  la margine (comportamentul instrucțiunii de minim / maxim cu NaN; nemăsurat de noi). Maximul pe rând sau pe coloană ignoră NaN-ul,
  iar o scară NaN devine 1,0 (`q8_scale`).
- **Ce se poate întâmpla:** activări sau gradienți stricați devin ±127 × scara. Pierderea și norma rămân numere, iar verificarea
  „toate pierderile și normele numere: DA” trece. Pe drumul f32 / f16 de dinainte, același defect s-ar fi văzut ca NaN.
- **Propunerea:** un contor de valori nefinite văzute de `q8_wmax` (un cuvânt pe pas, citit cu norma), sau o verificare a lui w
  după `opt_step` la fiecare N pași. Proba de SIMULARE: un NaN pus într-o activare la pasul 2 trebuie să apară în raport.

## K4 — SIGUR (în Cyber-GPU), încă nefolosit de OS: copia `acc = g` lipsă ar strica adunarea fără eroare

- Pentru zonele comune (C-205), `micro_mixed_shared` (`grad_accum.rs:294-313`, ramura de azi, `list.truncate(cut)`) și
  `micro_mixed_shared_ram` (`grad_accum.rs:87-109`, `if i == 0 { return Ok((list, None)); }`) întorc la micro-lotul 0 lista
  **fără** copia `acc = g`. Copia vine separat, din `first_copy` (320), așa scrie și contractul din comentariu. Celelalte lanțuri
  doar adună în `acc`. Notă: aici Cyber-GPU dă corect `self.n` lui `step_mixed_accum`, nu 2 (vezi K1).
- **Ce se poate întâmpla, dacă legarea în OS o uită:** la pasul 1 se pierde micro-lotul 0; de la pasul 2, în `acc` rămâne suma
  parțială a pasului trecut. Pierderea scade oricum, deci nu se vede.
- **Propunerea:** copia să intre în lista întoarsă (sau `micro_mixed_shared` să refuze `i = 0` fără ea). Proba DP / M-1 să
  compare și gradientul pasului 1 cu suma celor 4 micro-loturi din oracol, nu doar pierderea.

## K5 — SIGUR: reluarea nu verifică ce date sunt

- Semnătura punctului (`gpu_i14.rs:21265-21275` și 17277-17295) are forma modelului, lotul, adunarea și „; ferestre pachet”, dar
  **nu** amprenta SHA-256 a lui `ferestre.bin` / `index.json`. Se verifică doar amprenta greutăților de start.
- **Ce se poate întâmpla (probabil, rar):** dacă se schimbă pachetul de date cu aceeași formă, rularea reia din punct pe alte
  ferestre, din mijlocul listei noi, fără niciun mesaj.
- **Propunerea:** amprenta ferestrelor și a indexului intră în semnătură.

## K6 — PROBABIL (urmărit o singură dată): rata de învățare merge după ceas, nu după pași

- Rata vine din `ClockLr::at` (secunde de rulare): încălzire, apoi palier, apoi răcire liniară până la 0 în ultimele minute ale
  bugetului. Kronos, în `model_gpt.py:395-401`, folosește o curbă cosinus pe progres, cu o fracție finală. Ce formă cere rețeta
  lui Kronos pentru placă trebuie confirmat de Kronos.
- Mai sunt trei lucruri mici, de verificat:
  - Timpul salvat în punct (`run_secs`, 19231) e luat înaintea pauzei punctului (adunată la 19277), deci după o reluare rata e ușor
    înainte.
  - Dacă pașii se termină înaintea bugetului, răcirea nu se mai face (doar un rând în raport, 21037).
  - Fără `--rata-kronos`, rata implicită e 1e-3 (14827). Rândul de antet scrie „AdamW lr 1e-3” chiar și în rularea cu ceasul
    (rândul 303), deci antetul poate înșela.

## K7 — PROBABIL, efect mic: scara pierderii e aleasă pentru 1 024 de simboluri, nu pentru 3 072

- `LOSS_SCALE_513 = 16384` (`train_step.rs:3909`; comentariul de la 3913 spune „(16 384, 1 024)”). La 6 × 512 = 3 072 de simboluri
  pe micro-lot, gradientul capului e (p − y) × 5,33. Pentru probabilități sub ~1e-5 iese sub cel mai mic număr f16 normal (subnormal),
  iar sub ~1e-8 devine 0. Pierderea de precizie e foarte mică, dar e altfel decât la oracol.
- **Propunerea:** `loss_scale_for(16384, 3072)` = 2¹⁶ (funcția există), cu proba de 200 de pași de la M-1a ca pază.
- **Retras 24 dec 2026 (16:05):** A2 s-a oprit cu NaN la pasul 90.290 (`NOAPTEA-A2.md` 2b). Nu mări S; marginea de sus (65.504 în f16) e cea care a cedat.

## K8 — PROBABIL: o copie de pierderi care n-a sosit se citește ca 0

- Pierderile micro-loturilor A vin prin RAM, într-o zonă care pornește cu zerouri (`gpu_i14.rs:19086-19087`). O copie lipsă ar
  scădea media raportată, fără eroare. Ar strica doar raportul, nu învățarea, dar regulile LL / notele se uită la el.
- **Propunerea:** zona umplută cu NaN înaintea fiecărui pas, ca o copie lipsă să se vadă.

## Ce am verificat și e în regulă (sigur, pe scurt)

- **Împărțirea la 4** se face o singură dată, exact: puteri ale lui 2 (`grad_accum.rs:212-230`). Cele 4 micro-loturi sunt ferestre
  diferite (`antrenare_mini.rs:255-288`).
- **Contorul pasului** pentru corecția AdamW (β₁ᵗ, β₂ᵗ) e `k + 1`, același după reluare (`gpu_i14.rs:18824-18832`, `start = r.done`).
  w, m și v se salvează și se urcă împreună; nu se poate lua un punct în mijlocul adunării (o singură trimitere pe pas).
- **Sumele pe coloane `colsum_tab`** stau înaintea adunării `g = acc + g` în lanțul G. Fiecare lanț A are tabelele și zonele lui
  (`ChainTables`, `gpu_i14.rs:17674-17677`), deci bias-urile și γ/β ale LayerNorm se adună corect pe toate micro-loturile.
- **Rotunjirea pe 8 biți** e la cel mai apropiat număr par, cu limite ±127 și scara 1 la maxim 0. Sumele int32 nu pot depăși
  (K ≤ 133 144).
- **Semințele:** pe placă nu există aleatoriu (fără dropout, fără rotunjire stocastică). Ordinea datelor e lista din `ferestre.bin`.
- **Weight decay** pe toți parametrii (inclusiv LayerNorm, bias-uri, înglobări), β = 0,9 / 0,999, ε = 1e-8: la fel ca la Kronos
  (un singur grup AdamW, `weight_decay=0.1`).
- **Ferestrele** au 512 + 1 simboluri, granițele dintre bucăți sunt verificate, iar simbolurile ≥ 16 384 sunt refuzate.
