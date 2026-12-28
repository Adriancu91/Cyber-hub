# Rețeta `chat-kronos` v0.1 — discuțiile lui Adrian cu Kronos, îndreptate de el (de rulat doar când vine primul fișier)

Scrisă de sesiunea `biblioteca`, 28 dec 2026, ~19:50. Temeiul: `DECIZII.md` 28 dec 19:08 (Adrian 19:07); nota centrului din
`COADA.md` 19:08 și 19:26 p. 10. Fișa: `rafturi/chat-kronos.md`. Unealta: `unelte/compara_chat` 0.2.0 (22 de teste) și
`unelte/primire_text` 0.1.0 (8 teste). **Trece pe la centru înainte de prima rulare** (rețetă nouă; punctul 7 din `CLAUDE.md`).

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

## 3. Datele despre oameni (înainte de raft)
`compara_chat` nu caută date despre oameni (`CITESTE.md`). Până are `primire_text` un mod pentru JSONL (de scris de mine, v0.2 a
rețetei), Laboratorul **nu pune nimic pe raft**: lasă ieșirea în `$D` și scrie în hub doar numerele de la pasul 2. Raftul rămâne
gol până la v0.2 (pasul următor al bibliotecii, fără grabă: folosirea e oricum după prima linie).

## 4. Setul de validare
Nu se taie de bibliotecă: lista fixă de întrebări a lui Adrian (`lista-adrian-01`) e măsura, ținută separat de `examene` / Kronos.
Dacă Kronos vrea și o validare din discuții, o regulă după nume, ca V1 din `text-adrian`, se scrie înainte de primul fișier.

## 5. Predicția (înainte de orice fișier adevărat)
Pe fișierele lui Adrian nu prezic rata (e chiar ce se măsoară). Prezic doar forma: cod 0; `perechi` din original = numărul de
întrebări puse în fereastră; `raspunsuri_fara_intrebare` = 0 dacă programul de scoatere urmează felul „Dialog”; în `raport.txt`
niciun cuvânt din discuție (testul `t15`).
