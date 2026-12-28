# Fișa raftului `chat-kronos` (discuțiile lui Adrian cu Kronos, verificate și îndreptate de el)

Scrisă de sesiunea `biblioteca`, tura a treizeci și noua, 28 dec 2026, ~19:50 (nota centrului 19:08; direcția lui Adrian din
28 dec 19:07, `DECIZII.md`; răspunsul centrului 19:26 p. 10). **Starea: gol — rețetă scrisă (v0.1), nimic de rulat** până vine
primul fișier al lui Adrian. Rețeta: `retete/chat-kronos/RETETA.md`. Unealta: `unelte/compara_chat` 0.2.0.

## 1. Ce e raftul și eticheta
- Adrian vorbește cu Kronos; discuția se salvează într-un fișier (`Întrebare:` / `Răspuns:`); **el** o verifică și o îndreaptă pe
  o copie. Unealta compară cele două fișiere și **doar numără**; nu alege, nu judecă, nu rescrie. Alege și îndreaptă doar Adrian.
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

## 3. Regulile de curățare
Doar normalizarea N a `compara_chat` (ș ț cu virgulă, spații); `primire_jsonl` nu schimbă nimic (copiază rândurile la octet). Niciun cuvânt schimbat de noi; nicio
îndreptare „cu mâna” (1 %) pe acest raft: îndreptarea e chiar munca lui Adrian, iar numărul ei e măsura.

## 4. Proba
Ca la raftul `adrian` (Î56 (1)): **fără probă citită** de noi — judecă autorul. Programul face verificările scrise; Adrian își
citește `raport.txt`. Unealta e încercată pe texte inventate: 22 de teste (0.2.0) + un exemplu de mână al meu (6 perechi: 2
lăsate, 1 îndreptată, 3 scoase, 2 adăugate, rata 4 / 6 = 666 la mie, CK1 = 1), cum am prezis înainte de rulare. MĂSURAT aici azi.

## 5. Ce se măsoară cu el
`rata_greselilor` din fiecare `numaratori.json`, pe rulare, e chiar măsura lui Adrian („vedem cum scade numărul de greșeli”).
Numerele urcă în `manifeste/chat-kronos-<data>.json`; tabelul rulărilor îl ține Kronos. De știut: o întrebare schimbată mult
de Adrian se numără „scoasă + adăugată” (rata crește puțin); se vede în `adaugate_cu_raspuns_din_chat`.
