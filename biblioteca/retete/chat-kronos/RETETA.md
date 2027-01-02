# Rețeta `chat-kronos` v0.3 — discuțiile lui Adrian cu Kronos, alese și îndreptate de Adrian
**v0.3 (tura a șaizeci și patra, 1 ian 2027, ~05:20; C-220 (D)):** rețeta urmează acum **forma ferestrei din OS**
(`integrare/cyber-universe/C-220/RASPUNS-A.md`, P6-735): numele fișierelor, titlul, fișierul îndreptat care are doar perechile
hotărâte. Unealta trece la `compara_chat` **0.3.0** (26 de teste): CK2, CK3 (paza etichetei), RH (rata pe cele hotărâte) și
cuvintele raftului, scrise în `unelte/compara_chat/FORMA.md` înainte de cod. Verificările V1–V5: `verifica.sh` (nou).
v0.2 (28 dec): pasul datelor despre oameni, `primire_jsonl`. v0.1 (28 dec): prima formă.

Temeiul: `DECIZII.md` 28 dec 19:08 (Adrian 19:07), 1 ian 02:09 (Adrian 02:04–02:08); `COMENZI.md` C-220 (D): „ia în primire
`compara_chat`, scrie fișa și rețeta raftului `chat-kronos` … cu proba pe un fișier mic făcut de mână; numără, nu alege”.
Fișa: `rafturi/chat-kronos.md`. **Trece pe la centru înainte de prima rulare** (punctul 7 din `CLAUDE.md`).

## 0. Legea, pe scurt
- **Eticheta raftului:** „discuții ale lui Adrian cu Kronos, alese și îndreptate de Adrian” (C-220 D). Două părți, niciodată
  amestecate: `kronos-primit` („răspuns al lui Kronos, primit de Adrian” — text de model) și `adrian-scris` („răspuns scris
  de Adrian”). `kronos-primit` **nu se numără niciodată la „scris de oameni”**.
- Textul nu intră niciodată în hub sau în vreun depozit: stă pe stick și pe TUF. În hub: doar `numaratori.json` (numere, sume).
- Unealta nu alege și nu judecă; alege și îndreaptă doar Adrian. Laboratorul rulează programele fără să citească textul.
  Niciun alt AI nu îndreaptă, nu notează și nu completează dialogul.
- Un răspuns neatins de Adrian nu intră nicăieri (fereastra nu-l scrie în fișierul îndreptat; `compara_chat` îl vede „lipsă”).

## 1. De unde vin fișierele și unde stau
```text
stație (OS):  /usb/kronos/discutii/AAAA-LL-ZZ_<model>_<suma8>-original.txt     ← scris singur de fereastră; doar crește
              /usb/kronos/discutii/AAAA-LL-ZZ_<model>_<suma8>-indreptat.txt    ← „lasă” / „îndreaptă” ale lui Adrian; doar crește
              (pe un disc `cyber.rw` cu model: /disk/kronos/discutii/, copiat pe stick de aplicația Fișiere)
TUF:          <biblioteca>/primire/chat-kronos/<aceleași nume>                 ← copiate de pe stick (Adrian sau Laboratorul)
              <biblioteca>/chat-kronos/<N>/                                    ← ieșirea compara_chat (dosar nou pe zi)
              <biblioteca>/chat-kronos-raft/<N>/raft/                          ← raftul, după datele despre oameni
```
`N` = numele fără `-original.txt` / `-indreptat.txt`, adică `AAAA-LL-ZZ_<model>_<suma8>` (un fișier pe zi **și pe model**).
Fila „Kronos” de pe TUF (C-220 B), dacă scrie aceeași formă și aceleași nume, intră pe același drum.

## 2. Verificările dinainte (V1–V5, `verifica.sh`; oricare pică → oprire, nimic rulat)
- **V1** — numele e `AAAA-LL-ZZ_<model>_<8 cifre hex>`.
- **V2** — există amândouă fișierele; titlul originalului e
  `Discuții cu Kronos · <ziua din nume> · de la HH:MM · model <model>_<suma8> · originalul, scris de fereastra`, iar titlul
  fișierului îndreptat are aceeași zi, același `model …` și „indreptat de Adrian”. (Titlul minte → nu rulăm.)
- **V3** — ziua din nume s-a încheiat (e înaintea zilei de azi, ora României): fișierele doar cresc, deci o zi se numără o dată, întreagă.
- **V4** — ziua nu are deja manifest în hub (`biblioteca/manifeste/chat-kronos-<N>.json`): a doua rulare pe un fișier crescut ar
  număra perechile de două ori. Dacă Adrian a mai lucrat pe o zi numărată → întrebare la centru, nu rulare peste.
- **V5** — numele nu începe cu `masura-`, `raspunsuri-`, `note-` (măsurătoarea `lista-adrian-01` nu ajunge pe raft).

## 3. Pașii (Laboratorul, prioritate mică; `H` = hub-ul la commitul cu rețeta v0.3, `B` = dosarul bibliotecii)
```sh
N=<AAAA-LL-ZZ_model_suma8>; P=$B/primire/chat-kronos; D=$B/chat-kronos/$N; R=$B/chat-kronos-raft/$N
sh $H/biblioteca/retete/chat-kronos/verifica.sh $P $N $H/biblioteca/manifeste || exit 1          # V1–V5
test ! -e $D && test ! -e $R || exit 1                                                             # dosare noi, nimic scris peste
(cd $H/biblioteca/unelte/compara_chat && cargo test --release --offline && cargo build --release --offline)  # 26 de teste verzi
$H/biblioteca/unelte/compara_chat/target/release/compara_chat \
   --original $P/$N-original.txt --indreptat $P/$N-indreptat.txt --iesire $D
(cd $H/biblioteca/unelte/primire_text && cargo test --release --offline && cargo build --release --offline)  # 10 teste verzi
$H/biblioteca/unelte/primire_text/target/release/primire_jsonl --intrare $D --iesire $R \
   --lasa $B/primire/lasa-chat.txt --cuvinte-lasate $B/primire/cuvinte-lasate.txt
```
- `primire_jsonl` caută pe întrebare și pe răspuns `LEGATURA`, `DATE_OAMENI`, `NUME_OAMENI` (ca la raftul `adrian`) și **nu schimbă
  nimic**: perechile curate sunt copiate la octet în `$R/raft/`; cele oprite rămân în `$D` și în `$R/raport.txt`, cu motivul, ca
  Adrian să hotărască. Lista „lasă” (`lasa-chat.txt`, doar a lui Adrian): `kronos-primit.jsonl#<nr> <amprentă>`; lipsa ei = nimic ridicat.
- **Eticheta e păzită de două ori:** `compara_chat` 0.3.0 (CK3: un rând cu răspunsul întocmai ca unul al lui Kronos din discuție
  merge la `kronos-primit`, oricum l-ar fi așezat Adrian) și `primire_jsonl` (fiecare rând cu eticheta fișierului lui, altfel cod 1).
- Cele două `raport.txt` rămân la Adrian (pe TUF); al doilea poate avea un nume găsit: **nu urcă în hub**.

## 4. Ce urcă în hub (manifestul zilei)
`biblioteca/manifeste/chat-kronos-<N>.json` = `$D/numaratori.json` (compara_chat) + `$R/numaratori.json` (primire_jsonl), alături.
Numerele cerute de C-220 pasul 3 se citesc de acolo:
- **perechi**: `lasate`, `indreptate`, `scoase` (din care `scoase_din_care_raspuns_gol`), `adaugate`, `lipsa_din_indreptat`;
- **cuvintele lui Adrian**: `cuvinte_raft.ale_lui_adrian` (întrebările + răspunsurile scrise de el, fără cuvintele lui Kronos rămase);
- **cuvintele lui Kronos rămase neschimbate**: `cuvinte_raft.ale_lui_kronos_neschimbate` (răspunsurile lăsate + cuvintele păstrate
  în cele îndreptate);
- **rata greșelilor** (`rata_greselilor`, regula din 28 dec, neschimbată) și **rata pe cele hotărâte** (`rata_pe_hotarate`, vezi §7 a).
Tabelul rulărilor, zi cu zi, îl ține Kronos; biblioteca doar urcă manifestul și scrie rândul în `CATALOG.md` / `GATA-PENTRU-KRONOS.md`
(pe rând separat, cu cele două părți despărțite).

## 5. Predicția (înainte de orice fișier adevărat)
Pe fișierele lui Adrian nu prezic rata (e chiar ce se măsoară). Prezic forma: V1–V5 trec; cod 0 la ambele programe; `rânduri în afara
perechilor` = 1 în fiecare fișier (titlul) + 0 răspunsuri fără întrebare; `adaugate` = 0 (fereastra nu adaugă perechi; dacă Adrian
adaugă de mână, se văd aici); `paza_etichetei` = 0; `oprite` mici; în rapoarte niciun cuvânt din discuție.

## 6. Proba pe fișiere făcute de mână (MĂSURAT azi, 1 ian 2027, în sesiunea bibliotecii; texte inventate de mine, doar pentru probă)
Două fișiere în forma ferestrei (titlul, o linie goală între două discuții, un răspuns pe două rânduri; fișierul îndreptat doar cu
perechile hotărâte): 5 perechi în original; hotărâri: 1 îndreptată, 2 lăsate (una e **a doua** dintre două întrebări la fel, prima fiind
scoasă — cazul spus de OS), 1 scoasă, 1 neatinsă. Aceleași fișiere sunt testul `t26` din `compara_chat`.
- **Cu 0.2.0 (ce era):** lăsate 1, îndreptate 2, scoase 2, rata 800 ‰ — și **răspunsul lui Kronos „lăsat” ieșea în `adrian-scris.jsonl`
  cu eticheta „răspuns scris de Adrian”** (potrivirea „prima cu prima” lega prima întrebare, scoasă, de perechea lăsată). Greșeală de
  etichetă, adică de legea lui Kronos → 0.3.0.
- **Cu 0.3.0, prezis înainte de rulare și ieșit la fel:** lăsate 2, îndreptate 1, scoase 2 (lipsă 2: una scoasă, una neatinsă), rata
  3 / 5 = 600 ‰, rata pe cele hotărâte 1 / 3 = 333 ‰, mutate 0, paza 0; cuvinte: întrebări 15, răspunsuri Adrian 5, răspunsuri Kronos
  primite 12, păstrate din Kronos în cea îndreptată 1 → **ale lui Adrian 19, ale lui Kronos neschimbate 13**; `kronos-primit` 2 rânduri,
  `adrian-scris` 1. `primire_jsonl`: 3 primite, 0 oprite, raftul la octet cu ieșirea (sume SHA-256 egale). `verifica.sh`: fiecare
  oprire încercată (V1 nume; V2 fișier lipsă, titlul originalului, titlul celui îndreptat; V3 zi neîncheiată; V4 manifest existent;
  V5 nume de măsurătoare) și trecerea.
- Teste: `compara_chat` 26 / 26 (4 noi: `t23` CK2, `t24` CK3 pe îndreptată, `t25` RH, `t26` proba de mână; `t22` schimbat la CK3,
  cu motivul scris în test), `primire_text` 10 / 10, `extrage_adrian` neatins (28 / 28 cu noul `compara_chat`).

## 7. De cerut (prin centru) — nu țin rețeta, dar schimbă ce măsoară numerele
- **(a) către OS:** „scoate” să scrie în fișierul îndreptat perechea cu `Răspuns:` **gol** (forma din `FORMA.md` o știe deja:
  „scoasă prin răspuns gol”, nu intră nicăieri). Acum „scoate” și „neatins” arată la fel (lipsă), deci `rata_greselilor` numără și
  răspunsurile pe care Adrian nu le-a citit încă drept greșeli. Cu cererea (a), `rata_pe_hotarate` e rata adevărată, iar
  `lipsa_din_indreptat` = câte a lăsat nehotărâte. Fără ea, biblioteca scrie lângă rată „cuprinde și nehotărâtele”.
- **(b) către Laborator (fila de pe TUF, C-220 B):** aceeași formă și aceleași nume ca fereastra OS-ului; altfel V2 oprește.
- **(c) de știut:** răspunsurile din ferestre mai vechi ale aceleiași zile se hotărăsc doar în fereastra lor (RASPUNS-A); cele
  rămase nehotărâte nu intră nicăieri — e bine așa.
- **(d) potrivit la nota centrului din 2 ian 07:03 (DECIZII 2 ian 05:52; tura a șaptezeci și una):** locul de vorbit e acum
  **stația** (S270 al lui Kronos: pagina de chat salvează originalul și îndreptatul în forma `FORMA.md`). Rețeta nu se schimbă:
  fișierele zilei ajung pe TUF (drumul îl spune Kronos / Laboratorul), `verifica.sh` (V1–V5) le verifică întâi, iar dacă pagina
  stației scrie alte nume sau titluri decât fereastra OS-ului, V2 oprește și scriu centrului. **În date intră doar perechile cu
  răspunsul scris de Adrian (`adrian-scris`) sau lăsate de el cu „bine” (`kronos-primit`, doar cele hotărâte)**; cele nehotărâte
  rămân afară (ca la (c)). Numărătoarea „bine / rău / scris” a stației (S273) trebuie să iasă egală cu a lui `compara_chat`
  (lăsate / scoase / îndreptate): altfel oprire și scris centrului. Cererea (a) către OS rămâne pentru mai târziu.

## 8. Ce nu hotărăște biblioteca
Dacă partea `kronos-primit` intră la învățare (propunerea lui Kronos, `integrare/kronos/C-220/RASPUNS-C.md` §4: nu, sau raft separat
cu o trecere), câte treceri are `adrian-scris` și ce pondere are raftul — le hotărăște Adrian. Raftul le ține despărțite ca oricare
alegere să se poată face fără altă rulare. Setul de validare: lista fixă a lui Adrian (`lista-adrian-01`), ținută de `examene` / Kronos.
