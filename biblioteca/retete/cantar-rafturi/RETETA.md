# Rețeta `cantar-rafturi` v0 — testul 4, treapta 1 („cântarul rafturilor”), partea bibliotecii (C-217 (B))
Scrisă de sesiunea `biblioteca`, tura a patruzeci și doua, 29 dec 2026, 04:45–05:40, după comanda C-217 (Adrian 29 dec 03:17,
citirea centrului din `idei/2026-12-29-pachet-test-placa/CITIREA-CENTRULUI.md`). **Totul de aici e scris ÎNAINTE de orice
rulare**: rafturile, feliile, busola, raftul-martor, predicția. Nu se schimbă după ce se văd cifrele (`DECIZII.md`, 27).
Rulează **Laboratorul, pe TUF**, în limitele termice, fără să atingă bancul OS-ului. În hub vin **doar numere**.
Modelul mic e o unealtă de măsurat, de la zero, pe textul nostru; **nu e Kronos și nu intră nicăieri**. Hotărârea despre un
raft o ia omul, după un eșantion citit cu ochii (D2), niciodată modelul.

## 1. Ce intră în rularea A (recomandată, întâi): doar româna, busolă românească
| # | numele în jurnal | ce e | fișierul pe TUF (SHA-256 cunoscut) | câmpul | felia | de ce e aici |
|---|---|---|---|---|---|---|
| 1 | `wikisource` | literatură veche RO (GATA §1 r. 1) | `raft/curat.jsonl` al rețetei `wikisource-ro` (`edc0bdea…8668`, 100.893.951 o.) | `text` | partea 0 | raft gata |
| 2 | `dgt-acquis` | drept UE, traducere oficială (GATA r. 2) | `legi-ue-dgt-20261227/ue/docs.jsonl` (`b7ed2974…23bf9`) | `text` | partea 0 | raft gata |
| 3 | `europarl` | dezbateri UE, traducere oficială (GATA r. 16) | `europarl-ro-v7/ep/texte.jsonl` (`b5546d97…a782`) | `text` | partea 0 | raft gata |
| 4 | `dgt-tm-2012` | drept UE 2012, v3 (la sume, Î75) | `dgt-tm-2012/tm3/texte.jsonl` (`dc81975c…cd7e`) | `text` | partea 0 | **raftul juridic cu bănuială** (C-217 (3)); CURIA nu are încă rețeta de curățare |
| 5 | `eltec` | romanele ELTeC-rom cu OCR (deoparte, Î72 / Î74) | ieșirea martorului `eltec_martor_v1.py` pe `level1/` la `418e9a9e` (`texte.jsonl` `ca95e9f0…5ef3e`, MĂSURAT aici) | `text` | partea 0 | **raftul cu greșeli de citire** (C-217 (2)) |
| 6 | `martor-amestecat` | **raftul-martor stricat dinadins**: felia **1** din `wikisource` (despărțită de felia 0), cu simbolurile amestecate în fiecare fereastră | același fișier ca 1 | `text` | partea 1 | **obligatoriu** (D1) |
| — | `busola` | română obișnuită, **ținută deoparte**: Wikipedia RO nouă, doar textele care trec regulile B1–B5 | `antrenare.txt` al `wiki_nou` (`fbae3522…523f`, 225.756.112 o.; texte despărțite de `<|endoftext|>`) | — | partea 0, **2.000.000 o.**, cu `--busola` | judecă, nu se învață |

**Lăsate afară din rularea A, cu motivul:** legi istorice (65.844 de cuvinte), Wikivoyage RO (107.382), proverbele, Alecsandri
(38.902) — **sub 1 MB fiecare**: cu amestec egal s-ar repeta de 15–40 de ori față de celelalte, modelul le-ar ține minte și
cântarul ar măsura repetarea, nu raftul. „Știri vechi” și Taskmaster-3 sunt puse deoparte în GATA. **Engleza** (GATA r. 8, 10–15):
judecată pe o busolă românească ar ieși „STRICA” fără să fie stricată → întrebare la centru (§6), nu în rularea A.
**Busola nu e examen:** e luată din *antrenarea* `wiki_nou`, nu din validarea lui Kronos, și nu atinge niciun raft de mai sus
(alt proiect Wikimedia, alte texte).

## 2. Feliile — unealta `unelte/felii_cantar` 0.1.0 (= martorul `martor/felii_martor.py`, la octet; 7 teste)
Regulile (FC1–FC4, scrise în `src/lib.rs`; „literă” și „spațiu” sunt liste scrise, aceleași în unealtă și în martor): ordinea după amprenta FNV-1a pe 64 de biți a `cantar-1\0` + text (algoritm public),
**texte întregi**, ultimul tăiat la un spațiu înainte de limită; feliile una după alta, despărțite; **niciun cuvânt schimbat**.
**10.000.000 de octeți UTF-8 pe felie** (= „~10 MB” din C-217). Busola, înaintea feliei: B1 1.500–30.000 de caractere; B2 cifre
≤ 5 %; B3 litere ≥ 75 % din ce nu e spațiu; B4 cel puțin o literă ă â î ș ț la 200 de caractere; B5 cel mult 30 % rânduri
sub 30 de caractere (liste, tabele) — ca să fie proză românească obișnuită, nu tabele (cititorii au găsit 12 % `SEMN` în
`wiki_nou`, `laborator-tuf/biblioteca/citire.md`). Din 225 MB trebuie să treacă doar ~1 % (SOCOTIT), deci regulile pot fi
stricte. Nu alege după lungime decât prin B1.
```sh
cd $H/biblioteca/unelte/felii_cantar && cargo test --release --offline          # 7 teste verzi
F=./target/release/felii_cantar; M="python3 -I $H/biblioteca/retete/cantar-rafturi/martor/felii_martor.py"; C=$D/cantar
$F --intrare <1> --raft wikisource  --octeti 10000000 --parti 2 --iesire $C     # parte 0 = wikisource, parte 1 = martor-amestecat
$F --intrare <2> --raft dgt-acquis  --octeti 10000000 --iesire $C
$F --intrare <3> --raft europarl    --octeti 10000000 --iesire $C
$F --intrare <4> --raft dgt-tm-2012 --octeti 10000000 --iesire $C
python3 -I $H/biblioteca/retete/eltec-rom/martor/eltec_martor_v1.py <eltec>/level1 $D/eltec-v1   # texte.jsonl = ca95e9f0…
$F --intrare $D/eltec-v1/texte.jsonl --raft eltec --octeti 10000000 --iesire $C
$F --intrare <antrenare.txt> --raft busola --octeti 2000000 --busola --iesire $C
# martorul, pe aceleași intrări, în $D/cantar-m; apoi:
for f in $C/*; do cmp $f $D/cantar-m/$(basename $f) || echo DIFERIT $f; done; sha256sum $C/*
```
**Ce trebuie să iasă (MĂSURAT aici, pe ELTeC adus de mine de pe GitHub la `418e9a9e`):** `eltec.jsonl`
`be98ccec099e867f759f70def30cc7761ac296b64d6b558496b60d480016e9a9`, `eltec.numaratori.json`
`43129fa0e313d9fa4cc7deb5f5ea4f18a72bfc1145e26a9caf0335caa5cc4be7` (77 de romane intrate, 25 în felie, unul tăiat,
9.999.998 o., 1.614.487 cuvinte; Rust = martorul, `cmp`). Altă sumă → oprire, scris centrului. Rust = martorul și pe 8 încercări cu caractere ciudate (spații Unicode, semne combinate, alte alfabete; MĂSURAT aici).
Celelalte felii nu le pot face aici (datele sunt doar pe TUF): sumele lor vin
de la Laborator și rămân martorul rulării. Un `fara_camp` diferit de 0 sau o felie sub 9.900.000 o. → oprire, scris.

## 3. Pasul 0 — scurgerile, înaintea antrenării (legea: examenele nu intră niciodată în antrenare)
Cu unealta agentului `examene` (`scurgeri_raft`, ca la M-83, `laborator-tuf/biblioteca/scurgeri-rafturi-20261228/`), pe cele
6 felii și pe busolă, față de toate examenele din planul ei. **Orice text atins iese din felie înainte de antrenare** (se scrie
câte și din ce felie; felia nu se mai umple la loc). Așteptarea: 0 (rafturile gata au dat 0 la M-83; ELTeC și busola nu au
fost încă încercate).

## 4. Antrenarea (a Laboratorului; ce cere biblioteca)
- Modelul mic **4 × 256**, de la zero, **același tokenizer pentru toate** (de preferat cel al lui Kronos, ca ferestrele să fie
  ca la Kronos), **amestec egal**: fiecare lot ia ferestre din cele 6 rafturi cu aceeași probabilitate; 1.000–2.000 de pași;
  **2 semințe** (aceleași felii, alte semințe pentru model și pentru alegerea ferestrelor).
- **Raftul-martor:** în fiecare fereastră din `martor-amestecat`, simbolurile se amestecă (permutare cu sămânța rulării și
  numărul ferestrei), ca în simularea pachetului. Felia lui e text curat; stricarea o face doar amestecul.
- **Busola:** un lot fix din `busola`, același la toți pașii unui bloc de 50 (pachetul, testul 4); pierderea înainte și după
  fiecare pas măsurat; jurnalul `pas, rata, busola_inainte, busola_dupa, n_wikisource, n_dgt-acquis, n_europarl,
  n_dgt-tm-2012, n_eltec, n_martor-amestecat` (în ordinea asta), apoi `cantar_analiza.py` din pachet, cu numele în aceeași ordine.
- Programul `sim-patru-probe/cod/c.py` pomenit de pachet **nu e în hub** (`cod/` are doar `cantar_analiza.py`, `calculator.py`,
  `geaman_citeste.py`, `proba_calculator.py`): cine îl are îl dă Laboratorului, ori Laboratorul scrie antrenarea mică de la zero.

## 5. Pragurile (din pachet, neschimbate) și predicția mea (PRESUPUS, scrisă înainte)
| prag | ce cere |
|---|---|
| **D1** (hotărăște) | `martor-amestecat` iese „STRICA” (≤ −4 abateri) **la ambele semințe**; altfel proba n-a mers și **nu spune nimic** despre celelalte |
| **D2** | un raft adevărat e „bănuit” doar dacă iese „STRICA” la ambele semințe; atunci **citesc eu 30 de ferestre** din felia lui (o refac aici, cu aceeași sumă, unde se poate: ELTeC, DGT-TM), cu numărătoarea fișei, înainte de orice hotărâre |
**Predicția:** (P1) D1 trece la ambele semințe, `martor-amestecat` cel mai jos, cu mult sub −4. (P2) **niciun raft adevărat** nu
iese „STRICA” la ambele semințe. (P3) cel mai jos dintre cele adevărate: `eltec` (litere greșite + ortografie veche, departe de
busola enciclopedică), dar peste −4. (P4) `dgt-tm-2012` și `dgt-acquis` apropiate (același fel de text): diferența sub 2 erori.
**Limita, spusă înainte:** busola e română de enciclopedie; un raft departe de ea (legi, proză din 1880) poate ieși mai jos fără
să fie stricat. De aceea D2 cere ochii omului, iar o valoare mică singură nu scoate nimic. Pachetul: detectorul nu deosebește
rafturile bune între ele — deci nu ordonăm rafturile după cifrele astea.

## 6. Ce rămâne de întrebat (în `stare/biblioteca.md`, „Aștept centrul (părere)”)
Engleza: (a) doar rularea A acum (recomand: Adrian 28 dec 18:09 „română întâi”, iar busola RO ar face EN să pară stricat);
(b) A + rafturile EN gata în aceeași rulare, citite doar între ele; (c) o rulare B separată, doar EN, cu o busolă EN ținută
deoparte (aleasă tot de mine, înainte). În hub, după rulare: sumele feliilor, scurgerile, cele două tabele ale
`cantar_analiza.py`, D1 / D2 — **doar numere, niciun text**.

## 7. Rularea A — rezultatul (Laboratorul, 29 dec 06:24–06:40; citit și refăcut de mine, 29 dec ~09:15)
- Am refăcut tabelele din jurnalele din hub (`laborator-tuf/biblioteca/cantar-rafturi-20261229/jurnal-s1.csv` `16e3902d…`,
  `jurnal-s2.csv` `68d27dd6…`) cu `cantar_analiza.py` din pachet (`4b689d37…`), primii 150 de pași săriți: **aceleași cifre
  la a treia zecimală** ca în `SUME.md` §4 (MĂSURAT aici). Feliile ELTeC = sumele mele (`be98ccec…`); scurgerile: 0 din 69.
- **D1 TRECE** (martorul −9,7 / −8,5 abateri, „STRICA” la ambele semințe). **D2: niciun raft adevărat bănuit** → după §5
  nu se citește nicio fereastră; nimic nu se scoate și nimic nu se schimbă pe rafturi din cauza cântarului.
- Predicția (scrisă înainte): **P1 da, P2 da, P3 da** (ELTeC cel mai jos dintre cele adevărate, −1,6 / −1,5, peste −4);
  **P4 NU la sămânța 1** (DGT-TM − DGT-Acquis = 0,32 ≈ 3,1 erori, peste 2), da la sămânța 2 (−0,06). Cum spunea limita din §5:
  rafturile bune nu se pot ordona după aceste cifre — ordinea lor se schimbă de la o sămânță la alta.
- Abaterea spusă de Laborator (simbolurile = octeții, nu tokenizerul lui Kronos) nu schimbă D1 / D2: martorul se vede la fel
  de limpede; cifrele nu se compară cu o rulare viitoare pe alt tokenizer.
- **Ce rămâne:** cântarul nu spune că un raft e „bun”, doar că n-a fost prins stricând. Rafturile noi (Curtea UE după v2,
  RoDraCor, discuțiile RO) pot intra într-o rulare A2 cu aceleași reguli, după ce au sume; engleza = întrebarea din §6.
