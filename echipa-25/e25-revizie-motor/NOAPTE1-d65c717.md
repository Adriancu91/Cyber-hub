# Cererea `7cfb89d` și lista nopții 1 (P6-699 `d65c717`) — citire de cod, sesiunea 74 (30 dec 2026, 17:28–17:50)

Doar citire: OS `7cfb89da` (candidatul) și `d65c7173` (lista repetată în QEMU), Cyber-GPU `g0-g2-fundatie`. Nimic rulat pe placă, nimic în QEMU. Predicția pentru proba candidatului: `PREDICTIE-C7-7cfb89d.md`, scrisă înainte. Am citit trecerea 72 a `e25-revizie-os` abia după ce mi-am făcut drumurile de mai jos; ce a găsit ea nu repet, doar confirm.

## 1. Cererea `7cfb89d` (lista `LISTA-NOAPTE-P6-680.txt`, 308 o., `f806fce2…c4b4`, recitită acum)
- **Nu scrie, nu mută, nu șterge nimic în `/disk/antrenare/` — sigur.** `git diff b976dc1 7cfb89d` pe `kernel/src/drivers`, `kernel/src/shell`, `Cargo.toml`, `Cargo.lock` = gol (refăcut azi, a doua oară după R73-1). Deci rândul și cele două `antrenare punct-513` merg pe exact drumul pe care l-am urmărit la `b976dc1` (`P683-b976dc1.md`): 200 de pași fără `--punct-513` = niciun punct, nici `punct-proba.ck`; `antrenare punct-513` doar citește.
- **Cele 220 de rânduri noi din `kernel/src/main.rs` nu sunt pe drumul plăcii — sigur.** Ele sunt în `test_kronos_window` (care are `fs::remove(CKPT_513_PATH)`!), dar funcția are `#[cfg(feature = "test-kronos-fereastra")]` și e chemată doar din `run_tests`, care are `#[cfg(feature = "qemu-test")]` (r. 183–184, 352–353). În imaginea de stick (fără aceste trăsături) codul nu există. Restul: B-007 (`mem/frame.rs`, cadrul 0 nu se mai dă), ferestrele (`syscall/ui.rs`, `ui/`) și numărătoarea testului de telecomandă (doar în construcția de test).
- **Rândul e PRIMIT** la `python3 -I tools/verifica-rand.py` pe `7cfb89d` („1 primite, 0 refuzate”).
- **Nou pentru placă: nimic — sigur.** Lista: neschimbată, cum e în cerere.

## 2. Lista nopții 1 (`docs/LISTA-NOPTII.md` §8, repetată în QEMU de `auto-lista-noaptea-1`)
**„Sigur” pe listă, pentru ce privește punctul 117.064: nu se poate pierde.** Am urmărit de două ori:
- `punct-deoparte` (`antrenare_model513.rs` r. 978–1060): doar citește `punct.ck`, scrie `deoparte/…pas117064.ck.nou`, recitește suma, apoi redenumește; dacă ținta există, n-o rescrie niciodată (aceeași sumă = „deja deoparte”, altă sumă = NU); fără loc = NU. Punctul de 1,1 GiB e un singur fișier (bucățile încep abia la ~4 GiB), deci nu dă „NU: în bucăți”.
- După un NU al copiei, `punct-nou` = REFUZAT (T54-1) și rândul de 16 straturi = REFUZAT înainte de primul pas (T46-2, `ckpt_513_guard` r. 24550–24590): punctul neatins. A nu devine B pe tăcute (văzut și în QEMU, `-fara-loc`).
- Cu copia făcută: rândul [4/7] folosește acordul (mutat în `acord-punct-nou-folosit.txt`, r. 24574), pornește de la pasul 1 pe bucăți și scrie peste `punct.ck` la primul punct. Rândul [5/7] (același text) trece pe simboluri din capătul fazei pe bucăți. Dacă [4/7] cade înainte de primul punct, acordul e deja folosit, iar [5/7] e REFUZAT (T46-2): tot fără pierdere.

**Confirm, independent, cele două lucruri ale `e25-revizie-os` (trecerea 72):** repetiția nu folosește acordul (rândurile `test-placa-sim` lucrează în `/tmp/punct-513/`, cel mult 4 pași), iar „16 din prima” depinde de pachet (RO72-1: un pachet de 12 straturi dă o noapte de 12 fără refuz; ramura P6-605 e r. 16215).

### R74-1 — o reluare după o pană în rândul [5/7] face ca lista să se încheie ESUAT, deși noaptea e bună (fără pierdere de date) — sigur pe cod, nevăzut în QEMU
- **Unde:** `shell/reluare.rs` r. 123: `commands.iter().position(|c| *c == cmd)` dă **primul** rând cu textul tăiat. Lista are două rânduri identice ([4/7] și [5/7]).
- **Ce se întâmplă:** curentul cade (sau stația se blochează) în faza pe simboluri, adică în [5/7] — partea cea mai lungă a nopții. La a doua pornire (`reia 2`) lista se reia de la **[4/7]**, nu de la [5/7]. [4/7] vede punctul neterminat pe simboluri (`row_phase`, r. 90–107) și duce noaptea **până la capăt** — corect, e exact ce ar fi făcut [5/7]. Apoi rulează și [5/7]: vede punctul terminat și e **REFUZAT înainte de primul pas** („ambele lui faze sunt gata”, P6-519 pasul 5, `gpu_i14.rs` r. 19271–19278). De la P6-669 un rând refuzat dă `NU A RULAT: refuzat inainte de primul pas` și lista se încheie **ESUAT**, cu „1 refuzate”, și intră în „2 eșecuri la rând”. `punct-513` și `model-pe-stick` rulează după el, normal.
- **Ce nu se întâmplă (sigur):** punctul terminat al nopții nu e rescris: refuzul P6-519 pasul 5 vine **înaintea** pazei punctelor (care, altfel, l-ar fi lăsat rescris, fiindcă modelul lui e scos). Acordul nu mai e pe disc (`agreed` citește doar `acord-punct-nou.txt`), deci nu poate porni o rulare nouă.
- **Cum citește centrul raportul, până la o reparație:** după o reluare, rândul [5/7] cu „(P6-519 pasul 5) REFUZAT … ambele lui faze sunt gata” **nu e un eșec** dacă [4/7] (pornit „din punctul de control”) s-a oprit la buget și a scris modelul. Verdictul listei se judecă atunci pe [4/7], nu pe `ESUAT`.
- **Propunerea, în cuvinte:** la reluare, indicele rândului tăiat să se ia din antetul `== [k/N] … ==` de dinaintea ultimului `in lucru (inceput):` din raport (verificat că rândul k are același text), cu primul rând ca rezervă. **Proba în QEMU:** ca `auto-reluare`, cu două rânduri `test-placa-sim --faza-bucati` identice și resetul în al doilea; azi: reluat la [4/7] și [5/7] REFUZAT; cu reparația: reluat la [5/7], „0 refuzate”.

### Ce se citește în raportul nopții 1, în primul sfert de oră (pe lângă C7 / N-3b)
- [2/7] `antrenare punct-deoparte: GATA … (pasul 117064) copiat la /disk/antrenare/deoparte/punct-513-pas117064.ck … sha256 <S> la amandoua` și [1/7] aceeași sumă `<S>` pentru `punct.ck`.
- [3/7] `antrenare punct-nou: ACORD scris … pasul 117064`.
- [4/7] `acum: faza pe BUCATI (rulare noua, ceruta cu `antrenare punct-nou`)`, apoi în rândul punctelor `… pornesc de la pasul 1 … acordul listei (antrenare punct-nou) pentru punctul vechi (pasul 117064) folosit, mutat in …acord-punct-nou-folosit.txt`.
- Forma: `forma din reteta pachetului (L2, P6-605): 16 straturi x E 768 …` și semnătura punctelor cu `straturi 16`. **Dacă scrie 12: noaptea e pe forma greșită (RO72-1)** — punctul 117.064 e deja deoparte, deci se poate opri fără pierdere.
- [5/7] `acum: faza pe SIMBOLURI, din punctul fazei pe bucati`. [6/7] `punct-513`: punctul nou (16 straturi), copia 117.064 întreagă, acordul folosit.

## 3. Ce a intrat în `main` după candidat (`7cfb89d..1f26fb0c`)
Pe drumul plăcii doar 5 rânduri în `antrenare_model513.rs` (RO71-3: `punct-513` recitește antetul după sumă și scrie `ATENTIE` dacă s-a schimbat) — doar citire, sigur. Nu e în candidatul nopții 1 și nu trebuie să fie.
