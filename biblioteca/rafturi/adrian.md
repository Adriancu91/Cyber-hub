# Fișa rafturilor `adrian` și `prieteni` (textul scris de Adrian și de prietenii și testerii lui)

Scrisă de sesiunea `biblioteca`, 27 dec 2026 (nota centrului 02:11 și 02:17; direcția lui Adrian 02:10 și 02:16).
**Starea: rețetă aprobată (v0.2, Î56 — 27 dec 07:06), fără text încă.** Rețeta: `retete/text-adrian/RETETA.md`.

## 1. Sursa și „licența”
- Autorul e Adrian (raftul `adrian`) sau un prieten / tester cu voia lui trecută de Adrian (raftul `prieteni`). Nu e o
  sursă publică: nu are pagină de licență; dreptul de folosire vine din voia autorului, scrisă de Adrian în `voie.tsv`
  (pe TUF). **Nimic din text nu intră în hub** (nici bucăți, nici titluri, nici numele fișierelor).
- Legea lui Kronos: doar text scris de oameni. Programul nu poate ghici un text făcut de un AI; regula e cea din
  `FORMAT-TEXT-ADRIAN.md` („scris de el sau dictat, nu făcut și nu rescris de un AI”), iar centrul o ține la Adrian.

## 2. Regulile de curățare
Doar N1–N7 (codarea și așezarea, rețeta §3); niciun cuvânt schimbat; opririle și notele pe motiv. Îndreptările mărunte
„cu mâna” (1 %) **nu se fac** pe acest raft: autorul e de față și își îndreaptă singur textul din raport.

## 3. Proba
Hotărârea Î56 (1): pe raftul `adrian` **nu se face probă citită** (autorul hotărăște; programul face verificările scrise;
Adrian își citește raportul). Pe raftul `prieteni`, proba de 30 o face un cititor pe TUF, **doar cu „da”-ul lui Adrian**,
cerut de centru la primul text al unui prieten. Unealta e încercată pe fișiere inventate (rețeta §6).

## 4. Ce urmează
Centrul i-a spus lui Adrian unde pune fișierele (`<biblioteca>/primire/adrian/` pe TUF); la primele fișiere, Laboratorul rulează rețeta și urcă
`numaratori.json` în `manifeste/`; eu scriu aici numărătorile (MĂSURAT) și, la „da”, `PREDARE → kronos`.

## 5. Sursa a doua a raftului `adrian`: mesajele lui din conversații (C-218, 29 dec 2026)
- **De unde:** exportul datelor contului lui Adrian (îl cere doar el), lăsat pe TUF, desfăcut deoparte de Laborator.
  Hotărârea: `DECIZII.md` 29 dec 13:21 (Adrian 13:20) — doar vorbele lui, cuvânt cu cuvânt; răspunsurile asistentului nu.
- **Unealta și regulile:** `unelte/extrage_adrian` 0.1.0; `retete/text-adrian-chat/RETETA.md` v0.1 (17 motive, alegerea
  conversațiilor, validarea pe conversații întregi). Ieșirea pe raftul `adrian`, cu **listă de validare proprie**
  (`<biblioteca>/adrian-chat/validare.txt`), separată de fișierele din `primire/adrian` și de `adrian-carti`.
- **Starea:** rețetă propusă (Î79), unealtă testată pe un export inventat; **fără text încă**. Aștept forma exportului
  (`--structura`, de la Laborator) după ce Adrian aduce exportul (C-218 B).
- **Proba:** propusă o probă de 30 de mesaje citită de Adrian pe TUF (Î79 (5)); până la răspuns, nimic „gata”.

## 6. Sursa a treia a raftului `adrian`: mesajele lui din exportul celuilalt cont (C-218, 30 dec 2026)
- **De unde:** Adrian, 30 dec 00:42 (`DECIZII.md` 00:43): și-a descărcat datele celuilalt cont de conversații (~600 MB, mai ales
  atașări; textul în `conversations.json`); arhiva ajunge pe TUF prin el, Laboratorul o desface deoparte.
- **Unealta și regulile:** `unelte/extrage_adrian` 0.2.0 cu `--fel arbore` (mesajele într-un arbore de noduri, autorul cu rol,
  textul în părți — forma PRESUPUSĂ, de confirmat cu `--structura`); aceleași reguli ca la sursa a doua; motivul nou `D_VOCE`
  (transcrierile vocii lui → deoparte). Rețeta: `retete/text-adrian-chat/RETETA.md` v0.2 §8.
- Ieșirea pe raftul `adrian`, dosar `adrian-chatgpt`, **listă de validare proprie**; numărătorile pe sursă (manifest separat).
- **Starea (30 dec 01:25):** arhiva e pe TUF (Adrian, 00:51); structura urcată de Laborator (161 de conversații în două fișiere,
  3.739 de mesaje ale lui, 8.495 ale asistentului — MĂSURAT de Laborator) **confirmă forma**; `extrage_adrian` 0.3.0 (13 teste)
  citește ambele fișiere și găsește copiii după părinte. Rețeta v0.3 §8b–§8c: comanda pentru Laborator și predicția.
  **Fără text încă** (nicio rulare); fără probă citită; nimic „gata”. Î82 (1), (2) rămân.
- **Rularea M-89 (Laboratorul, 30 dec 02:13; citită de tura a patruzeci și noua, ~04:40):** P1–P4 și P6 trec, **P5 cade** (o
  transcriere a omului cu câmpul `text` gol — numele câmpului e bun); oprită, ieșirea nefolosită. 4 conversații alese, 245 de
  mesaje / 9.087 de cuvinte luate, 3 la validare (MĂSURAT de Laborator, doar numere). `extrage_adrian` **0.4.0** (16 teste; doar
  numărătorile se schimbă) și rețeta **v0.4 §8d** (rularea din nou, predicția P1–P8). Motivele scot 304 din 614 mesaje după
  lista din §8c (49,5 %) și 366 cu `FARA_TEXT` și `DUBLURA` (59,6 %); după cuvinte, `P_CHEIE` singur scoate 37.652 — numărătorile pe tipar
  vin cu v0.4 (nota centrului 04:41; Î84). Î82 = (1) a, (2) a (centrul, 04:41).
- **30 dec 2026, 13:30 (tura a cincizeci și treia):** ChatGPT scris — proba de 30 citită de Adrian **trece** (12:00); dictatul —
  **oprit de Adrian** (11:59: „Nu mai pune dictatul”; proba lui nu trecuse la 11:55): tot rămâne `D_VOCE`, deoparte.
  Exportul Claude (`conversations`, alegerea „toate”) rulat de Laborator (09:42, C1–C9): 1.325 + 173 de mesaje, 43.527 + 7.064 de
  cuvinte (MĂSURAT); manifestul `adrian-claude-2026-12-30-v07`. Gaura rapoartelor lipite (nota centrului 11:31): `extrage_adrian`
  **0.7.0** cu `D_FORMAT` (DEOPARTE, doar scoate) și canalele (`--fel canale`, CC4); rețeta v0.8 §10, cu trei rulări noi și
  predicțiile lor. Proba: a lui Adrian (scris trece; Claude: M-94); a cititorului bibliotecii nu se face (textul nu se citește).
