# Ce avem azi (pasul B0)

> **Îndreptare (24 dec, 17:50, nota centrului de la 17:37): amestecul W2 de mai jos, cu ~53 % text de model, e cel VECHI.**
> Din noaptea de 23 dec (`DECIZII.md`, 23 dec 19:55, „da”-ul lui Adrian) Kronos se antrenează pe **„varianta 1”**: textele
> scrise de alte modele (TinyStories, `fabule_ro`, `cod_instruct` — 40,57 % din ferestrele amestecului K-C1, SCRIS în
> pre-înregistrarea Kronos `docs/preinregistrari/2026-12-23_marire_16x768.md` §7, citit la commit `c398fb3`) **au ieșit din antrenare și stau
> deoparte** (nu se șterg, pentru comparații mici). Locul lor l-a luat română adevărată deja pe disc. Partea din ferestre
> pe grupe, după §7 (SCRIS DE KRONOS, nu măsurat de mine): **wiki 30,26 %, web 28,37 %, cărți 8,52 %, europarl + tatoeba
> 1,09 %, cod_stack 14,53 %, numere 7,23 %, conversație 10,00 %, engleză (TinyStories) 0 %.** Pe simboluri, la brațul A
> (~2,81 mil. ferestre) modelul trece de ~2,8 ori prin wiki și web și de ~3,1 ori prin cărți într-o noapte. Rămân deocamdată
> cele 525 de replici de conversație scrise de un asistent AI, până găsește `examene` înlocuitor scris de oameni.
> Ce urmează în pagină descrie W2 așa cum a fost până pe 23 dec și rămâne ca istorie a datelor.

> **De ținut minte în toată biblioteca (centrul, 24 dec 19:55 și 20:02; Adrian, 20:01):** răspunsurile unui asistent AI
> din orice conversație **nu sunt text scris de oameni** și nu intră pe niciun raft. Raftul „scris de Adrian” a fost
> propus și oprit în aceeași seară: nu se scoate nimic din conversații.

Scris de sesiunea `biblioteca`, 24 dec 2026. Am citit: `examene/INVENTAR.md` și cele șase `examene/*/SURSE.md`;
`echipa-25/e25-pachete/` (`README.md`, `WIKI-NOU.md`, `DISCUTII.md`, `RULARE-TUF.md`, `LANT-DATE.md`);
`laborator-tuf/wiki-nou/` (rularea de azi); `echipa-25/e25-cercetas/fise/D-*.md`; din depozitul Kronos (doar citire,
commit `dd6ebdb`, 24 dec 15:18) `docs/DATE_surse.md`. N-am adus nicio sursă nouă și n-am schimbat nimic în altă parte.

Cum se citesc cifrele: **MĂSURAT** = numărat de un program (al lui Kronos, al Laboratorului sau al agentului `examene`),
**SCRIS DE SURSĂ** = cifra din pagina sursei, **SOCOTIT** = făcut de mine din cifre de mai sus (cu regula scrisă lângă).

## 1. Ce a învățat Kronos până azi (textul W2 și conversația)

W2 = **4.885.859.040 de octeți**, 1.341.190.791 de simboluri (MĂSURAT de Kronos). Amestecul se face după o regulă fixă
(`LANT-DATE.md`, veriga 5): 45 % TinyStories, 35 % română, 15 % cod, 5 % numere; din fiecare sursă se ia **începutul**,
până la partea ei. Partea fiecărei surse în W2 de mai jos e **SOCOTITĂ** din regulă (nu e numărată pe grupe; cifra
exactă o are Kronos în `harta_surse_w2.json`). „Curățat” = ce a rămas după curățarea lui Kronos (MĂSURAT, `DATE_surse.md`).

| sursa din W2 | cine a scris textul | licența (din `DATE_surse.md`) | curățat | în W2 (SOCOTIT) | se poate pune pe raft? |
|---|---|---|---|---|---|
| Wikipedia RO, copia 1 nov 2023 | oameni | CC BY-SA 3.0 + GFDL | 277.357 texte, 0,76 GB | ~513 MB | **da** — fapte, științe, toate treptele de „explicație” |
| FineWeb-2 `ron_Latn`, fișierul 0 din 20 | oameni (pagini web), ca grămadă | ODC-By 1.0; textele rămân ale site-urilor | 873.232 texte, 2,97 GB | ~513 MB | **cu grijă**: e web amestecat (reclame, magazine), fără categorii; de tăiat pe domenii mai târziu |
| Wikisource RO, copia 1 dec 2023 | oameni (cărți vechi, mai ales domeniu public) | CC BY-SA 3.0 + GFDL | 12.241 texte, 0,13 GB | ~130 MB (toată) | **da** — povești, literatură, filosofie (pasul B3: pe autori și genuri) |
| Europarl v8 en–ro | oameni (dezbateri și traducerile lor oficiale) | fără licență formală; Parlamentul permite refolosirea | 382.273 texte, 0,13 GB | ~130 MB (toată) | **da, de verificat** licența la sursă (B1) |
| Tatoeba en–ro (OPUS 2023) | oameni | CC BY 2.0 FR | 16.110 texte, 1,5 MB | ~1,5 MB (toată) | **da** — propoziții de zi cu zi |
| The Stack smol + dedup, Python | oameni (cod de pe GitHub) | licențe permisive pe fișier | 138.096 fișiere, 0,67 GB | ~660 MB | **da** — programare |
| **TinyStories** (engleză) | **GPT-4** (fișierul `TinyStoriesV2-GPT4-train.txt`) | CDLA-Sharing-1.0 | ~2,2 GB | **~2.199 MB (45 %)** | **nu** — text de model |
| **fabule_ro** (`ds-tf3-ro-3m`) | **alt model** (scrie chiar pe fișă) | Apache-2.0 | 2.310.788 texte, 3,52 GB | ~342 MB | **nu** — text de model |
| **cod_instruct** (`self-oss-instruct-sc2`) | **un model** (StarCoder2) | ODC-By | 50.193 perechi, 65,1 MB | ~65 MB (toată) | **nu** — text de model |
| numere (`numere_ws.py`) | un program al proiectului, din reguli | al proiectului | 260 MB scriși | ~244 MB | **nu** — nu e text de om (doar notat) |

**SOCOTIT:** din W2, cam **40 %** e text scris de oameni (~1,95 GB: Wikipedia, web, Wikisource, Europarl, Tatoeba, cod),
cam **53 %** e text de model (~2,6 GB: TinyStories, fabule, cod_instruct) și **5 %** numere de program.
Asta e cea mai importantă cifră din pagină: **biblioteca nouă pornește doar de la cele ~40 %**; restul nu poate intra pe
rafturi după legea lui Kronos. Ce se face cu ele în antrenările de azi hotărăște centrul / Adrian (e și întrebarea Î13 a
`e25-pachete`).

**Conversația** de azi (MĂSURAT de Kronos): `conv_ec1_be12` = 8.913.851 de simboluri, 130.504 înregistrări — perechi
**făcute din Wikipedia RO cu șabloane** (`conversatie_chat6`, 166.475 de rânduri). Textul răspunsului e al oamenilor
(propoziții din articole), forma întrebării e a șabloanelor → pe raftul „discuții” nu intră; e altceva decât discuția
omenească. În octombrie au fost și perechi Qwen și traduceri automate: scoase sau ținute deoparte de Adrian.

## 2. Ce e deja scos și n-a intrat încă în antrenare

| ce | unde | cât | starea |
|---|---|---|---|
| **Wikipedia nouă** (articolele din copia 1 dec 2026 care nu sunt în W2) | TUF | 103.081 texte de antrenare, 205 MB, **62,58 M simboluri** (+1.032 de validare) — MĂSURAT, `laborator-tuf/wiki-nou/rulare-20261224/` | **preliminar**: fără titlurile ținute deoparte și fără filtrul de examene al lui Kronos |
| **Toate articolele** desfăcute (copia 1 dec 2026) | TUF, `articole.jsonl` | **551.002 articole**, 1,12 GB — MĂSURAT | baza raftului „enciclopedia pe domenii” (pasul B2) |
| **Discuțiile** Wikipedia RO (Oracol + Cafenea) | TUF | 9.230 de fire, 43.907 replici, 5,80 M simboluri; **6.870 de fire cu răspuns lung** (5,49 M simboluri) — MĂSURAT | preliminar; mai ales despre Wikipedia (Cafeneaua = 93 % din fire) |
| Arhiva `rowiki-20261201` | TUF | 796.568.860 o., SHA-1 = cel publicat — MĂSURAT | sursa celor de mai sus |
| Conversația, valul doi (`examene/conversatie-2/`) | adusă în cloud de `examene`, propusă lui Kronos | Oracol 358 fire (572 KB), Cafenea 5.308 fire (8,9 MB), Tatoeba ro 42.478 propoziții (1,65 MB), XQuAD ro 1.069 (1,13 MB), MASSIVE ro 16.493 cereri (0,63 MB) — MĂSURAT | propunere la Kronos; se suprapune cu discuțiile de pe TUF (aceleași pagini, copie mai nouă) |
| Raționament (`examene/rationament/`) | rețete gata | GSM8K train 7.407 probleme (3,7 MB), ARC 4.156 întrebări (0,7 MB) — engleză, MĂSURAT | propunere la Kronos |
| Planificare (`examene/planificare/`) | rețetă gata | Wikibooks Cookbook: 1.193 de rețete, 1,02 MB — engleză, MĂSURAT | propunere la Kronos |
| Cod (`examene/cod/`) | rețete gata | MBPP 345 probleme (187 KB), Exercism 146 exerciții (568 KB) — MĂSURAT | propunere la Kronos |
| Documente lungi (`examene/context/`) | rețetă gata, nedescărcat | FineWeb-2 fișierele 1–19: ~2 GB de text lung pe fișier (MĂSURAT pe fișierul 0) | acordul de descărcare C-127 există |
| Plan mare de cod Kronos-Cod (`docs/kronos_cod/SURSE.md` în Kronos) | doar plan | ~3 miliarde de simboluri (SCRIS în plan) | **parcat** (`DECIZII.md`) |
| HPLT v2 română (în `DATE_surse.md` al lui Kronos) | doar notat | 166,65 GB, 608 fișiere (SCRIS DE SURSĂ) | licența citită de Kronos: CC0 pe „ambalaj”; nu încape în buget |

**Examenele** (doar trecute în catalog, niciodată pe rafturi): `examen_bpb`, `romana_bpb`, EC-1, R1, examenul de cod,
CTX-1 (Belebele, FLORES), RAT-1 (Global PIQA, GSM8K **test**, ARC **test**), PL1/PL2, R4 (subiectele oficiale EN și Bac,
pe TUF, `laborator-tuf/r4/`). Atenție la nume: GSM8K și ARC au o parte de antrenare (pe raft) și una de examen (deoparte).

## 3. Ce are Kronos pe fiecare raft din `PLAN.md` (azi)

„Curat” = scris de oameni, cu licență notată. Cifrele în MB de text.

| raft | ce e azi în W2 (scris de oameni) | ce e scos și așteaptă | golul |
|---|---|---|---|
| discuții | nimic omenesc (conversația e din șabloane) | 9.230 fire pe TUF (~5,8 M simboluri, ~17 MB SOCOTIT); valul doi (~12,9 MB) | **mare**: doar Wikipedia, mai ales despre Wikipedia; nimic pe domenii |
| povești, fabule, proverbe | Wikisource RO (~130 MB, nedespărțit pe genuri) | — | fabulele și poveștile din W2 sunt **de model**; proverbele nu sunt adunate nicăieri |
| filosofie | o parte din Wikisource și din Wikipedia (necunoscut cât) | — | nimic despărțit |
| științe | articolele Wikipedia (~513 MB, nedespărțit); ARC (0,7 MB, engleză) | Wikipedia nouă (205 MB) | nedespărțit pe domenii; manuale: niciunul |
| programare | The Stack Python (~660 MB) | MBPP + Exercism (0,75 MB) | doar Python; fără documentații, fără întrebări-răspuns; nimic în română |
| fapte | Wikipedia RO (~513 MB) | Wikipedia nouă (205 MB) | — (cel mai plin raft) |
| legi | nimic | — | **gol**: `legislatie.just.ro` a refuzat cererile automate (403, 23 dec) |
| business, management | doar ce e în Wikipedia și web | — | **gol** |
| mecanică, inginerie | doar ce e în Wikipedia și web | — | **gol** |
| medicină | doar ce e în Wikipedia și web | — | **gol** |
| planificare, raționament | articolele de matematică și logică din Wikipedia | GSM8K (3,7 MB), Cookbook (1,02 MB), engleză | **în română: gol** (`examene` n-a găsit nimic curat) |
| examene | — | — | separat, al agentului `examene` |

Pe scurt: azi Kronos are **un singur raft plin** (Wikipedia în română) și câteva bucăți mici în engleză. Restul se
caută în B1, treaptă cu treaptă (`HARTA.md`).

## 4. Uneltele care există (le folosesc, nu le schimb)

- **`echipa-25/e25-pachete/pachet_kronos`** (Rust, fără dependențe; `cargo test` în dosar): `bz2`, `xml_wiki`
  (citește arhivele Wikimedia), `wikitext` (wikitext → text, regulile în `WIKITEXT.md`), programele `desface`
  (arhivă → `articole.jsonl`), `wiki_nou` (ce e nou față de W2), `discutii` + `masura_fire` (paginile de discuții),
  `parquet` (+ `zstd`, `gzip`: citește seturile de pe Hugging Face), `tokenizer` (numără simbolurile W2), `curatare`
  (curățarea Kronos, portată la octet), `bpe`, `rex`. **De folosit la B2:** `articole.jsonl` are textul, dar nu și
  categoriile (le scoate `wikitext` — de verificat în cod la B2).
- **`examene/*/program/`** (Python standard): `aduna.py` (aduce doar de pe gazde permise, cu sume și plafoane),
  `extrage.py`, `suprapunere.py` (suprapunerea cu EC-1), `aduna_lungi.py`, `aduna_surse.py`, `scurgeri.py`.
- **La Kronos** (pe workstation): `curata_date_ws.py` (curățarea), `scurgeri_examen.py` (bucăți de 50 de litere față de
  examene) — filtrul prin care trece orice raft înainte de antrenare.
- **Lipsesc:** un program care pune un text pe raft după categorie (B2), un program de probă „20 de texte la întâmplare”
  pentru calitate, un cititor pentru cărțile din biblioteca liberă de texte vechi pe autori (B3).

## 5. Ce am observat (pentru centru)
- Copia W2 a Wikipediei nu are toate articolele din noiembrie 2023 (Laboratorul: „Automobile Dacia” apare ca nou):
  W2 are 442.389 de rânduri, din care 158.105 au fost aruncate la curățare ca prea scurte — deci raftul „fapte” e mai
  subțire decât pare.
- Discuțiile de pe TUF și valul doi al lui `examene` sunt **aceleași pagini** (Oracol, Cafenea) scoase cu două programe
  diferite: la B5 trebuie ales unul, ca să nu intre de două ori.
- XQuAD ro e „tradus profesionist” (de oameni, scrie în README): după legea de aici e primit (nu e traducere automată), dar
  îl notez în catalog cu „tradus de oameni”.
