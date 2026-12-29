# Rețeta „politicile, îndrumările și paginile de ajutor ale Wikipediei RO” (catalog 2.10) — v0.3, sesiunea `biblioteca`, 29 dec 2026

Raftul: **`wikipedia-ro-proiect`** (text explicativ despre cum se scrie o enciclopedie: surse, neutralitate, titluri,
note, conflict de interese, purtarea între editori). Fișa cu proba: `rafturi/wikipedia-ro-proiect.md`.
Felul de text: (a) explicație; limba: română. **Nicio descărcare nouă:** arhiva e deja pe TUF.

## 1. Sursa și licența
- Arhiva de pe TUF: `rowiki-20261201-pages-articles.xml.bz2`, 796.568.860 o., SHA-256 `94929cf0…5291a2` (din
  `echipa-25/e25-pachete/RULARE-TUF.md`, aceeași arhivă ca `wiki_nou`). Ea are și paginile proiectului (spațiile 4 și 12).
- Licența: CC BY-SA 4.0 + GFDL, ca la 2.1 (`dumps.wikimedia.org/legal.html`, citită 24 dec). Atribuirea:
  „contribuitorii Wikipediei în limba română”, `ro.wikipedia.org`; aceeași licență mai departe.
- Câte pagini sunt (MĂSURAT azi pe indexul copiei `rowiki-20261201-pages-articles-multistream-index.txt.bz2`,
  16.200.837 o., SHA-1 `be750a02…e3e1f9f9` = cel din `dumpstatus.json`; titlurile, fără text): **22.982 „Wikipedia:”**
  și **108 „Ajutor:”** (cu redirecționările). Din cele 22.982, 17.080 sunt „Pagini de șters/…” (cu ș și cu ş).

## 2. Regulile (scrise înainte de probă; aceleași la fiecare rulare) — unealta `unelte/proiect_wiki` 0.1.0 → 0.2.0 (§2b) → **0.3.0** (§2c)
Primul motiv câștigă. Pagina scoasă nu lasă nimic în urmă (doar id-ul și motivul, în `afara.tsv`, pe TUF).
- **PW0** doar spațiile 4 („Wikipedia:”) și 12 („Ajutor:”); redirecționările afară.
- **PW1 `TITLU`**: afară paginile ale căror titluri încep cu una din cele 36 de vorbe din `TITLURI_AFARA` (discuțiile de
  ștergere și de recuperare — centrul 28 dec 19:26 p. 5: NU acum —, voturi, candidaturi, cereri, reclamații, arbitraj,
  concursuri, întâlniri, comunicate, căsuțe de utilizator, Cafeneaua și Oracolul, luate deja) și orice „/Arhivă…”.
- **PW2 `SEMNATA`**: pagina întreagă afară dacă wikitext-ul are **orice** urmă de om anume: legătură spre o pagină de
  utilizator (Utilizator:, User:, Discuție Utilizator:, User talk:) sau spre contribuțiile cuiva, șabloanele de chemare
  (`{{u}}`, `{{ping}}`, `{{re}}`, `{{nesemnat}}` …), ora unei semnături („12:34 (EET)”). Mai strict decât la discuții:
  aici nu înlocuim nume, scoatem pagina (Î2 p. 2, CLAUDE.md p. 2).
- **PW3**: afară paginile inactive (`{{Pagină învechită}}`, categoria „Pagini învechite” → `INVECHIT`; punctul 4: o regulă
  veche, depășită, nu se învață ca regulă de azi), propunerile neadoptate (`{{Propunere}}` → `PROPUNERE`), glumele
  (`{{Umor}}`, „Umor Wikipedia” → `UMOR`).
- **PW4 `FARA_MARCAJ`** (doar spațiul 4): rămân numai paginile cu semnul comunității pus pe ele — șabloanele
  `{{Politica Wikipedia}}` / `{{Policy}}` → politică, `{{Îndrumare}}` / `{{Guideline}}` → îndrumare, `{{Eseu}}` /
  `{{Eseu ghid}}` → eseu, `{{Supliment}}` → supliment, sau categoriile puse de mână „Politica oficială Wikipedia”,
  „Îndrumări Wikipedia”, „Îndrumări de stil Wikipedia”, „Wikipedia:Eseuri”, „Wikipedia:Eseuri ghid”, „Suplimente politici
  și îndrumări Wikipedia”, „Ajutor Wikipedia”, „Wikipedia cum-se-face” (→ ajutor). Numele din șabloanele aflate în arhivă
  (`Format:…`, citite azi). Paginile „Ajutor:” intră toate la pasul acesta. Criteriul e un semn pus de oameni, nu gustul meu
  (CLAUDE.md, „Ales”); arunc peste jumătate din spațiu, dar partea aruncată e mai ales discuții și liste (punctul 6: întreb).
- **PW5 curățarea**: desfacerea plină `pachet_kronos::plin` (cea de la `wiki_nou`, formulele `[…]`, codul cum e azi),
  apoi `curatare::normalizeaza` (ș/ț cu virgulă, rânduri); se scot rândurile care sunt doar comenzi rapide (`WP:PDVN`) și
  rândurile cu `[…]` sub 4 cuvinte.
- **PW6 `CONTACT`** (e-mail sau telefon în text), **PW7 `ALTA_LIMBA`** (mai multe cuvinte mărunte englezești decât
  românești), **PW8 `GAURI`** (≥ 5 `[…]`) și **`SCURT`** (sub 80 de cuvinte), **PW9 `DUBLURA`** (text identic).
- **Fără tăietura „după 2022”** (cea de la Î17 era pentru cele trei proiecte mici): arhiva nu are data reviziei în
  `pachet_kronos::xml_wiki`, iar articolele aceleiași arhive (`wiki_nou`) n-au avut-o. **Întreb centrul** (Î80).
- Nimic rescris: nicio îndreptare de mână în v0.

## 2b. v0.2 — regulile adăugate după proba 1 (25 / 35, §5), scrise înainte de proba 2
- **PW2b**: și legăturile spre un utilizator al altui proiect (`[[en:User:…]]`, `[[:m:User:…]]`) → `SEMNATA` (proba 1:
  un nume de utilizator rămas într-o listă de legături englezești).
- **PW5b**: înainte de desfacere se scot din wikitext secțiunile „Vezi și”, „Legături externe”, „Linkuri utile”, „Note”,
  „Referințe”, „Bibliografie”, „Surse”, „Mai multe informații” (14 nume, `SECTIUNI_AFARA`), până la titlul următor de
  același nivel; rândurile `[[Categorie:…]]` din ele rămân (forma W2: categoriile pe rânduri la sfârșit).
- **PW5c**: adresele web (`http…`, `www.…`, până la spațiu) se scot din text; rândul rămas sub 3 cuvinte se scoate.
- **PW7b `FARA_DIACRITICE`**: sub 2 % litere ă â î ș ț din toate literele → afară (textul scris fără diacritice; în
  proba 1, 1,32 % la pagina fără diacritice, cel puțin 2,92 % la celelalte 34).
- **PW8 `MARCAJ`**: peste 8 semne de marcaj (`{{ }} [[ ]] < > =`) la 1.000 de caractere → afară (proba 1: pagina de
  ajutor plină de cod 13,4; celelalte cel mult 4,4).
- **`GAURA` (înlocuiește „GAURI ≥ 5”)**: orice `[…]` rămas → pagina **deoparte** (`gauri.jsonl`, „de citit după”), nu pe
  raft și nici aruncată — ca la `wiki_nou` (`CITITOR.md`, 25 dec 02:36). Golurile vin din șabloane mărunte pe care
  desfacerea nu le știe (de ex. linia lungă `{{mdash}}`): se întorc pe raft când le știe `pachet_kronos`.

## 3. Cum am făcut regulile (cinstit)
Am citit întâi o **explorare** de 150 de titluri luate la întâmplare (sămânța 20261229) din cele 1.615 „Wikipedia:” fără
„/” și 108 „Ajutor:”: 96 de redirecționări; din 54 de pagini, regulile de mai sus păstrează 20 (18.689 de cuvinte).
De acolo am luat numele șabloanelor și ale categoriilor. **Proba (§5) e pe alte pagini**, alese după ce regulile au fost
scrise și urcate în hub.

## 4. Rularea pe TUF (Laboratorul, prioritate mică; ~10–20 min, memorie < 200 MB SOCOTIT)
```
cd biblioteca/unelte/proiect_wiki && cargo build --release && cargo test --release
target/release/proiect_wiki ~/laborator-sim/wiki-nou/rowiki-20261201-pages-articles.xml.bz2 \
  --iesire ~/biblioteca-kronos/wikipedia-ro-proiect/20261201
```
Ieșirea (pe TUF, deoparte): `pagini.jsonl` (raftul), `gauri.jsonl` (deoparte, „de citit după”), `afara.tsv`, `numaratori.json`. **În hub doar** `numaratori.json`, în
`laborator-tuf/biblioteca/wikipedia-ro-proiect/` (are `intrare_sha256` = suma arhivei: trebuie `94929cf0…5291a2`).

## 5. Proba (înainte de orice `PREDARE → kronos`)
- Cadrul: titlurile din index care trec PW1 (2.871, din care 1.404 subpagini), fără cele 150 ale explorării. Sămânța
  **20261230**: 400 de titluri; aduc din copia multistream doar fluxurile lor (cereri pe bucăți, câțiva zeci de MB,
  în afara hub-ului, șterse la sfârșit), rulez unealta, iar din paginile păstrate citesc **30** luate cu sămânța
  **20261231** (toate, dacă sunt mai puține de 40), după `CITITOR.md`.
- Numărătoarea: curate / cu resturi / altă limbă / `MASINA` (bănuială de text generat sau tradus automat) / dubluri /
  învechite / **un nume de om anume** (trebuie 0). Sub 27 / 30 curate → regula se îndreaptă și proba se repetă pe altele.

## 6. Predicția (scrisă înainte de probă și de rularea pe TUF; regula de judecată nu se schimbă după cifre)
- **P1** pe toată arhiva: rămân **200–450 de pagini**, **0,15–0,5 mil. de cuvinte** (SOCOTIT: ~13 % din cadrul de sus
  păstrat la explorare × ~900 de cuvinte; subpaginile adaugă puțin). Sub 0,15 sau peste 0,8 mil. = predicție ratată.
- **P2** motivul cel mai des, după redirecționări: `TITLU` (paginile de ștergere), apoi `FARA_MARCAJ`.
- **P3** proba: ≥ 27 / 30 curate, 0 nume de oameni.
- **P1 rămâne regula** și pentru v0.2: se judecă pe raft + deoparte (`pastrate_cuvinte` + `deoparte_gaura.cuvinte`).
  Scris în plus, înainte de proba 2: din ce rămâne, **20–40 % merge deoparte** pentru găuri (SOCOTIT din proba 1).

## 7. Proba 1 (v0.1.0) — rezultatul (MĂSURAT; citirea: `rafturi/wikipedia-ro-proiect.md` §3)
- 400 + 300 de titluri (semințele 20261230 și 20261232; a doua tragere fiindcă din primele 400 au rămas doar 22 de
  pagini): **35 de pagini păstrate, toate citite: 25 curate**, 10 cu resturi (găuri `[…]` 6, marcaj și adrese web 2, fără
  diacritice 1, un rând rupt la început 1), **1 nume de utilizator rămas** (într-o legătură `en:User:`), 3 `DELICAT`.
  **Sub 27 / 30 → regula se îndreaptă (§2b) și proba se repetă pe alte pagini.**
- Proba 2 (v0.2.0): cadrul de la §5 fără cele 850 de titluri folosite; sămânța **20261233**, 700 de titluri; citesc
  toate paginile de pe raft (fără cele deoparte), cel puțin 30.


## 8. Proba 2 (v0.2.0) — rezultatul (MĂSURAT; citirea: fișa §4)
- 700 + 200 de titluri noi (semințele 20261233 și 20261234; a doua tragere ca să ajung la 30): **34 de pagini pe raft,
  toate citite: 27 curate**, 0 nume de utilizator, 0 date de contact. Cele 7: **5 „goluri ascunse”** (exemplul anunțat
  cu „…astfel:” / „…următor:” e un șablon sau o imagine pe care desfacerea o pierde fără `[…]`), **1 copie dintr-o lucrare
  cu drepturi** (pagina spune singură că e copia unui tabel dintr-un dicționar din 2005), 1 listă goală lăsată de autori.
  **27 / 34 = 79 % → sub prag; regula se îndreaptă (§2c), proba 3 pe alte pagini.**

## 2c. v0.3 — regulile adăugate după proba 2, scrise înainte de proba 3
- **PW3b `LICENTA`**: paginile de pe lista `SCOASE_LICENTA` (azi 1: id 839573, copia unui tabel dintr-un dicționar cu
  drepturi) → afară, cu motivul scris în cod. Lista crește doar cu pagini citite, fiecare cu motivul; **o arăt centrului**.
- **PW8b `GOL_ASCUNS`**: un rând de wikitext care se termină în „:”, urmat (după semnele de listă) de un șablon, o
  imagine, o galerie sau un tabel → pagina **deoparte**, ca `GAURA` (nu pe raft, nu aruncată). `{{f|…}}`, `{{tl|…}}`,
  `{{tlx|…}}` nu se socotesc (desfacerea scrie numele șablonului). Pe proba 2: prinde cele 5 goluri, nicio pagină bună.
- **Proba 3 (v0.3.0)**: cadrul de la §5 fără cele 1.750 de titluri folosite până acum (rămân 1.271); sămânța
  **20261235**, 900 de titluri; citesc toate paginile de pe raft. Prag: ≥ 90 % curate, 0 nume, 0 contact.

## 9. Proba 3 (v0.3.0 → 0.3.1) și cifrele pe aproape tot cadrul (MĂSURAT; fișa §5–§6)
- 900 + 150 de titluri (semințele 20261235 și 20261236): **33 de pagini pe raft, 29 curate (87,9 %)** cu 0.3.0. O
  greșeală de program (semne invizibile U+200E / U+00A0 în numele categoriilor și ale titlurilor) lăsase o propunere pe
  raft și liste „Vezi și”; **0.3.1** o îndreaptă fără să schimbe vreo regulă scrisă → **29 / 32 = 90,6 %**. Întrebarea
  dacă proba se socotește: Î80.
- Cu 0.3.1 pe toate cele 2.800 de pagini aduse (din 3.021 ale cadrului): **98 de pagini / 91.075 de cuvinte pe raft**,
  49 / 74.387 deoparte. Predicțiile §6 judecate în fișă §6 (P1 ratată la pagini, P2 ratată, „20–40 %” ratată).
- Rularea pe TUF se face cu **0.3.1** (comanda din §4 neschimbată).
