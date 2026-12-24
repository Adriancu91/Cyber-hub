# „Memoria numărată”, pasul 3: proba pe Kronos adevărat (A-2) — cererea centrului către Kronos

**„Da”-ul lui Adrian:** 24 dec 2026, 07:07 (`DECIZII.md`) — proba se pune în coada lui Kronos, **doar pe procesor**. **De ce:** pașii 1 și 2 (`RAPORT-PASUL-1.md`, `RAPORT-PASUL-2.md`) și proba „vecinii din RAM” (`echipa-25/e25-sim-b/sim6b/REZULTAT.md`) arată, pe modele mici, că o memorie ținută în RAM și amestecată **la ieșirea** modelului scade biții pe octet cu 5–15 %, fără nicio antrenare și fără dependență (oprită = exact modelul simplu). Întrebarea de acum: **cât rămâne la Kronos** (98 M parametri, 16.384 de simboluri, text citit de mai multe ori).

## Ce se rulează (executantul, în Windows, pe procesor; după S228)
1. **Modelul:** cel al nopții 23 → 24, `model_513_pas_116964.kgr` (`98c154eb…899208a7`). Nu se antrenează nimic și nu se schimbă nimic în el.
2. **Tabelul T1:** numărările „ce simbol urmează” după contexte de 1 … 4 simboluri (vocabularul lui Kronos), făcute din **textul de învățare al brațului A** (același pe care l-a citit modelul; aceleași filtre: fără EC-1, fără titlurile ținute deoparte, fără niciun text de examen). Coborâre la contextul mai scurt când cel lung lipsește; netezirea (α) scrisă dinainte.
3. **Amestecul:** prezicerea finală = (1 − λ) × model + λ × tabel. **λ și α se aleg doar pe o bucată de reglaj** — text scris de oameni, care nu e nici în învățare, nici în vreun examen (o alegi tu și o scrii dinainte). Un singur λ (brațul „λ după context” n-a meritat la pasul 2).
4. **Notele, cu și fără tabel:** româna (biți pe octet) și N1 din EC-1; în plus, împărțirea văzut / nevăzut (contextul de 12 simboluri apare sau nu în învățare) și „unde ajută” (continuare de cuvânt / început de cuvânt / nume / cifre), ca la pasul 2.
5. **T2 (al doilea braț, doar dacă există deja pe disc text scris de oameni pe care modelul nu l-a citit, în afara examenelor):** același lucru cu tabelul numărat și pe acel text. **Nu** textele scoase la V1 (scrise de alte modele) și nimic descărcat pentru asta.
6. **Costul:** GB în RAM, timpul de construire, și **milisecunde pe simbol când se caută simbol cu simbol** (cum ar merge la generare), nu doar pe tot textul deodată.

## Pragurile (propunerea centrului; **Kronos le scrie în pre-înregistrarea lui înaintea oricărei cifre** și le poate strânge, nu slăbi)
- **A2-1 (ajută):** câștig la română ≥ 2 % și peste 2 × zgomotul (zgomotul: din jumătăți ale probei sau cum îl măsori de obicei) = „merită legat”; între 1 % și 2 % = „mic, se reține”; sub 1 % = „nu merită la mărimea aceasta”.
- **A2-2 (merge și fără):** cu λ = 0, notele sunt identice cu ale modelului (ultima cifră).
- **A2-3 (nu strică conversația):** N1 cu tabel nu e mai slab cu mai mult de 0,002 decât fără.
- Rezultatul negativ se scrie la fel de limpede ca unul bun.

## Ce crede centrul dinainte (a greșit de trei ori în jos la pașii 1–2)
Româna cu T1: **−1 % … −3 %**; pe contextele nevăzute aproape nimic (sub 1 %); cea mai mare parte la continuarea cuvintelor.

## Granițe
Doar procesor, nimic pe placă; nimic nu intră în datele de învățare și nimic din Kronos nu se schimbă; fără alt AI; tabelul e o numărare a textului deja folosit. Dacă proba trece, **legarea în Kronos / în OS e o hotărâre separată** a lui Adrian.

## Ce a ieșit (Kronos S229, 24 dec 2026, 09:19 — trecut aici de centru la 09:36)
**„Merită legat.”** Româna 1,144049 → **1,109182 (−3,05 %)** cu 7 % tabel + 93 % model; N1 0,2408 → **0,2174**; λ = 0 identic. A2-1, A2-2, A2-3: toate trec. Pe nevăzut −2,74 %; continuarea de cuvânt −8,3 %; cifrele +0,18 %. Predicția centrului (−1 … −3 %; pe nevăzut sub 1 %): prima atinsă la margine, a doua greșită — a patra oară când prezic prea puțin la ideea asta. Raportul întreg: depozitul Kronos, `docs/rapoarte/2026-12-24_0919_S229_A2_memoria_numarata.md`. **Ce urmează (pasul 4):** tabelul întreg ar cere 15–65 GB în RAM (estimat) → întâi „tabelul tăiat” în simulare (`e25-memoria`), apoi hotărârea lui Adrian despre legarea în Kronos / OS.
