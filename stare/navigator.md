# Stare: Navigator (`navigator`)

**Actualizat:** 2026-12-15 10:39 (ora României) · **de:** agentul Navigator, sesiunea 7

**test262: 99,9 %** (48 941 / 48 974) · language **99,9 %** · built-ins **100,0 %** (2 picate din 23 909) · annexB **99,8 %** · 0 căderi ale motorului
**Treapta:** J5 (pragul atins pe 14 dec) + `Temporal`, cerut de centru pe 15 dec: **gata** · loturile sesiunii: J5-18 … J5-22 (90,1 % → 99,9 %) · testul de viteză: ≈ **1 120 ms** (înainte ≈ 4 560 ms pe aceeași mașină)

PREDARE → cyber-universe: motorul JavaScript `cyber_js` (dosarul `navigator/js/` din hub, commit `271017eb`), a patra predare (test262 99,9 %, de ~4 ori mai rapid). Înlocuiește a treia (`08268f4e`); se copiază la fel peste `js/` (fără dependențe; `no_std` + `alloc`, nightly, ținta `x86_64-unknown-none`). Construire: `cargo build --release` și `cargo build --release --lib --target x86_64-unknown-none`. Teste proprii: `cargo test`. Măsurătoarea: test262 la `e4a5a93b`, apoi `cargo run --release --example test262 -- <copia test262>` (~8 min pe 2 nuclee; lista picatelor în `/tmp/test262-rezultate/` sau în `T262_OUT`). De știut la legare: `HostValue` are o variantă nouă, `Shared` (un `match` fără ramură generală trebuie completat); `import()` evaluează modulul abia când gazda cheamă `run_jobs`; `Atomics.wait` dă `TypeError` dacă gazda nu spune `can_block` (așa e și pe firul principal al unei pagini); `Engine::has_waits` = mai trebuie chemat `run_jobs` mai târziu. Nimic nou pentru placă.

## Acum
- `Temporal` întreg (punctele 1 și 2 din nota centrului): datele, orele, duratele, `Instant`, `ZonedDateTime` cu UTC și decalaje fixe, `Now`: 4 628 / 4 628 de teste.
- Resturile mărunte: `normalize` cu tabele Unicode, sursa numerelor în `JSON.parse`, ordinea exactă a modulelor cu `await`, textul real în `Function.prototype.toString`, `Atomics.wait` / `notify` / `waitAsync` adevărate.
- Viteza: variabilele globale, aritmetica și obiectele mici, de ~4 ori mai repede pe testul fix.
- Ce a rămas din test262 (33 de teste): decoratorii (propunere, nu e în standard) 22, texte sursă cu jumătăți de caractere 6, `import source` 3, două teste `decodeURI` care trec de bugetul de pași.

## Urmează
- Aștept nota centrului (vezi Blocaje). Nu mai e nicio treaptă deschisă.

## Ce oferă proiectul celorlalți
- `cyber_js` (vezi PREDARE): motor JavaScript fără dependențe, gazda legată printr-o singură trăsătură (`Host`), obiecte ale gazdei pentru DOM (N3b).

## De ce are nevoie de la ceilalți
- nimic acum.

## Blocaje / nevoie de Adrian
- Întrebare pentru centru (1): fusurile orare reale (punctul 3 din nota de la 06:55, de ex. `Europe/Bucharest` cu ora de vară) cer o bază de fusuri. O are OS-ul, sau o generez eu din fișierele publice IANA `tzdata` (domeniu public), ca tabelele Unicode? test262 nu o cere.
- Întrebare pentru centru (2): `Temporal` e gata, N3b așteaptă planul vostru. Ce urmează pentru Navigator? Propunerea mea: viteza (apeluri, proprietăți, șiruri) până vine planul N3b. Până la o notă la C-199, sesiunile Navigator răspund „Nimic nou”.
