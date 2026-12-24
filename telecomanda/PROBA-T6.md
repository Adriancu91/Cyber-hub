# Proba telecomenzii pe workstation — pașii pentru Adrian și pentru centru

**Scris de:** sesiunea `telecomanda`, 24 dec 2026, la cererea centrului (`COADA.md`, 13:32). Nimic de aici nu e probat pe workstation; predicțiile sunt scrise înainte.

**O lămurire întâi.** Cererea spune „placa liberă și lista nu e pe stick”. În fereastra aceasta se poate proba **controlul** (partea A). **Costul pe antrenare (T6) nu**: el cere ca placa să lucreze, iar rândurile vin din listă. De aceea sunt trei părți, fiecare în pornirea ei:

| Partea | Ce aflăm | Lista pe stick | Ce cere în plus față de azi | Cât ține |
|---|---|---|---|---|
| **A** | mouse și tastatură de pe telefon, pe OS-ul adevărat | **nu** | nimic | ~10 minute |
| **B** | încetinește antrenarea cât privește cineva? | da, 3 rânduri | nimic: OS-ul de azi, pagina de azi | ~40 de minute |
| **C** | același lucru, cu codorul nou și tot ecranul în mișcare; **doar ea închide T6** | da, 1 rând | legarea `cec3`, un rând de probă nou, pagina nouă pe releu | ~5 minute |

Nicio parte nu pornește cât rulează o antrenare a lui Kronos. Fereastra, biletele și „da”-ul pentru pornire: ca la orice probă (`placa/GHID_OPUS.md` §2).

---

## A. Controlul de pe telefon
**Centrul, înainte**
1. Placa liberă, workstation-ul rezervat pentru probă (~20 de minute cu tot cu porniri).
2. **În listă nu scrii nimic:** pe stick nu trebuie să fie `auto/teste.txt`, altfel controlul e refuzat toată pornirea. Îl pui deoparte sub alt nume, nu-l ștergi.
3. Pornești OS-ul și aștepți să apară la releu.
4. Îi spui lui Adrian să stea **lângă calculator, cu telefonul în mână**: parola de control apare doar pe monitor.

**Adrian, pe telefon** (pagina de azi, cu cheia deja ținută minte)
| Pas | Ce apasă | Ce trebuie să vadă |
|---|---|---|
| 1 | „Conectează” | sus, verde: „conectat (doar vedere)”; ecranul calculatorului |
| 2 | „Verifică” | jos: „copia e identică cu ecranul OS-ului” |
| 3 | „Cere control” | apare câmpul pentru parolă; pe **monitor** apare o parolă din cifre |
| 4 | scrie parola, „Trimite parola” | sus: „conectat, cu control”. **Dacă scrie „CONTROL REFUZAT: …”:** se oprește aici și trimite centrului rândul întreg |
| 5 | atinge pe imagine un buton mare al OS-ului | butonul face ce face și la un clic, pe telefon **și** pe monitor. Notează: „repede” (sub o secundă) sau „încet” |
| 6 | deschide un loc unde se scrie, scrie în „text de scris” cuvintele `ană și știucă 123`, apoi „Scrie” | exact textul acesta, cu ă, ș, ț |
| 7 | butonul `⌫` de trei ori, apoi `Esc` | dispar cele trei cifre; `Esc` face ce face și la tastatură |
| 8 | „Doar vedere”, apoi atinge imaginea | sus: „conectat (doar vedere)”; în OS nu se întâmplă nimic |
| 9 | trece în altă aplicație un minut, apoi se întoarce | pagina de azi pierde legătura: apasă din nou „Conectează”. Controlul **nu** trebuie să fie pornit |
| 10 | „Închide” | pagina cu cheia |

**Nu se ating:** „Oprește antrenarea” și „Repornește”.
**Centrul, după:** din jurnalul OS-ului, rândul `telecomanda: sesiune inchisa (releu): … cadre, … KiB trimisi` împărțit la durata sesiunii = cadrele pe secundă. Pui lista la loc.

| | Bine înseamnă | Predicția mea |
|---|---|---|
| A1 | pașii 1–4 din prima | 85 % |
| A2 | 5–7: fiecare atingere și fiecare literă ajung unde trebuie | 80 % |
| A3 | 8–9: fără control nu se întâmplă nimic; controlul nu se reia singur | 95 % |

Dacă până atunci pagina nouă e pe releu, pașii sunt aceiași, dar butoanele stau la „Comenzi”, iar la pasul 9 pagina se leagă singură și scrie cât a stat ascunsă și că trebuie cerut din nou controlul. În plus: ținut apăsat și mișcat pe titlul unei ferestre = fereastra se mută (doar după ce OS-ul are legarea `intrari/`).

---

## B. Încetinește antrenarea cât privește cineva? (fără cod nou)
**Ideea:** aceeași antrenare scurtă de trei ori la rând, în aceeași pornire. Doar la a doua se uită Adrian. Prima și a treia sunt martorul.

**Centrul, în listă** (`auto/teste.txt`; fiecare rând trecut întâi prin `verifica-rand.py`):
```
ceas 60
ore-max 1
paznic
test-placa --baza --lot-513 6 --pasi-513 8000
test-placa --baza --lot-513 6 --pasi-513 8000
test-placa --baza --lot-513 6 --pasi-513 8000
```
E rândul din 17 dec, fără `--ecran-ab` și cu mai mulți pași: 8 000 × ~70 ms ≈ 9,4 minute (CALCUL). Mai scurt nu ajunge: Adrian trebuie să prindă începutul.

**Cum se face**
1. Adrian are telefonul la încărcat, cu blocarea automată a ecranului oprită pentru o oră, și citește mesajele centrului **pe alt aparat**: dacă trece în altă aplicație pe telefon, privitul se rupe.
2. Rândul 1: **nu se leagă nimeni.**
3. Când începe rândul 2, centrul îi scrie „acum”. Adrian: „Conectează”, vede „conectat (doar vedere)” și lasă telefonul așa. Nu cere control (ar fi refuzat, corect). Nu atinge tastatura calculatorului.
4. Cu un minut înainte de capătul rândului 2, centrul îi scrie „gata”. Adrian: „Închide”. După câteva minute pune la loc blocarea ecranului.
5. Rândul 3: **nu se leagă nimeni.**

**Regula, scrisă înainte.** Cifra = `mediana` din rândul „pasul intreg pe pasii 2..8000” al fiecărei rulări: R1, R2, R3.
| | Cere | Predicția mea |
|---|---|---|
| B1 martorul e liniștit | R1 și R3 diferă cu cel mult 5 ‰; altfel nu se judecă nimic | DA 80 % |
| B2 viteza | R2 / media (R1, R3) ≤ 1 010 ‰ | 999–1 004 ‰, DA 85 % |
| B3 a privit cineva cu adevărat | sesiunea din jurnal acoperă cel puțin 80 % din rândul 2 și nimic din 1 și 3 | DA 65 % (ține de oameni și de rețea) |
| B4 rularea | toți pașii, 0 nenumere, TRECE, de trei ori | DA 95 % |

**Ce spune și ce nu:** codorul de azi, rețeaua adevărată, ecranul așa cum e el în timpul unei antrenări (se schimbă puțin). Cel mai greu caz, tot ecranul de 10 ori pe secundă, a fost măsurat pe 17 dec fără rețea: 1 002 ‰. Dacă B2 = NU, ecranul de departe se ține închis cât lucrează placa până găsim de ce.

---

## C. Proba care închide T6
Regula și predicțiile sunt în `predare/T6-centru.md` (E1–E4) și nu se schimbă. **Înainte trebuie să existe:**
- [ ] legarea `cec3` unită în OS (diferența e gata la `e25-integrator`);
- [ ] în proba `--ecran-ab`, un cuvânt nou care trece blocurile B prin codorul nou **și** prin sesiunea adevărată a telefonului (azi: codorul vechi, fără rețea). Numele îl dă sesiunea OS; e un singur lucru nou pe probă;
- [ ] pagina nouă pe releu, cu „da”-ul lui Adrian pentru repornirea releului; altfel sesiunea cade pe formatul vechi și măsurăm din nou codorul vechi.

**Centrul, în listă:**
```
ceas 30
ore-max 1
paznic
test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab <cuvântul nou>
```
**Adrian:** se leagă în primele minute de la pornire („Conectează”, „conectat (doar vedere)”) și rămâne legat până la capăt. Pașii țin doar ~28 s: de patru ori la rând ~3,5 s nemișcat, apoi ~3,5 s cu tot ecranul în mișcare. Dacă nu vede deloc mișcare, spune centrului: proba n-a măsurat nimic, oricât de bună ar ieși viteza.

**Paznicul** (`plafon/`, proba 2 din `T6-centru.md`) vine după C: legarea lui nu e pregătită încă.

---

## Ordinea propusă
**A, apoi B**, oricând, chiar în zile diferite: niciuna nu așteaptă pe altcineva. **C** după ce sunt bifate cele trei.
