# Cele cinci note de text: cum le dă Kronos în Windows și cum le dă OS-ul (`--note-kronos`)

Scris de `e25-note`, 23 dec 2026, **doar din citirea codului** (nimic rulat pe vreun model, nimic reparat). Kronos
(`Adriancu91/cyberspace`, commit `bed0c4e`): `module/examen_romana.py`, `module/examen_bpb.py`, `module/model_gpt.py`
(`biti_pentru`, `bucati_deodata`, `_autocast`), `module/date_bucati.py`, `unelte/validari_text.py` (`inceput_de_text`),
`unelte/martori_date.py`, `unelte/examen_validari_ws.py`, `unelte/laborator_trepte.py` (`examene`, `VALIDARE`),
`docs/rapoarte/2026-12-22_1045_S214_nota_1_9_pas3.md` (cifrele de comparat). OS (`Adriancu91/cyber-universe`, commit
`6a08c8b1`): `user/src/bin/kronos.rs` (`NOTE_FILES`, `run_notes`, `run_exams`, `run_exam`, `exam_text`, `exam_prefix`,
`exam_positions`). „Sigur” = drum urmărit de două ori; „probabil” = nu am putut verifica rulând.

## 1. Ce note sunt și de unde vin textele

| nota | Windows (Kronos) | OS (`--note-kronos <dosar>`) |
|---|---|---|
| **română** | `ExamenRomana(caractere=100_000)`: cele 3 validări curate `date/ws/curat/{wikipedia_ro,fineweb2_ro,wikisource_ro}/validare_curata.txt` | `validare/1..3/validare_curata.txt`, în aceeași ordine |
| **examen_bpb** | `ExamenBpb()`: `date/tinystories_r2/validare.txt` (`laborator_trepte.VALIDARE`), prin `DateBucati.text_validare()` | `examen_bpb/validare.txt` |
| **cod** | `martori_date`: `date/ws/curat/cod_stack/validare.txt` | `martori/cod/validare.txt` |
| **fabule** | `martori_date`: `date/ws/curat/fabule_ro/validare.txt` | `martori/fabule/validare.txt` |
| **numere** | `martori_date`: textul făcut de program, `text_numere(300.000 de caractere, samanta=1)`, tăiat | `martori/numere/validare.txt` = textul **deja tăiat** în Windows |

(sigur) Windows mai dă un martor, **europarl** (informativ, fără prag); OS-ul nu-l are în `NOTE_FILES`.

## 2. Bucata de text (tăierea)
- **română, cod, fabule** — Windows `inceput_de_text`: citește fișierul ca text (`\r\n` și `\r` → `\n`), primele 100.001
  caractere; dacă sunt ≤ 100.000, tot textul; altfel până la ultimul `<|endoftext|>` care încape întreg în primele 100.000
  de caractere, dacă începe după caracterul 50.000; altfel până la ultimul `\n` din primele 100.000 (inclusiv), iar
  dacă nu e niciunul, primele 100.000. OS `exam_text`: **aceeași regulă** (citește un început de 4 × 100.001 octeți,
  aceleași schimbări de rând, aceeași căutare în primele 100.000 de caractere, același prag `> 100.000 / 2`). (sigur)
- **numere** — Windows taie șirul generat cu `taie_la_text_intreg` (aceeași regulă, fără schimbările de rând). OS
  aplică `exam_text` pe fișierul deja tăiat: are ≤ 100.000 de caractere, deci rămâne întreg. La fel, **dacă** fișierul de
  pe stick e exact textul tăiat din Windows (un `\r\n` scris de Windows în mod text redevine `\n` la OS). (sigur pentru
  regulă; potrivirea fișierului se vede din suma SHA-256 a bucății, pe care OS-ul o scrie, iar `martori_date` o pune în
  rezultat — de comparat cele două)
- **examen_bpb** — Windows: `Path.read_text` (aceleași schimbări de rând), apoi primele 100.000 de caractere, **netăiate**.
  OS `exam_prefix`: la fel. (sigur)

## 3. Biții (aceeași regulă, altă precizie)
- Ambele: textul întreg codificat o dată; ferestre de câte `context` simboluri care pornesc la 0, `context`, 2·`context`…
  (`n = min(context, simboluri − 1 − start)`), fiecare **fără** memoria ferestrei de dinainte; se adună `−ln p` pe
  fiecare simbol următor; primul simbol al textului primește log₂(vocabular) biți („probabilitate uniformă”). (sigur)
- Diferența de calcul (nu de regulă): Windows, pe procesor, ia logiții în `float32`, face `cross_entropy` în `float32`
  și adună în `float32` câte un grup de ferestre (`bucati_deodata(512, 16.384)` = 8 ferestre), apoi grupurile în `double`;
  log₂ al vocabularului e `math.log2` (exact 14 la 16.384). OS: log-sum-exp pe fiecare poziție în `f64`, cu funcțiile
  lui `exp64` / `ln64`, iar primul simbol e `ln64(vocabular) / ln 2`. (sigur pentru cod; mărimea efectului: probabil
  sub 10⁻⁵ pe notă)
- Ce se vede în cifre (raportul S214, același model): OS-ul iese **mereu cu ~0,000001 mai mare** la toate cele cinci note
  (1,244087 față de 1,244086 etc.). Faptul că e mereu în aceeași parte arată (probabil) o deviere mică de calcul (adunarea
  `float32`, sau `exp64`/`ln64`), nu o regulă diferită; e de o mie de ori sub pragul `|Windows − OS| ≤ 0,001`.

## 4. Nota și rotunjirea
- **Octeții:** ambele = lungimea UTF-8 a bucății. Nota = biți / octeți. (sigur)
- **Grupa română:** Windows = Σ(bpbᵢ · octețiᵢ) / Σ octețiᵢ, cu bpbᵢ = bițiᵢ / octețiᵢ calculat întâi; OS = Σ bițiᵢ / Σ
  octețiᵢ. Matematic aceeași; în virgulă mobilă pot diferi la ultima cifră binară (~10⁻¹⁶). (sigur)
- **Rotunjiri:** în Windows notele rămân întregi în rezultat (`martori_date`: `biti_pe_octet` nerotunjit; `examen_romana`:
  `romana_bpb` nerotunjit); `examen_validari_ws.numere` (jurnalul) le rotunjește la **4** zecimale; rapoartele lui Kronos
  le scriu cu 6. OS: fiecare notă pe rândul ei cu **4** zecimale, rândul `NOTE KRONOS` cu **6** (`{:.6}`, rotunjire
  corectă a valorii exacte, ca formatul lui Python). (sigur)
- Text gol: Windows dă `inf` (`examen_romana`, `examen_bpb`); OS refuză cu cod 4, fără rândul de note. (sigur)

## 5. Paza fișierelor
- Windows `examen_romana` recalculează SHA-256 la cele 3 validări curate și **refuză** dacă diferă de sumele scrise în cod
  (`AMPRENTE`). OS-ul **scrie** suma fișierului și a bucății, dar nu le compară cu nimic: o validare schimbată ar fi
  notată. Pentru `examen_bpb` și martori nici Windows nu are sume fixe (martorii scriu doar suma bucății). (sigur)
- OS-ul verifică înainte de orice examen că toate cele 7 fișiere există și refuză la primul lipsă; Windows, la un fișier
  lipsă, oprește examenul cu eroare. (sigur)

## 6. Pe scurt: diferențele găsite
1. europarl lipsește din OS (informativ; nu intră în verdicte).
2. Precizia (`float32` în Windows, `f64` în OS) și funcțiile `exp`/`ln` diferite: OS-ul iese constant cu ~10⁻⁶ mai sus;
   regula e aceeași.
3. Grupa română: aceeași formulă scrisă în două feluri (diferență ~10⁻¹⁶).
4. Rotunjirea afișată: 4 / 6 zecimale în ambele, dar în locuri diferite (jurnalul Kronos 4, rândul OS 6).
5. Paza: OS-ul nu compară sumele celor 3 validări cu sumele fixe din `examen_romana` (doar le scrie).
6. „numere”: OS-ul se bazează pe un fișier tăiat în Windows; potrivirea se vede comparând suma bucății din ambele părți.

Ferestrele, tăierea bucăților, primul simbol și numărarea octeților sunt aceleași (urmărite de două ori). Nicio
reparație făcută nicăieri; ce e de hotărât rămâne la centru (vezi `stare/e25-note.md`, Blocaje).
