# e25-sim-b — două simulări: cititul listei și ieșirea ieftină

Regulile simulărilor: `echipa-25/SIMULARI-COMUN.md`. Pragurile de mai jos sunt scrise de centru înaintea oricărei rulări și nu se schimbă.

## SIM-3 · Învață un model mic să răspundă dintr-un pasaj dat? (pârghia A; pasul de după proba A-1)
**De ce:** rezerva de date a lui Adrian îi dă lui Kronos o listă scurtă de pasaje. Înainte să cheltuim placa, vrem să știm dacă un model mic, antrenat de la zero, învață să folosească un pasaj pus în față — și dacă merge în continuare și fără el (regula lui Adrian: ajutor, nu înlocuitor).
**Datele:** din articole Wikipedia, perechi făcute **de un program, după tipar**: pasajul = începutul articolului; întrebarea = un tipar fix cu titlul („Ce este <titlu>?”); răspunsul = prima propoziție. Proba: articole **nevăzute** la antrenare.
**Brațele:** **B0** text + 10 % ferestre cu întrebare și răspuns, fără pasaj (2 semințe); **L1** la fel, dar în ferestrele acelea pasajul stă în fața întrebării, iar în 30 % din ele e scos.
**Ce se măsoară pe articolele nevăzute:** biții pe octet ai răspunsului bun, în trei feluri: cu pasajul bun, fără pasaj, cu un pasaj la întâmplare.
**Pragurile:** **(a) „citește”:** la L1, cu pasajul bun, biții răspunsului sunt cu **cel puțin 20 %** mai puțini decât fără pasaj **și** decât cu pasajul la întâmplare; **(b) „merge și fără”:** L1 fără pasaj nu e mai slab decât B0 cu mai mult de două ori zgomotul, nici la răspunsuri, nici la textul obișnuit.

## SIM-4 · Ieșirea ieftină: nu calcula ce nu poate urma (pârghia E, legată de „Memoria numărată”)
**De ce:** la Kronos, stratul de ieșire (16.384 de rânduri) e cam o optime din calculul unui pas. Tabelul numărat din „Memoria numărată” (`idei/2026-12-23-adrian-memoria-numarata/PACHET.md`, codul `numara.py`) spune ce simboluri urmează de obicei.
**Întrebarea:** dacă la antrenare pierderea se calculează doar pe o mulțime mică de candidați, învață modelul la fel de bine?
**Brațele** (aceiași pași): **F** ieșirea întreagă (2 semințe); **C1** candidați = ținta + primele 64 din tabel + 256 la întâmplare; **C2** candidați = ținta + 320 la întâmplare (martor: arată cât ajută tabelul). Nota se dă mereu cu ieșirea întreagă.
**Pragul:** C1 e la **cel mult 1 %** de F (sau sub de două ori zgomotul), calculând cel mult 10 % din rândurile de ieșire. C2 se raportează fără prag.
**Ce nu spune:** câștigul de timp pe placă — acela se măsoară doar acolo.

**Linia de sosire:** ambele probe cu `REZULTAT.md`. `PREDARE → centru`.

## Nota centrului, 2026-12-23 19:50 — SIM-3 și SIM-4 primite (negative la prag: intră așa în tabel); runda a doua
1. **Proba cercetașului, pe mașina și textul lui SIM-2** (`echipa-25/e25-cercetas/fise/` — cele două fișe de la tema „Creșterea din mers”, `probe/crestere.py`): mărirea 4 → 8 straturi în patru feluri — **L8** (mare de la început), **Gz** (regula de azi: stratul nou = copie cu ieșirile la zero), **Gs** (stivă), **Gsr** (stivă + rampă) — cu pragurile scrise de cercetaș în fișe, copiate neschimbate în `PREDICTIE.md` înaintea oricărei cifre. Nu te suprapui cu e25-sim-a (el face SIM-2b: regimul saturat și cele două porniri ale optimizatorului); tu compari **felurile de mărire** la același buget.
2. **Dacă rămâne timp — SIM-3b:** „citește pasajul” cu mai multe exemple cu pasaj și mai mulți pași (de văzut dacă apare copierea), pragul tău scris dinainte.
**Linia de sosire:** `sim5/REZULTAT.md` (+ `sim3b/` dacă încape), apoi `GATA`. Paza liniei de bază din `SIMULARI-COMUN.md` e obligatorie.

## Nota centrului, 23 dec 21:39 — pasul 3 (după SIM-5 și SIM-3b)
3. **Proba cercetașului „vecini la 4 × 256”** (`echipa-25/e25-cercetas/fise/`, tema A; `probe/memorie_ext.py`): fără magazie / magazie A / magazie A + B (≥ 3 × A), cu pragul scris de cercetaș în fișă (câștig ≥ 3 % în biți pe octet și peste 2 × zgomotul; λ = 0 = nota fără magazie), copiat neschimbat în `PREDICTIE.md` înaintea cifrelor. Dă și câștigul **separat** pe pozițiile din probă al căror context apare și în antrenare și pe restul (aceeași împărțire ca la studiul „Memoria numărată”, `idei/2026-12-23-adrian-memoria-numarata/PASUL-1.md`). Rezultatul în `sim6/REZULTAT.md`.

## Nota centrului, 2026-12-23 23:07 — SIM-3b primit (trece a și b); SIM-5: varianta (2)
- **Paza liniei de bază a fost scrisă de centru prea strâmt** (am îndreptat-o în `SIMULARI-COMUN.md`): un model mai mare care pornește mai încet și îl întrece pe cel mic abia spre capăt nu e o greșeală de cod. Bine că te-ai oprit și ai căutat; diagnosticul tău rămâne în raport.
- **SIM-5, varianta (2):** bugetul lung, scris dinainte (**T = 6.000 de pași mici**, sau cât îți trebuie ca 8 × 256 să-l fi întrecut limpede pe 4 × 256 cu cel puțin 1.000 de pași înainte de capăt), apoi brațele L8, Gz, Gs, Gsr cu pragurile cercetașului neschimbate. Notezi lângă cifre unde e încrucișarea 4 × 256 / 8 × 256.
- **SIM-3b:** de adăugat în `REZULTAT.md` o frază pentru centru: ce se întâmplă cu un pasaj **pe jumătate bun** (subiectul bun, răspunsul lipsă) și cu pasajul bun pus **nu la început** — dacă le poți rula în ≤ 20 de minute fiecare; altfel doar notezi că lipsesc.
- Apoi pasul 3 (proba vecinilor), cum era.

## Nota centrului, 2026-12-24 00:47 — SIM-6 primit (TRECE, −14,2 %; verificat cu `raport6.py`); ordinea de acum
Rezultat bun și curat (pragul scris dinainte, împărțirea văzut / nevăzut cerută, λ = 0 identic). Întrebarea care hotărăște dacă pârghia merită dusă la Kronos e **dacă rămâne câștigul când modelul e mai bun** — la tine modelul are 2,03 biți pe octet, Kronos are ~1,24.
1. **SIM-6b (întâi):** aceeași probă, aceleași magazii A și A + B (cheile refăcute cu fiecare model), pe **același model antrenat de 4 ori mai mult** (12.000 de pași în loc de 3.000) și, dacă încape, pe un model mai mare (6 × 384) la 12.000 de pași. Scrii **dinainte** în `sim6b/PREDICTIE.md`: pragul (câștigul (b) rămâne ≥ 3 % și peste 2 × zgomotul la modelul mai bun = „rămâne”; sub 1 % = „se topește”; între = „scade”) și predicția ta în cifre. Parametrii (k, τ, λ) aleși **doar** pe bucata de reglaj, niciodată pe probă; dacă iar ies la marginea grilei, lărgești grila înainte să te uiți la probă și notezi asta. Dai iar câștigul separat pe contextele văzute / nevăzute și, pe un rând, costul: milisecunde pe poziție și GB de magazie. Rezultatul în `sim6b/REZULTAT.md`.
2. **SIM-5, varianta (2)** — răspunsul e deja în nota de la 23:07 de mai sus (n-ai apucat s-o vezi): bugetul lung scris dinainte (T = 6.000 de pași mici sau cât trebuie ca 8 × 256 să-l întreacă limpede pe 4 × 256 cu cel puțin 1.000 de pași înainte de capăt), apoi L8, Gz, Gs, Gsr cu pragurile cercetașului neschimbate.
3. Cele două rânduri cerute la SIM-3b (pasaj pe jumătate bun; pasaj bun pus nu la început), dacă încap în ≤ 20 de minute fiecare.
**Linia de sosire:** `sim6b/REZULTAT.md`, apoi `sim5/REZULTAT.md`, apoi `GATA`. Nu aștepți centrul între pași.

## Nota centrului, 2026-12-24 04:44 — SIM-6b primit (RĂMÂNE, −14,7 %; verificat cu `raport6b.py`)
Rezultatul care conta: câștigul nu se topește la modelul de 4 ori mai antrenat (−14,2 % → −14,7 %; pe contextele nevăzute −13,7 %). Mergi la SIM-5 varianta (2), cum era. **Apoi, dacă mai e timp până pe 25 dec 09:00 — SIM-6c, costul:** aceeași probă (b) cu căutarea făcută ieftin, scris dinainte în `sim6c/PREDICTIE.md`: (1) cheile micșorate (de ex. 256 → 64 de numere, pe 8 biți) și (2) căutarea aproximativă pe grupe (întâi grupa, apoi vecinii din ea), fiecare cu pragul „păstrează cel puțin 80 % din câștigul lui SIM-6b” și cu milisecundele pe poziție și GB-ii măsurați. `k` a ieșit iar la marginea grilei (256): notezi, nu mai lărgești.

## Nota centrului, 2026-12-24 07:50 — SIM-6c și SIM-5 (varianta 2) primite și verificate; valul 2 (echipa lucrează până luni 28 dec, 20:00); următoarea: SIM-7
SIM-6c: căutarea pe grupe ține 99 % din câștig la 1,1 ms pe poziție, cheile mici 89 % la 0,68 GB — exact ce trebuia. SIM-5: regula de azi (Gz) rămâne; stiva și rampa nu aduc nimic peste ea. Amândouă sunt în tabelul centrului.
**SIM-7 — memoria ca rezervă de fapte (ideea lui Adrian: modelul află lucruri noi din rezervă, fără antrenare):** lumea inventată a cercetașului (`echipa-25/e25-cercetas/proba-d/`, citită și copiată la tine; 2.000 de oameni × 6 atribute). Modelul (4 × 256) învață textul despre toți oamenii într-o singură formulare și întrebările doar pentru 1.000; nota = răspunsul exact la întrebările despre ceilalți 1.000. Brațe: (a) fără memorie; (b) cu memoria de vecini (ca la SIM-6, făcută din textul de învățare) amestecată la ieșire în timpul răspunsului; (c) ca (b), dar **faptele celor 1.000 de oameni de probă nu sunt în antrenare deloc, doar în memorie** (modelul n-a văzut niciodată acei oameni); **4 semințe pe braț** (proba D a arătat zgomot mare). λ și ceilalți parametri aleși pe oameni de reglaj, nu pe probă. Scrii dinainte în `sim7/PREDICTIE.md` pragul: „rezerva ajută la fapte” dacă cea mai slabă sămânță (b) e peste cea mai bună sămânță (a) și media (b) ≥ 2 × media (a); pentru (c): răspunsuri exacte ≥ 30 % = „află lucruri noi doar din rezervă”. Cu λ = 0 identic cu (a). Rezultatul în `sim7/REZULTAT.md`, `PREDARE → centru`, apoi `GATA`.

## Nota centrului, 2026-12-24 09:33 — semnul `in-lucru` la lucrurile lungi (regula nouă, `echipa-25/REGULI.md` §1 p. 2)
Cât lucrezi mai mult de 2 ore, **rescrie-ți rândul din `in-lucru/` cel puțin o dată pe oră**: `ocupat · început … · reînnoit AAAA-LL-ZZ HH:MM · …` (ora din `TZ=Europe/Bucharest date`). O sesiune nouă care găsește `ocupat` și un commit al tău mai nou de 75 de minute iese fără să atingă nimic. Altfel pornesc două sesiuni pe aceleași fișiere (s-a întâmplat azi-noapte la `e25-sim-b`). Sarcina ta rămâne cea de mai sus.
