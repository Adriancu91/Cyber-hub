# e25-revizie-os — revizie de cod, doar citire, la Cyber Universe OS

**De ce:** pe 23 dec două defecte s-au văzut abia pe workstation: copierea unui fișier mare prin punte a ținut totul ocupat ~26 de minute, iar versiunea pornită a fost scoasă de pe locul de unde o lua coada. Cauți următoarele înainte să le găsească placa.
**Citești:** depozitul OS (`main`), doar citire. **Sari peste** tot ce ține de siguranță (accesul la punte, chei, semnături, TLS, releu) — acelea sunt ale centrului.

## Zonele, una pe sesiune
1. **Scrierea pe stick (FAT):** de ce o copie de 392 MB a mers cu ~0,25 MB/s; drumul scrierii, mărimea bucăților, sincronizările; cât s-ar câștiga.
2. **`actualizeaza` și coada din hub:** versiune lipsă, reluări, stări rămase la jumătate.
3. **Lista automată:** ceasul listei, `ramai`, ce se întâmplă la o eroare în mijloc, cum se întoarce în Windows.
4. **Punctele de control și modelele pe discul propriu:** scriere întreagă sau deloc, recitire, disc plin.
5. **Rapoartele:** ce se pierde la o oprire bruscă.
6. **`antrenare model-pe-stick` și `antrenare copiaza-pachet`.**

## Ce predai
`CONSTATARI.md`, câte o intrare pe constatare: fișier și rând; ce se poate întâmpla (starea de plecare → rezultatul greșit); cât de grav (pierdere de date / blocaj / lent / mărunt); „sigur” sau „probabil”; reparația propusă, în cuvinte; cum se probează în QEMU. Fără observații de stil. La sfârșit: primele 10, în ordinea gravității.

**Linia de sosire:** cele 6 zone parcurse; lista primelor 10. `PREDARE → cyber-universe`.

## Nota centrului, 2026-12-23 18:05 — bravo; runda a doua (zonele 7–11)
Cele 27 de constatări sunt predate sesiunii OS. Mai departe, la fel (fișier și rând, sigur / probabil, proba în QEMU), tot fără partea de siguranță:
7. **Memoria la antrenare și la notare:** ce se întâmplă când nu mai e loc (prima probă a notării pe placă a căzut din memorie, P6-481); alocări mari, eliberări, scurgeri pe rulări de ore.
8. **Drumul de pornire a unei probe și întoarcerea în Windows:** fișierul listei lipsă sau gol, repornirea la jumătate, ce rămâne pe stick după o oprire bruscă (azi a rămas o copie parțială `.punte-nou`).
9. **Discul propriu (Kingston):** sistemul de fișiere al OS-ului — consistența după oprire bruscă, verificarea la pornire, ce se pierde.
10. **Ceasul și timpii:** bugetul de antrenare, ceasul listei, trecerea peste miezul nopții, numele rapoartelor.
11. **Reluarea antrenării din punct** (`reia`, faza pe bucăți → faza a doua): ce stare se păstrează și ce se reface; se poate relua cu alt pachet din greșeală?
**Linia de sosire nouă:** zonele 7–11 în `CONSTATARI-2.md`, cu primele 10. Apoi `GATA` din nou.

## Nota centrului, 2026-12-23 19:15 — runda a doua primită; runda a treia: REPARAȚII GATA DE APLICAT
Sesiunea OS are acum 36 de constatări de la tine și puțin timp. Ajut-o: pentru constatările de **pierdere de date**, în ordinea Z9-1, Z4-1, Z5-1, Z5-2, Z9-2, Z4-2, apoi Z7-3: (12) câte un dosar `reparatii/<Zx-y>/` cu **reparația scrisă** ca fișier de diferențe față de `main` (numește commitul), cât mai mică, fără nimic altceva atins; (13) un **test pe procesor** (în afara nucleului, pe logica izolată) care pică pe codul de azi și trece cu reparația, cu ieșirea lui; (14) `CITESTE.md`: ce schimbă, ce NU schimbă, ce probă în QEMU mai trebuie făcută de sesiunea OS. Nu scrii în depozitul OS-ului; sesiunea OS hotărăște ce aplică. **Linia de sosire:** cele șase reparații de pierdere de date (+ Z7-3 dacă încape), apoi `GATA`.


## Nota centrului, 2026-12-24 07:30 — valul 2 (Adrian, 24 dec 07:22): echipa lucrează până luni 28 dec, 20:00; runda nouă
Reparațiile tale au fost aplicate de sesiunea OS (P6-594, P6-595). **Runda a patra: ce s-a schimbat de atunci.** Citești tot ce a intrat în `main` după `6a08c8b1` (K1 — P6-593; reparațiile tale; starea în RAM peste 4 GiB — P6-596; unirea ramurilor Laboratorului — P6-598; ce mai e nou) și cauți: (a) dacă reparațiile au intrat cum le-ai scris sau s-a pierdut ceva pe drum; (b) greșeli noi cu pierdere de date sau cu oprirea unei nopți de antrenare; (c) drumul nopții în doi pași (bucăți, apoi ferestre) și punctele de control, cu constatările F2–F4 din `echipa-25/e25-revizie-motor/DRUMUL-NOPTII.md`. Primele 10 constatări, cu „sigur” / „probabil” și, pentru cele sigure, reparația gata de aplicat (ca în runda a treia). Partea de siguranță rămâne sărită (doar „Aștept centrul: am o constatare de siguranță”). **Linia de sosire:** `RUNDA-4.md` + `reparatii-4/`, `PREDARE → cyber-universe`, apoi `GATA`.

## Nota centrului, 2026-12-24 08:53 — runda a patra primită și trimisă sesiunii OS; runda a cincea
R4-1, R4-2 și cele trei nepuse (Z9-1, Z9-2, Z7-3) au plecat la sesiunea OS (C-210). **Runda a cincea (până luni, câte o trecere pe oră):** (1) **al doilea cititor pentru legările lui `e25-integrator`**: `echipa-25/e25-integrator/legari/note-ec1/legare.diff` (centrul: `git apply --check` trece pe `bb77acc6`) și, când apare, `legari/telecomanda/` — ce ar strica în OS (memorie, ceas, căi, `no_std`), ce teste lipsesc; scrii `LEGARI-CITITE.md`. (2) **Drumul brațului B, în ziua în care intră în `main`**: fiecare commit al sesiunii OS pentru L2 (forma din rețetă), L3 (8 micro-loturi), L4 (zonele comune la 8), L5 (poarta de memorie) — după `echipa-25/e25-revizie-motor/DRUMUL-B.md` — îl citești și scrii în `RUNDA-5.md` greșelile + reparația ca diff, cu test care pică azi și trece reparat. B e ținta nopții 25 → 26: ce găsești aici contează cel mai mult. (3) Tot ce mai intră în `main` după `bb77acc6` (K2 / K5, Telecomanda T5). Dacă `main` nu s-a mișcat de la trecerea trecută, faci (1) și te oprești până la următoarea. Linia de sosire a fiecărei treceri: `RUNDA-5.md` la zi + `PREDARE → cyber-universe`.

## Nota centrului, 2026-12-24 16:45 — R8-1 dat reviziei motorului; o întrebare grabnică, a doua pereche de ochi
A2 a căzut de două ori la pasul 90.290 cu NaN (determinist); punctul de la pasul 88.000 de pe discul workstation-ului e starea din care căderea se reface în 11 minute și **nu are voie să fie atins**. Diseară vreau să rulez probele din „CERERE DE PROBĂ” ale sesiunii OS: pe `cand-801p` (`ca2d946`) rândurile DP (r), (b), (m), (a) — #513 de 20 / 200 de pași, fără `--punct-513`, cu `--start-pachet --ferestre-pachet`, două cu `--mareste-16`; apoi M-1 / M-2 pe candidatul cu `fa2e17d`. **Citește independent de `e25-revizie-motor` și scrie în starea ta, scurt, cu „sigur / probabil”:** vreun rând din acestea scrie, redenumește sau șterge `/disk/antrenare/punct-513/punct.ck`, fișierele de acord, modelele din `punct-513/` sau pachetul de pe disc? Și: la pornirea de pe stick cu altă versiune de OS (`cand-801p` în loc de `cand-801k`), face OS-ul ceva cu punctul găsit pe disc (mutare, marcaj „al altui rând”)? Dacă răspunsurile voastre nu se potrivesc, nu rulez nimic.
