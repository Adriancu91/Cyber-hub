# Ce nu avem implementat și ce merită (29 dec 2026)

Cerută de Adrian pe 28 dec, 16:33. Am citit „profit” ca folos pentru Kronos, nu ca bani.
Surse: lista ideilor și fișele din acest dosar, plus starea din Dispecer citită pe 29 dec, 01:46 (doar citire). Nimic rulat pentru această analiză.

Cuvinte: MĂSURAT = pe placa sau pe mașina adevărată. SIMULAT = model mic, pe procesor, în cloud. CALCUL = socoteală pe hârtie.

## 1. Bilanțul cinstit

- Am studiat peste 35 de idei și variante în 6 zile. Cele mai multe au ajuns la probă.
- **O singură idee e implementată și câștigă:** „Triunghiul împăturit”. MĂSURAT pe placă: −378 MiB la 12 straturi, −504 MiB la 16. E deja în lanțul nopții și e una din economiile care fac loc modelului mai mare.
- Restul au căzut la probe sau existau deja la alții. Ideile îndrăznețe de la zero („Kronos visează”, „Kronos pe sferă”, „Oglinda”, „Domino”, „Ciclul V”, „Tunelul de vânt”) au căzut toate pe dovezi, nu pe lipsă de curaj.
- De ce cad: trucurile de învățare care arată −5…−15 % pe model mic ajung la Kronos la o treime sau o cincime (tabelul numărat: −14,6 % SIMULAT, −3,05 % MĂSURAT). Ce face același calcul altfel trece. Ce schimbă învățarea sau ieșirea cade.
- Cele mai mari pârghii nu sunt ale acestui proiect și sunt deja în lucru la centru: textul românesc (de la ~0,26 la ~0,49 mld. simboluri, SOCOTIT de ei) și modelul de 24 × 768.

## 2. Ce merită, în ordinea folosului

### A. De făcut acum (ieftin, nu atinge antrenarea)

**1. Atelierul la chat: unelte pornite de sistem.**
- Ce e: la chat, programul vede singur o socoteală și o dă calculatorului; ține un caiet cu ce a spus omul; verifică răspunsul înainte să-l arate. Miezul lui Kronos rămâne neschimbat.
- De ce merită: e singurul loc unde omul vede direct diferența. La chat Kronos folosește sub o miime din placă (CALCUL), deci avem calcul liber.
- Dovada: SIMULAT, model mic: cu calculator 79 % socoteli corecte, fără el 0 %. Atenție: asta e din explorarea de după verdict, pe o singură sămânță. Pragul scris dinainte a picat (0 % la antrenare scurtă). Greul a fost copiatul numerelor de către model, de aceea propun întâi uneltele pornite de sistem, care nu cer copiat.
- Starea în hub: chatul se construiește acum (C-215). Unelte de felul acesta nu am găsit acolo.
- Risc: mic. Nu schimbă nimic la antrenare. Cost: cod în OS, la chat.

**2. „Cântarul rafturilor” ca detector de raft stricat.**
- Ce e: la antrenare se notează nota busolei înainte și după fiecare pas și câte ferestre au venit din fiecare raft. Un raft care strică iese la iveală.
- Dovada: SIMULAT, raftul stricat iese la ~8 abateri, la ambele semințe; scos, nota e cu 5 % mai bună. Ca pilot de amestec a picat; rămâne doar detector.
- De ce acum: biblioteca primește rafturi noi (Curtea UE, stenogramele) chiar înainte de 5 ianuarie.
- Noutate: există la alții (Simfluence, arXiv 2303.08114). Cost: mic, fără gradienți în plus.

### B. Cer placa, deci „da”-ul lui Adrian și al centrului

**3. „Geamănul”, forma simplă.** Două copii pornesc din același punct salvat, pe aceleași texte, una cu schimbarea, una fără. Judecă o schimbare în ~35 de minute (CALCUL) în loc de o noapte. SIMULAT: semn corect la 3 din 4 schimbări, zgomot aproape zero. Nu vede efectele de orar. Trebuie calibrat pe Kronos adevărat. Folosul: mai puține nopți pierdute pe încercări.

**4. „F7 pe drum lung”.** O economie de viteză de −9 % la pas, MĂSURATĂ deja de echipa motorului, oprită de o regulă a lor (LL-3). Propunerea e doar proba pe drum lung, ca să se vadă dacă regula mai are rost.

### C. Bune mai târziu, cu condiție

**5. Doi muncitori „la pas” pe două plăci.** După upgrade. SIMULAT: 60 % din câștigul unei dublări. De măsurat întâi mutarea a ~392 MB între plăci la fiecare pas. Echipa motorului spune și ea „nu acum, sub ×2”.

**6. Straturi reglate pe grupe de 3.** Memoria unui pas scade la 51–53 % (MĂSURAT pe procesor), dar nota e cu 2,6 % mai slabă la timp egal (SIMULAT). Miezul există deja (SOLO, arXiv 2609.35440). De redeschis doar dacă memoria oprește un Kronos mai mare decât 24 × 768. Cere antrenare de la zero și programe noi pe placă.

**7. „Greutăți din coduri”.** Există deja (Bicameral, arXiv 2612.12167). La Kronos de azi câștigă puțin: 0,3–0,9 GiB (CALCUL). Devine interesantă la un Kronos mai lat. Proba mică de aici n-a fost rulată.

**8. „Bibliotecarul alege experții”.** Prima măsurătoare: +3,6 % mai rău la text puțin (SIMULAT). De reluat doar când textul e de câteva ori mai mult.

## 3. Rămase nemăsurate (mici)

- Mai multe răspunsuri la chat, ales cel pe care cad de acord: neprobat.
- „Caietul de greșeli” (examen fix corectat de program, exerciții după greșeli): neprobat.
- Lucrarea PRAC (ICML 2026, −36 % memorie la activări, RAPORTAT de autori): de dat cercetașului echipei motorului.

## 4. Ce NU merită reluat

Tabelele la ieșire sau la intrare (strică cifrele și codul la Kronos), „Ținta numărată”, „Golurile”, „Ștafeta”, „Ecoul”, „Oglinda”, „Harta cu răscruci”, „Kronos visează”, „Kronos pe sferă”, parametrii activi pe rând, reglajul întârziat, doi Kronos care învață unul de la altul (la calcul egal câștigul e sub 1 %).

## 5. Părerea mea

- Dacă se alege un singur lucru: **atelierul la chat (1)**. E vizibil, ieftin, fără risc pentru antrenare și cade exact când se construiește chatul.
- Al doilea: **detectorul de raft stricat (2)**, înainte de 5 ianuarie.
- Pentru idei noi îndrăznețe, locul cu loc de inventat nu mai e antrenarea (acolo regulile de mai sus taie aproape tot), ci ce face Kronos la chat cu calculul liber și cu procesorul de 36 de nuclee.

## 6. Limitele acestei analize

- Aproape toate cifrele sunt SIMULATE pe modele de 50–100 de ori mai mici decât Kronos. Probele noastre scurte nu pot judeca întrebarea „merită modelul mare?”.
- Starea din hub se schimbă zilnic; am citit-o o singură dată, pe 29 dec, 01:46.
- Ordinea de la punctul 2 e părere, sprijinită pe cifrele arătate, nu rezultat măsurat.
