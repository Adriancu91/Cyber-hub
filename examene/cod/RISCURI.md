# Riscurile examenului de cod COD-1 (și ce am făcut cu fiecare)

Scris 23 dec 2026. Ce e încă deschis are „DE FĂCUT” sau „ÎNTREBARE”.

## 1. Scurgeri examen ↔ date (cel mai mare risc la cod)
- **HumanEval și MBPP sunt copiate peste tot pe GitHub** din 2021 (în depozite de evaluare, în articole, în seturi
  de date). Grupa `cod` a W2 vine din **The Stack** (GitHub) → e foarte posibil ca unele probleme să fie acolo cu
  soluție cu tot. The Stack smol / dedup cer cont Hugging Face (acceptat de Adrian), deci **nu le pot citi din cloud**.
  **DE FĂCUT la Kronos, înainte de martor:** `program/scurgeri.py` pe W2 întreg (mai ales `cod_stack`) + conversație +
  hrana; `excluse` scoate problemele găsite. Pragul „valabilă” (`PRAGURI_PROPUSE.md` §1) cere să rămână ≥ 480.
- **Ce am verificat aici** (cifrele în `scurgeri_cloud.json`): `cod_instruct` (self-oss-instruct-sc2, revizia
  `356bb069ee`, suma `7bd6092e…` = cea din `DATE_surse.md`, e în W2), fișierul FineWeb-2 al grupei `web` din W2
  (`train/000_00000.parquet`, suma `fc26165c…` verificată) și cele două surse propuse (după curățare: 0).
- **Regula s-a schimbat o dată, înainte de orice notare** (ca la CTX-1): prima formă („orice 13-gram comun”) scotea
  45 din 164 de probleme HumanEval doar din `cod_instruct`, aproape toate din **potriviri întâmplătoare de cifre** din
  exemplele docstring-urilor („1 , 2 , 3 , 3 , 3 , 4 , 4”, „' a ' , ' ab ' , ' abc '”). Acum contează doar
  13-gramele cu ≥ 4 semne cu litere, iar la soluție cel puțin jumătate și cel puțin 3 (un `while b: a, b = b, a % b`
  e cod obișnuit, nu o copie a problemei). Cu regula nouă, `cod_instruct` scoate 13 probleme (10 HumanEval, 3 MBPP),
  de exemplu HumanEval/3 („You're given a list of deposit and withdrawal operations on a bank account…” — 30 din 50
  de 13-grame) și HumanEval/18 (soluția: 24 din 31). Regula rămâne strictă: câteva scoateri sunt tot întâmplătoare
  (lista de vocale „a , e , i , o”, numerele „five , six , seven , eight”) — prefer să pierd o problemă decât să țin
  una văzută.
- **Cifrele din cloud (toate cele 4 fișiere, 11,3 miliarde de caractere, ~15 min):** se scot **14** probleme (CD1 11, CD2 3): 9 pentru enunț, 2 pentru teste, 6 pentru soluție; FineWeb-2 adaugă una singură (HumanEval/78). Rămân **648 / 662**; la alegere **543** (CD1 140, CD2 403), ghicit 0,295. 118 probleme au câte un 13-gram atins, dar sub regulă (rămân).
- **13-gramele „de șablon”** (în două sau mai multe probleme: „write a function to find the … of the given”) nu scot
  pe nimeni; se raportează (`sablon_gasit`, cu exemple).
- **Sursele propuse vs. examen:** `aduna_surse.py` aruncă orice text cu un 13-gram comun cu COD-1 (orice parte, și
  cele de șablon): MBPP-rest 129 din 474, Exercism 2 din 148 → 0 potriviri, verificat.
- **Copiile examenului** (HumanEval+, MBPP+, HumanEval-X, MultiPL-E, „sanitized MBPP”) sunt la
  `nu_intra_in_antrenare`. Seturile mari de „instruct” de cod au fost curățate de autori de HumanEval/MBPP, dar sunt
  oricum interzise (generate de modele).

## 2. Textul generat de modele (legea lui Kronos)
- **HumanEval** (OpenAI, scris de mână, iulie 2021) și **MBPP** (Google, crowdsourcing, august 2021) sunt de dinainte
  de modelele de chat. Autorii HumanEval l-au scris tocmai ca să nu fie pe internet; MBPP e scris de oameni plătiți,
  cu soluții verificate de autori (partea „sanitized”, pe care n-o folosesc separat).
- **Mutanții** (variantele greșite) **nu sunt text de model**: un program schimbă un singur semn în soluția omului, după
  o listă fixă (`comun.SCHIMBARI_OP`, `SCHIMBARI_NUME`, `not`, n → n + 1), într-o ordine fixă (sămânța + id), iar
  „greșit” îl spun **testele autorilor**. E aceeași idee ca la PLAN-1 (pașii aceleiași rețete mutați): programul doar
  mută / schimbă ce au scris oamenii.
- **ÎNTREBARE pentru centru** (aceeași familie cu cea de la PLAN-1, PL2 drum): sunt mutanții făcuți de program în
  regulă ca variante greșite? Dacă „nu”: rezerva e scrisă înainte de cifre — rămân `bpb_solutie` (doar codul omului)
  și pass@1 (doar testele autorilor), fără nicio variantă făcută de program; „crește” = `bpb_solutie` Δ ≥ 0,05 cu paza.
- `cod_instruct` (generat de StarCoder2) l-am citit **doar ca să caut scurgeri**; nu intră în nimic.

## 3. Licențe
- **HumanEval:** MIT (OpenAI) — păstrarea notei de copyright (`EXAMEN/LICENTE.md`). **MBPP:** CC BY 4.0 după fișa
  Google; depozitul e Apache-2.0 — atribuirea e în `EXAMEN/LICENTE.md`, cu schimbările noastre (CRLF → LF, mutanții).
  **Exercism:** MIT. Toate permit folosirea comercială; nimic copyleft.
- **Respinse pentru licență / îndoială:** pbinfo, infoarena (drepturi ale site-urilor), Rosetta Code (GFDL necitită
  la sursă azi), CodeContests / APPS (enunțuri de pe site-uri de concurs). Subiectele oficiale de Bac la informatică:
  „da”-ul lui Adrian e doar pentru examen, iar ele nu au teste care rulează → nefolosite aici.

## 4. Rularea codului
- **Notarea de azi (biți) nu rulează nimic scris de model.** `construieste.py` rulează doar codul autorilor (soluțiile
  și mutanții lor) ca să verifice examenul (~40 s pe 4 fire în cloud).
- **Versiunea de Python:** am făcut examenul cu Python 3.13. Pe altă versiune, o soluție a omului poate pica sau un
  mutant poate trece (alte mesaje, alte funcții în `math`, alt `round`). `construieste.py` refuză atunci și spune
  problema; regula din `PRAGURI_PROPUSE.md` §1: se trece la `--excluse`, înainte de orice cifră. **DE FĂCUT la
  Kronos:** scrieți versiunea de Python de pe workstation în pre-înregistrare.
- **pass@1 rulează cod scris de model** (`ruleaza_teste.py`): proces separat, dosar gol șters la capăt, mediul golit,
  10 s — dar **nu e o cușcă**. Un model mic scrie rar ceva periculos, dar poate scrie `os.remove` sau o buclă care
  umple discul. Rulați-l într-un cont Windows fără drepturi, fără stick-ul cu cheile și fără hub-ul clonat la îndemână;
  ideal fără rețea.
- 2 probleme MBPP (123, 367) au soluția omului care **nu trece** propriile teste → scoase (`PROVENIENTA.json`).

## 5. Părtiniri și limite
- **Engleză + Python.** Kronos e mai ales românesc; cerințele în engleză îl dezavantajează (tokenizerul e făcut pe
  română, deci codul și engleza costă mai mulți biți). Comparația e mereu cu martorul, deci părtinirea se anulează
  în Δ, dar nota absolută e mică.
- **„Naturalețea”:** un mutant ca `range(len(s) + 2)` arată ciudat și fără să înțelegi enunțul; o parte din
  alegere se poate câștiga doar din stil. De aceea pragul cere Δ față de martor la ambele surse.
- **Lungimea:** promptul + soluția au de obicei 0,5 KB (cel mai lung CD2: 5,7 KB); la 512 simboluri, câteva prompturi
  se taie din stânga (se pierde începutul docstring-ului). Peste ~1,3 KB (512 simboluri dacă la cod un simbol ≈ 2,5 octeți) sunt 12 din 662
  de probleme; peste 1,86 KB (3,64 octeți pe simbol, media W2) sunt 4. Kronos poate scrie câte au fost tăiate.
- **Feluri de mutanți** inegale: număr 491, aritmetică 498, comparație 269, logică 139, nume 59. Raportat, nu în
  verdict.
