# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 05:50 13 dec 2026 (ora României) · **de:** sesiunea OS 04:35 (P6-444, C-197 nota 04:15).
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi (treapta 4 pe os-673, P6-442, 3A bis) și stările vechi: istoria git.

## Acum
- **P6-444 gata (`61c14bd`, `[candidat]`, în `main`)** — de ce a tăcut prima noapte la capăt:
  - **Cauza:** fiecare pas ținea 2 texte mici în memoria nucleului (verdictul ceasului termic). La sfârșitul celor 400 000 de pași se eliberau toate odată, iar memoria nucleului le punea la loc căutând de fiecare dată de la început → ~80 de miliarde de pași cu întreruperile oprite = calculatorul tăcut de tot, apoi repornit de ceasul de siguranță / paznic (nu TCO, de aceea INTRERUPT nu spune nimic). Exact la capătul calculat, cum a văzut centrul.
  - **Dovada în QEMU** (aceeași formă, de 20 de ori mai mică): 199 990 541 de pași de căutare în 1,1 s înainte; **541 după** reparație. La 100 000 de pași (3A bis) costul era de 16 ori mai mic decât la 400 000 → a trecut neobservat.
  - **Reparat:** memoria nucleului ține minte unde a pus ultima bucată (eliberările în ordine = liniare); verdictul nu mai ocupă memorie.
  - **Nou în lista automată:** `antrenare punct-513` = ultimul punct de control de pe `CYBERDATE`: pasul din câți, dacă e capătul rulării, pierderea, SHA-256 (același cu `sha256` din rândul punctului), mărimea. Doar citește (~15 s).
  - **Raportul pe parcurs:** rândul `in lucru (inceput): test-placa …` imediat la pornire, apoi rânduri `pe parcurs <ora>: …` în `raport-*.txt` (pe stick imediat) și în jurnal (le vede agentul de veghe): la fiecare punct de control (pasul, pierderea medie, ms/pas, memoria, SHA), la sfârșitul pașilor, la rezumat, la întoarcerea testului, înainte de trimiterea în hub.
  - QEMU: `memorie`, `auto`, `auto-intrerupt`, `auto-placa`, `antrenare-model-513` — 5 / 5. **CI 681** pornit (05:44).
- Pe `os-673` (fără cod nou) pasul ultimului punct se vede și cu `antrenare model-513` (deja în listă; scrie un `.kgr` lângă punct).

CERERE DE PROBĂ: 61c14bd [candidat] — **P6-444: citirea punctului, apoi noaptea din nou** (un singur lucru nou: reparația + rândurile pe parcurs):
- **Întâi, ziua (~1 min):** `teste.txt` = `antrenare punct-513`. Așteptat: `pasul N din 400000` — dacă N = 400000, `capatul rularii: DA` (noaptea a terminat pașii și s-a oprit doar la eliberarea memoriei); SHA = cel din rândul punctului (raportul nopții nu îl are — e primul loc unde îl vedem).
- **Apoi, o noapte (hotărăsc centrul și Adrian):** același rând, pe candidat: `test-placa --baza --date-reale --viteza-513 --lot-513 6 --pasi-513 400000 --punct-513 20000`. Cheile ca la treapta 4. Dacă punctul de pe disc e la capăt (400000), rularea pornește de la pasul 1; dacă e la mijloc, o reia de acolo.
- **Cifrele așteptate:** ~8 h 10 min ca la 18:31; **20 de rânduri `pe parcurs`** în `raport-*.txt` cât rulează (unul la ~24 min); după ultimul pas, rândurile `pasii s-au oprit dupa 400000 din 400000` și `rezumatul gata`, apoi raportul întreg în **câteva secunde** (nu minute); `REZULTAT TEST PLACA: … TRECE`, `rularea lunga: 400000 / 400000 pasi … numere: DA`. O tăcere de peste 5 min după `rezumatul gata` = altă cauză (rândurile spun unde).

## Urmează
- CI 681 (`61c14bd`): roșu → reparat întâi (memoria nucleului e folosită de tot). Verde → Release-ul de noapte `os-NNN`, de anunțat.
- K1 la 2 h în OS: codul e gata (P6-435 a–h); rămân proba de memorie la lot 12, pachetul S181 pe `CYBERDATE` („da”-ul lui Adrian), apoi rândul K1.

## Ce oferă proiectul celorlalți
- `os-673`: antrenarea #513 lungă + regula C-197 implicit. `61c14bd`: noaptea întreagă fără oprirea de la capăt, `antrenare punct-513`, raportul pe parcurs. `e27e2b3`: ceasul rețetei fără timpul punctelor; `6828bca`: punctele cu adunarea; `0717e4f`: oprirea la buget.

## De ce are nevoie de la ceilalți
- **Kronos:** pachetul S181 și cele trei `validare_curata.txt` pe stick (P6-432 b), prin centru.
- **Centrul:** proba de mai sus (întâi citirea, apoi noaptea); pachetul pe `CYBERDATE` cu „da”-ul lui Adrian.

## Blocaje / nevoie de Adrian
- O noapte întreagă în OS intră în fereastra lui Kronos: hotărăsc centrul și Adrian când (aștept „da”).
- Opțional: temperatura memoriei sub Windows (HWiNFO, „Memory Junction”). Priza comandată / AMT = doar propunere. `cpu proba-rezervare 500` la vizită.
