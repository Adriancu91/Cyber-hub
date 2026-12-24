# SIM-8 · Rezerva de fapte, mai departe — predicția și pragurile (scrise 2026-12-24 16:56 — commit 493be1442 —, înaintea oricărei cifre a probei)

SIMULARE pe procesor (2 fire), model mic 4 × 256, lumea inventată a cercetașului + cei 200 de oameni de reglaj (ca la SIM-7).
Sarcina: nota centrului din 24 dec 16:22 din `SARCINA.md`, punctele (1)–(4). Nimic de aici nu spune ceva despre Kronos sau despre placă.
Pragurile de mai jos le scriu eu (centrul a cerut asta), acum, și nu le schimb după ce văd cifrele.

## Modelele
Modelele lui SIM-7 nu stau în hub (prea mari), deci le refac: **aceleași programe** (`sim7_antr.py`, `genereaza7.py`), aceleași
semințe 1–4, același buget (7.200 + 1.200 de pași), cu `lant8.sh`. Ordinea: c1–c4, apoi a1–a4. Paza refacerii: nota fără memorie și
memoria biografiilor trebuie să iasă ca la SIM-7 (pierderea la pasul 100 a ieșit deja la fel la c1: 3,9903). Dacă diferă mult, mă
opresc și caut. Toți parametrii memoriei (k, τ, λ; la tabel α, λ) se aleg **doar pe cei 200 de oameni de reglaj**, cu aceeași grilă și
aceeași regulă de egalitate ca la SIM-7, separat pe fiecare braț, sămânță și mărime. Proba = întrebările celor 1.000 de oameni de probă.
Verdictele: pe **media celor 4 semințe**; dau și fiecare sămânță și întinderea (max − min).

## (1) Cât ține rezerva când crește (brațul (c): oameni nevăzuți, faptele doar în memorie)
- **1×** = memoria lui SIM-7 (c): textul de învățare al modelului (c) + biografiile celor 1.000 de probă și 200 de reglaj = 2.200 de oameni.
- **4×** = 8.800 de oameni (încă 6.600 de „vecini greșiți”), **16×** = 35.200 (încă 33.000). Oamenii în plus: făcuți de
  `sim8_lume.py` (sămânța 2028), la fel ca ceilalți (o biografie, aceleași șabloane și liste de valori), cu nume **unice**.
  Problema numelor: listele vechi dau doar 6.400 de nume (40 + 40 de prenume × 80 de nume), 2.200 folosite. De aceea am scris
  încă 80 de prenume și 160 de nume românești obișnuite; oamenii în plus de la 4× și 16× au cel puțin o bucată nouă de nume.
  Asta poate face vecinii greșiți **mai ușor de deosebit** (simboluri pe care modelul nu le-a văzut). Martor: **2,9×** = încă 4.200
  de oameni cu **numai nume vechi** (toate perechile rămase), cei mai grei vecini greșiți pe care îi pot face fără să repet un nume.
  4× folosește primii 6.600 din aceeași mulțime ca 16× (16× îi conține pe toți cei de la 4×).
- **Pragul (scris acum):** la mărimea m, rezerva **„ține”** dacă media (c, m) ≥ ½ × media (c, 1×) (media mea refăcută la 1×);
  **„cade sub jumătate”** altfel. Răspunsul la întrebarea centrului = cea mai mică mărime la care cade sub jumătate (sau „nu cade
  până la 16×”). La 2,9× (martorul) aplic același prag. Dacă scăderea față de 1× e mai mică decât întinderea semințelor la 1×,
  scriu „nedovedit” lângă ea.
- **Ce cred:** 1× ≈ 26 % (refacerea); **2,9× ≈ 19 %, 4× ≈ 21 %, 16× ≈ 14 %**. Cade sub jumătate: **nu până la 16×**, cu încredere
  ~55 %. (Cheia de la „Răspuns:” poartă numele bine — vecinul cel mai apropiat era din biografia aceluiași om în 57–83 % din cazuri —
  dar orice nume care începe la fel adaugă vecini aproape.) La 16×, ~2,1 milioane de chei (~2,2 GB în 32 de biți).

## (2) Întrebări puse altfel decât biografiile — (b) și (c) din nou
Citirea mea (o scriu, fiindcă nota se poate înțelege în două feluri; le fac pe amândouă, sunt ieftine):
- **(2i) faptele din memorie în altă formulare decât la antrenare** — formulările din D2 (`bio5`: alt șablon pe fiecare propoziție și
  ordinea amestecată): la (b) biografiile celor 1.000 de probă și 200 de reglaj din memorie sunt înlocuite cu `bio5[·][0]` (modelul (a)
  a învățat `bio1`); la (c) la fel (modelul (c) nu i-a văzut deloc).
- **(2ii) întrebări formulate altfel** decât cele învățate, cu șabloane noi scrise de mine (câte unul pe atribut, cu „ Răspuns:” la
  capăt): „Care este data nașterii pentru {N}?”, „Din ce oraș provine {N}?”, „Unde și-a terminat studiile {N}?”, „Ce specializare
  are {N}?”, „Care este angajatorul pentru {N}?”, „În ce localitate lucrează {N}?”. Memoria e cea de la 1× (cu întrebările vechi,
  învățate, în ea); parametrii se reglează iar pe oamenii de reglaj, cu întrebările noi.
- **Pragul (scris acum), la fiecare din (2i) și (2ii), pe (b) și pe (c):** rezerva **„ține”** dacă media cu memoria ≥ 2 × media fără
  memorie (în aceeași formă) **și** ≥ ½ × media aceluiași braț la SIM-8 (1) (formă veche, 1×); altfel „nu ține”.
- **Ce cred:** (2i) (b) ≈ 16 %, (c) ≈ 22 % → ambele „ține”. (2ii) modelul singur scade mult (întrebările noi n-au fost învățate):
  (a) fără memorie ≈ 3 %; (b) ≈ 10 %, (c) ≈ 9 % → **„nu ține”** la (c), ~50/50 la (b). Încredere ~60 % pe fiecare.

## (3) Memoria de vecini față de memoria numărată (tabelul lui `e25-memoria`), ca rezervă de fapte
- **Tabelul:** numărările pe simboluri ale **aceluiași text** ca memoria de vecini de la 1× (la (b) și la (c)), cu formatul și
  formula lui `e25-memoria` (`MEMNUMv1`, context de cel mult 4 simboluri, coborârea cu α; `oracol/numarari_ref.py`, citit, nu
  schimbat: numărarea și mărimea fișierului din el; prezicerea pe tot vocabularul o scriu eu vectorizat, verificată pe câteva poziții
  față de `Tabel.prob`). Amestecul la ieșire ca la memoria de vecini; α ∈ {0,01; 0,1; 1; 10} și λ din aceeași grilă, pe reglaj.
- **Pragul (scris acum):** „X regăsește mai bine” dacă media X > media Y **și** cea mai slabă sămânță X > cea mai bună sămânță Y;
  altfel „nedovedit”. Costul: **octeți pe fapt** = mărimea memoriei / numărul de fapte din ea (oameni × 6); la vecini: cheile pe 32 de
  biți + valoarea (și, separat, cheile pe 8 biți ca la SIM-6c, doar ca număr); la tabel: mărimea fișierului `MEMNUMv1`.
- **Ce cred:** tabelul **nu** regăsește fapte: la „Răspuns:” ultimele 4 simboluri sunt „? Răspuns:” sau ceva de felul ăsta, fără
  nume, deci tabelul știe doar ce răspuns e des. (c) cu tabel ≈ 2 % (ca fără memorie), (b) cu tabel ≈ 6–7 %. Vecinii câștigă limpede
  (încredere ~90 %). Tabelul e mai mic: ~10–20 de octeți pe simbol față de ~1 KB pe cheie la vecini.

## (4) Data nașterii: de ce nu iese (fără reglaj pe probă)
Fără prag (e o explicație, nu o probă de trecut). Cu parametrii aleși la (1), 1×, pe reglaj, măsor pe probă, la (b) și (c):
nota pe bucăți (ziua, luna, anul; răspunsul are 3 simboluri, de ex. „ 17”, „ iunie”, „ 1984”); nota pe fiecare din cele 5 formulări
ale propoziției cu data din biografie; cât de des vecinul cel mai apropiat e din biografia aceluiași om la fiecare simbol al datei
(față de celelalte atribute); unde e cheia potrivită (după nume sau înaintea lui) și ce simbol aduce. **Ce cred:** ziua e bucata care
pică (după „pe” vin 28 de zile, cheia de acolo seamănă la toți), luna și anul ies mai bine dacă ziua e dată; la formularea „Pe {X}
s-a născut {N}” nota e ~0, la celelalte tot mică (< 5 %).

## Îndreptare înaintea cifrelor (2026-12-24 17:00, nicio rulare de memorie făcută; commit-ul cu codul, 17:01)
- **(2i):** `bio5` există doar pentru cei 2.000 de oameni vechi (nu și pentru cei 200 de reglaj), iar `bio5[·][0]` poate repeta din
  întâmplare șablonul din `bio1` (1 din 5 pe propoziție). Iau deci, pentru cei de probă și de reglaj, o biografie făcută de
  `sim8_lume.py` (`bio_alt`): **fiecare propoziție cu un alt șablon decât în `bio1`** (din aceleași 5 șabloane, ca la D2) și ordinea
  amestecată. Pragul și predicția rămân cum sunt scrise mai sus.
- Oamenii „vechi” ai martorului sunt **4.280** (nu 4.200: listele vechi dau 6.480 de nume), deci martorul e **~2,9×** (6.480 de oameni).

## Adaos la (4), 2026-12-24 18:58 — după ce am văzut cifrele lui c1 (m1, q2, m4, m16, v, f2, tab), înaintea rulărilor noi
Văzut la c1: cu faptele în altă formulare (f2), data nașterii iese la **41,9 %** (la memoria obișnuită 0,2 %). În `bio1` ordinea
propozițiilor e fixă și **data e mereu prima propoziție**; f2 schimbă două lucruri deodată (șablonul și ordinea). Ca să știu care din
ele contează, adaug două memorii (fără prag; parametrii tot pe reglaj): **o2** = aceleași șabloane ca `bio1`, doar ordinea amestecată;
**s2** = alt șablon pe fiecare propoziție, ordinea fixă (data tot prima). **Ce cred:** ordinea e cauza — o2: data ≈ 35–45 %;
s2: data ≈ 0–2 %. (Dacă iese invers, explicația mea cu „prima propoziție” e greșită și o scriu așa.) Pragurile de mai sus nu se schimbă.

## Ce nu va spune proba
Nimic despre Kronos, despre placă sau despre faptele din Wikipedia; o lume inventată cu 6 atribute fixe și numele întreg în fiecare
propoziție; un model de ~3,6 mil. de parametri; un singur fel de cheie. Memoriile de 4× și 16× au vecini greșiți **făcuți** de noi, nu
fapte reale; un „ține” aici nu înseamnă că ține la milioane de fapte reale.
