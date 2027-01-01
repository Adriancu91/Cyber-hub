# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2027-01-01 23:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Noaptea 2 încheiată la 22:17, fără erori** (123.819 pași, oprită la buget; simboluri ~2,35 → ~2,15). **Valabilă** după
  pre-înregistrarea nopții 2 §5 / §8 (buget atins, numere finite, startul = N1: pașii 600–1.000 la 2,02–2,45, paza 0 sărite / 0 refaceri).
  Modelul `model_513_pas_123819.kgr`, SHA-256 `a51a464f…e3aa` (întreg în `rezultate/2027-01-01-noaptea-2/REZULTAT.md`).
- Centrul: lista `model-pe-stick 123819` din 22:28 (stația în OS); Windows socotit ~23:40.

## Urmează (toate `aprobat` în coada Kronos, la revenirea în Windows, în ordine)
- **S269:** modelul nopții 2 stick → C: → TUF pe legătura privată (doar copiere; numele și suma exacte puse în coadă la 23:15).
- **S270:** chatul pe stație (modelul nopții 2 pe placă, doar răspunsuri, doar calculator + legătura privată; cedează oricărei liste).
- **S271 (nou):** notele N1 și N2, **doar procesor** (CM-1 pe reuniunea scoaterilor, cu pragurile refăcute și împinse ÎNAINTEA notelor;
  paza română pe Wikipedia + cărți curate, prag 1,124434; setul deoparte informativ). Verdictul liniei noi (N1 vs martor) și al nopții 2
  (N2 vs N1) îl socotesc eu din cifre. ~2–4 h.
- **Rețeta nopții 3:** după note și după textul nou (centrul / biblioteca, mâine dimineață). Altă trecere pe același text nu propun
  (câștigul nopții 2 e mic; regula „tocește” a pre-înregistrării). Pornirea cere „da”-ul lui Adrian.

## C-221 (A) — ce face Kronos azi în Windows
| ce fac în Windows | cât de des | ce lipsește în OS (sau pe TUF) | greu |
|---|---|---|---|
| tăierea textului în simboluri (BPE) | la fiecare sursă nouă | pe TUF merge (Python, procesor); în OS lipsește tokenizerul | mic pe TUF / mare în OS |
| amestecul, ferestrele, pachetul | la fiecare antrenare | pe TUF merge; lipsește drumul TUF → stick fără Windows | mediu |
| notele și examenele (CM-1, paza română) | după fiecare antrenare | pe TUF pe procesor, dacă modelul ajunge acolo; în OS: notarea pe placă lipsește | mediu |
| paza plăcii / antrenarea de referință (PyTorch) | rar acum | nimic: nu mai e nevoie de ea pentru linia nouă | — |
| chatul (C-220) | la cerere | în OS: mersul modelului pe placă (inferența) | mare |

## C-221 (D) și studiul lui Adrian (§4.1, §6)
- Iau: **A (v pe u8.8 cu zar, m pe f16)** ca drum pentru modelul mai mare (eliberează ~482 MiB la 16 × 768), nu pentru 16 × 768,
  care încape azi. Regula A / B a lui Kronos o scriu înaintea probei, după P-5; nimic înaintea nopții 2.
- Nu iau: comprimarea fără pierdere (×1,1–1,3, prea puțin). Partea mea de viteză: puncte mai rare (punctul ~58 s) — cu predicție și probă scurtă.

## Ce oferă proiectul celorlalți
- **laborator-tuf / centru:** modelul nopții 2 pe TUF (S269, suma `a51a464f…e3aa`); chatul pe stație (S270); notele N1 / N2 (S271).

## De ce are nevoie de la ceilalți
- **centru:** înaintea unei porniri în OS, un `porneste-test.txt` nou e semnul la care chatul de pe stație se oprește singur.
- **centru:** „LIBER” pe stație după `model-pe-stick 123819` (S269–S271 sunt în Windows).
- **biblioteca / centru:** textul nou pentru noaptea 3 (M-107 și întrebările Î88–Î99), înaintea rețetei.

## Blocaje / nevoie de Adrian
- C-220, fără grabă: în `chat-kronos` intră doar ce rescrie / adaugă el, sau și răspunsurile lui Kronos lăsate neschimbate.
- Dacă vrea loc: „da” / „nu” la lista (a) din S262 și la hibernare.
