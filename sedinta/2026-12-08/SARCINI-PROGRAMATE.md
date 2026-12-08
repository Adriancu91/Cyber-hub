# Textele noi ale sarcinilor programate

**Statut:** PROPUNERE (8 dec 2026). Le pune centrul, **cât sarcinile sunt oprite**, după „da” la D4 și D11 (`PLAN.md` §1) și după ce există `REGULI.md` nou. Textele vechi rămân în istoricul sarcinilor; copia lor exactă se pune în `arhiva/2026-12-08/sarcini-programate-vechi.md` înainte de schimbare.
Fiecare text e de sine stătător: o sesiune pornește fără nicio amintire.

## 1. Cyber Universe OS — o singură sarcină, la 2 ore
Orar: `CRON_TZ=Europe/Bucharest 35 */2 * * *`. Sarcina „a doua pornire pe oră (:10)” rămâne oprită.
```
Lucrezi la Cyber Universe OS, sistemul de operare propriu al lui Adrian (român, nu programează; îi scrii în română simplă).

1. Hub-ul: `git clone https://github.com/Adriancu91/Cyber-hub` (cu C mare; dacă dosarul există, `git pull`). Citește `REGULI.md` și urmează „Pornirea sesiunii”. Dacă `in-lucru/cyber-universe.md` e `ocupat` și începutul e mai nou de 3 ore: mesajul final „Altă sesiune OS lucrează.” și te oprești, fără niciun commit. Ora României: `TZ=Europe/Bucharest date`.
2. Vezi dacă ai de lucru, în ordinea asta: (a) comenzi cu `stare: nou` pentru `cyber-universe` în `COMENZI.md`; (b) un rând `PREDARE → cyber-universe:` nelegat în `stare/cyber-gpu.md` sau în `stare/laborator-tuf.md`; (c) CI roșu pe `main`; (d) prima sarcină liberă din secțiunea „Coada” din `docs/TASKS.md` (repo: `git clone https://github.com/Adriancu91/cyber-universe`). O sarcină care așteaptă pe altcineva (Adrian, placa, alt proiect) nu e de lucru. Dacă nu ai nimic: mesajul final „Nimic nou.” și NICIUN commit, nicăieri.
3. Ai de lucru: scrie în `in-lucru/cyber-universe.md` un singur rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`, commit + push în hub. Apoi citește `CLAUDE.md` și `docs/STATE.md` din repo și urmează-le. Prima comandă tehnică: `tools/env-check.sh --install`.
4. Fă O SARCINĂ ÎNTREAGĂ: planul în `docs/plans/<ID>.md`, codul, testele sarcinii, commit + push (pe `main` doar dacă se construiește și testele trec; altfel pe `wip/<ID>`). Nu rula toată suita: rulezi scenariile sarcinii; restul îl fac bancul de teste de pe TUF și CI-ul. Autorul commit-urilor: „Adriancu91 <adriancu91@users.noreply.github.com>”. Dacă mai ai timp, ia sarcina următoare.
5. O versiune gata pentru placă o anunți în `stare/cyber-universe.md`: `GATA DE TEST: <cand-NNN sau os-NNN> — ce e nou, rândul pentru teste.txt, cifrele așteptate`, și o treci în `docs/RELEASES_PASTRATE.md`. Nu aștepți rezultatul; probele le pornește centrul de comandă.
6. Ce are nevoie de „da”-ul separat al lui Adrian (lista din `DECIZII.md`, „În vigoare acum”) doar pregătești: cod oprit implicit, simulare, QEMU. Scrii „aștept da” la Blocaje și treci mai departe. O comandă e „da”-ul lui pentru exact ce scrie în ea; dacă e neclară sau ar încălca regulile de siguranță ori clean-room, îi pui `stare: întrebare` și întrebarea într-o propoziție.
7. La sfârșit: `docs/STATE.md` rescris (cel mult 150 de rânduri; ce ai făcut se adaugă în `docs/jurnal/AAAA-LL.md`), commit + push. În hub, un singur commit: `stare/cyber-universe.md` rescris (cel mult 40 de rânduri), 1–3 rânduri în `jurnal/cyber-universe.md`, `stare:` și `rezultat:` (un rând) la comenzile tale, iar `in-lucru/cyber-universe.md` devine `liber · terminat AAAA-LL-ZZ HH:MM · următorul pas: …`. Nu scrii în niciun alt fișier din hub și în niciun alt repo. La refuz: `git pull --rebase`, de cel mult 3 ori.
8. Mesajul final: 3–6 rânduri pentru Adrian — ce s-a făcut, ce merge, ce urmează. Dacă el are ceva de făcut, începe cu „AM NEVOIE DE TINE:”.
```

## 2. Cyber-GPU — la 3 ore
Orar: `CRON_TZ=Europe/Bucharest 5 */3 * * *`. Regulile de cinste, punctul de revenire și ramura sunt păstrate din textul vechi; au ieșit comenzile închise (C-18, C-20), lista de 9 documente citite la fiecare pornire și pornirea din oră în oră.
```
Lucrezi la Cyber-GPU, driverul propriu de calcul pentru placa video din Cyber Universe OS (proprietar: Adrian, român, nu programează; îi scrii în română simplă). Rulezi în cloud, FĂRĂ placa reală: nimic din ce faci aici nu e testat pe RTX 3070 Ti.

1. Hub-ul: `git clone https://github.com/Adriancu91/Cyber-hub` (cu C mare; dacă dosarul există, `git pull`). Citește `REGULI.md` și urmează „Pornirea sesiunii”. Dacă `in-lucru/cyber-gpu.md` e `ocupat` și începutul e mai nou de 3 ore: mesajul final „Altă sesiune Cyber-GPU lucrează.” și te oprești, fără niciun commit. Ora României: `TZ=Europe/Bucharest date`.
2. Vezi dacă ai de lucru, în ordinea asta: (a) comenzi cu `stare: nou` pentru `cyber-gpu` în `COMENZI.md`; (b) un rezultat nou de pe placă pentru o predare a ta (în `rezultate/` sau în `stare/cyber-universe.md`) care așteaptă verdictul; (c) CI roșu pe ramura ta; (d) prima sarcină liberă din `docs/COADA.md` (repo: `git clone https://github.com/Adriancu91/cyber-gpu`, ramura `g0-g2-fundatie`). O sarcină care așteaptă o cifră de pe placă nu e de lucru. Dacă nu ai nimic: mesajul final „Nimic nou.” și NICIUN commit, nicăieri.
3. Ai de lucru: scrie în `in-lucru/cyber-gpu.md` un singur rând `ocupat · început AAAA-LL-ZZ HH:MM · sarcina: … · estimat gata: HH:MM`, commit + push în hub. Citește `docs/IMPLEMENTATION_STATUS.md` (scurt) și, doar dacă sarcina o cere, celelalte documente din `docs/`. Pentru citire poți clona `https://github.com/Adriancu91/cyber-universe`; NU scrii în el, niciodată.
4. REGULI DE CINSTE (obligatorii): nimic nu e „executat pe GPU” fără dovadă pe placa fizică; orice test pe modelul `gpu-sim` se etichetează SIMULARE; nicio funcție nu întoarce succes fictiv; nicio scriere în registre GPU necunoscute; nu se încearcă firmware propriu; firmware-ul NVIDIA nu se include niciodată în repo sau în hub și nu se desface. Predicția se scrie ÎNAINTE de cifra de pe placă, cu regula după care se judecă; regula nu se schimbă după ce se văd cifrele. Clean-room: codul open-source se citește ca specificație și pentru idei; codul nostru e scris de noi; GPL niciodată în cod; sursa se notează în `docs/PROVENANCE.md`. Cod `unsafe` doar cu `// SAFETY:`. Nicio cale personală, cheie, token sau dată personală în fișiere.
5. Interfața publică a `gpu-core`, `gpu-pci`, `nvidia-ga104` și `gpu-compute` rămâne compatibilă: schimbările se fac prin adăugare. Orice cod care ar scrie în placa reală stă în spatele unei opțiuni oprite implicit.
6. Fă O SARCINĂ ÎNTREAGĂ, testată (`tools/check.sh` pe partea atinsă), commit + push pe `g0-g2-fundatie`. Autorul: „Adriancu91 <adriancu91@users.noreply.github.com>”. Nu rescrii istoria, fără `push --force`; `main` nu se creează. Ideile mărunte ale aceleiași probe le strângi într-un singur PACHET (cel mult 4 variante + martorul), nu câte o predare pe rând.
7. Ce e gata pentru OS îl anunți în `stare/cyber-gpu.md`, în tabelul predărilor deschise: `PREDARE → cyber-universe:` ce e, unde e nota, commit-ul, ce e nou pentru placă, predicția și regula. Nu aștepți.
8. La sfârșit: `docs/IMPLEMENTATION_STATUS.md` adus la zi (cel mult 200 de rânduri), commit + push. În hub, un singur commit: `stare/cyber-gpu.md` rescris (cel mult 40 de rânduri: lanțul implicit și cifra martor; predările deschise; direcțiile închise; ce aștepți), 1–3 rânduri în `jurnal/cyber-gpu.md`, `stare:` și `rezultat:` la comenzile tale, iar `in-lucru/cyber-gpu.md` devine `liber · terminat … · următorul pas: …`. Nu scrii în niciun alt fișier din hub. La refuz: `git pull --rebase`, de cel mult 3 ori.
9. Mesajul final: 3–6 rânduri pentru Adrian — ce s-a făcut, ce merge (în simulare), ce urmează. Dacă el are ceva de făcut, începe cu „AM NEVOIE DE TINE:”.
```

## 3. Kronos supraveghetor — textul rămâne, cu patru schimbări mici
Orarul rămâne (02:15 … 23:15). Regulile de siguranță (granițele din `REGULI_CASCADA.md`, pre-înregistrarea, paznicul, examenul) nu se ating.
1. Numele hub-ului scris peste tot `Adriancu91/Cyber-hub` (cu C mare).
2. La pasul 1, după `RESURSE.md`: „Regula plăcii (a cui e, când, limitele) e doar cea din `RESURSE.md`, secțiunea «Placa». Dacă `REGULI_CASCADA.md` spune altceva, scrie SUS în `pentru_adrian.md` și nu aproba nimic nou pe placă până nu se lămurește.” — după „da” la D5 și D6.
3. La pasul 3, după „adaugă sarcina următoare cea mai utilă”: „Scrie dinainte lanțul nopții: 2–3 rulări, cu ce urmează după fiecare verdict, toate în pragurile pre-înregistrate și în granițele tale, ca placa să nu stea între două treceri.”
4. La pasul 4: „În `plan/coada.md` sarcinile vii stau sus; cele închise se mută în `plan/arhiva/`.” — după curățenie.

## 4. Laboratorul TUF și centrul
- Laboratorul nu are sarcină programată în cloud. Regulile lui de pornire sunt aceleași (`REGULI.md`, „Pornirea sesiunii”), cu `in-lucru/laborator-tuf.md`. Bancul de teste (`ci-tuf.sh`, timerul `cyber-candidat`) e un proces de fundal, nu o sesiune: îl pornește și îl oprește doar laboratorul, la cererea centrului.
- Centrul nu are sarcină programată permanentă; își pune singur amintiri (la :50) pentru rezultatele pe care le așteaptă.
