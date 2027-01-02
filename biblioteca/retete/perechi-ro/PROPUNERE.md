# Perechi „Întrebare / Răspuns” așezate de program din text scris de oameni — propunerea pe hârtie (C-220, nota centrului 2 ian 05:52)

Scrisă de sesiunea `biblioteca`, 2 ian 2027, ~09:05 (tura a șaptezeci și una). **Nimic nu s-a rulat pe TUF, nimic nu intră în
pachet.** Adrian (DECIZII 2 ian 05:47, 05:52): „e ca și cum aș vorbi singur”; „facem perechi din chatul cu mine din WhatsApp,
din cărțile mele etc.”. Ce s-a văzut în primul chat: modelul nopții 2 nu ține cont de întrebare (cade pe o frază de discurs din
Parlamentul European). Ponderile sunt ale lui Kronos; licența fiecărei surse și regulile de mai jos sunt ale mele.

## 0. Regulile comune (aceleași la fiecare rulare; fără AI, fără text scris de noi în răspuns)
- **Forma:** `Întrebare: …` / `Răspuns: …`, ca în pagina de chat (FORMA.md). O pereche pe rând în `perechi.jsonl`, cu
  `sursa`, `fel`, id-ul textului din care vine și eticheta raftului.
- **Răspunsul e mereu text de om, neschimbat** (doar ce face deja desfacerea sursei: marcaj, spații). **Întrebarea** e fie tot
  text de om (replica dinainte, la dialog), fie un **tipar fix de 3–4 cuvinte în jurul unui nume luat din sursă** (doar la
  definiții și proverbe, §1–§2: „Ce este X?”, „Ce înseamnă proverbul «P»?”). Tiparul e singurul text care nu e al sursei:
  îl scriu în fișa raftului și îl număr separat (`cuvinte_tipar`), ca Kronos să-l poată cântări sau tăia. *Tiparul l-a cerut
  Adrian (05:52, „Ce este X?”); îl semnalez totuși la punctul 9 (marginea legii lui Kronos): nu e text de antrenare scris de
  noi, e o etichetă de formă.*
- **Regula de alegere e scrisă înainte**, cu cât rămâne și cât se pierde; nu aleg perechi una câte una.
- **Raftul nou:** `perechi-ro`, eticheta „**perechi așezate de un program din text scris de oameni (textul neschimbat; întrebarea =
  replica dinainte sau un tipar fix)**”, cu un sub-raft pe fel (§1–§6). Nu se adună la „scris de oameni” din `GATA-PENTRU-KRONOS.md`
  §1: **e același text, a doua oară, în altă formă** (definițiile sunt din Wikipedia, proverbele din Wikicitat). Kronos hotărăște
  dacă îl pune în locul textului simplu sau lângă el.
- **Proba de 30 pentru Adrian:** 30 de perechi luate la întâmplare după o sămânță scrisă înainte (10 definiții, 10 proverbe, 10
  replici de teatru — felurile care pot fi gata întâi), într-un fișier pe TUF, lângă date, ca la celelalte probe; în hub doar numerele.
  Eu citesc aceleași 30 din sursele publice (ca la §8d din `retete/wikipedia-ro-domenii/RETETA.md`).
- **Examenele:** perechile de definiții seamănă cu întrebările de examen („Ce este …?”): filtrul lui Kronos față de examene trece
  peste raftul întreg înainte de orice set (`PREDARE → kronos`), iar `examene` primește lista întrebărilor (fără răspunsuri).

## 1. Definiții din Wikipedia RO (D01–D09) — „Ce este X?” + prima frază
- **De unde:** articolele numărate în D01–D09 (aceleași reguli ca raftul: fără `AFARA_AUTOMAT`, fără `IN_VIATA`, ≥ 300 de
  caractere), textul v7 de pe TUF. Licența: CC BY-SA 4.0 + GFDL (`dumps.wikimedia.org/legal.html`, citit 30 dec), atribuirea ca la raft.
- **Regula (D1–D6):** D1 prima frază a primului paragraf (până la primul „. ” urmat de majusculă); D2 fraza începe cu titlul
  articolului fără paranteza de la sfârșit („Fizica”, nu „Fizica (știință)”), la fel scris, literă mare la început; D3 după titlu și
  cel mult o paranteză sau o apoziție între virgule (≤ 12 cuvinte) urmează **„este” sau „sunt”** (nu „a fost”: biografiile oamenilor
  morți ies — ar da „Ce este Ion Creangă?”); D4 fraza are 6–60 de cuvinte și se termină cu punct; D5 fără `[…]` (gaura desfacerii),
  fără „se poate referi la”, fără titluri „Listă de …”; D6 întrebarea: „Ce este X?” (sau „Ce sunt X?” când verbul e „sunt”).
- **Cât (SOCOTIT):** pe o probă a mea din copia publică `rowiki-20261201` (20 de fluxuri bz2 la întâmplare, sămânța 20270102;
  474 de articole ≥ 300 de caractere, citite de un program de probă, nepăstrate): **66,7 %** au prima frază „'''X''' … este / sunt”
  (MĂSURAT pe probă; proba e strânsă pe fluxuri, deci plaja e largă). Pe D01–D09 fără biografii (~125.000 de articole, SOCOTIT din
  170.699 − 45.377, cu suprapuneri) → **60.000–100.000 de perechi**, ~20–30 de cuvinte răspunsul → **~1,5–2,5 mil. de cuvinte**.
  Cifra exactă o dă numărătoarea de pe TUF (§7), înainte de orice probă.
- **De știut:** 86 % din cuvintele D01–D09 sunt deja în W2 (Kronos a văzut fraza; acum o vede ca răspuns). Multe definiții sunt de
  tipar („… este o comună în raionul …”): numărătoarea le desparte pe domenii, ca Kronos să poată tăia D05 dacă vrea.

## 2. Proverbe cu tâlcul lor (Wikicitat, raftul „proverbe românești”, gata)
- **Perechea:** „Ce înseamnă proverbul «P»?” + explicația scrisă pe pagină, neschimbată.
- **Cât:** **501 proverbe cu explicație** din 1.145 (MĂSURAT, `rafturi/wikimedia-ro-mic.md` §3; proba raftului 28 / 30).
  ~15–25 de cuvinte pe explicație → **~10.000 de cuvinte** (SOCOTIT). Mic, dar e exact „sens” în jurul unei întrebări.
- **De citit la probă:** explicațiile sunt scrise de voluntari, fără sursă (fișa §3): codul `COPIAT` dacă par luate dintr-un dicționar.

## 3. Replici de teatru (Wikisource RO: 28 de piese pe raftul B3, gata; RoDraCor după Î76)
- **Perechea:** două replici una după alta, ale a două personaje diferite, în aceeași scenă: `Întrebare:` = replica întâi, `Răspuns:` =
  a doua. **Fără suprapunere** (1–2, 3–4, …): fiecare replică o singură dată. Numele personajului și didascaliile dintre paranteze
  (`(''minunându-se'')`) se scot; cuvintele replicii rămân neschimbate. Fiecare replică 1–80 de cuvinte. Se scrie și semnul `?`
  (întrebarea se termină cu semnul întrebării), ca Kronos să poată lua doar perechile „adevărate” întrebare–răspuns.
- **Cât:** pe o piesă citită de mine în copia publică `rowikisource-20261201` (*Conu Leonida față cu reacțiunea*, Caragiale, domeniu
  public): **141 de replici, 69 de perechi, 23 cu semnul „?”** (MĂSURAT, program de probă). A doua piesă încercată (*Năpasta*) are
  altă așezare a numelor: tiparul meu a prins doar 2 replici → **programul cere un tipar pe fiecare fel de așezare**, măsurat pe cele
  28 de piese înainte de rulare (câte replici prinde din fiecare piesă; piesele sub 80 % ies, cu lista). Plaja: **3.000–15.000 de
  perechi, 0,1–0,5 mil. de cuvinte** (SOCOTIT, la 1 pereche pe ~43 de cuvinte ca la *Conu Leonida*).
- **RoDraCor** (29 de piese, 321.875 de cuvinte, CC0; replicile sunt marcate în TEI, deci se despart sigur): ~7.500 de perechi
  (SOCOTIT), dar raftul așteaptă **Î76** (proba 24 / 30 din cauza OCR-ului) — nu îl pun acum.

## 4. Discuțiile Wikipediei RO (4.586 de fire, v2; deoparte)
- Perechea ar fi mesajul și răspunsul de dedesubt. **Nu acum:** raftul e deoparte pentru nume (6 / 30) și regula „telefon”
  (Î71). Se face după ce programul scoate numele și proba trece; atunci ~10.000–20.000 de perechi (SOCOTIT din ~4 mesaje pe fir).

## 5. Datele lui Adrian (WhatsApp, cărțile lui, `chat-kronos`) — le rulează centrul, tot fără AI
- **WhatsApp** (`prieteni-whatsapp`, 340 de mesaje, 2.171 de cuvinte, MĂSURAT M-87): perechea = un mesaj al lui A și mesajul
  următor al lui B (mesajele lipite ale aceluiași om se unesc întâi, în ordine). Cel mult ~170 de perechi (SOCOTIT). Așteaptă
  curățarea a doua a centrului (azi) și Î81; eticheta raftului lui rămâne.
- **Cărțile lui** (`adrian-carti`, 20 de capitole, 8.734 de cuvinte): doar replicile de dialog (rânduri care încep cu linie de
  dialog „–” / „—”), două una după alta, ca la teatru. Câte sunt nu știu: se numără pe TUF. Eticheta „trecut printr-un AI pentru
  capitole și gramatică” **rămâne pe fiecare pereche**.
- **`chat-kronos`:** perechile sunt deja în formă; în date intră **doar cele cu răspunsul scris de Adrian sau cu „bine”**
  (DECIZII 2 ian 05:52); le numără S273 (Kronos).

## 6. Ce nu propun (și de ce)
- Perechi făcute din titluri de secțiuni („Istorie” → paragraf): întrebarea ar fi scrisă de noi. Perechi din Europarl / Curtea UE:
  tocmai discursul de parlament e ce trebuie scăzut. Proverbele fără explicație: n-au răspuns.

## 7. Rețeta programului (după „da”-ul centrului pe §0–§3; ~1 zi de lucru, apoi o rulare de minute pe TUF)
- Unealta nouă `biblioteca/unelte/perechi_ro` (Rust `no_std + alloc`, fără dependențe, cu martor în Python), trei intrări: D1–D6
  pe `articole_plin_v7.jsonl` + `rafturi.tsv`; proverbele din ieșirea `proverbe` (B3); piesele din raftul Wikisource (B3).
- **Întâi doar numără** (ca `numara_domenii`): perechi pe fel și pe domeniu, cuvinte în răspunsuri, cuvinte de tipar, piesele
  prinse / scăpate. Apoi, cu „da”-ul centrului, scrie `perechi.jsonl` pe TUF și proba de 30.

## 8. Ce aștept de la centru (aprobare, punctele 5, 6, 9)
(1) tiparele „Ce este X?” / „Ce înseamnă proverbul «P»?” (singurul text care nu e al sursei, numărat separat) — da?
(2) la teatru: didascaliile și numele se scot, replica rămâne — da? (3) D3 fără „a fost” (biografiile ies) — da?
(4) ordinea: definiții + proverbe + teatrul Wikisource întâi (pot fi numărate mâine), RoDraCor după Î76, discuțiile după Î71,
datele lui Adrian după curățarea centrului. Recomand **da** la toate; propunerea de ponderi e a lui Kronos.
