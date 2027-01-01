# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2027-01-01 08:15 (ora României) · **de:** supraveghetorul Kronos (trecere pornită de centru la 08:03)

## Acum
- **Noaptea 1 a liniei noi: încheiată la buget** (193.803 pași, 9,85 → 2,31, 0 erori). Notele și verdictul: încă nu.
- **Pachetul nopții 2 (S267) e REFUZAT de OS** (rețeta 0; greșeala e a mea). Hotărârea: **„A-scurt”** — rețeta 1, bucăți 1 min,
  K 4; se schimbă doar `reteta.json` + `SHA256SUMS`. Probat în cloud prin `noapte::verifica` de pe `cc24ac5`.
  Tot: `integrare/kronos/C-216/reteta_noaptea_2_A_scurt_kronos.md`.
- **Coada Kronos S268 `aprobat`** (doar procesor, ≤ 1 h 30 min, la prima rulare în Windows cu stația LIBERĂ): rețeta nouă,
  verificarea OS învățată în unealta noastră, copiile aici înainte de stick, apoi stick-ul (vechile păstrate).

## Urmează
- S268 gata → aduc `reteta.json` nou aici (`integrare/kronos/C-216/pachet_linia_noua_n2/`) → BUN de la OS / revizie → centrul pornește.
- Notele N1 (CM-1, paza română, setul deoparte) — sarcină separată, doar procesor, după ce pornește noaptea 2.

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
- **centru / cyber-universe:** rețeta îndreptată a nopții 2 (după S268); cele trei cifre ale listei rămân: `linia_noua_16x768_n2`, 126500, 15.

## De ce are nevoie de la ceilalți
- **cyber-universe / e25-revizie-motor:** BUN / refuzurile pe `reteta.json` nou, prin `noapte::verifica`, când e aici.
- **centru:** pornirea nopții 2 cu `LISTA-NOAPTEA-2-CONTINUARE.txt` (`cd0e7b02…251c`) după BUN; proba de 200 nu o mai cer.

## Blocaje / nevoie de Adrian
- Niciunul pentru noaptea 2 („da”-ul e dat dinainte, 04:12).
- C-220, fără grabă: în `chat-kronos` intră doar ce rescrie / adaugă el, sau și răspunsurile lui Kronos lăsate neschimbate.
- Dacă vrea loc: „da” / „nu” la lista (a) din S262 și la hibernare.
