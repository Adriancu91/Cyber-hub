GATA
# e25-chat-unelte — starea (2026-12-28 19:23)

**Pasul:** toți cei patru pași din SARCINA.md sunt făcuți (SIMULARE pe procesor, doar texte inventate).

**Ce e predat și unde** (totul în `echipa-25/e25-chat-unelte/`):
- `FORMA.md` — forma celor două fișiere (discuția scoasă din chat + fișierul îndreptat de Adrian) și regulile de numărat, scrise înainte de cod.
- `PREDICTIE.md` (înainte) și `REZULTAT.md` (după): 6 din 7 preziceri ținute; una greșită în bine (credeam că 1–3 teste pică la prima rulare; au trecut toate).
- `compara_chat/` — unealta (Rust, fără dependențe; biblioteca `no_std + alloc`, programul cu `std` doar pentru fișiere) + `compara_chat/CITESTE.md` + `tests/compara.rs` (20 de teste, toate trec).
- `PROVENIENTA.md` — SHA-256 după FIPS 180-4, restul algoritmi de manual, scriși de noi.

**Ce numără:** lăsate / îndreptate / scoase (și câte prin răspuns gol) / adăugate / mutate / întrebări ușor schimbate; cuvintele schimbate la fiecare răspuns îndreptat; rata greșelilor = (îndreptate + scoase) / (lăsate + îndreptate + scoase), ca fracție și la mie.
**Ce scrie:** `numaratori.json` (doar numere + SHA-256; singurul pentru hub), `raport.txt` (pentru Adrian, doar numere de perechi), `kronos-primit.jsonl` („răspuns al lui Kronos, primit de Adrian”), `adrian-scris.jsonl` („răspuns scris de Adrian”). Cele două JSONL au text: rămân pe TUF.

PREDARE → biblioteca: unealta `compara_chat`, în `echipa-25/e25-chat-unelte/compara_chat/` (de mutat în `biblioteca/unelte/` când vrea biblioteca). Se verifică: `cd echipa-25/e25-chat-unelte/compara_chat && cargo test` (20 trec), apoi `compara_chat --original <f> --indreptat <f> --iesire <dosar>`; regulile în `FORMA.md`, folosirea în `CITESTE.md`.

**Ce urmează (nu al meu):**
- `cyber-universe` / `laborator-tuf`: fișierul scos din chat să aibă forma din `FORMA.md` (`Întrebare:` / `Răspuns:`, linie goală între discuții). Dacă scrie altfel, se schimbă doar funcția `citeste`.
- `biblioteca`: raftul `chat-kronos` și rețeta (unealta dă deja cele două JSONL cu etichete); textul trece tot prin `primire_text` pentru datele despre oameni.

**De știut (hotărâri luate de mine, scrise în FORMA.md înainte de rulări; centrul le poate schimba):**
- potrivirea „aproape” a întrebărilor: cel mult un sfert din cuvinte schimbate, minimum 4 cuvinte; se numără și se arată separat;
- o pereche cu răspunsul lăsat gol de Adrian se numără „scoasă”; un răspuns schimbat doar la ş → ș sau la spații se numără „lăsat”.

**Blocaje:** niciunul. Nemăsurat: niciun fișier adevărat scos din chat (nu există încă), deci nicio rată adevărată.
