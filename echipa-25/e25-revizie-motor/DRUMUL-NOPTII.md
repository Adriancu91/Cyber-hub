# Pasul 8 — Drumul unei nopți care pornește dintr-un model antrenat în OS (brațul A, pachetul S224)

**e25-revizie-motor · 23 dec 2026, runda a treia · doar citire de cod.** Rândurile urmărite: § M-A din
`integrare/kronos/ANTRENARI_OS.md` (`copiaza-pachet S224_A_kc1_t304`, `punct-nou`, rândul `--faza-bucati` de două ori).
- **OS:** `Adriancu91/cyber-universe`, `main` la `6a08c8b` (neschimbat de la 18:01). **Kronos:** `cyberspace` la `5ae9247`.
- „Sigur” = drum urmărit de două ori. „Probabil” = citit o dată sau luat din documente, nu din fișiere.
- Cifrele K-C1 sunt MĂSURATE (rapoartele `ciclu-auto-20261223-0757.txt` r. 2228 și `ciclu-20261223-1115.txt` r. 2063 din hub).

## Pe scurt
1. **F1 (sigur): a doua noapte vede aceleași ferestre, în aceeași ordine, ca prima.** Și pe cele mai multe, probabil, a treia oară.
2. **Din model vine doar greutățile.** m = v = 0, contorul AdamW de la 1, ceasul ratei de la 0 (încălzire nouă), ferestrele de la
   prima. Asta e exact regula lui Kronos pentru A (și pentru B). Sigur.
3. **Faza a doua** (rândul al doilea) continuă tot: m, v, contorul, ceasul, poziția în ferestre. Sigur.
4. Punctul vechi al lui K-C1 nu poate fi luat din greșeală (alt rând și alt start). Sigur. Restul sunt mărunțișuri (F2–F4).

## Drumul, pas cu pas
| # | Momentul | Ce se întâmplă | Fișier:rând (OS) | Cât de sigur |
|---|---|---|---|---|
| 1 | `copiaza-pachet S224_A_kc1_t304` | stick → `/disk/antrenare/pachet`; `SHA256SUMS` se șterge primul și se scrie ultimul; un pachet care nu se poate copia lasă dosarul fără `SHA256SUMS`, deci antrenarea refuză („LIPSESTE PACHETUL”), nu merge pe alt start | `shell/antrenare_copiaza_pachet.rs:9-30` | probabil (doar descrierea) |
| 2 | `antrenare punct-nou` | scrie doar `acord-punct-nou.txt` cu pasul și semnătura punctului K-C1 (117.204); nu șterge nimic | `shell/antrenare_model513.rs:605-625` | sigur |
| 3 | rândul 1: ce fază | punctul K-C1 = faza pe simboluri terminată (oprit la buget) → **faza pe bucăți** | `drivers/gpu_i14.rs:21486-21497`; `shell/reluare.rs:90-104` | sigur |
| 4 | startul | `SHA256SUMS` → `reteta.json` (aceeași formă ca placa) → `start_f32.kgr` cu suma cerută (`cf929935…`), `kronos_gpt` F32, cheile drumului înapoi, 148 de tensori, toți finiți | `shell/antrenare_mini.rs:1110-1143`, `1146-1177` | sigur |
| 5 | punctul de pe disc | K-C1 are semnătura fazei pe simboluri (`…; dupa bucati 4`), rândul cere `…; bucati 4` → „al altui rând”. Chiar cu semnături egale, startul diferă (`c014…` ≠ `cf92…`) → „al altui start”. Paza vede modelul K-C1 scos → voie să scrie peste | `gpu_i14.rs:21628-21645`, `21430-21459` | sigur |
| 6 | **ce se pune la zero** | **m, v:** arena urcă doar zerouri, greutățile și loturile; m, v se urcă doar la reluare (`if let Some(r) = &resume`). **Contorul:** `step = k + 1` cu `k` de la `start = 0` → t = 1. **Ceasul:** `clock_base_s = 0` → rata pornește iar de la 0 (încălzire 912 s la 6e-4). **Sămânța:** pe placă nu e nimic aleator. **Pierderi, norme:** serii noi | `gpu_i14.rs:17667`, `17690-17694`, `17716`, `18005`, `18049`, `19130-19138` | sigur |
| 7 | **ferestrele** | lista se citește de la fereastra 0, oricare ar fi modelul de start: `window_starts_513` ia indicii 0…n−1; lotul i al pasului k = ferestrele (k·4 + i)·6 … +5; bucla cere `data.get(k)` de la `k = start = 0` | `antrenare_mini.rs:1235-1259`, `228-235`; `antrenare_ferestre.rs:3-6`, `69-72` | sigur |
| 8 | capătul fazei pe bucăți | după ceas (`patch_s`): punctul „faza pe bucati incheiata” | `gpu_i14.rs:21587` | sigur |
| 9 | rândul 2 | ia punctul fazei pe bucăți al aceluiași rând (semnătura „după bucăți” + același start); m, v, contorul, ceasul și pierderile merg mai departe; prima fereastră pe simboluri = `inceput[P × 24]` | `gpu_i14.rs:21636-21645`, `17614-17628`, `17716`, `18005` | sigur |
| 10 | punctele de control, reluarea (`reia 2`) | la 4 000 de pași; după o tăiere: aceeași semnătură și același start, pașii de la `done + 1` cu aceleași loturi, ceasul din `secunde` (fără timpul căderii) | `gpu_i14.rs:21591-21625`, `21628-21671`; runda 1 | sigur |
| 11 | modelul și notarea | `antrenare punct-513` scrie modelul; `ultimul-513` îl caută după punctul de acum, cu startul în `sursa`, deci nu poate lua modelul K-C1 nici dacă ar avea același pas | `antrenare_model513.rs:420-428`, `461-474` | sigur |

## F1 — SIGUR (cod) / PROBABIL (lanțul pachetelor): aceleași ferestre, în aceeași ordine, a doua (și a treia) oară
- **Codul:** poziția în ferestre nu vine din model și nici din punctul vechi; o rulare nouă (fără reluare) pornește mereu de la
  fereastra 0 (rândurile 6–7 de mai sus).
- **Pachetul:** A folosește **același** `ferestre.bin` ca K-C1 (`db77b0f5…` la ambele: `ANTRENARI_OS.md` M-A, condiția 3; coada Kronos
  S224 p. 3; comanda S224 = comanda S219 cu aceeași sămânță 2219, doar alt start).
- **Cifrele K-C1 (MĂSURAT):** 77.423 de pași pe bucăți + 39.781 pe simboluri = 117.204 pași = ferestrele **0 … 2.812.895** din 4.080.000.
  Cu aceeași viteză și același buget (304 min), A trece prin **aceleași 2,81 milioane de ferestre, în aceeași ordine**; chiar și
  trecerea bucăți → simboluri cade aproape la același pas (o hotărăște ceasul). Ferestrele 2.812.896 … 4.079.999 (52.796 de pași)
  nu le vede nicio noapte.
- **Mai înapoi (probabil, din documente):** K-C1 = ferestrele pachetului `S174_A_t304_s1163_lung` la aceiași indici, afară de 10 %
  mutate în conversație (Kronos, `unelte/pachet_os_amestec.py`, descrierea și `amesteca`). Noaptea 1.9 (Q-15, pachetul
  `S174_A_t304_s1163_start`, modelul 117.156) a mers pe primele ferestre ale aceluiași șir (Kronos, coada S211: ferestrele vechi
  sunt identice cu primele din cele noi). Deci la A, **~90 % din ferestre sunt văzute a treia oară**, în aceeași ordine.
- **E ales așa:** coada S224 spune „încă o noapte, pe aceleași ferestre”. Nu e o greșeală de cod, dar are efecte de știut:
  (a) pierderea de antrenare a lui A scade ușor, pentru că textul e cunoscut: nu se citește ca progres (notele pe text separat da);
  (b) A / B rămân comparabile (amândouă pe aceleași ferestre), dar B pornește din greutăți care au văzut ferestrele de două ori;
  (c) conversația: aceleași 10 % de ferestre (408.000), din nou.
- **Propunerea (hotărăște Kronos):** fie scris în pre-înregistrarea S222 că A și B sunt „a doua / a treia trecere peste aceleași
  ferestre”, fie, pentru date noi, o listă cu altă sămânță (ferestrele nevăzute ajung doar pentru ~52.800 de pași, sub o noapte).
- Tot ales așa (de știut): A face din nou faza pe bucăți (K = 4) pe un model deja antrenat pe simboluri, ca la K-C1.

## Mărunțișuri
- **F2 (probabil, foarte mic):** acordul `punct-nou` rămâne pe disc nefolosit (paza iese mai devreme, pe „model scos”,
  `gpu_i14.rs:21441-21443`). Semnătura nu are startul, deci dacă A se oprește la buget **exact** la pasul 117.204, `agreed()`
  (`antrenare_model513.rs:596-600`) l-ar lua drept acordul pentru punctul lui A. Ar conta doar la o a treia pornire a aceluiași rând
  (ar reîncepe faza pe bucăți; modelul lui A e deja scos). Propunerea: acordul să numească și `start`.
- **F3 (sigur, e K2 din runda 1):** la reluare se verifică doar greutățile, pierderile și normele, nu m și v (`gpu_i14.rs:21668`).
  Paza Cyber-GPU (`2a59e80`) nu e încă în OS (OS pe `1599999`).
- **F4 (probabil):** semnătura punctului (`gpu_i14.rs:21571-21582`, `17584-17600`) nu spune pragul tăierii. Un punct scris cu 0,5
  ar fi continuat fără semn de un candidat cu 1,0 (de pildă o reluare după tăiere pe alt candidat). La A, pe un singur candidat,
  nu prinde. Propunerea: `; taiere 1` în semnătură, odată cu K1.
- **Condiția 4 a lui M-A:** la 19:40, `main` din OS are încă `, 2)` la `gpu_i14.rs:18160` și `18162` (K1 nereparat acolo).
  Centrul verifică în antetul raportului că pragul e 1,0 (proba R-K1a a Cyber-GPU) înainte să socotească noaptea „cu K1 reparat”.

## Ce e în regulă (verificat)
Startul greșit nu trece (suma, forma, cheile); un pachet necopiat nu lasă un pachet vechi bun de folosit; punctul altei nopți nu e
continuat; faza a doua nu are start propriu (refuză fără punctul fazei întâi); modelul scos și notat e cel al nopții, după start.
