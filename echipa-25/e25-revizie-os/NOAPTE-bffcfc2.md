# Noaptea 2 pe `bffcfc2`: răspunsul la nota centrului de la 13:38 (A1–A4, B) și la cea de la 13:24

Trecerea 36, 26 dec 2026, 14:12–14:30. Am citit doar codul (`9cc7becb..bffcfc24`; `main` = `b855e3ab`, doar documente după el) și rapoartele din hub. Am rulat doar unelte pe procesor. Partea de siguranță am sărit-o. Predicția e în `PREDICTIE-36.md`.
**Cine a scris punctul și ce cere cel care îl citește:** `punct.ck` (pasul 88.000, `e01eb2b4…`, 1.122 MiB, „intr-un fisier”) l-a scris `cand-801k` (`36dee32`). Nu are amprenta K5 și nici cheile pazei. `bffcfc2` îl primește pentru o rulare care scrie doar cu cinci condiții: același rând fără amprentă, aceeași pornire, nu `oprit`, `fel` #513 și copia întreagă (`ckpt_513_kept_before_k5`, `gpu_i14.rs` 23372–23383).

## (A1) `antrenare punct-deoparte`: doar citește `punct.ck` — **sigur**
- **Ce atinge:** `punct_deoparte_at` (`antrenare_model513.rs`, P6-627) cheamă pe `punct.ck` numai citiri: `head`, `size`, `file_sha`, `read`. Scrie doar în `/disk/antrenare/deoparte/`: face dosarul, `punct-513-pas88000.ck.nou`, îl golește, îl recitește, îl redenumește. Nu există `remove` și nici `rename` pe punct.
- **Copia e verificată:** suma se calculează din octeții citiți din punct, apoi se compară cu recitirea copiei. Copia primește numele ei doar dacă cele două sume sunt egale.
- **Disc plin:** se refuză dinainte, dacă locul liber e sub mărime + 64 MiB („nimic scris”). Dacă discul se umple totuși la mijloc, rămâne un `.nou` neterminat, iar punctul e neatins.
- **Întrerupere:** la fel, rămâne doar un `.nou` și nimic nu-l șterge. La a doua încercare: `NU: a ramas … .nou`, nimic scris. Rândul nopții e apoi refuzat curat: fără copie, primirea dă `None`, iar căutarea dă „fara amprenta”. Ramura `after_k > 0` (r. 18511–18517: `trecerea la simboluri … REFUZATA inainte de primul pas … punctul neatins`) refuză înainte de paza acordului. Rezultatul e un blocaj, nu o pierdere.
- **Tăiere chiar în redenumirea copiei:** poate rămâne numele copiei cu 0 octeți (R21-1). Atunci apare `NU: la … e alt fisier`, rândul e refuzat curat, iar punctul e neatins (probabil; fereastra e foarte mică).
- **Loc:** 216.207 MiB liberi (`ciclu-auto-20261226-1339.txt`, rândul Z4-2). Copia ia 1.122 MiB, iar rândul nopții cere 1.754 MiB. **E loc, sigur.**
- **Timp:** ~30 s scrierea, ~15 s citirea și ~16 s recitirea (cât la punctele din 24 dec). La pornirea rândului se mai citesc ~30 s cele două sume. `ceas 30` nu se apropie.

## (A2) Rândul nopții e primit și REIA din 88.000, în faza a doua — **sigur**
- **Cele două verificări sunt aceleași:** condițiile primirii cu copie (23376–23379) sunt la literă cele din `ckpt_513_find` (23575–23578). Le-a trecut deja pe placă P626b (`ciclu-auto-20261226-1339.txt` r. 258 și 267: `PRIMIT … REIAU … dupa pasul 88000 din 170000`).
- **Rândul P626b** era rândul nopții fără `--garda-scara` și cu `--nefinit-unde`. Niciunul din cele două cuvinte nu intră în semnătură (`ckpt_513_signature` 23504 și adaosurile de la 18391–18432). Paza nu schimbă nimic din ce intră în semnătură (`mixed`, `micro2`, `fa_on`).
- **Faza se citește din punct:** `row_phase_513` (23426) și `reluare::row_phase` (`reluare.rs` 90–107) văd punctul din faza pe simboluri, neterminat, și aleg simbolurile (`after_k = 4`, ca la P626b).
- **Condiția: niciun acord pentru 88.000 pe disc.** Cu un acord, faza devine „rulare noua” (r. 92–93), pe bucăți de la pasul 1 (vezi B). **Primul `antrenare punct-513` din raport trebuie să spună `acordul: niciun acord-punct-nou.txt pe disc`.** Nimeni n-a rulat `antrenare punct-nou 88000`, deci probabil așa e. Și dacă ar fi un acord, copia din `deoparte/` rămâne.
- **Fără `punct-nou`:** pe drumul `Ok` al căutării, paza acordului nu e chemată deloc.
- **Faza:** punctul e la mijlocul fazei a doua (88.000 > 77.139). E reluat ca la P626b, cu `m`, `v` și ceasul de la 10.331,8 s.
- **Paza:** punctul nu are cheile ei, deci pornește de la 16384 / 0 / 0 (18566–18573: „ca azi”).
- **Primul punct (92.000):** `ckpt_at` e adevărat (18840: nu e probă, nu e `--nefinit-unde`). Se scrie cu semnătura de acum, care are amprenta (18424–18427), și cu cheile pazei (P6-626, văzute pe placă la P626). Ia locul lui `punct.ck` prin rescrierea sigură. Copia rămâne, pentru că e alt fișier, cu alte clustere.
- **În raport trebuie să apară:** `antrenare punct-deoparte: GATA: … copiat la /disk/antrenare/deoparte/punct-513-pas88000.ck … sha256 e01eb2b4… la amandoua`; apoi `PRIMIT pentru o rulare care scrie, fiindca are copia intreaga …`; `REIAU … dupa pasul 88000`; `punct de control dupa pasul 92000 … recitit`. Ultimul `antrenare punct-513` arată `cheile pazei: scara …`.

## (A3) `ore-max 7` ajunge — **sigur**. Rândurile de după noapte: în liste separate, ca la A2
- **Durata:** noaptea se oprește la bugetul rețetei, 18.240 s pe ceasul rulării, deci rămân ~7.908 s (~2 h 12 min). Se adaugă punctele (~6 × ~55 s), copia și pornirea, cam 2,4 h. `ore-max` poate fi oricât între 1 și 168.
- **Mai puțini pași decât A2 (probabil):** la P626b, ceasul a mers 867,9 s pentru 2.289 de pași (~379 ms pe pas). La ritmul acesta, bugetul se termină pe la **~108.000–110.000 de pași, nu la ~116.000**. Pasul e mai lent decât la A2 în faza a doua (~283 ms). Dacă Kronos cere un număr de pași, întrebați-l înainte.
- **Notele și modelul nu sunt în lista nopții:** la A2 erau liste separate (Q-26 și Q-27, `placa/coada-os.md`), și așa le-aș păstra (probabil cel mai sigur). Notele au durat 6.148 s cu `ceas 120`, iar într-o listă cu `ceas 30` le-ar tăia ceasul (probabil). Liste, verificate cu `verifica-rand.py` la `bffcfc24` (toate PRIMIT):
  - `gata/economie/PROBA-bffcfc2-noaptea2.txt`: 339 de octeți, sha256 `c1f990bf…a5e6`; e lista sesiunii OS, octet cu octet;
  - `PROBA-bffcfc2-notele.txt`: `ceas 120` · `run kronos --model ultimul-513 --note-kronos /usb/antrenare` (69 de octeți, `a284566c…5d3f`);
  - `PROBA-bffcfc2-model-pe-stick.txt`: `ceas 20` · `antrenare model-pe-stick <PAS>`, cu pasul din raportul nopții (`oprita la bugetul retetei dupa pasul N`). Fără pas, comanda copiază toate modelele de pe disc.
- **Noaptea tăiată:** lista nu are `reia`, deci pornirea a doua o face centrul. `punct-deoparte` copiază atunci și punctul nou (alt nume, încă 1,1 GiB), iar rândul îl reia pe drumul obișnuit, cu amprentă și cu cheile pazei. **Mai întâi citește R36-2.**

## (A4) Ce a văzut QEMU și ce nu
- **Văzut:** testul de pornire, cu copia, recitirea, a doua copie (nimic scris), alt fișier refuzat și punctul neatins. Tot acolo s-a văzut primirea doar cu copia întreagă (fără copie, alt rând sau un octet schimbat = nu). Rândurile P6-627 s-au văzut în `--lungi -513-impaturit` și `-513-bucati-garda`.
- **Nevăzut în QEMU:** drumul întreg (punct fără amprentă, refuz, `punct-deoparte`, PRIMIT, REIAU, primul punct cu amprentă). P6-628 spune singur că scenariul `--lungi` nu e făcut.
- **Nevăzut pe placă:** `punct-deoparte` (o copie de 1,1 GiB pe Kingston); o rulare care scrie reluată dintr-un punct fără amprentă; paza pe două locuri împreună cu `--p-impaturit` și reluarea (P626 a avut paza fără R-8, iar P626b R-8 fără pază); refacerea pe două locuri la NaN-ul de la 90.290; primul punct scris după o astfel de reluare.

## (B) De la capăt pe `bffcfc2`: merge DOAR cu `antrenare punct-nou 88000` (cu pasul) — **sigur** (R36-1)
- **`antrenare punct-nou` fără pas e refuzat:** punctul e neterminat și fără model (R31-1, `punct_nou_at` 659–667: „REFUZAT … nimic scris”). Atunci faza rămâne simbolurile, copia face căutarea să reușească, iar **rândul REIA din 88.000 fără niciun cuvânt că nu e de la capăt**. Lista de la 13:24, cu `antrenare punct-nou` simplu, ar fi deci tot reluarea.
- **Cu `antrenare punct-nou 88000`:**
  - se scrie `acord-punct-nou.txt` pentru punctul 88.000;
  - `row_phase` (`reluare.rs` 92–93) alege „rulare noua”: faza pe bucăți, `after_k = 0`, semnătura `…; bucati 4` + amprenta;
  - primirea cu copie dă `None`, fiindcă semnătura fără amprentă nu mai e a punctului (`…; dupa bucati 4`), iar căutarea dă `Err`;
  - paza acordului (23339) găsește acordul, îl mută în `acord-punct-nou-folosit.txt` și scrie „pornesc de la pasul 1”;
  - primul punct (4.000) ia locul lui `punct.ck`; **copia din `deoparte/` rămâne neatinsă** (alt fișier, iar rularea nu scrie acolo).
- **Lista (B), octet cu octet:** `gata/economie/PROBA-bffcfc2-de-la-capat.txt`: `ceas 30` · `ore-max 8` · `antrenare punct-513` · `antrenare punct-deoparte` · `antrenare punct-nou 88000` · rândul nopții · `antrenare punct-513` (365 de octeți, sha256 `88ae3ece…2ef0`). Toate PRIMIT la `verifica-rand.py`. `punct-deoparte` trebuie să stea înaintea lui `punct-nou`. Partea din spate e ca la A2.
- **`ore-max 7` pentru (B): probabil nu ajunge.** Faza 1 a luat ~2 h la A2. Faza 2 merge până la bugetul de 18.240 s pe ceasul rulării, deci ~5,1 h pe ceas plus ~30 de puncte × ~55 s. Rezultă ~5,5–6 h, aproape de 7. Recomand `ore-max 8`; tot așa e primit (1–168).
- **Rândurile de după noapte:** aceleași două liste ca la (A3).
- **13:24 (3): `--p-impaturit` pe faza pe bucăți + trecerea în a doua.** Pe placă, R-8 n-a rulat niciodată pe faza pe bucăți (P626 nu l-a avut). Trecerea în a doua fază s-a văzut doar fără R-8, la A2. **Probabil** primit, dar nevăzut. Un cuvânt doar pentru faza 1 nu există: același rând face ambele faze. Dacă vreți doar ce e probat, rândul fără `--p-impaturit` (ambele faze fără R-8, deci fără −378 MiB) e cel de mai sus minus cuvântul. E tot PRIMIT, iar paza și R-3 rămân.
- **13:24 (4), nevăzute pe placă la (B):** R-8 pe faza pe bucăți; paza pe două locuri timp de ~5 h; refacerea la ~90.290; trecerea de fază cu paza și cu R-8.

## Constatări noi
- **R36-1** (de mai sus, B): cu `antrenare punct-nou` fără pas, lista „de la capăt” reia din 88.000 fără să spună. **Sigur**, gravitate: alt drum decât cel cerut, fără pierdere. Reparația: în listă trebuie `antrenare punct-nou 88000`. Unealta `proba` ar refuza oricum cuvântul `punct-nou`, care e oprit; e nevoie de `--permite` cu „da”-ul lui Adrian.
- **R36-2: după o tăiere între cele două redenumiri ale unei rescrieri a punctului, rularea care scrie pornește de la pasul 1 și pierde drumul nopții.** Drumul e sigur; e rar. Reparația are 8 rânduri: `reparatii-5/R36-2/` (diff pe `bffcfc24`, se aplică și pe `main`, `cargo check` 0 erori, testul pe procesor pică azi și trece reparat). **Nu oprește noaptea**: punctul 88.000 stă oricum în `deoparte/`. Până la reparație, după o tăiere, verificați din Windows că există `punct.ck` înainte de a doua pornire.
- **R36-3:** unealta `proba --pastreaza` scoate acum `antrenare punct-deoparte` și cere ca OS-ul să aibă și primirea P6-628. Pe `f27fa26`, rândul nopții e tot refuzat (cazul nou 36). Testele dau 38 / 38.
