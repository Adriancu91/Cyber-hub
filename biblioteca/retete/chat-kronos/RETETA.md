# Rețeta `chat-kronos` v0.2 — discuțiile lui Adrian cu Kronos, îndreptate de el (de rulat doar când vine primul fișier)
**v0.2 (tura a patruzecea, 28 dec 2026, ~21:05):** pasul 3 are acum unealta — `primire_jsonl` din `primire_text` 0.2.0 (10 teste).

Scrisă de sesiunea `biblioteca`, 28 dec 2026, ~19:50. Temeiul: `DECIZII.md` 28 dec 19:08 (Adrian 19:07); nota centrului din
`COADA.md` 19:08 și 19:26 p. 10. Fișa: `rafturi/chat-kronos.md`. Unealta: `unelte/compara_chat` 0.2.0 (22 de teste) și
`unelte/primire_text` 0.2.0 (10 teste; programul `primire_jsonl`). **Trece pe la centru înainte de prima rulare** (rețetă nouă; punctul 7 din `CLAUDE.md`).

## 0. Legea, pe scurt
- Textul nu intră niciodată în hub sau în vreun depozit. Pe TUF, în dosarul bibliotecii. În hub: doar `numaratori.json`.
- Unealta nu alege și nu judecă; alege și îndreaptă doar Adrian (om). Laboratorul rulează programele fără să citească textul.
- `kronos-primit` = text scris de Kronos (model), cu eticheta lui; nu se numără niciodată la „scris de oameni”.

## 1. Dosarele (pe TUF, în `<biblioteca>`, în afara hub-ului)
```text
<biblioteca>/primire/chat-kronos/<model>-<data>-original.txt   ← scos din chat de programul OS-ului; Adrian nu-l atinge
<biblioteca>/primire/chat-kronos/<model>-<data>-indreptat.txt  ← copia îndreptată de Adrian
<biblioteca>/chat-kronos/<model>-<data>/                       ← ieșirea (un dosar nou pe pereche de fișiere; nimic peste)
```
Numele fișierelor le dă programul de scoatere (OS / Laborator; ideea, punctul 1: „cu modelul și data în nume”).
Primirea **refuză** orice fișier care începe cu `masura-`, `raspunsuri-` sau `note-` (măsurătoarea `lista-adrian-01`).

## 2. Pașii (Laboratorul, prioritate mică; `H` = hub-ul la commitul care are rețeta)
```sh
B=<dosarul bibliotecii>; N=<model>-<data>; D=$B/chat-kronos/$N; test ! -e $D && mkdir -p $D   # dosar nou, gol
case "$N" in masura-*|raspunsuri-*|note-*) echo "oprit: fisier al masuratorii"; exit 1;; esac
(cd $H/biblioteca/unelte/compara_chat && cargo test --release --offline)    # 22 de teste verzi (altfel oprire)
(cd $H/biblioteca/unelte/compara_chat && cargo build --release --offline)
$H/biblioteca/unelte/compara_chat/target/release/compara_chat \
   --original $B/primire/chat-kronos/$N-original.txt --indreptat $B/primire/chat-kronos/$N-indreptat.txt --iesire $D
```
Apoi verificarea datelor despre oameni, pe ambele `.jsonl` (pasul 3), și urcarea numerelor:
`$D/numaratori.json` → `biblioteca/manifeste/chat-kronos-<model>-<data>.json` (doar numere și sume). `raport.txt` rămâne la Adrian.

## 3. Datele despre oameni (înainte de raft) — `primire_jsonl` (v0.2)
`compara_chat` nu caută date despre oameni (`CITESTE.md`); o face `primire_jsonl`, cu aceleași trei căutări ca la fișierele lui
Adrian (`primire_text`): `LEGATURA` (adrese de internet), `DATE_OAMENI` (e-mail, IP, 9+ cifre, IBAN, adresă de stradă),
`NUME_OAMENI` (două cuvinte la rând cu literă mare), pe întrebarea **și** pe răspunsul fiecărei perechi. Nu schimbă nimic:
perechile fără nimic găsit sunt copiate în `raft/` rând cu rând, la octet; cele oprite rămân doar în `$D` (ieșirea lui
`compara_chat`) și în `raport.txt`, cu motivul și ce s-a găsit, ca Adrian să hotărască.
```sh
(cd $H/biblioteca/unelte/primire_text && cargo test --release --offline)    # 10 teste verzi (altfel oprire)
(cd $H/biblioteca/unelte/primire_text && cargo build --release --offline)
P=$H/biblioteca/unelte/primire_text/target/release/primire_jsonl
$P --intrare $D --iesire $B/chat-kronos-raft/$N --lasa $B/primire/lasa-chat.txt --cuvinte-lasate $B/primire/cuvinte-lasate.txt
```
- **Eticheta e păzită:** fiecare rând din `kronos-primit.jsonl` trebuie să aibă eticheta lui Kronos, fiecare din
  `adrian-scris.jsonl` pe a lui Adrian; altfel programul se oprește (cod 1) și nu scrie raftul. Textul unui model nu
  poate trece drept text de om.
- **Lista „lasă”** (`lasa-chat.txt`, scrisă doar de Adrian): `kronos-primit.jsonl#<nr_indreptat> <amprentă>` (amprenta e
  scrisă în `raport.txt` lângă fiecare pereche oprită; dacă perechea se schimbă, se verifică din nou). Lipsa listei = nimic
  ridicat. `cuvinte-lasate.txt` (de ex. numele personajelor din poveștile lui) e aceeași listă ca la `text-adrian`.
- `--iesire` trebuie să fie un dosar nou (nimic scris peste). `raport.txt` poate avea un nume găsit: **nu urcă în hub**.
- În hub: doar `numaratori.json` al lui `primire_jsonl` (rânduri, primite, ridicate, oprite pe motiv, sume SHA-256) →
  `biblioteca/manifeste/chat-kronos-<model>-<data>.json`, lângă numerele de la pasul 2.
- Raftul `chat-kronos` = `$B/chat-kronos-raft/$N/raft/`. **Predicție (pe fișierele lui Adrian, înainte de cifre):** cod 0;
  `oprite` mici (discuțiile cu Kronos sunt despre lucruri, nu despre oameni); fiecare oprire o vede Adrian în raport.

## 4. Setul de validare
Nu se taie de bibliotecă: lista fixă de întrebări a lui Adrian (`lista-adrian-01`) e măsura, ținută separat de `examene` / Kronos.
Dacă Kronos vrea și o validare din discuții, o regulă după nume, ca V1 din `text-adrian`, se scrie înainte de primul fișier.

## 5. Predicția (înainte de orice fișier adevărat)
Pe fișierele lui Adrian nu prezic rata (e chiar ce se măsoară). Prezic doar forma: cod 0; `perechi` din original = numărul de
întrebări puse în fereastră; `raspunsuri_fara_intrebare` = 0 dacă programul de scoatere urmează felul „Dialog”; în `raport.txt`
niciun cuvânt din discuție (testul `t15`).
