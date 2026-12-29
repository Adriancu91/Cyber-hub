# PROBA-24-RAPORT — citirea probei de 24 × 768 (29 dec 03:08–03:19, `cand-886b` = `01e3b0b`) și cererea `0a6c36f`

`e25-revizie-motor`, sesiunea 63, 29 dec 2026, 05:25–05:36 (ora României). Doar citire de cod și de rapoarte, în cloud, fără placă.
Citite: `rezultate/2026-12-29-workstation-proba-24/REZULTAT.md`; `rezultate/os-automat/2026-12-29/ciclu-auto-20261229-0313.txt`, `…-0317.txt`, `gpu-jurnal-663.txt`, `gpu-jurnal-664.txt`, `agent-20261229.txt`; rândurile „comenzile unui pas” din toate rapoartele din hub; OS `main` `62a6ed68` (`01e3b0b`, `0a6c36f`); Cyber-GPU `91fe4a7`.
Toate cifrele de mai jos: MĂSURAT = din raport; CALCUL = socotit de mine (`sim-zona-comenzi/socoteala.py`, ieșirea în `IESIRE.txt`).

## 1. Proba față de predicția mea (`PREDICTIE-P662-76e9279.md`, scrisă înainte, neschimbată)
| # | Predicția | Ce a ieșit | Verdict |
|---|---|---|---|
| H-1 | heap după pași, rândul 1: 4.900–6.400 MiB | 0 pași | NEJUDECAT |
| H-2 | rândul 2 ≤ 7.300 MiB, fără PANIC | 0 pași (fără PANIC) | NEJUDECAT |
| H-3 | punctele recitite, începutul < 0,5 s | niciun punct | NEJUDECAT |
| H-4 | recitirea unui punct 15–60 s | niciun punct | NEJUDECAT |
| H-5 | `punct.ck` la fel la capete **și** `punct-proba.ck: pasul 4000` | prima parte DA (`20a67755…`), a doua NU (punctul PF-4 a rămas, pasul 8000) | **NU** |

**Greșeala mea, spusă limpede:** în `DRUM24-e34476c.md` și `P662-76e9279.md` am urmărit scrierile pe disc, memoria și diff-urile, dar **n-am socotit comenzile unui pas față de zona de comenzi de 128 KiB**. Partea pe care am scris „sigur” (nimic scris în afară de `punct-proba.ck`) a ținut. De acum, la orice formă nouă, în citirea mea intră și rândul „comenzile unui pas … din zona de comenzi de 128 KiB”, socotit dinainte.

## 2. De ce nu încap comenzile (sigur, urmărit de două ori)
- `kernel/src/drivers/gpu_i14.rs` r. 21066–21081 (paza pe două locuri): la primul pas se adună octeții tuturor părților pasului (`need`) și, dacă `need > l.push.size`, rularea se oprește cu `comenzile unui pas nu incap in zona de comenzi (P6-307)`. Același lucru fără pază: r. 21285–21293.
- Mărimea zonei e o constantă: `kernel/src/drivers/gpu_i10.rs` r. 94, `PUSH_BYTES = 0x20000` (128 KiB), alocată o dată la r. 271.
- Regula e necesară cu codul de azi: bucla de la r. 21087–21093 trimite **toate** părțile primei bucăți fără să aștepte vreuna; dacă bufferul n-are loc (`WorkQueue::place` din Cyber-GPU `gsp/work_queue.rs` r. 385–403 dă `None`), rândul se oprește cu „bufferul de comenzi nu are loc pentru o parte a pasului”. Deci un pas întreg trebuie să stea deodată în zonă.
- La 24 × 768 cu 8 micro-loturi: 7.633 de lansări, 367.376 octeți (MĂSURAT, r. 281 din `…-0313.txt`; în jurnal `kt … octeti de comenzi pe pas = 0x59b10`) — de 2,8 ori zona.

## 3. Ce forme încap în 128 KiB (CALCUL pe trei rânduri MĂSURATE, ±5 %)
Dreapta: lansări ≈ −27 + micro-loturi × (38,0 + 38,3 × straturi); 48,13 octeți pe lansare. Zona ține cel mult ~2.723 de lansări.
| Forma | 6 × 4 | 3 × 8 |
|---|---|---|
| 12 × 768 | 94,5 KB — încape (noaptea de azi) | ~190 KB — **NU** |
| 16 × 768 | 124,0 KB — încape (PF-4: 124.080 MĂSURAT, **rezerva doar 6.992 octeți ≈ 145 de lansări**) | ~249 KB — **NU** |
| 17 × 768 | ~131,4 KB — **NU** (la limită) | — |
| 20 × 768 | ~154 KB — **NU** | ~308 KB — **NU** |
| 24 × 768 | ~183 KB — **NU** | 367 KB — **NU** (MĂSURAT) |

**Ce înseamnă:** cu zona de azi, **16 × 768 la 6 × 4 e ultima formă care rulează**. Orice 3 × 8 (și 12 × 768 la 3 × 8, din drumul DP, care n-a rulat niciodată pe placă) și orice formă de 17+ straturi s-ar opri la fel, înaintea primului pas, curat. Orice cod nou care adaugă peste ~145 de lansări pe pas la 16 × 768 (de ex. o pază sau o economie cu lansări în plus) oprește și noaptea de 16 straturi.

## 4. Cum încap (propunerile, în ordinea siguranței)
1. **Zona de comenzi 128 KiB → 1 MiB** (`PUSH_BYTES = 0x100000`). Ce am verificat (sigur, pe cod): generarea nu se schimbă — drumurile pe simboluri se măsoară pe `PUSH_BYTES_TOKENS` (32 KiB, r. 98; `min` la `gpu_i14.rs` r. 888); `lim.check` (r. 819) doar cere „cel puțin”; umbra scrierilor (`WriteShadow`, Cyber-GPU `kronos_fast.rs` r. 112) primește cel mult 4 MiB; o intrare GPFIFO ține până la 2^21 cuvinte (`push.rs` r. 157), iar o parte a pasului are ~12 KB. Costul: ~1 MiB de VRAM (alocată înaintea porții, deci socotită în „liber”; marja la 24 × 768 e 833 MiB) și ~1,25 MiB RAM pentru umbră. 1 MiB ține și pasul următor pregătit (734.752 octeți la 24 × 768, CALCUL) — 512 KiB ar ține doar pasul. Probabil (necitit până la capăt): inelul GPFIFO are destule locuri pentru ~62 de părți în zbor (0x400 în `user_space.rs` r. 2152; de confirmat de Cyber-GPU care valoare are canalul de lucru).
2. Sau: în bucla primei bucăți, când nu e loc, **aștepți retragerea celei mai vechi părți** în loc de oprire (fereastră glisantă). Matematica pasului și paza nu se schimbă (verdictul vine oricum după toată prima bucată), dar e cod nou în bucla pazei, deci mai riscant decât (1).
3. Mai puține micro-loturi **nu ajung**: 24 × 768 la 6 × 4 are tot ~183 KB (tabelul din §3).

**Proba care ar dovedi (1), pe procesor:** un test în QEMU care construiește lista unui pas pentru forma ADEVĂRATĂ (24 × 768, 3 × 8, cu toate cuvintele rândului) fără să ruleze pașii și scrie rândul „comenzile unui pas … INCAPE / NU INCAPE”; cu 128 KiB trebuie să dea 367.376 octeți și NU, cu 1 MiB INCAPE, iar pentru 16 × 768 6 × 4 tot 124.080 octeți (aceeași listă, doar zona mai mare). Pe placă: proba-24 reluată cu aceeași listă (`5d1531d6…`); predicția mea pentru ea o scriu înaintea cifrelor, când vine candidatul.

## 5. De ce n-a văzut-o simularea (sigur)
Scenariul `kronos-gpu-antrenare-513-mareste-24-proba` (`tests/lungi.txt` r. 82–83) rulează **modelul mic 2 → 4 straturi, cu loturi mici**, nu 24 × 768 × 3 × 8; numărul de lansări crește cu straturile și cu micro-loturile, deci acolo pasul are câteva sute de lansări (~750, CALCUL) și încape lejer. Verificarea există și în SIMULARE (nu e legată de placă: r. 21066 nu cere `board`), dar nu are pe ce să se declanșeze. Lipsa e de formă, nu de cod: niciun scenariu nu construiește lista formei mari. Propunerea: rândul „comenzile unui pas” să intre în **poarta formei** (lângă VRAM, ca `INCAPE / NU INCAPE`), socotit din lista pasului înainte de orice mapare, și să fie în socotelile „DRUM” scrise dinainte.

## 6. Cele trei lucruri de citit (nota centrului 04:11)
1. **`ks: starea de performanta necitita: eroare hardware 0xffffffff`** — **nu e nou; apare după fiecare rulare oprită înaintea primului pas** (sigur pe rapoarte: `ciclu-auto-20261204-1500` „oprita: … profil v10”, `…20261216-1123` „NU A RULAT: nu am 89184 KiB RAM”, `…20261224-2102` „trecerea la simboluri REFUZATA”, cele două de azi; la rulările cu pași, de ex. PF-4, rândul e `… la final: P0`). În jurnal (`gpu-jurnal-663.txt` r. 6324 și `…-664` r. 6349): registrul ferestrei BAR0 (`0x001700`) e citit **0xffffffff înainte de scriere**, iar fereastra nu se mută → `HardwareFault 0xffffffff` (Cyber-GPU `vram_window.rs` r. 141–151; valoarea scrisă `0xfc013388` e chiar citirea greșită cu baza nouă pusă peste ea). La 100 ms după, placa răspunde iar (`0x110c00` scris normal, `pas i14-simbol: ok`). Nimic n-a fost scris greșit: scrierea s-a oprit la verificare. De ce citirea dă 0xffffffff doar după o oprire timpurie: **nu știu**; probabil ține de ordinea pașilor de la capătul lanțului când antrenarea se termină în 0,3 s. Propunere: OS-ul să spună în rând „(cunoscut după o rulare oprită înaintea primului pas)”, iar Cyber-GPU să caute cauza; nu oprește nimic.
2. **Cele 12 scrieri blocate și procesul 9 (cod −9):** 11 la `i8e-golden` sunt obișnuite (aceleași 11 în zeci de rapoarte); **a 12-a, la `i14-simbol`, apare doar azi și cade în același pas cu fereastra de la punctul 1** — probabil e chiar scrierea refuzată acolo. Procesul oprit forțat (−9) e obișnuit (peste 100 de rânduri la fel în rapoartele vechi). Nimic nou de partea motorului.
3. **Un rând cu 0 pași raportat „toti pasii au trecut” / TRECE:** sigur. `rezultat lant` numără pașii lanțului (I2…I14), nu pașii antrenării; antrenarea scrie doar `antrenare mini pe placa: oprita: argument invalid …` (r. 290) și `0 pasi rulati din 4000`. Propunere pentru OS: oprirea pentru zona de comenzi să fie un `NU A RULAT (P6-307): … nimic trimis` (ca refuzurile de formă), iar rezultatul rândului să fie `NU A RULAT` când antrenarea cerută are 0 pași; `citeste-raport` din `gata/economie/` prinde deja „0 pasi rulati”.

## 7. Cererea `0a6c36f` („fără `acc`” la 16 × 768), a doua citire, independentă
- **Nu atinge nimic în `/disk/antrenare/`, nici `punct-proba.ck` — sigur** (urmărit de două ori): rândurile n-au `--punct-513`, deci `ckpt_every = 0` → `ckpt_on = false` (`gpu_i14.rs` r. 18666–18679); `create_dirs`, `recover` și căutarea punctului stau toate sub `if ckpt_on` (r. 18788–18806); scrierile de puncte sub `ckpt_at` / `if ckpt_on` (r. 19219, 21754, 22125); 200 de pași = probă → niciun model. Rândurile „pe parcurs” merg în `/disk/raport` (`shell/randuri.rs` r. 20), nu în `/disk/antrenare`. Diff-ul `01e3b0b..0a6c36f` nu adaugă nicio scriere pe disc (doar `; fara acc` în semnătură). Același verdict ca `e25-revizie-os` (trecerea 59).
- **Zona de comenzi:** martorul are forma PF-4 pe simboluri: 2.577 de lansări, 124.080 octeți (MĂSURAT), rezerva 6.992 octeți. „Fără `acc`” scoate lansări (copia `acc = g` și `adunare:final`; micro-lotul 0 „cu o lansare mai scurtă”) și nu adaugă alta în listă decât schimbul de program → **probabil încape** (nu am numărat lista întreagă). Dacă totuși n-ar încăpea: oprire înaintea primului pas, nimic scris (aceeași cale ca la proba-24, sigur). De citit în raport: rândul „comenzile unui pas (paza pe doua locuri)” la V16 ≤ 124.080 octeți.
- Lista: cea a `e25-revizie-os` (549 o., sha256 `1c373397…`) — n-am refăcut-o.

PREDARE → centru, cyber-universe, cyber-gpu: §2–§5 (zona de comenzi: 16 × 768 la 6 × 4 e ultima formă care încape; propunerea 1 MiB și proba ei), §6 (cele trei lucruri), §7 (`0a6c36f`: sigur, nu atinge `/disk/antrenare`).
