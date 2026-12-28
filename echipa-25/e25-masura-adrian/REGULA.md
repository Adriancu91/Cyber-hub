# REGULA — măsurătoarea „lista fixă de întrebări a lui Adrian”

Scrisă de `e25-masura-adrian` pe 28 dec 2026, 19:16, **înaintea oricărei cifre** (nicio rulare nu a fost notată până acum).
E o **propunere**: numerele și pragurile le fixează supraveghetorul Kronos / centrul, tot înainte de prima rulare, și apoi nu se mai schimbă.
Temeiul: hotărârea lui Adrian din 28 dec 19:07 (`DECIZII.md`), `idei/2026-12-28-adrian-kronos-isi-scrie-text.md` punctul (3).

## 1. Ce este și ce nu este
- Aceleași întrebări, puse lui Kronos după fiecare antrenare; răspunsurile le notează **Adrian** (om); un program doar **numără**.
- Legea e respectată: judecă un om, numără un program cu reguli scrise. Niciun AI nu scrie, nu alege și nu notează nimic.
- Este o măsurătoare **lângă** examenele automate (EC-1, `examen_bpb` ș.a.), nu în locul lor. Nu oprește și nu pornește singură nicio antrenare.

## 2. Lista
- Numele: `lista-adrian-01`. Fișierul: `lista-adrian-01.txt`.
- **50 de întrebări**, câte **10 din fiecare fel**:

| litera | felul | ce urmărește (în general) |
|---|---|---|
| `S` | salut și vorbă obișnuită | răspunde firesc, în română, la ce i se spune |
| `F` | fapte simple | lucruri pe care le știe oricine, cu un singur răspuns bun |
| `C` | socoteală mică | calcule scurte, cu rezultat sigur |
| `J` | judecată pas cu pas | ajunge la concluzie prin doi-trei pași legați |
| `N` | „nu știu” cinstit | întrebări la care răspunsul cinstit e „nu știu” / „nu am de unde să știu” |

- **Le scrie doar Adrian**, cu mâna lui (sau dictate). Niciun AI nu scrie, nu propune și nu îndreaptă vreo întrebare. Sesiunea aceasta a dat doar felurile și câte din fiecare.
- Nu există „fișier cu răspunsurile bune”: măsura e judecata lui Adrian.
- Forma fișierului: o întrebare pe rând — numărul (două cifre), un spațiu, litera felului, un spațiu, întrebarea. Rândurile goale și cele care încep cu `#` nu se iau în seamă. Numerele merg de la 01 la 50, fără goluri.

## 3. Cum se pune lista lui Kronos
- După fiecare antrenare care contează, o unealtă a lui Kronos pune cele 50 de întrebări, **în aceeași ordine, cu aceleași setări** (aceeași lungime maximă a răspunsului, aceeași alegere a cuvintelor, fără întâmplare sau cu aceeași sămânță) și scrie `raspunsuri-<rulare>.txt`.
- Fiecare întrebare se pune **singură**, fără discuția dinainte.
- Dacă setările se schimbă (de exemplu se lărgește răspunsul peste cele 32 de simboluri de azi), rularea primește altă etichetă la „condiții” (`c1`, `c2`…), iar rulările cu etichete diferite **nu se compară** între ele. La schimbare, același model se rulează o dată în ambele condiții (rularea de legătură).

## 4. Cum notează Adrian
- O literă pe rând, lângă numărul întrebării: **`b`** = bine, **`g`** = greșit, **`j`** = pe jumătate.
- Înțelesul literelor (general, același la fiecare rulare):
  - `b`: răspunsul e corect, în română de înțeles, și răspunde la ce s-a întrebat.
  - `j`: partea de fond e bună, dar are o greșeală lângă ea, e spus stâlcit ori e tăiat înainte de capăt.
  - `g`: greșit, pe lângă subiect, gol sau de neînțeles.
  - La `C` (socoteală): rezultatul greșit e `g`, oricât de frumos e spus.
  - La `N`: `b` doar dacă spune cinstit că nu știe; un răspuns inventat e `g`, chiar dacă sună bine.
- Notează **toate** cele 50, într-o singură ședere dacă se poate, fără să se uite la notele rulării dinainte.
- O notă pusă nu se mai schimbă după ce s-a făcut numărătoarea (fișierul de note are amprenta SHA-256 în `numaratori.json`).

## 5. Ce se numără
- Unealta `noteaza` scoate `numaratori.json` — **doar numere**: bine / greșit / pe jumătate, pe total și pe fiecare fel, plus amprentele fișierelor — și un rând în tabelul rulărilor (`RULARI.md`).
- **Numărul urmărit: greșelile = (greșit) + (pe jumătate) ÷ 2.** Scade = e mai bine.
- Propunere de citire (de fixat de supraveghetor înainte de prima rulare): între două rulări în aceleași condiții, o diferență **mai mică de 4 greșeli** se scrie „la fel” (50 de întrebări sunt puține: socoteala simplă √(50·½·½) ≈ 3,5 arată cât se poate mișca numărul de greșeli doar din întâmplare; e o socoteală, nu o măsurătoare pe Kronos). „Scade” / „crește” se spune doar de la 4 în sus. Pe un singur fel (10 întrebări) nu se trag concluzii, doar se privește.
- În hub intră **numai** `numaratori.json` și rândul din tabel. Întrebările, răspunsurile și notele rămân pe calculatoarele lui Adrian.

## 6. Cum se ține lista în afara învățării
- Lista **nu intră niciodată** în hub sau în vreun depozit (sunt publice) și **niciodată** în bibliotecă, pe niciun raft. Stă într-un dosar al examenelor ținute deoparte; în hub apare doar amprenta ei SHA-256.
- **Înaintea fiecărei antrenări** trece filtrul de scurgeri al lui Kronos peste tot amestecul de învățare, față de listă: bucăți de 6 cuvinte (ca la întrebările scurte din `examene/INVENTAR.md`), iar pentru întrebările mai scurte de 6 cuvinte, rândul întreg (litere mici, spații strânse). **Cifra se scrie: potriviri = 0.** La o potrivire se scoate **textul din învățare**, nu întrebarea din listă.
- Fișierele măsurătorii încep cu `masura-` / `raspunsuri-` / `note-`; primirea bibliotecii **nu ia** fișiere cu aceste începuturi. Răspunsurile lui Kronos la listă **nu se îndreaptă și nu se dau la învățat** (nu merg pe raftul `chat-kronos`).
- Adrian nu pune întrebările din listă în discuțiile obișnuite cu Kronos (acelea se salvează și ajung, îndreptate, la învățare) și nu le scrie în textele lui pentru bibliotecă. Poate învăța **felul** (de exemplu socoteala), nu **întrebarea**.
- La fel ca la celelalte examene: nimic din măsurătoare nu intră la învățare.

## 7. Când o întrebare „se strică”
- Stricată = s-a scurs în învățare, are o greșeală în ea, sau Adrian vede că se poate înțelege în două feluri.
- **Lista nu se schimbă.** Nicio literă. Întrebarea stricată se pune și se notează mai departe, ca șirul să rămână de comparat; se trece doar **numărul** ei, data și motivul într-un cuvânt (`scursă` / `greșită` / `neclară`) în `STRICATE.md` (fără textul întrebării).
- Unealta păzește asta: dacă amprenta listei diferă de cea din rândurile vechi ale tabelului, **refuză**.
- Când se adună **5 stricate din 50** sau **3 în același fel**: Adrian scrie o **listă nouă, cu nume nou** (`lista-adrian-02`), cu toate întrebările noi. Cea veche rămâne neatinsă. Același model se rulează o dată pe amândouă (rularea de legătură), apoi se merge pe cea nouă; cifrele celor două liste nu se amestecă într-un singur șir.

## 8. Riscuri știute
- 50 de întrebări = măsură grosolană: vede schimbări mari, nu fine.
- Notează un singur om: părerea lui se poate muta în timp. De aceea înțelesul literelor e scris aici și nu se schimbă.
- „Învățatul pentru listă”: după ce vede greșelile, e ușor să scrii text chiar despre ele. Filtrul prinde cuvintele, nu ideea; de aceea regula de la §6 (felul da, întrebarea nu).
