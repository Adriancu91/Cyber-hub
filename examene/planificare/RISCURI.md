# Riscurile examenului de planificare PLAN-1 (și ce am făcut cu fiecare)

Scris 23 dec 2026. Ce e încă deschis are „DE FĂCUT” sau „ÎNTREBARE”.

## 1. Scurgeri examen ↔ date
- **W2 întreg nu e în cloud.** Am verificat aici (cifrele în `scurgeri_cloud.json`): fișierul FineWeb-2 din care vine
  grupa `web` a W2 (`train/000_00000.parquet`, suma `fc26165c…` verificată) și sursa de antrenare propusă
  (`cookbook_train.txt`). **DE FĂCUT la Kronos:** `program/scurgeri.py` pe W2 întreg + conversație + hrana, înainte
  de martor. Unde mă tem cel mai mult: grupa `cod` (The Stack) — **PlanBench e pe GitHub din 2022** și fișierele lui
  (enunțuri, planuri, răspunsuri de modele) ar putea fi în copia The Stack; `sablon_gasit` arată dacă forma
  problemelor a fost văzută, `excluse` scoate problemele găsite întocmai.
- **Rețetele Wikibooks sunt copiate pe multe site-uri** (în engleză). W2 are engleză doar din TinyStories și cod, deci
  riscul e mic; regula de 50 de caractere le prinde dacă apar.
- **Sursa de antrenare vs. examen:** `aduna_surse.py` scoate rețetele examenului și pe cele cu o bucată proprie comună
  cu PL1 (123 de rețete scoase, 1.193 rămase) → 0 potriviri, verificat.
- Enunțurile PL2 sunt din aceleași șabloane: bucățile comune între itemi („the hand is empty, the red block is on top
  of the …”) **nu** scot pe nimeni (altfel orice text Blocksworld ar goli examenul); se raportează pe parte
  (`pe_examen.PL2.sablon_gasit`, cu exemple). **462 din 500** de enunțuri nu au nicio bucată proprie, deci nu se pot
  verifica unul câte unul — garanția e ca antrenarea să nu aibă **deloc** propoziții Blocksworld (`sablon_gasit` = 0;
  regula în `PRAGURI_PROPUSE.md` §1). În cloud: PL2 0 / 0, niciun șablon văzut; PL1 2 rețete scoase (Shakshouka,
  ~70 de caractere la rând comune cu o pagină din web; Oatmeal Stout Brownies, o frază comună), 31 de bucăți de șablon
  PL1 văzute (fraze de bucătărie: „… with salt and freshly ground black pepper”) — nu scot pe nimeni.

## 2. Textul generat de modele (legea lui Kronos)
- **Wikibooks după 2022:** copia de azi (1 dec 2026) are **3.711 din 5.188** pagini Cookbook schimbate ultima dată în 2025, fără să pot
  vedea ce s-a schimbat. De aceea iau **copia din 1 mai 2022** (Internet Archive; md5 și sha1 = cele publicate de
  Wikimedia), cu **toate reviziile dinainte de 30 nov 2022** (lansarea modelelor de chat). Un text scris cu GPT-3 în
  2021–2022 pe Wikibooks e puțin probabil, dar nu imposibil — nu am cum să-l văd.
- **PlanBench:** depozitul conține și **răspunsuri ale modelelor** (`responses/`, `results/`) — nu le folosesc deloc
  și le-am trecut la `nu_intra_in_antrenare`. Din `task_1_plan_generation.json` iau doar enunțul ([STATEMENT]), nu
  exemplul rezolvat și nu „ground_truth_plan” (acela e făcut de un program de căutare, Fast Downward).
- **ÎNTREBARE pentru centru:** la PL2 drum, promptul are pașii deja făcuți pe drumul cel mai scurt — **aleși de
  simulatorul meu** (o căutare simplă, deterministă, după regulile jocului), scriși cu șabloanele PlanBench. Nu e text
  de la un model și nu e scris de mine, dar e făcut de un program. Corectitudinea variantelor e tot a simulatorului
  (ca un calculator: regula jocului spune singură care mutare apropie ținta). Dacă centrul spune „nu”, rezerva e scrisă
  înainte de cifre: PL2 start (fără niciun pas în prompt) devine principala (`PRAGURI_PROPUSE.md` §2).

## 3. Licențe
- **Wikibooks:** CC BY-SA 3.0 + GFDL (fișa copiei la Internet Archive); azi Wikimedia scrie CC BY-SA 4.0 + GFDL
  (`dumps.wikimedia.org/legal.html`, citit azi). Cere atribuire (autorii = istoria paginii; fiecare item are titlul și
  revizia) și **aceeași licență** pentru ce derivă: `pl1_retete.jsonl` și `cookbook_train.txt` rămân CC BY-SA. Un model
  antrenat pe text CC BY-SA — statutul juridic nu e lămurit nicăieri; e același caz ca Wikipedia RO din W2. De pus pe
  lista avocatului (`DECIZII.md`, principiul 19), nu e nou.
- **PlanBench:** MIT (`LICENSE` din depozit, citit la revizia fixată) — doar păstrarea notei de copyright
  (`EXAMEN/LICENTE.md`). Stările vin din generatorul bwstates (Slaney și Thiébaux), rulat de autorii PlanBench; noi
  nu redistribuim generatorul.
- **Respinse pentru licență:** wikiHow (CC BY-NC-SA, comercial interzis); proScript (AI2) — pe pagina setului și pe
  arXiv **nu scrie licența** → îndoială = nu intră; DeScript / InScript — pagina cu datele nu s-a putut citi →
  nu intră; CoScript — scripturi **generate de un model** (după articolul autorilor; nu l-am recitit azi) → nu intră.

## 4. Părtiniri și limite
- **Engleză:** ambele părți sunt în engleză; Kronos e mai ales românesc, deci cifrele absolute vor fi slabe și vor
  măsura și engleza. Comparația cu martorul (Δ) taie o parte din asta; de aceea pragurile sunt pe Δ.
- **PL1:** bucătărie mai ales americană și europeană; unele inversări de pași vecini nu contează în bucătărie (ordinea
  omului e „corectă” din regulă) → plafonul nu e 1. „Pasul următor” poate fi ghicit și din legături de cuvinte („the
  mixture”) — e tot o urmă de plan, dar nu doar plan.
- **PL2:** doar lumea cu blocuri (3–5 blocuri, mâna goală la început); acțiunile au lungimi diferite, deci `acc_norm`
  și `acc_brut` pot ieși diferit — principala e fixată acum (`acc_norm`). Ținta e uneori parțială (doar câteva
  „X pe Y”), ca în PlanBench. Problemele de 5 blocuri sunt doar 55 din 500.
- **Context:** 203 rânduri din 24.602 trec de ~1.800 de caractere (rețete lungi spre ultimii pași); se taie din stânga
  (se pierde întâi titlul și ingredientele). Cu context mai lung (pasul 2) problema dispare.

## 5. Ale mele (greșeli posibile ale programelor)
- Curățarea wiki poate lăsa urme rare (o legătură ciudată); rețetele cu `[ ] { } < > | =` rămase sunt scoase.
- Simulatorul e scris după domeniul PDDL PlanBench cu 4 acțiuni; testul îl verifică pe un caz făcut de mână, iar
  `construieste.py` refăce toate cele 3.792 de decizii la fiecare rulare (refuză dacă ies altfel).
