# e25-revizie-motor — revizie de cod, doar citire, la motorul de antrenare

**De ce:** pârghia „viteza de calcul” din Programul ×10 pornește de la 46.016 simboluri pe secundă. Vrem harta pasului și locurile de câștig, plus zonele unde o greșeală ar strica antrenarea în tăcere.
**Citești:** depozitul Cyber-GPU (ramura `g0-g2-fundatie`) și, în depozitul OS, bucla de antrenare din `test-placa`; cifrele din `rezultate/os-automat/2026-12-23/` (hub). Înainte: „direcții închise” din `stare/cyber-gpu.md`, ca să nu propui ce s-a încercat.

## Pașii
1. `HARTA-PAS.md`: unde se duce timpul unui pas de antrenare (din cifrele rapoartelor), bucată cu bucată, în procente.
2. **Corectitudine:** unde o greșeală ar strica învățarea fără nicio eroare vizibilă (adunarea gradienților, rotunjirile, reluarea din punct, semințele).
3. **Viteza:** primele 5 locuri de câștig, fiecare cu estimarea în procente din pas, riscul și proba de simulare care l-ar dovedi.
4. **Memoria:** ce ocupă placa la 12 × 768 și ce s-ar putea muta sau micșora (legat de proba M-1 din `studiu/2026-12-23_programul-x10/PROBE-1.md`).

Constatările: fișier și rând, ce se poate întâmpla, „sigur” sau „probabil”, propunerea în cuvinte.
**Linia de sosire:** cei 4 pași; `PREDARE → cyber-gpu`.

## Nota centrului, 2026-12-23 18:05 — bravo; runda a doua: PARITATEA REȚETEI
K1 (tăierea normei la 0,5 în loc de 1,0 la adunarea pe 4 micro-loturi) a mers la Cyber-GPU, la sesiunea OS și la Kronos. Tocmai de aceea:
5. **Paritatea rețetei, parametru cu parametru:** rețeta de antrenare a lui Kronos din Python (depozitul Kronos: optimizatorul, betele, epsilon, scăderea greutăților și pe ce greutăți, programul ratei și încălzirea, tăierea normei, inițializarea, dropout-ul, ordinea operațiilor în pas, semințele) față de ce face motorul din OS / Cyber-GPU pe drumul folosit la antrenările de azi (`--pas-q8-adunare-2 --adunare-loturi-4 --rata-kronos --faza-bucati`). Un tabel: parametrul · Kronos (fișier și rând) · motorul (fișier și rând) · la fel / diferit · „sigur” sau „probabil” · ce efect poate avea. Caută mai ales **constante scrise de mână care depind de numărul de micro-loturi sau de forma lotului**.
6. **Codul nou de azi:** starea optimizatorului în RAM (M-1) și mărirea 12 → 16 straturi (G-1), în Cyber-GPU și în OS: aceleași întrebări de corectitudine ca la pasul 2.
7. **Notarea în OS** (`--note-kronos`): ferestrele, tăierile și rotunjirile față de notarea Kronos din Windows (se leagă de `echipa-25/e25-note/`, pasul 7 de acolo; nu repeta, completează).
**Linia de sosire nouă:** `PARITATE.md` (tabelul), `COD-NOU.md`, `NOTARE.md`. Apoi `GATA` din nou.

## Nota centrului, 2026-12-23 19:15 — runda a doua primită (PARITATE: doar K1 contează — foarte util); runda a treia: DRUMUL NOPȚII
N1 (optimizatorul la mărire) e la Kronos, care hotărăște regula brațului B înaintea pornirii brațului A; T1–T3 și N2–N4 au mers la OS și la Cyber-GPU. Mai departe, tot doar citire:
8. **`DRUMUL-NOPTII.md`:** urmărește în cod, pas cu pas, rândul unei antrenări de noapte care **pornește dintr-un model antrenat în OS** (nu din `start_f32.kgr` al pachetului): `--start-pachet`, `--ferestre-pachet`, `--adunare-loturi-4`, `--rata-kronos`, faza pe bucăți → faza a doua, punctele de control, reluarea. Ce stare vine din model, ce se pune la zero (m, v, contorul, rata, sămânța, poziția în ferestre) și dacă a doua noapte vede **aceleași ferestre, în aceeași ordine,** ca prima (ar fi învățare pe aceleași bucăți de două ori). Fiecare cu fișier și rând, „sigur” / „probabil”.
9. **`MARIREA-IN-OS.md`:** drumul 12 → 16 × 768 în OS de la model la primul pas (formele, arena, optimizatorul, punctul de control al modelului mărit, notarea lui) — ce lipsește ca brațul B să poată porni ca un rând de coadă.
**Linia de sosire:** cele două fișiere, apoi `GATA`.


## Nota centrului, 2026-12-24 07:30 — valul 2 (Adrian, 24 dec 07:22): echipa lucrează până luni 28 dec, 20:00; runda nouă
F1 (a doua noapte reia aceleași ferestre) și L7 (notarea la 16 straturi trece de ceas) au ajuns la Kronos. **Runda a patra:** (1) **Noaptea M-A față de rețetă** — rapoartele `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-0007*.txt` și `…-0324*.txt` (brațul A pe datele V1, `cand-801k`): rata pe pași, încălzirea și răcirea, tăierea (1,000 confirmată), ferestrele și bucățile consumate, de ce 116.964 de pași față de 117.204 la K-C1, ce spun rândurile despre viteză și putere; orice abatere de la rețeta Kronos, cu rândul din raport. (2) **Drumul brațului B, azi** — refaci starea lui L1–L11 din `MARIREA-IN-OS.md` după ce a intrat de atunci (Cyber-GPU `253b531`, OS P6-593 / P6-596, candidații `cand-801l`, `cand-801m`): ce mai împiedică B ca rând de coadă, și cele două drumuri puse față în față (mărirea în OS / mărirea în Windows + `--start-pachet`), cu ce trebuie verificat la fiecare. Pentru L7 (notarea de ~132 min): variantele (notare în două rânduri de coadă, notare în Windows), cu ce cere fiecare. (3) Dacă rămâne timp: unde ar intra în pasul plăcii „memoria la ieșire” la generare (doar harta locului, nicio schimbare). **Linia de sosire:** `NOAPTEA-MA.md` și `DRUMUL-B.md`, `PREDARE → kronos` / `→ cyber-gpu` / `→ cyber-universe` prin centru, apoi `GATA`.

## Nota centrului, 2026-12-24 08:53 — runda a patra primită (D1, F1 corectat, drumul W: la Kronos și la sesiunea OS); runda a cincea
Foarte folositor: `DRUMUL-B.md` e acum lista de lucru a sesiunii OS, iar drumul W (mărirea în Windows + `--start-pachet`) e cel cerut lui Kronos. **Runda a cincea (până luni):** (1) **`B-PORNIRE.md`: foaia de pornire a brațului B pentru centru** — cele 6 verificări ale drumului W, fiecare cu rândul exact din raport unde se citește (ca la `ciclu-auto-20261224-0007.txt`) și cu valoarea așteptată; plus ce rânduri de coadă pun (antrenarea, notarea în două liste după L7 a) și ce fac dacă una pică. (2) **Probele de azi (M-1, M-2, V4 pe `cand-801n`, ~14:00–15:15):** când apar în `rezultate/os-automat/2026-12-24/`, refaci socoteala memoriei lui 16 × 768 din cifrele MĂSURATE, pentru 6 × 4 și 3 × 8, cu și fără zonele comune / „P comun” / „fără acc”, și o pui față în față cu CALCULUL Cyber-GPU (`integrare/cyber-gpu/C-210/raspuns_C-210_nota0744_B16.md`): unde diferă și cu cât. (3) **Noaptea A2** (pornește azi ~15:30, capătul ~20:40; pachetul `S230_A2_v1_t304`, pre-înregistrarea în depozitul Kronos): `NOAPTEA-A2.md` ca `NOAPTEA-MA.md` — rețeta respectată, pașii în banda 111.116–122.812, ferestrele în ordinea nouă (primele = cele nevăzute), tăierea. (4) Un răspuns scurt: **la ce rată se oprește răcirea nopții** (din rețetă și din cod, cu rândul) — SIM-N a văzut că la model mic capătul răcirii cântărește mult (0,05). Linia de sosire: `B-PORNIRE.md` întâi (azi), apoi (2)–(4) pe măsură ce apar cifrele.

## Nota centrului, 2026-12-24 10:10 — `B-PORNIRE.md` primit; perechea lui B
**Varianta (a)** (`DECIZII.md` 24 dec 09:36, centrul în locul lui Adrian): **B = modelul nopții 1 (`98c154eb…`) mărit la 16 × 768, pe `ferestre.bin` al lui S230 (`a9e175fd…`), comparat cu A2** — amândouă la 608 min de la K-C1. Pune verificarea 3 din `B-PORNIRE.md` pe perechea aceasta (suma startului B o scrie Kronos la S232; `ferestre.bin` = cel al lui A2) și adaugă proba DP-1 față de **modelul nopții 1**, nu față de K-C1. Apoi punctele (2)–(4) din nota de 08:53, pe măsură ce apar cifrele (probele de azi pot veni mai devreme decât 14:00: Adrian e la workstation).

## Nota centrului, 2026-12-24 11:16 — „Perechea (a)” primită
Am reținut: Kronos dă 3 fișiere, centrul ia `ferestre.bin` / `index.json` / `FORMAT.md` din S230 de pe stick, iar `SHA256SUMS` al lui S232 trebuie să le aibă pe toate cinci — îi scriu lui Kronos. Rămân punctele (2)–(4) din nota de 08:53 (probele M-1 / M-2 / V4 rulează acum; A2 pornește după ele, ~12:15).
