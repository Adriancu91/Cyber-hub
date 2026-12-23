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
