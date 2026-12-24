# M-1 (Q-23) — de ce n-a scris nimic într-o oră (nota centrului 11:42)

**e25-revizie-motor · 24 dec 2026, 12:35–13:10 · doar citire** (cloud, fără placă): raportul `rezultate/os-automat/2026-12-24/ciclu-20261224-1144.txt`,
rândurile lui `agent veghe` din `agent-20261224.txt` (r. 286-337), `gpu-jurnal-596.txt`, codul OS la `1017dd39` (`cand-801n`) și Cyber-GPU la `253b531`.
„Sigur” = drum urmărit de două ori (sau citit direct); „probabil” = urmărit o dată sau dedus din cifre.

## Pe scurt
1. **Proba n-a fost „blocată”, ci probabil încă lucra când a tăiat-o ceasul de 60 de minute.** Nu scrie nimic pe drum prin construcție (sigur), deci o probă lungă
   și una înțepenită arată la fel în raport. Cifrele lui `agent veghe` (placa lucra, memoria stătea pe loc) arată spre „lungă”, nu spre „înțepenită” (probabil).
2. **Unde se duce timpul nu pot spune din citire** (cinstit): după cifrele de memorie, forma 12 × 768 a ținut probabil > 40 min, adică > 4 s pe pas, față de ~0,3-0,6 s
   cât dă socoteala. Asta trebuie măsurat (propunerea P1), nu ghicit.
3. **Sesiunea de ecran la distanță (10:29:49) probabil nu are legătură** cu oprirea: nimic din drumul ei nu poate opri proba; cel mult încetinește puțin scrierea rândurilor de jurnal.

## Ce s-a întâmplat, după rânduri
| Ora | Ce | Unde |
|---|---|---|
| 10:29:21 | lista pornește, ceasul de siguranță 60 min (capătul 11:29:21) | `1144` r. 11 |
| 10:29:22 | „in lucru (inceput): test-placa --ram-vram --stare-ram”; **apoi niciun rând** | `1144` r. 18 |
| ~10:29:32 | „gpu recupereaza” trecut (I4 … I6 pregătire: ok), la ~627-637 s de la pornire | `gpu-jurnal-596.txt` (urcat abia la 11:44:10) |
| 10:40 → 11:22 | 5 ture `agent veghe`: proba „în desfășurare”; în jurnal „doar mesaje informative de la placa video, aceleași scrieri repetate”; memoria folosită ~3,7 GiB și heap ~0,7 din 2,5 GiB, **neschimbate 42 de minute** | `agent-20261224.txt` r. 298-337 |
| 11:22 → 11:56 | nicio tură (ar fi venit ~11:32) | același fișier, r. 337 → 346 |
| 11:43:55 | pornire nouă (325 s la 11:49:20) → INTRERUPT găsit la 11:43:57 | `1144` r. 22; `ciclu-20261224-1149.txt` r. 33 |

Golul 11:29 → 11:43 (repornire, Windows, apoi Q-24) e în `placa/coada-os-amanate.md` („a repornit singur în Windows (~11:30)”): se potrivește cu ceasul.

## Drumul în cod, de la „in lucru” la primul rând „pe parcurs”
| # | Constatare | Fișier și rând | Cât de sigur |
|---|---|---|---|
| B-1 | **Proba nu are niciun rând „pe parcurs”.** Rândurile probei se strâng în memorie (`lines`) și ajung în raport abia la capătul testului pe placă. `auto::progress` e chemat doar din antrenarea #513 (`gpu_i14.rs` 13751, 17920, 19959-20014, 20160, 21346-21349); în `state_ram_probe` (4168-4370) și `state_ram_run` (4671-5045) nu e niciun apel. Rândul din raport promite „randurile `pe parcurs` de mai jos vin cat ruleaza” (`auto.rs:294`), dar pentru proba aceasta nu vine niciunul. | `auto.rs:51-61, 294`; `gpu_i14.rs:3547-3554` | **sigur** (căutat de două ori) |
| B-2 | **Ceasul nu e împins de probă.** `push_safety_clock` e doar în #513 (`gpu_i14.rs` 15548, 20023, 20118); `board_start` îl împinge la cel mult 20 min de acum (`auto.rs:753-756, 810`), mai puțin decât cele 60 din listă. Deci repornirea era la 10:29:21 + 60 min, oricât lucra placa. | `auto.rs:1151-1166` (firul ceasului: `reboot`) | **sigur** |
| B-3 | **O placă înțepenită nu tace o oră.** Fiecare trimitere așteaptă cel mult 2 s (`WAIT_US`, `gpu_i10.rs:56`; așteptarea în `gpu_i11.rs:395`); dacă placa nu termină, proba scrie „NU A TERMINAT … proba oprita, fara reincercare” și se încheie (`gpu_i14.rs:4305-4310`). Golirea TLB are 100 ms (`vram_window.rs:61` în Cyber-GPU). | cele de alături | **sigur** |
| B-4 | **Buclele de pe procesor se termină toate:** urcarea arenei (`while off < used`, bucata > 0), citirea înapoi (`hash_vram`), luarea paginilor stării (`state_ram_pages`: la refuz înjumătățește, la o pagină se oprește). Niciuna nu poate merge la nesfârșit. | `gpu_i14.rs:4618-4640, 4930-4944, 4987-5007` | probabil (o dată, atent) |
| B-5 | **Proba merge fără „rutina” jurnalului.** `set_routine` (rândurile de rutină ținute în memorie) e pus doar la generare și la #513 (`gpu_i14.rs:3190, 14278, 18247`); aici fiecare rând (mutarea ferestrei VRAM, golirea TLB, soneria, notele) e scris pe loc: `info!` (ecran + port serial) și o scriere cu sincronizare (`gpu_i6.rs:275-300`). Pe calculatorul acesta un astfel de rând costă ~0,72 ms (MĂSURAT: `gpu-jurnal-594.txt` r. 2000-2030, rânduri la 0,72 ms una de alta). ~10 rânduri pe trimitere → ~7 ms pe trimitere. Încetinește, dar **nu explică singur** 4 s pe pas. | idem | sigur (lipsa rutinei); probabil (costul) |
| B-6 | **Durata promisă e „~20-25 min de placă (DEDUS)”** pentru: modelul mic 3 × 50 de pași, 12 × 768 (lot 6 × 512 × 4) 3 × 200, 26 × 768 (3 × 512 × 8) 1 × 200 = 950 de pași, plus urcarea arenei și citirea înapoi la fiecare formă. Socoteala mea: la 12 × 768 pasul nopții e 273 ms (`HARTA-PAS.md`), plus V / m, v pe legătură și trimiterile mici ale probei ≈ 0,3-0,6 s → 600 de pași ≈ 3-6 min. | `ciclu.rs:4560`; `gpu_i14.rs:124-130` | probabil |
| B-7 | **Memoria arată că 26 × 768 probabil n-a început până la 11:22.** Heap-ul mapat a stat la 2,5 GiB; la 26 × 768 imaginea arenei cere mult mai mult (codul spune că numai zerourile lui g sunt 790 MB, `gpu_i14.rs:4985`), deci heap-ul ar fi crescut. Deci modelul mic + 12 × 768 au ținut probabil > 40 de minute (10:40 → 11:22 cu aceleași cifre). | `agent-20261224.txt` r. 300-337 | probabil |

**Unde se poate „bloca” fără să scrie nimic:** oriunde în probă, de la primul rând la ultimul (B-1): nu există un loc anume, ci lipsește orice rând pe drum. Din B-3 și B-4,
o oprire adevărată fără nicio eroare scrisă e puțin probabilă; din B-6 și B-7, proba a fost de 5-10 ori mai lentă decât socoteala. **De ce, nu se vede din citire.**

## Sesiunea de ecran la distanță (pornită la 10:29:49, la 27 s după probă)
- Ce face (citit): de până la ~14 ori pe secundă ia o copie a ecranului **din copia din RAM** (`framebuffer.rs:229-244`), sub lacătul consolei
  (`console.rs:233-247`, `capture_rgb` la 312-317), apoi o compară și o trimite pe alt fir (`telecomanda.rs:723-755`). Controlul e refuzat cât placa e ocupată (antetul fișierului).
- Legătura posibilă cu proba: fiecare rând de jurnal al probei (B-5) trece prin `info!` → consolă → **același lacăt**. Lacătul se ține cu întreruperile pornite și cel care îl ține
  poate fi scos de pe procesor („others wait until it runs again”, `console.rs:234-235`). Deci un rând poate aștepta cât durează o copie a ecranului (câțiva ms) sau o tură a planificatorului (10 ms,
  `sched/mod.rs:1-3`). **Încetinește rândurile, nu le oprește;** placa nu e atinsă (doar citiri din RAM). Probabil fără legătură cu tăierea; cel mult o parte din încetineală, nemăsurată.
- Primele 30 de secunde: la 10:29:49 lanțul era la pornirea plăcii, care a trecut (activitatea canalului de lucru 10:40-11:22). Probabil nimic de văzut aici.

## Propuneri (în cuvinte; prin centru → cyber-universe)
- **P1 (înainte de reluare):** proba M-1 să scrie rânduri `pe parcurs` (prin `auto::progress`): la începutul și sfârșitul fiecărei forme (forma, ora, heap-ul) și la fiecare 25 de pași
  (pasul, timpul plăcii și timpul ceasului de perete al pasului). Fără ele, o reluare care trece de ceas lasă iar un raport gol. Ceasul **să nu** fie împins de probă: trebuie să rămână plafonul.
- **P2:** reluarea cu `ceas 120` (maximul, `auto.rs:38`, `MAX_MINUTES`) și, ca să nu riște totul pe un rând, proba tăiată în două rânduri de listă dacă OS-ul o permite (modelul mic + 12 × 768; apoi 26 × 768).
- **P3:** în bucla pașilor probei, rutina jurnalului ca la #513 (`set_routine` + `GenHold`, `gpu_i14.rs:18246-18247`), ca proba să măsoare pasul, nu jurnalul.
- **P4:** o pornire fără sesiune de ecran în primele minute nu e necesară pentru diagnostic: rândurile din P1 (timpul plăcii față de timpul de perete) arată singure dacă se pierde timp pe procesor.

## Ce aștept la reluare (scris înainte; nu schimb)
- Cu P1: timpul de perete al pasului la 12 × 768 **de cel puțin 3 ori** timpul plăcii; diferența pe procesor (trimiteri, jurnal, citiri), nu pe placă.
- Biții: V și m, v în RAM **aceiași** cu starea pe placă la modelul mic și la 12 × 768 (codul pune aceleași operații, doar în alt loc).
