# Predicția 77 — trecerea 79 (scrisă înainte de citirea codului și a listelor, 2026-12-31 14:16)

Văzute înainte: mesajele commiturilor `e87269aa..bd33e06d` (P6-721 … P6-726), `git show --stat` (P6-721: 4 rânduri în `antrenare_verifica_pachet.rs` + pachetul de test `fara-straturi`; P6-722: `ui/mod.rs` ±24; P6-723: `telecomanda_intrari.rs` ±32, `main.rs` +8; P6-724: `ui/server.rs` +54, `desktop.rs`, `syscall/ui.rs`; P6-725: `LISTA-NOPTII.md` §8 + 5 rânduri în `urgenta.rs` „doar comentariu”; P6-726: doar `docs/`) și nota centrului 13:44 (proba de 200 de pași TRECE; lista nopții 1 + copia 117.064 + noaptea a doua, de citit cu ochii pe primii pași pe ferestrele adevărate, copie, reluarea după pană).

1. P6-721 = diff-ul meu RO78-1 din `reparatii-5/T78/` la literă. Cred: da (80 %).
2. P6-722 … P6-724 (telecomanda, meniul Start, rotița) nu ating placa, discul `/disk/antrenare` sau lista automată. Cred: da (85 %).
3. P6-725: schimbarea din `urgenta.rs` e doar comentariu (nu schimbă ce face codul). Cred: da (85 %).
4. Lista nopții 1 `5a8c6d76` pe `cc24ac5`: `antrenare punct-deoparte` vine înaintea lui `antrenare punct-nou`, iar copia 117.064 nu poate fi stricată de noaptea nouă (doar citește `punct.ck`, scrie în `deoparte/`). Cred: da, „sigur” pe cod (75 %).
5. Lista nopții 1: dacă `copiaza-pachet` sau `verifica-pachet --forma 16x768` nu ies bune, nici `punct-nou`, nici rândul nopții nu rulează (poarta P6-703 / P6-718) — deci `punct.ck` 117.064 rămâne neatins și nedeplasat. Cred: da (80 %).
6. Rândul nopții de pe ferestrele adevărate ale pachetului nou (nu sintetice) are pe cod un drum nevăzut pe placă la proba de 200 de pași (ex. `--faza-bucati` cu ferestrele pe grupe, trecerea bucăți → simboluri). Găsesc cel puțin un lucru „nevăzut pe placă” de numit. Cred: da (70 %).
7. Lista nopții a doua `f9f48844` (reluare după `ore-max`) nu are `punct-deoparte` / `punct-nou` și reia din punctul nopții 1, nu de la pasul 1. Cred: da (75 %).
8. Constatări noi de pierdere de date: 0 (70 %).
