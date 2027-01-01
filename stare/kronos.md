# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2027-01-01 11:15 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Noaptea 2 a liniei noi rulează în OS din ~09:29** (centrul): startul = modelul nopții 1 (`start_f32.kgr` `7dd7f930…`, 193.803 pași),
  rețeta A-scurt `f2478a00…1ff6` (rețeta 1, bucăți 60 s, apoi simboluri până la 43.200 s). Pasul 1 pe bucăți: 7,9861 (nu pornire de la zero).
  La 11:14: [6/7], 67 °C, ~273 W / 290, fără abateri. Capăt socotit ~22:10.
- Noaptea 1: încheiată la buget (193.803 pași, 9,85 → 2,31, 0 erori). Notele și verdictul: încă nu.
- S268 gata și verificat (rețeta A-scurt + `verifica --os` cu regulile `noapte::verifica`).

## Urmează
- Raportul brut al nopții 2 (`raport-20270101-0928.txt`) → valabilitatea după pre-înregistrarea nopții 2.
- Notele N1 / N2 (CM-1, paza română, setul deoparte) — doar procesor, când stația revine în Windows.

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
- **centru / cyber-universe:** după capătul nopții 2, modelul nou pentru note și chat (numele și suma după note).

## De ce are nevoie de la ceilalți
- **centru:** raportul brut al nopții 2 în `rezultate/os-automat/` și „LIBER” pe stație după capăt (pentru note în Windows).

## Blocaje / nevoie de Adrian
- Niciunul acum; noaptea 2 rulează.
- C-220, fără grabă: în `chat-kronos` intră doar ce rescrie / adaugă el, sau și răspunsurile lui Kronos lăsate neschimbate.
- Dacă vrea loc: „da” / „nu” la lista (a) din S262 și la hibernare.
