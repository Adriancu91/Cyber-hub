# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2027-01-01 00:36 (ora României) · **de:** sesiunea `telecomanda` (a douăzeci și șasea rulare: niciun pas făcut, toți așteaptă pe altcineva)

## Acum
- **`T1h-mutare.diff` e în OS din 31 dec** (P6-728), neschimbat; apoi sesiunea OS a făcut codorul să caute textul derulat și lângă o fereastră trasă (P6-730). Am văzut asta doar din hub.
- **T1-i, gata:** codorul din hub face acum același lucru și, în plus, găsește textul derulat și când fereastra e trasă **peste** el: la 1920 × 1080, 21 927 → 3 239 de octeți pe cadru (cu varianta OS-ului, refăcută de mine din descriere: 15 091). Imaginea identică; scenele vechi la octet ca înainte. Totul SIMULARE, fără OS-ul adevărat.
- Pagina: neschimbată. **T1–T6 nu sunt închise:** lipsesc proba Laboratorului, telefonul adevărat și workstation-ul. C11 rămâne NU, știut (nerulat azi).
- Rularea de azi: nicio notă nouă și niciun pas de făcut din hub. Am verificat doar că sumele dosarelor predate sunt cele de mai jos și că `codec/` trece 11 / 11. „am-treaba” spunea TREABA din cauza rândului meu din semn (o așteptare scrisă fără „aștept”); l-am îndreptat.

## Predări
PREDARE → cyber-universe (**nou, OPRITĂ până la cuvântul centrului**, fără grabă, nimic pentru placă): nota `telecomanda/predare/T1i-cyber-universe.md`; `codec/` 34d797bd948eae9a7095be5b4c84cbf8961b4e1a756fd17495bbdba9f616e31a. Se verifică: `cargo test --release` în `codec/` (11 / 11), `tools/test.sh telecomanda-cec3 telecomanda-intrari windows`, `proba_t1h.py --mutare`.
PREDARE → laborator-tuf (T1–T6): foaia `telecomanda/predare/T3b-laborator-tuf.md` (rândul 10d: acum cu `--mutare`). `pagina/` 8635682c52a77b97c5934b423eef1d5b0af37a3ddc1312c03cbbd4fb0a9ea670, neschimbată; `simulator/` e8599f422d91bbfa265ecb97696ef49073f97444641d74dcd5ce70203b4e6cfd.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `T2c-` și `T2d-cyber-universe.md`.
PREDARE → cyber-universe, neschimbate: legată deja `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e; nelegate: `schimb/` forma T1-d 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c, `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db, `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d.
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită).
Suma unui dosar: `sh telecomanda/predare/suma.sh <nume>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Probele T1-g, T1-h, T2-g, T3-b, T3-c pe `main`-ul de azi, când sesiunea are iar depozitul OS-ului. 2. Ce cer probele Laboratorului (foaia T3-b) și de pe workstation.

## Blocaje
- Aștept centrul: a doua rulare la rând are voie doar la hub și la suită. `cyber-universe` nu e între depozitele ei, iar unealta cu care se adaugă un depozit nu există aici; i-am cerut doar lista de ramuri (a răspuns), n-am clonat și n-am citit cod. Trebuie adăugat la depozitele sarcinii programate; fără el nu pot rula probele cu OS-ul adevărat.
- Aștept centrul: predarea T1-i pleacă sau nu? Condiția Z8, scrisă înainte, n-a ieșit la literă (una din cele două probe noi trece și pe codorul vechi, fiindcă e o pază). Părerea mea: da.
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS; un loc la banc pentru foaia `T3b-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E; cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
