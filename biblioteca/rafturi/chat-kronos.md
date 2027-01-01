# Fișa raftului `chat-kronos` — „discuții ale lui Adrian cu Kronos, alese și îndreptate de Adrian”

Scrisă de sesiunea `biblioteca`, tura a treizeci și noua, 28 dec 2026, ~19:50 (nota centrului 19:08; direcția lui Adrian din
28 dec 19:07, `DECIZII.md`; răspunsul centrului 19:26 p. 10). **Adusă la zi 1 ian 2027, ~05:20 (tura a șaizeci și patra,
C-220 D):** eticheta raftului din C-220; forma ferestrei din OS (P6-735); rețeta v0.3; unealta `compara_chat` 0.3.0.
**Starea: gol — rețetă scrisă (v0.3), de trecut pe la centru; nimic de rulat** până vine prima zi încheiată de discuții.
Rețeta: `retete/chat-kronos/RETETA.md` (+ `verifica.sh`). Unealta: `unelte/compara_chat` 0.3.0 (26 de teste).

## 1. Ce e raftul și eticheta
- Adrian vorbește cu Kronos; fereastra din OS scrie singură discuția zilei („originalul”, `Întrebare:` / `Răspuns:`) și, lângă
  fiecare răspuns, el alege „lasă”, „îndreaptă” (rescrie) sau „scoate”; ce alege ajunge în fișierul „îndreptat”, alături. Pe telefon,
  la fel, prin fila de pe TUF (C-220 B), dacă scrie aceeași formă. Unealta compară cele două fișiere și **doar numără**; nu alege, nu judecă, nu rescrie. Alege și îndreaptă doar Adrian.
- **Două părți, cu etichete diferite, niciodată amestecate:**
  - `chat-kronos/kronos-primit` — perechile lăsate de Adrian (și, după CK1, cele cu răspunsul lui Kronos sub o întrebare
    schimbată): **„răspuns al lui Kronos, verificat și primit de Adrian”**. Răspunsul e scris de un model (Kronos), nu de un
    om; intră doar pentru că Adrian l-a hotărât (19:07) și doar cu această etichetă.
  - `chat-kronos/adrian-scris` — perechile îndreptate și adăugate: **„răspuns scris de Adrian”** (întrebările sunt ale lui oricum).
- Nu e o sursă publică: nu are pagină de licență; dreptul vine de la autor (Adrian). **Nimic din text nu intră în hub** (nici
  bucăți, nici titluri, nici întrebări); în hub doar `numaratori.json`.

## 2. Condițiile (din DECIZII 19:07 și părerea supraveghetorului Kronos, 19:40, în `idei/2026-12-28-adrian-kronos-isi-scrie-text.md`)
- Se folosește doar **după prima linie** (Kronos-ul nou știe româna binișor); cel mult ~10 % din amestec, mereu lângă text scris
  de oameni, cu probă pe o copie față de martorul fără el (regula scrisă înainte) — acestea le hotărăsc Kronos și Adrian, nu biblioteca.
- Partea `kronos-primit` e text de model: **nu se numără niciodată la „scris de oameni”**, în nicio sumă a bibliotecii
  (`GATA-PENTRU-KRONOS.md` îl ține pe rând separat).
- Întrebările **măsurătorii** (`lista-adrian-01`, `echipa-25/e25-masura-adrian/REGULA.md` §6) nu ajung pe raft: primirea refuză
  fișierele care încep cu `masura-`, `raspunsuri-`, `note-`; filtrul de scurgeri al lui Kronos trece peste amestec înaintea
  fiecărei antrenări (potriviri = 0).
- Date despre oameni: după comparare, ambele părți trec prin `primire_jsonl` (`primire_text` 0.2.0; opririle `DATE_OAMENI`,
  `NUME_OAMENI`, `LEGATURA`, ca la raftul `adrian`; rețeta v0.2 §3); Adrian ridică o oprire doar cu rândul „lasă”.

- **Paza etichetei (0.3.0, CK2 + CK3):** un răspuns întocmai ca unul scris de Kronos în discuție merge mereu la `kronos-primit`,
  oriunde l-ar fi pus Adrian; proba de mână a arătat că 0.2.0 putea da un răspuns al lui Kronos drept „scris de Adrian” (rețeta §6).

## 3. Regulile de curățare
Doar normalizarea N a `compara_chat` (ș ț cu virgulă, spații); `primire_jsonl` nu schimbă nimic (copiază rândurile la octet). Niciun cuvânt schimbat de noi; nicio
îndreptare „cu mâna” (1 %) pe acest raft: îndreptarea e chiar munca lui Adrian, iar numărul ei e măsura.

## 4. Proba
Ca la raftul `adrian` (Î56 (1)): **fără probă citită** de noi — judecă autorul. Programul face verificările scrise; Adrian își
citește `raport.txt`. Unealta e încercată pe texte inventate: 22 de teste (0.2.0) + un exemplu de mână al meu (6 perechi: 2
lăsate, 1 îndreptată, 3 scoase, 2 adăugate, rata 4 / 6 = 666 la mie, CK1 = 1), cum am prezis înainte de rulare. MĂSURAT 28 dec.
**1 ian 2027 (0.3.0), proba de mână în forma ferestrei** (5 perechi; rețeta §6, testul `t26`): lăsate 2, îndreptate 1, scoase 2,
rata 600 ‰, pe cele hotărâte 333 ‰; ale lui Adrian 19 cuvinte, ale lui Kronos neschimbate 13; `primire_jsonl` 0 oprite.
Prezis înainte, ieșit la fel. MĂSURAT.

## 5. Ce se măsoară cu el
(1 ian) Pe zi, în manifest: perechile, **cuvintele lui Adrian** (`cuvinte_raft.ale_lui_adrian`), **cuvintele lui Kronos rămase
neschimbate** (`ale_lui_kronos_neschimbate`), rata și rata pe cele hotărâte. Cât timp fereastra nu scrie „scoate” ca răspuns gol
(cererea din rețetă §7 a), rata cuprinde și răspunsurile nehotărâte încă.

`rata_greselilor` din fiecare `numaratori.json`, pe rulare, e chiar măsura lui Adrian („vedem cum scade numărul de greșeli”).
Numerele urcă în `manifeste/chat-kronos-<data>.json`; tabelul rulărilor îl ține Kronos. De știut: o întrebare schimbată mult
de Adrian se numără „scoasă + adăugată” (rata crește puțin); se vede în `adaugate_cu_raspuns_din_chat`.
