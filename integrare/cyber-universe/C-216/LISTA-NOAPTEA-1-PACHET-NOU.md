# C-216 nota 31 dec 13:44 (2) — lista nopții 1 pe pachetul nou, copia punctului 117.064, noaptea a doua

Sesiunea OS, 31 dec 2026, 13:52–14:25, P6-726. Temei: Adrian 31 dec 13:49 („Da pornește acum” — doar această sesiune, pentru listă).
**Nu e „da”-ul pornirii.** Nimic din ce e aici nu a rulat pe placă; listele sunt doar hârtie până la „da”-ul lui Adrian.
Candidatul: **`cc24ac5` (cand-908k)**, cum spune nota (probat de două ori azi). `main` de azi (`c7e78b4`) are aceleași rânduri primite.

## 1. Lista nopții 1 — `LISTA-NOAPTEA-1-PACHET-NOU.txt` (795 o., sha256 `5a8c6d76b2bdbd8aa9f7e613c4cfe5d512a19792b0b3b807241f42489a0ed201`)
```
ceas 30
ore-max 12
reia 2
antrenare copiaza-pachet linia_noua_16x768
antrenare verifica-pachet linia_noua_16x768 --forma 16x768
antrenare punct-513
antrenare punct-deoparte
antrenare punct-nou 117064
test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 196607 --punct-513 4000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet --faza-bucati --zone-comune --greutati-o-data --fara-zone-moarte --p-impaturit --garda-scara --garda-creste 250
<același rând, a doua oară>
antrenare punct-513
antrenare model-pe-stick
```
- **Ce cerea nota, rând cu rând:** `copiaza-pachet` + `verifica-pachet --forma 16x768` primele (RO72-1 / RO73); `--pasi-513 196607` (R78-1);
  `ore-max 12` (R78-2; 625 min de rețetă + ~50 min de puncte + ~15 min restul ≈ 11,5 h — dacă centrul vrea marjă, 13; nimic altceva nu se schimbă);
  varianta (b): **fără `--adunare-fara-acc`** lângă `--faza-bucati`, fără cod nou; `antrenare punct-513` la ambele capete.
- **Fără `--mareste-16`:** pachetul e 16 × 768 din rețetă (verificat de `verifica-pachet --forma 16x768`). **Fără `--rata-pe-pas`:** ceasul nopții e cel
  adevărat (secunde reale + ale punctului reluat, fără timpul scrierii punctelor — răspunsul P6-719 la S264 §3).
- **De ce rândul e scris de două ori:** primul face faza pe bucăți (până la ~250 min), al doilea pornește din capătul ei faza pe simboluri până la buget.
- **`tools/verifica-rand.py` → PRIMIT** pe toate cele 7 rânduri, atât pe codul lui `cc24ac5`, cât și pe `main` `c7e78b4`.
- **QEMU** pe `main`: `auto-lista-noaptea-1` (aceeași listă, rândurile plăcii prin lanțul prefăcut) și `auto-lista-pachet-bucati` (copia cu nume) — rezultatul în §5.

## 2. Copia punctului 117.064 (hotărârea 7 a lui Adrian, 30 dec 15:27) — limpede
- **Comanda care face copia:** `antrenare punct-deoparte` (rândul 7 din 12), care stă **înaintea** oricărui rând care ar putea scrie `punct.ck`.
- **Ce face (cod: `kernel/src/shell/antrenare_model513.rs`, `punct_deoparte_at`):** citește `punct.ck` (doar citire), îl scrie bloc cu bloc în
  `/disk/antrenare/deoparte/punct-513-pas117064.ck.nou` socotind SHA-256 pe drum, golește discul, **recitește copia** și o redenumește în numele
  final **doar dacă suma recitită = suma punctului**. Nu scrie niciodată peste un fișier existent și nu șterge nimic.
- **Unde ajunge:** `/disk/antrenare/deoparte/punct-513-pas117064.ck`, lângă copia veche `punct-513-pas88000.ck` (care rămâne). Mărimea: **1.122 MiB**;
  cere 1.122 + 64 MiB liberi (sunt ~216 GB). Copia durează ~1–2 min.
- **Cum se verifică (trei rânduri din raport, toate în primele minute, înainte de primul pas pe placă):**
  1. `antrenare punct-513` (rândul 6) spune `punct.ck: pasul 117064 … sha256 20a677559ad9707d54dff4ec952a76aca3d8a5b51a3861970399ee33fdd31c8c`
     (aceeași sumă ca la proba de azi și ca la scrierea din noaptea 2, 26 dec 17:04);
  2. `antrenare punct-deoparte` spune `GATA: /disk/antrenare/punct-513/punct.ck (pasul 117064) copiat la /disk/antrenare/deoparte/punct-513-pas117064.ck:
     1122 MiB …; sha256 20a67755…1c8c la amandoua`. **Aceeași sumă ca la 1 = copia e bună.**
  3. `antrenare punct-nou 117064` spune `ACORD scris … pasul 117064` — abia acum rândul de 16 straturi are voie să scrie peste `punct.ck`.
- **Dacă copia nu iese** (lipsă de loc, un `.nou` rămas, o eroare de citire): `punct-deoparte` spune `NU`, `punct-nou` = `REFUZAT (T54-1)`, cele două rânduri
  plăcii = `REFUZAT … (T46-2)`, nimic trimis, `punct.ck` neatins; lista se termină ESUAT. Varianta A **nu devine B pe tăcute** (QEMU `auto-lista-noaptea-1-fara-loc`).
- **După noapte:** `antrenare punct-513` de la capăt arată `punct.ck` nou (16 straturi, pasul N); el **nu mai verifică copia 117.064** (caută copia pasului N).
  Copia rămâne neatinsă: nicio comandă a listelor de mai jos nu scrie în `deoparte/` peste un fișier existent. Dovada ei rămâne rândul GATA din raportul nopții 1.

## 3. Ce se așteaptă în raportul nopții 1 (scris înainte; regula: orice rând altfel = oprim și citim)
| Rândul | Așteptat |
|---|---|
| `copiaza-pachet linia_noua_16x768` | `DEJA PE DISC` + `PACHET BUN` (copiat azi la proba de 13:22, aceleași sume) |
| `verifica-pachet … --forma 16x768` | `BUN: pachetul se poate folosi pentru noapte` |
| `punct-513` (întâi) | pasul 117064, 12 straturi, `20a67755…1c8c`, 1.122 MiB |
| `punct-deoparte` | `GATA … sha256 20a67755…1c8c la amandoua` |
| `punct-nou 117064` | `ACORD scris … pasul 117064` |
| rândul 1 | `acum: faza pe BUCATI (rulare noua, ceruta cu antrenare punct-nou)`; poarta INCAPE pe ambele faze; puncte la fiecare 4.000 de pași, recitite; capătul fazei pe bucăți la ~250 min |
| rândul 2 | `acum: faza pe SIMBOLURI, din punctul fazei pe bucati`; `trecerea la simboluri (P6-519 pasul 4)`; la capăt `oprita la bugetul retetei dupa pasul …` (~195.000) și `model_513_pas_<N>.kgr` scris |
| `punct-513` (capăt) | `punct.ck` pasul N, 16 straturi, `oprit: buget` |
| `model-pe-stick` | modelul pasului N pe stick, cu suma |
**De știut (R40-3):** dacă `ore-max` taie rândul 2, ultimele două rânduri nu mai rulează; suma punctului se citește la lista următoare.

## 4. Noaptea a doua — trei cazuri, după cum s-a terminat noaptea 1
**(a) Noaptea 1 s-a terminat la buget (cazul așteptat, ~10,4 h de placă):** nu mai e antrenare. Noaptea / lista următoare = **notele** (A5, doar procesor):
`ceas 120` · `run kronos --model /disk/antrenare/punct-513/model_513_pas_<N>.kgr --note-kronos /usb/antrenare` (N din numele modelului scris). Verificare: rândul
`16 straturi, 12 capete, n_emb 768, context 512, vocabular 16384`, cele 7 note, cod 0.

**(b) Calculatorul a căzut (pană de curent, blocare, repornire):** de cele mai multe ori nu e nevoie de nicio listă nouă. `reia 2` face ca la repornire lista
să continue **chiar de la rândul tăiat** (cele de dinainte — copia, acordul — nu se mai rulează), din ultimul punct (la cel mult 4.000 de pași în urmă),
de cel mult 2 ori. Raportul arată `== RELUARE k din 2: … continua de la punctul de control, pasul X ==`.
**Îndreptat la P6-727 (RO79-2 al `e25-revizie-os`, confirmat de `e25-revizie-motor`, `LISTA-N1-5a8c6d76.md` §3; citit și de mine pe `cc24ac5`,
`kernel/src/shell/reluare.rs` `decide` r. 130–166, `antrenare_model513.rs` r. 633–666 și 1003–1014):** nu orice pană se reia. Tabelul complet:

| Când cade | Ce face `reia 2` | Ce pune centrul |
|---|---|---|
| în **rândul 1, înainte de primul lui punct** (pasul 4.000, ~10–25 min) | **nu reia**: pe disc e tot punctul 117.064 de 12 straturi, al altui rând (`e al altui rand … nu apucase sa scrie unul`) → INTRERUPT, lista ESUAT. Nimic pierdut: `punct.ck` și copia neatinse, acordul doar mutat în `acord-punct-nou-folosit.txt` | **din nou lista nopții 1, neschimbată** (`5a8c6d76…`). **Nu lista (c):** fără acord, ambele rânduri ar fi REFUZAT (T46-2) și nu s-ar lucra nimic |
| în rândul 1, după un punct | reia rândul 1 din punct, apoi rândul 2 | nimic |
| în rândul 2, înainte de primul lui punct | reia rândul 2 din capătul fazei pe bucăți | nimic |
| în rândul 2, după un punct | reia rândul 2 din punct | nimic |
| în timpul scrierii unui punct | punctul întreg dinainte e pus la loc; reia de acolo | nimic |
| în rândurile 1–8 de dinainte (ceas, pachet, `punct-513`, copia, acordul) | nu reia (nu e un rând de antrenare) → INTRERUPT | din nou lista nopții 1 (vezi `.nou` mai jos) |
| a treia pană / tăiere `ore-max` | — | lista (c) |

- **Cum se recunoaște primul rând al tabelului:** raportul nopții 1 se termină cu rândul 1 INTRERUPT și **fără niciun punct scris** de el (niciun rând de punct
  la pasul 4.000), iar la repornire raportul dă motivul `punctul de pe disc (pasul 117064) e al altui rand …; randul taiat nu apucase sa scrie unul`. La lista pusă din nou, primul `antrenare punct-513` arată **tot pasul 117064,
  12 straturi, `20a67755…1c8c`** (dacă arată 16 straturi, pasul X → era alt caz: lista (c)).
- **Ce spune lista nopții 1 pusă din nou** (cod citit): `punct-deoparte` = `… e deja deoparte la … (pasul 117064, sha256 20a67755…, aceeasi suma); nimic scris`
  (nu e `NU`, deci poarta T54-1 rămâne deschisă; recitește ambele fișiere, ~2 × 1,1 GiB, câteva minute în plus); `punct-nou 117064` = `ACORD scris … pasul 117064`
  (acordul vechi e deja `-folosit`); rândul 1 pornește iar de la pasul 1, pe bucăți.
- **R79-1 (`e25-revizie-motor`) — o pană chiar în timpul copiei** (rândul 7, ~1–2 min din ~11,5 h, puțin probabil): rămâne
  `/disk/antrenare/deoparte/punct-513-pas117064.ck.nou`. Codul nu-l șterge niciodată (`il poate sterge doar omul`), deci orice listă a nopții 1 pusă după aceea
  spune `punct-deoparte: NU: a ramas … .nou` → `punct-nou` REFUZAT (T54-1) → rândurile REFUZAT, ESUAT, nimic trimis. `punct.ck` rămâne neatins, dar
  **noaptea nu pornește până ce un om șterge fișierul `.nou`** — o ștergere, deci cu „da”-ul lui Adrian (`REGULI.md` §7). Nu se scrie cod pentru asta înainte de pornire.
- **O pană între `punct-nou` și pornirea rândului 1** lasă acordul pe disc, nefolosit: fără pierdere (copia există); lista nopții 1 pusă din nou îl scrie iar.
- **RO79-3 / R79-2 (mărunt):** `model-pe-stick` fără pas copiază toate modelele din `punct-513/` (cele deja pe stick: `DEJA PE STICK`, dar recitite;
  stick-ul ~5,6 MB/s) — câteva minute în plus, după noapte; o tăiere acolo nu strică nimic.
- **`ore-max` (RO79-1 / `e25-revizie-motor` §2):** ambele revizii socotesc ~690–710 min din 720 și propun `ore-max 13`. Lista `.txt` de mai sus rămâne cu 12
  (suma `5a8c6d76…` neschimbată); cifra o alege centrul / Kronos. Dacă e 13, se schimbă doar rândul 2 al listei (`ore-max 13`) și suma, nimic altceva.

**(c) `ore-max` a tăiat noaptea sau a treia pană a închis lista (punctul e la jumătate):** centrul pune pe stick **`LISTA-NOAPTEA-2-RELUARE.txt`**
(743 o., sha256 `f9f48844e20796d1de4c6553d2a9d1bc3c8a0902247dd2dbf174c37ee50bbcbd`), pe **același candidat**:
```
ceas 30
ore-max 12
reia 2
antrenare copiaza-pachet linia_noua_16x768
antrenare verifica-pachet linia_noua_16x768 --forma 16x768
antrenare punct-513
<rândul nopții, identic>
<rândul nopții, identic>
antrenare punct-513
antrenare model-pe-stick
```
- **Fără `punct-deoparte` și fără `punct-nou`.** Un acord ar porni o rulare NOUĂ de la pasul 1 și ar scrie peste punctul nopții 1 — de aceea lipsește.
  Fără acord, rândul ia doar punctul cu **semnătura lui** (același rând, același pachet, același start) și îl continuă: aceleași greutăți, m, v, loturi, ceasul.
- **Ce verifică:** `copiaza-pachet` = `DEJA PE DISC`; `verifica-pachet` = `BUN`; `punct-513` = pasul X din 196.607, 16 straturi, fără `oprit` (sau `oprit: capatul
  fazei pe bucati`); rândul 1 spune `punctele de control … REIAU de la punctul … dupa pasul X` (nu „pornesc de la pasul 1”).
  - tăiat pe **bucăți**: rândul 1 termină bucățile, rândul 2 face simbolurile până la buget (ca în noaptea 1);
  - tăiat pe **simboluri**: rândul 1 continuă simbolurile până la buget; rândul 2 spune atunci `REFUZAT inainte de primul pas: ambele lui faze sunt gata …;
    nimic trimis, punctul neatins` (P6-519 pasul 5) — **e așteptat**, nu o greșeală (lista se notează cu un refuz).
- **Plasă de siguranță:** pusă pe stick după o noapte terminată la buget, lista (c) nu strică nimic: ambele rânduri spun `REFUZAT … ambele lui faze sunt gata`,
  nimic trimis. Și invers: dacă cineva pune din nou lista nopții 1, `punct-nou 117064` e `REFUZAT: pasul numit 117064 nu e al punctului`, iar rândurile își reiau
  punctul (doar `punct-deoparte` ar face încă o copie, de ~1,5 GiB, a punctului nou). Recomand totuși lista (c), mai curată — afară de pana din rândul 1 înaintea primului punct (tabelul de la (b)), unde e greșită.
- Cifra `ore-max` pentru (c) o poate micșora centrul după minutele rămase; 12 nu strică (rândul se oprește singur la buget).

## 5. Ce a rulat în sesiune
- `tools/verifica-rand.py`: 7 / 7 PRIMIT pe `cc24ac5` și pe `main`.
- QEMU pe `main` `c7e78b4`: `auto-lista-noaptea-1` **TRECUT** (21 verificări: copia deoparte = punctul la octet, acordul pentru pasul 117064, punctul neatins,
  pachetul BUN, 8 / 8 rânduri o dată, lista redenumită); `auto-lista-pachet-bucati` **TRECUT** (10). Niciun cod schimbat (repo: P6-726, `docs/plans/P6-726.md`).
