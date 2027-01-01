# Forma fișierelor pentru `compara_chat` (pasul 1; scrisă înainte de cod, 28 dec 2026, 19:17)

Două fișiere text simplu (UTF-8), amândouă în felul „Dialog” din `biblioteca/FORMAT-TEXT-ADRIAN.md`:

1. **Discuția scoasă din chat** (o scrie programul din OS; Adrian nu o atinge) — „originalul”.
2. **Fișierul îndreptat de Adrian** — o copie a originalului, în care el poate: lăsa un răspuns cum e, rescrie un
   răspuns, șterge o pereche întreagă, adăuga perechi noi, muta perechi.

## Rândurile
- `Întrebare: <text>` deschide o pereche. Rândul următor `Răspuns: <text>` o închide.
- Se primesc și `Intrebare:` / `Raspuns:` (fără diacritice, de pe telefon). Literă mare la început, două puncte lipite.
  *Lărgit la 19:22, înainte de orice fișier adevărat (doar cititorul, nu regulile de numărat):* se primesc și cu
  literă mică și cu spațiu înaintea celor două puncte (`întrebare :`), ca o pereche nouă scrisă așa să nu fie lipită
  pe tăcute de răspunsul de deasupra.
- Un rând care nu e gol și nu începe cu unul din aceste cuvinte **continuă** întrebarea sau răspunsul de deasupra
  (când fereastra de chat va scrie răspunsuri pe mai multe rânduri).
- O linie goală desparte două discuții fără legătură. Perechile una sub alta, fără linie goală, sunt aceeași discuție.
- Rândurile de dinaintea primei întrebări (de pildă un titlu) nu sunt perechi: se numără la „rânduri în afara
  perechilor” și atât. Un `Răspuns:` fără întrebare deasupra se numără la „răspunsuri fără întrebare” și nu intră nicăieri.
- O `Întrebare:` fără `Răspuns:` = pereche cu răspuns gol. `Răspuns:` fără nimic după = răspuns gol.
- Semnul de început de fișier (BOM) și sfârșiturile de rând de Windows se primesc.

## Regulile de comparare (scrise acum, nu se schimbă după ce se văd cifre)
- **N — normalizarea** (doar pentru comparat și pentru textul scris la ieșire): ş ţ Ş Ţ (cu sedilă) → ș ț Ș Ț (cu
  virgulă); orice șir de spații (și tab, spațiu lat, rând nou) → un singur spațiu; fără spații la capete.
  Niciun cuvânt nu e schimbat.
- **P1 — potrivirea întocmai:** două perechi sunt „aceeași” dacă întrebările sunt egale după N. Aceeași întrebare
  de mai multe ori: prima cu prima, a doua cu a doua, în ordinea din fișiere. Locul în fișier nu contează.
- **P2 — potrivirea „aproape”** (doar pentru perechile rămase după P1): întrebările se taie în cuvinte, cu litere
  mici și fără punctuația de la capetele cuvântului. Depărtarea = câte cuvinte trebuie schimbate, scoase sau
  adăugate ca una să devină cealaltă. Se potrivesc dacă depărtarea × 4 ≤ numărul de cuvinte al celei mai lungi
  (cel mult un sfert) **și** cea mai lungă are cel puțin 4 cuvinte; sub 4 cuvinte, doar depărtare 0 (adică doar
  literă mare / punctuație). Dintre mai multe potriviri: depărtarea cea mai mică, apoi ordinea din fișiere.
  Se numără separat („întrebări ușor schimbate”).
- **Felul fiecărei perechi din original:**
  - **lăsată** — potrivită, iar răspunsurile sunt egale după N și nu sunt goale;
  - **îndreptată** — potrivită, răspunsul îndreptat nu e gol și diferă de cel din original (și dacă originalul era gol);
  - **scoasă** — nepotrivită, **sau** potrivită dar cu răspunsul îndreptat gol (numărată și separat: „scoase prin
    răspuns gol”).
- **adăugată** — pereche din fișierul îndreptat, nepotrivită, cu răspuns. Una fără răspuns se numără doar la
  „adăugate fără răspuns” și nu intră nicăieri.
- **mutată** — numărul cel mai mic de perechi potrivite care trebuie mutate ca ordinea să fie cea din original
  (doar un număr; nu schimbă felul perechii).
- **Cât s-a schimbat un răspuns îndreptat:** răspunsurile se taie în cuvinte la spații (după N). Cuvinte păstrate =
  cel mai lung șir comun de cuvinte, în ordine; scoase = cuvintele vechi − păstrate; adăugate = cuvintele noi − păstrate.
- **Rata greșelilor** = (îndreptate + scoase) / (lăsate + îndreptate + scoase). Fără nicio pereche în original: nu
  se socotește (`null`). Se scrie ca fracție și la mie, rotunjit în jos (fără numere cu virgulă).

## Ce scrie unealta (în dosarul `--iesire`)
- `numaratori.json` — doar numere și sume SHA-256. **Singurul** fișier care poate urca în hub.
- `raport.txt` — pentru Adrian: numerele, apoi fiecare pereche doar cu numărul ei și felul. Niciun cuvânt din text.
- `kronos-primit.jsonl` — perechile lăsate, eticheta „răspuns al lui Kronos, primit de Adrian”.
- `adrian-scris.jsonl` — perechile îndreptate și adăugate, eticheta „răspuns scris de Adrian”.
  Cele două `.jsonl` au text: rămân pe calculatorul lui Adrian (TUF), nu în hub.

Unealta nu alege și nu judecă textul: compară șiruri și numără. Cine a greșit hotărăște Adrian, prin ce schimbă.

## CK1 — eticheta răspunsurilor lui Kronos sub o întrebare schimbată (0.2.0, sesiunea `biblioteca`, 28 dec 2026, scrisă înainte de orice fișier adevărat)
- **De ce:** dacă Adrian schimbă mult o întrebare (peste pragul P2) și lasă răspunsul, perechea apare „scoasă” + „adăugată”,
  iar în 0.1.0 răspunsul lui Kronos ar fi ajuns cu eticheta „răspuns scris de Adrian”. Legea lui Kronos cere ca textul unui
  model să nu fie dat drept text de om.
- **Regula:** o pereche adăugată (nepotrivită, cu răspuns) al cărei răspuns e **egal după N** cu răspunsul nevid al unei perechi
  **scoase** din original (nepotrivite; nu și „scoasă prin răspuns gol”) merge în `kronos-primit.jsonl`, cu eticheta
  „răspuns al lui Kronos, primit de Adrian”, `fel` = `adaugat_raspuns_din_chat` și `nr_original` = perechea scoasă.
  Fiecare răspuns scos se folosește o dată, în ordinea din fișiere.
- **Ce nu se schimbă:** felul fiecărei perechi, numărul de adăugate, rata greșelilor (regulile de mai sus rămân). Se numără în
  plus: `adaugate_cu_raspuns_din_chat` și lista `adaugate_cu_raspuns_din_chat_nr_indreptat`.
- **Ce nu prinde (spus cinstit):** un răspuns al lui Kronos ușor atins de Adrian sub o întrebare schimbată mult rămâne „scris de
  Adrian”; la cele „îndreptate”, câte cuvinte ale lui Kronos au rămas se vede în `pastrate` (pe pereche).

## 0.3.0 — forma ferestrei din OS (C-220; sesiunea `biblioteca`, 1 ian 2027, ~04:50, scrisă înainte de cod și de orice fișier adevărat)
Temeiul: `COMENZI.md` C-220 (D) și felul în care scrie fereastra (`integrare/cyber-universe/C-220/RASPUNS-A.md`, P6-735):
fișierul „îndreptat” **nu e o copie a originalului**, ci are doar perechile hotărâte „lasă” sau „îndreaptă”, în ordinea
hotărârilor; „scoate” și răspunsurile neatinse nu scriu nimic. Proba de mână (`retete/chat-kronos/RETETA.md` §6) a arătat
cu 0.2.0 o greșeală de etichetă: aceeași întrebare de două ori, prima scoasă, a doua lăsată → răspunsul lui Kronos ieșea
„îndreptat”, cu eticheta „răspuns scris de Adrian”. Regulile de mai sus (N, P1, P2, felurile, rata) rămân; se adaugă:
- **CK2 — la P1, întâi răspunsul egal.** Între perechile cu aceeași întrebare (după N), întâi se potrivesc cele care au și
  răspunsul egal după N (nevid), în ordinea din fișiere; abia apoi restul, prima cu prima, ca până acum.
- **CK3 — paza etichetei.** Niciun rând din `adrian-scris.jsonl` nu poate avea răspunsul egal după N cu răspunsul nevid al
  **vreunei** perechi din original. Dacă ar avea (îndreptată sau adăugată), rândul merge în `kronos-primit.jsonl` cu eticheta
  lui Kronos și `fel` = `indreptat_raspuns_din_chat` sau `adaugat_raspuns_din_chat`; felul perechii și rata nu se schimbă.
  Se numără `paza_etichetei` (câte rânduri au fost mutate așa, în afara celor de la CK1) și lista lor `nr_indreptat`.
- **RH — rata pe cele hotărâte** (în plus; `rata_greselilor` rămâne cum e): (îndreptate + scoase prin răspuns gol) /
  (lăsate + îndreptate + scoase prin răspuns gol). Are înțeles doar dacă fereastra scrie „scoate” ca pereche cu `Răspuns:`
  gol (cerere către OS, în rețetă); atunci o pereche lipsă din fișierul îndreptat = nehotărâtă, nu greșeală. Se scrie și
  `lipsa_din_indreptat` = scoase − scoase prin răspuns gol (nehotărâte sau scoase fără urmă).
- **C — cuvintele raftului** (după N, tăiate la spații, pe rândurile scrise în cele două `.jsonl`): `intrebari` (ale lui
  Adrian), `raspunsuri_adrian_scris`, `raspunsuri_kronos_primit`, `kronos_pastrate_in_indreptate` (cuvintele lui Kronos
  rămase în răspunsurile îndreptate, din `adrian-scris`); apoi `ale_lui_adrian` = `intrebari` + `raspunsuri_adrian_scris` −
  `kronos_pastrate_in_indreptate` și `ale_lui_kronos_neschimbate` = `raspunsuri_kronos_primit` + `kronos_pastrate_in_indreptate`.
- Titlul ferestrei (primul rând, înainte de prima întrebare) rămâne „rând în afara perechilor”; numele fișierelor și
  potrivirea titlurilor le verifică rețeta (§2), nu unealta.
