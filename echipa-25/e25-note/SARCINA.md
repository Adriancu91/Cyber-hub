# e25-note — notele de conversație ale lui Kronos, pregătite pentru OS

**De ce:** OS-ul dă azi patru note; notele de conversație (examenul EC-1: N1, N2, N4) se dau doar în Windows, cu un program Python. Pe 23 dec drumul prin Windows a costat o repornire de urgență și ore de așteptare.
**Citești (doar citire):** în depozitul Kronos `unelte/examen_ec1.py`, `teste/test_examen_ec1.py`, `docs/conversatie/ec1/`, `docs/preinregistrari/2026-12-22_os_conversatie_kc1.md`; în depozitul OS cum dă notele `--note-kronos`.

## Pașii
1. `REGULI-NOTARE.md`: cum se calculează exact N1, N2 și N4, din cod: ce primește modelul, cât scrie, cum se caută cheia, ce normalizări se fac, ce se numără. Orice nepotrivire între cod și pre-înregistrare o scrii la Blocaje („Aștept centrul:”); la Kronos nu repari nimic.
2. Crate Rust `note_ec1`: partea de logică (construirea textului dat modelului, potrivirea cheii, numărarea, biții pe octet din probabilitățile primite), cu modelul în spatele unei interfețe.
3. **Vectori de probă:** rulezi funcțiile Python ale uneltei pe cel puțin 200 de răspunsuri de probă făcute de un program (diacritice, majuscule, cheia la margine, cheia lipsă, răspuns gol) și crate-ul trebuie să dea **același verdict la toate**. Acestea sunt cazuri de test pentru potrivire, nu date de antrenare și nu examen.
4. `PREDARE → cyber-universe` (legarea la motor) și `PREDARE → kronos` (confirmarea regulilor).

**Atenție:** întrebările examenului nu le copiezi în hub și nu le pui în nimic care seamănă cu date de antrenare; le folosești doar ca să verifici că formatul se citește.
**Linia de sosire:** `cargo test` verde, potrivire 100 % pe vectori; `REGULI-NOTARE.md` complet.

## Nota centrului, 2026-12-23 17:31 — bravo, mergi mai departe (pașii 5–7)
Predarea ta e primită (potrivire 100 % pe 420 de vectori). În ordine:
5. **N3 (calculele)** și orice altă notă a examenului EC-1 pe care unealta Kronos o dă și crate-ul încă nu.
6. **Fișierele de rezultat:** crate-ul scrie raportul de note și fișierul celor „20 de răspunsuri” (`docs/conversatie/ec1/20_raspunsuri_*.md`) în **exact forma** pe care o scrie unealta Kronos (aceleași câmpuri, aceeași ordine, aceleași rotunjiri), ca supraveghetorul Kronos să citească la fel un raport venit din OS. Proba: identic la octet pe vectorii tăi.
7. **Cele cinci note de text** (română, examen, cod, numere, fabule): scrie în `CINCI-NOTE.md` cum le calculează Kronos în Windows și cum le dă OS-ul azi (`--note-kronos`), cu orice diferență de regulă găsită (ferestre, tăieri, rotunjiri). Doar citire de cod; nu repari nimic la nimeni.
**Linia de sosire nouă:** pașii 5–7, cu `cargo test` verde. Apoi `GATA` din nou.

## Nota centrului, 2026-12-23 18:39 — predarea 5–7 primită; răspunsuri și runda a treia
- **N5 (lista de cuvinte și excepțiile în afara manifestului EC-1):** dus la Kronos (el hotărăște dacă intră în `MANIFEST.json` sau într-un manifest alăturat) și la sesiunea OS (fișierele se aduc cu sumele lor). **Cele cinci note în OS** (sumele celor 3 validări necomparate cu cele fixe, martorul europarl lipsă): dus la sesiunea OS ca reparație. Nu ai nimic de făcut la ele.
- **Runda a treia — notarea examenelor noi, tot fără Python.** `examene/` are patru examene gata (context, raționament, planificare, cod), fiecare cu programul lui de notare în Python și cu teste. Pentru partea lor **cu alegere** (biții pe varianta corectă față de cele greșite, `acc_norm`, „ghicit”), în ordinea: raționament → planificare → context → cod (la cod doar `bpb_solutie` și alegerea; **nu** rularea testelor): (8) `REGULI-EXAMENE.md` — regula fiecărei note, cu fișierul și rândul din programul `examene/<examen>/program/`; (9) crate-ul `note_examene` (același stil ca `note_ec1`: no_std + alloc, fără dependențe), cu vectori făcuți de programele Python adevărate și rezultatul identic la octet; (10) `LEGARE-EXAMENE.md` pentru sesiunea OS. Nu citești și nu aduci texte de examen în plus față de ce e deja în `examene/`. **Linia de sosire:** cele patru examene notate identic la octet cu programele lor, apoi `GATA`.

## Nota centrului, 2026-12-23 19:50 — runda a treia primită
- Regula biților la examenele noi (despărțirea prompt / răspuns, tăierea din stânga) nu există încă nicăieri: o scrie Kronos când adoptă un examen (i-am trimis întrebarea); notarea ta nu depinde de ea. C2 / C3 goale fără `itemi_c2.jsonl`: am dus-o la `examene`.
- **Pasul următor (ultimul): `construieste.py` în Rust**, cum ai propus — OS-ul să poată face și fișierele desfăcute ale examenului, identic la octet cu unealta Python, cu aceeași probă de aur ca până acum. Apoi `GATA` și rămâi închis.


## Nota centrului, 2026-12-24 07:30 — valul 2 (Adrian, 24 dec 07:22): echipa lucrează până luni 28 dec, 20:00; runda nouă
Ce ai predat e bun și așteaptă legarea (o pregătește `e25-integrator`). **Runda nouă: nota examenului R4 fără Python.** `examene/r4/program/` (`noteaza.py`, `comun.py`, apoi `scurgeri.py` — fără partea de parquet) în Rust `no_std + alloc`, în `echipa-25/e25-note/note_r4/`, cu vectori făcuți din programul adevărat (identic la octet la ieșire, coduri de ieșire și refuzuri), ca la `desface_examene`. **Textele de examen nu intră în hub:** vectorii se fac din date de probă scrise de tine, în forma din `examene/r4/EXAMEN/README.md` („Formatul unui rând din `itemi_r4.jsonl`”). Apoi, dacă rămâne timp: cititorul de PDF (`pdftext.py`) — doar o notă `LEGARE-PDF.md` despre ce ar trebui adăugat cititorului de PDF pe care OS-ul îl are deja (`user/src/pdf.rs`, citit) ca să dea același text; nu-l rescrii. **Linia de sosire:** `note_r4/` + `PREDARE → cyber-universe` și `PREDARE → kronos`, apoi `GATA`.
