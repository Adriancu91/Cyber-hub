# Mutarea rafturilor „gata” de pe TUF pe stație (C-216, nota centrului 30 dec 15:28; Adrian 15:27, punctul 9) — v1

Scris de sesiunea `biblioteca`, tura a cincizeci și patra, 30 dec 2026, ~16:40. **Doar copiere**: nicio descărcare, niciun text
citit, nimic schimbat în fișiere. Pe stație textul îl ia Kronos (`surse_zero.json`, scurgerile CM-1 + R4, pachetul B2 / B3);
biblioteca doar spune **ce** se mută și **cum se verifică**. Ce intră în antrenare hotărăște Adrian, după filtrul lui Kronos.

## 1. Ce se mută: `LISTA.tsv` (v0: 26 de fișiere, 3 părți; v1: 50 de rânduri, ca `PLECARE.tsv` — vezi §4)
`LISTA.tsv` (lângă fișierul acesta; SHA-256 îl scrie commitul) are un rând pe fișier: raftul, limba, calea pe TUF (față de
dosarul bibliotecii, `~/biblioteca-kronos/`), rolul, octeții și SHA-256 (MĂSURAT, din hub) sau `-` (nu sunt în hub), cuvintele
(MĂSURAT pe TUF), propunerea.
| parte | ce | fișiere | cuvinte la învățare | starea |
|---|---|---|---|---|
| **A** | româna din surse publice, rândurile 1–6 și 16–18 din `GATA-PENTRU-KRONOS.md` §1 | 9 | **63.904.484** (+ 1.145 de proverbe) | semnat de centru (29 dec 21:35; DGT-TM 30 dec 04:41) |
| **B** | „datele noastre”: `adrian-carti`, `adrian-chatgpt`, `adrian-claude`, `adrian-claude-canale` (v0.8) | 8 (4 de învățare + 4 `DOAR-PENTRU-MASURARE`) | **83.326** (+ 6.896 validare) | cărțile semnate (29 dec); conversațiile „gata” (Adrian 15:31) |
| **C** | engleza propusă „intră” (§1 rândurile 8, 10–15) | 9 | **92.232.643** | **nesemnată anume de centru** (semnătura din §4 numește româna și cărțile); Kronos o socotește în amestec („cu engleza «gata» și codul”) — **centrul spune dacă se mută** |
Mărimea pe disc (SOCOTIT): A ~0,45 GB, B < 2 MB, C ~0,55 GB — **sub 1,1 GB** cu totul.
**Nu se mută:** rândurile „pus deoparte” (Wikiștiri, Taskmaster-3), tot ce e „deoparte” (discuțiile RO, ELTeC, Biblia 1688,
voce, `deoparte/` din fiecare ieșire `adrian-*`), `prieteni-whatsapp` (Î81), FineWeb-2 (iese din amestec, Î78 = a, Adrian 15:27),
GPT-Neo (doar măsurat), nimic din `examene`.

## 2. Pașii (Laboratorul, pe TUF; apoi pe stație)
1. **La plecare**, pe TUF: pentru fiecare rând, `sha256sum` și `stat -c %s` pe fișier; **unde `LISTA.tsv` are suma, trebuie să
   fie aceeași** (altfel rândul nu pleacă, se scrie în hub). Unde are `-`, suma de la plecare devine suma rândului (o scrie
   Laboratorul în `laborator-tuf/biblioteca/mutare-statie/PLECARE.tsv`, aceleași coloane).
2. Rândurile cu cale `<…>` (4, 5, 19, 21, 23, 25, 26): Laboratorul pune calea exactă, cum o are pe disc (doar numele, nimic citit).
   - **Rândul 5 (proverbe):** ieșirea `proverbe` are 1.894 de proverbe pe 24 de pagini; raftul e **doar pagina „Proverbe
     românești”, 1.145** (Î3, fișa `rafturi/wikimedia-ro-mic.md` §12). Laboratorul mută fișierul întreg, iar alegerea paginii o
     face Kronos la `surse_zero` după câmpul paginii — sau, dacă centrul vrea fișier separat, îl scriu eu ca rețetă mică (v0.1).
   - **Rândurile 21 și 23:** ieșirile M-59 (SICP, Go, cele 4 cărți Rust, PostgreSQL; Boole × 2, Rouse Ball, *forall x*), câte un
     fișier pe sursă; cuvintele pe sursă sunt în `manifeste/programare-en.json`, `programare-rust.json`, `programare-en-c.json`,
     `gutenberg-boole.json`, `gutenberg-rouse-ball.json`, `forallx-1.40.json`.
3. **Pe stație** se păstrează aceeași împărțire: `biblioteca/<parte>/<raft>/…`, fișierele **`DOAR-PENTRU-MASURARE` într-un dosar
   separat** (`biblioteca/masurare/<raft>/`), niciodată lângă cele de învățare. Lângă fiecare raft: rândul lui din
   `ATRIBUIRI.md` și fișierele cerute de licență (`SURSA.txt` la Europarl, `README.md` la Taskmaster-1, `LICENSE` la MultiWOZ și M1,
   licențele programării).
4. **La sosire**, pe stație: aceleași `sha256sum` și octeți; **toate rândurile trebuie să fie egale cu plecarea**. Un rând diferit
   se copiază încă o dată; a doua oară diferit → oprire, se scrie în hub.
5. În hub (`laborator-tuf/biblioteca/mutare-statie/`): `PLECARE.tsv`, `SOSIRE.tsv` (doar căi relative, octeți, sume) și un rând
   „N / 26 egale”. Niciun text, nicio cale de rețea.

## 3. Cum se judecă (scris înainte de copiere)
- **MS1** rândurile cu sumă în hub: la plecare = `LISTA.tsv` (23 de rânduri; fără sumă în hub: 5, 21, 23). **MS2** toate cele 26 (sau 17, dacă partea C nu se
  mută): sosire = plecare, la octet. **MS3** octeții cunoscuți (rândurile 1, 2, 4, 6, 7, 8, 22) = `LISTA.tsv`.
- **MS4** cuvintele la învățare pe stație (numărate de Kronos la `surse_zero`, bucăți despărțite de spații): A 63.904.484 (+ proverbele),
  B 83.326, C 92.232.643. O diferență de numărare (alt fel de a tăia cuvintele) nu oprește; o sumă diferită oprește.

## 4. v1 (tura a cincizeci și cincea, 30 dec ~20:37): sumele de la plecare trecute în `LISTA.tsv`; MS1 și MS3 judecate
`LISTA.tsv` v1 are **aceleași 50 de rânduri ca `PLECARE.tsv`** (Laborator M-95), cu calea exactă, octeții și SHA-256 din plecare
la fiecare rând; rândurile 21 și 23 sunt despărțite pe surse (21a–21g, 23a–23d), iar fișierele de licență sunt rânduri
`insotitor` (7i, 18i, 19i, 20i, 21bi…23di; nu intră la învățare). Coloana nouă `suma_din` spune de unde e suma.
- **MS1 (scris înainte):** cele 23 de rânduri cu sumă în hub: **23 / 23 egale** la plecare (MĂSURAT de Laborator, judecat de mine).
- **MS3:** octeții cunoscuți (rândurile 1, 2, 4, 6, 7, 8, 22): **6 / 7 egali**; rândul 4 (Wikivoyage) **745.554**, nu 723.043 — greșeala
  era a mea: 723.043 sunt octeții textului din `rowikivoyage.numaratori.json`, nu ai fișierului `curat.jsonl` (suma e aceeași, deci
  fișierul e cel bun). Îndreptat (nota centrului 17:36).
- **Cuvintele pe rânduri noi** (din manifestele pe sursă, MĂSURAT): SICP 177.929, Go 427.099, Rust book 176.796, reference 85.020,
  nomicon 43.336, by-example 48.319, PostgreSQL 811.829 (= **1.770.328**; în v0 scrisesem 1.770.324, din totalul §1 r. 11 socotit
  cu P3 „minus 15.132”, dar P3 măsurat dă 1.261.113, nu 1.261.109); Boole 126.705 + 21.423, Rouse Ball 117.022, *forall x* 39.790.
- **Totaluri v1 (SOCOTIT din rânduri):** A **63.904.484** (+ proverbele), B **83.326**, C **92.232.647** (+4 față de v0). Octeții
  fișierelor: A 448.361.275, B 673.434, C 555.249.369 = **1.004.284.078** (arhiva `tar` are 1.004.369.920: + `CAI.tsv`, `PLECARE.tsv`,
  `ATRIBUIRI.md` și antetele `tar` — se potrivește).
- **MS2** (sosire = plecare) și **MS4** (cuvintele pe stație) le dă executantul Kronos în `SOSIRE.tsv` (S261) — încă nesosite la 20:37.

## 5. MS2 și MS4 judecate (tura a cincizeci și șasea, 30 dec ~23:58), după `integrare/kronos/C-216/SOSIRE_S261.tsv` (S261)
- **MS2 (scris înainte: sosire = plecare, la octet): 50 / 50 egale — TRECE.** Am comparat eu, rând cu rând, octeții și SHA-256 din
  `SOSIRE_S261.tsv` cu `LISTA.tsv` v1 (= `PLECARE.tsv`): **50 de rânduri, 50 egale, 0 lipsă, 0 diferite** (MĂSURAT, program de
  comparație rulat azi); coloana „rezultat” a executantului: 50 × „egal”.
- **MS4 (cuvintele la învățare pe stație, numărate de Kronos; `stare/kronos.md`, 30 dec):** A **63.941.996** (cu proverbele) față de
  63.904.484 + proverbele (**+37.512**, din care o parte sunt chiar proverbele, nenumărate de noi); B **83.326** = 83.326 (la fel);
  C **92.274.087** față de 92.232.647 (**+41.444**, +0,045 %). Regula scrisă înainte: „o diferență de numărare nu oprește; o sumă
  diferită oprește” — sumele sunt toate egale (MS2), deci **MS4 TRECE**; diferențele vin din felul de a tăia cuvintele, nu din
  fișiere. Mutarea e încheiată din partea bibliotecii: MS1 23 / 23, MS2 50 / 50, MS3 7 / 7 (după îndreptarea rândului 4), MS4 trece.
