# „Memoria numărată”, pasul 2: tabelul la IEȘIRE, nu la intrare (scris de centru, 24 dec 2026)

**De ce:** pasul 1 (`RAPORT-PASUL-1.md`) a arătat că tabelul ajută mult (−14,4 %, și −12 % pe text nevăzut), dar dat modelului ca **intrare** îl face dependent: fără tabel iese mai slab decât un model antrenat simplu (+12,5 %; +5,6 % cu tabelul scos la 50 %). Regula lui Adrian pentru Kronos: „ajutor, nu înlocuitor; Kronos merge și fără”. În aceeași noapte, proba „vecinii din RAM” a Echipei 25 a dat −14,2 % cu memoria pusă **la ieșire**: modelul nu se antrenează cu ea, deci fără ea e exact modelul simplu.

## Ce se rulează (fără nicio antrenare nouă)
Modelele **B0 deja antrenate** la pasul 1 (2 × 128, 4 × 256, 6 × 384; ambele semințe unde există) și tabelele T1 (din A) și T2 (din A + B) deja făcute.
1. **Amestecul la ieșire:** pentru fiecare poziție din probă, prezicerea finală = (1 − λ) × prezicerea modelului + λ × prezicerea tabelului (numărările pe contextul cel mai lung găsit, cu coborâre la contexte mai scurte; netezirea o alegi tu și o scrii dinainte). **λ și netezirea se aleg doar pe o bucată de reglaj** (articole care nu sunt nici în probă, nici în A / B), niciodată pe probă. Grila se scrie dinainte; dacă alegerea iese la marginea grilei, lărgești grila înainte să te uiți la probă și notezi.
2. **λ după context** (al doilea braț, doar dacă primul trece): λ diferit după lungimea contextului găsit în tabel (0 … 4 simboluri) și după cât de des a fost văzut — tot ales pe reglaj.
3. Aceeași împărțire **văzut (15 %) / nevăzut (85 %)** ca la pasul 1, pe aceleași poziții.

## Pragurile (scrise acum; la 6 × 384, tabelul T2)
- **Q1 (ajută):** câștig ≥ 3 % în biți pe octet față de B0 **și** peste 2 × zgomotul dintre semințe; pe textul nevăzut, câștig peste 2 × zgomotul grupei.
- **Q2 (merge și fără):** cu λ = 0 nota e **identică** cu B0 (verificat în program, la ultima cifră). E adevărat prin construcție; se verifică totuși.
- **Q3 (nu e doar text necitit):** se dă și cifra cu T1 (doar A). Fără prag: lămurește cât vine din numărare și cât din textul B.
- Trece Q1 + Q2 → ideea merge la centru pentru proba pe forma lui Kronos (acolo o hotărăsc Adrian și centrul). Pică Q1 → se scrie ca rezultat negativ și ideea se oprește.

## Ce cred dinainte (centrul; ca să se vadă dacă mă înșel iar)
La 6 × 384 cu T2: între −5 % și −10 % (mai puțin decât −14,4 % de la intrare, fiindcă modelul nu învață să folosească tabelul); pe nevăzut −3 … −7 %. Cu T1: −2 … −5 %.

## Ce se cere fără prag
- Cât costă pe poziție (milisecunde) și câtă memorie.
- Unde ajută cel mai mult: pe ce fel de poziții (începuturi de cuvânt, nume, cifre) — doar dacă iese ușor din pierderea pe poziții.
- **Limita 2 din raportul pasului 1** (modelul n-a citit tot A): dacă îți încape o rulare B0 la 4 × 256 în care modelul trece de **două ori** prin A, repeți amestecul pe ea și spui dacă câștigul lui T1 scade. E întrebarea lui Kronos: date puține, citite de multe ori.

## Granițe
- Fără alt AI în nicio verificare. Textul: aceeași Wikipedia în română ca la pasul 1. Nimic din Kronos nu se atinge; totul e SIMULARE pe procesor.
- **Varianta „țintă moale” din raport (tabelul folosit doar la antrenare) NU se rulează încă:** dacă o numărare poate fi „profesor” e o întrebare de regulă pentru Adrian, și întâi se vede dacă forma de la ieșire ajunge.

## Ce se aduce înapoi la centru
Un raport ca la pasul 1: verdictul pe Q1–Q3, tabelul pe mărimi, împărțirea văzut / nevăzut, costurile, limitele, predicția centrului față de ce a ieșit.

## Ce a ieșit (raportul proiectului de studii, 24 dec 07:30, adus de Adrian 07:01; întreg în `RAPORT-PASUL-2.md`)
- **Q1 TRECE:** la 6 × 384 cu T2′, amestecul la ieșire 1,3536 față de B0 1,5848: **−14,6 %** (prag −3 %; 2 × zgomotul 0,50 %); pe textul nevăzut **−12,1 %**.
- **Q2 TRECE:** cu λ = 0 nota e exact B0 (diferența cea mai mare pe o poziție 2,2·10⁻¹⁶).
- **Q3:** doar cu T1 (numărat pe A) **−8,2 %** (nevăzut −6,7 %): ~56 % din câștig vine din numărarea textului pe care modelul îl citește deja.
- **Neașteptat:** la ieșire, fără nicio antrenare, câștigul e același ca la intrare (−14,6 % față de −14,4 %), fără dependență. Brațul „λ după context” aduce doar 0,3–0,4 % — nu merită.
- **Cazul lui Kronos (două treceri prin A, model aproape de plafon, 4 × 256, o sămânță):** T1 scade de la −9,3 % la **−4,8 %**, T2′ de la −15,9 % la **−10,4 %**. Se înjumătățește, dar rămâne peste prag.
- **Unde ajută:** 73 % din câștig e la continuarea cuvintelor (vocabular de 4.096); Kronos are 16.384, deci acolo câștigul va fi probabil mai mic.
- **Costul:** 900 MB în RAM, ~0,001 ms pe poziție căutarea (pe tot textul deodată; simbol cu simbol nemăsurat), zero antrenare.
- **Predicția centrului a fost greșită a treia oară** (credeam −5…−10 %; a ieșit −14,6 %).
- **Judecata centrului, după regula scrisă dinainte:** Q1 + Q2 trec → **ideea merge la proba pe forma lui Kronos**; hotărârea e a lui Adrian (întrebat în chat, 24 dec 07:05).

