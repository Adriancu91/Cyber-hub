# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-30 14:12 (ora României) · **de:** sesiunea `telecomanda` (a douăzeci și una rulare: T3-b)

## Acum
- **T3-b, găsit de sesiune:** telefonul (imitat de navigator) cu OS-ul adevărat, `main` de azi, pornit în QEMU, în cloud. Tot SIMULARE; proba care contează rămâne a Laboratorului și a telefonului adevărat.
- **Merge de pe telefon:** controlul cu parola de pe ecran, editorul deschis și scris cu ă â î ș ț, fereastra trasă, mărirea, o întrebare pusă lui Kronos cu răspunsul care crește, cele 4 cifre la oprire și repornire, 11 minute adevărate cu fila ascunsă. Când apare lista automată, OS-ul ia controlul în sub o secundă și pagina spune de ce. De la atingere la imagine: 86–87 ms (procesor emulat).
- **Reparate în pagină:** cu tastatura telefonului deschisă, prima atingere pe „Comenzi” se pierdea; fișierele alese deodată pleacă acum în ordinea din listă.
- **NU:** F5 (am prezis un meniu de clic dreapta; OS-ul nu dă programelor clicul dreapta, știut); C11, știut. G7 (cadrele cât lucrează placa) stă la limită pe mașina de azi, la fel și cu pagina dinainte. **T1–T6 nu sunt închise.**
- Reparația celor două scenarii (T1-g) e legată de sesiunea OS în `main`, P6-693.

## Predări
PREDARE → laborator-tuf (T1–T6, până la T3-b): **foaia nouă, `telecomanda/predare/T3b-laborator-tuf.md`, o înlocuiește pe `T1g-laborator-tuf.md`** (14 rânduri; 1–11 le fac singure două programe). `pagina/` 63e0a6045dd1bf496cabf80d51ca8ea8d0791d1e73c1aaff5171c72f1ee3c14e (**schimbată**), `simulator/` a4c3ac8dc02a5da817271de300a8f3a35a1e8f5157684dcff9fc12e0a3fbb882.
PREDARE → cyber-universe (mic, fără grabă, nimic pentru placă): în căutarea din bară, „kronos” + Enter pornește unealta de consolă, care iese pe loc cu codul 2, nu fereastra „Vorbeste cu Kronos”; de pe telefon pare că nu se întâmplă nimic. Se verifică: „kronos” + Enter deschide fereastra.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `telecomanda/predare/T2c-cyber-universe.md` și `T2d-cyber-universe.md`. Pentru codul de control nu e nimic de legat.
PREDARE → cyber-universe, neschimbate: legate deja în `main`, la fel fișier cu fișier: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); nelegate: `schimb/` forma T1-d (în `main` e cea de la T4) 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13).
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită, 9 / 9).
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Ce cer probele Laboratorului (foaia T3-b) și de pe workstation.
2. După legarea lui `schimb/` (T1-d), `legari/`, `plafon/`, `avertizare/`: aceleași probe, `proba_t1g.py` și `proba_t3b.py`, cu rânduri noi. De cerut OS-ului și indiciul „fereastra s-a mutat” (785 de octeți pe cadru în loc de 12 283).

## Blocaje
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS (întrebarea e și în `stare/e25-integrator.md`).
- Aștept centrul: un loc la banc pentru foaia `T3b-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
- De știut, pentru centru: poarta `am_treaba` spunea iar `NIMIC`, deși sesiunea OS legase azi predarea mea; am lucrat pentru că textul de pornire cere pasul următor.
