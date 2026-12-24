# Ce i-ar trebui cititorului PDF al OS-ului ca să dea același text ca `pdftext.py` („propriu”) — pentru sesiunea OS

*e25-note, 24 dec 2026. Doar citire de cod: `examene/r4/program/pdftext.py` (hub, commit `428d66cfd`) și
`user/src/pdf.rs` din `Adriancu91/cyber-universe` (commit `bb77acc`). Nu am rescris nimic și n-am rulat cititorul OS.*

## De ce contează
Pre-înregistrarea R4 (§3) fixează cititorul **`propriu`** = `citeste_pdf` din `pdftext.py`: din textul lui se taie
itemii, iar suma lui `itemi_r4.jsonl` intră în pre-înregistrare. Dacă OS-ul vrea să taie singur subiectele, textul trebuie să
fie **același caracter cu caracter** (aceleași spații, aceleași rânduri, `\n` între rânduri, `\f` între pagini). Cititorul OS
e mai aproape de standard în multe locuri, deci propun **un mod separat** (de ex. `pdf::text_r4(date) -> Result<String,
String>`) care refolosește citirea obiectelor și a fluxurilor, dar are fonturile, interpretarea și așezarea de mai jos.
„Sigur” = drumul urmărit de două ori în ambele fișiere; restul „probabil”.

## 1. Documentul
- **Criptarea RC4** (sigur): Python citește fișierele criptate RC4 (V < 4, sau V = 4 fără AESV2/AESV3), R2–R4, cu parola
  de deschidere goală: cheia MD5 din `_PAD + O + P (4 octeți, little-endian) + primul /ID` (+ `ffffffff` la R ≥ 4 fără
  metadate criptate), de 50 de ori MD5 la R ≥ 3, verificarea cu `/U`, apoi fiecare flux decriptat cu cheia obiectului
  (`MD5(cheie + nr pe 3 octeți + 0 pe 2)`, cel mult 16 octeți). AES → „criptat AES”, fișierul nu intră. **OS:** refuză orice
  `/Encrypt`. De adăugat: RC4 + MD5 (cu sumă MD5 scrisă de noi) pentru acest caz.
- **Obiectele** (probabil): Python nu citește `xref` deloc — caută în tot fișierul `N G obj`; la același număr câștigă
  ultima apariție; obiectele din `/ObjStm` intră doar dacă numărul nu există deja. Catalogul = primul obiect `/Type /Catalog`
  întâlnit (nu `/Root` din trailer); fără arbore de pagini, paginile = obiectele `/Type /Page` în ordinea din fișier.
  Fluxul: `/Length` doar dacă e un întreg direct și după el urmează `endstream`; altfel până la `endstream`, fără `\r` / `\n`
  de la capăt. Fișierul trebuie să înceapă exact cu `%PDF` (OS: oriunde în primii 1.024 de octeți).
- **Filtrele** (sigur): Python știe doar Flate (dacă fluxul e stricat, păstrează ce s-a decomprimat până la stricăciune) cu
  predictorii PNG (≥ 10, doar primul `DecodeParms`) și ASCIIHex; orice alt filtru într-o pagină oprește **tot fișierul**.
  OS știe în plus ASCII85 și RunLength — de oprit în modul R4, ca fișierele care intră să fie aceleași.
- **Imaginile din flux** (probabil): Python le șterge înainte, cu `(?<![A-Za-z])BI\b.*?\bID\b.*?\bEI\b` (înlocuite cu un
  spațiu); OS sare de la `ID` la un `EI` între spații albe. Pot tăia altfel în datele binare.

## 2. Fonturile (aici e cea mai mare parte a diferențelor)
- **Fonturile simple** (sigur): Python **nu folosește** `/BaseEncoding` și nici StandardEncoding implicit: ordinea e
  ToUnicode → `/Differences` (+ tabelul Symbol) → octetul citit ca **cp1252** cu înlocuire (0x81, 0x8D, 0x8F, 0x90, 0x9D →
  U+FFFD, care rămâne în text). OS: MacRoman / Standard după `/BaseEncoding`, Standard la Type1 fără codificare (0x27 → ’,
  0x60 → ‘), codurile < 32 și cele nefolosite → nimic.
- **Codurile de control** (sigur): Python scoate doar bucățile făcute numai din U+0000–U+001F / U+007F, **afară de**
  `\t \n \f \r` — acestea rămân și, la așezare, contează ca spațiu. OS nu le scrie.
- **Numele de glife din `/Differences`** (sigur): Python știe doar tabelul lui scurt (`_GLIFE`: ș ț ş ţ ă â î, ghilimele,
  liniuțe, semne), numele de un singur caracter (oricare), `zero`…`nine`, `uniXXXX…` (grupuri de 4, câte un caracter pe grup,
  fără perechi de surogate) și `uXXXX[XX]`; un nume necunoscut **lasă codul pe cp1252**. OS știe mai multe nume (`eacute`,
  `fi` → „fi”, `a.sc` → „a” …) și pune „nimic” la un nume necunoscut. De folosit tabelul lui Python, exact.
- **Fontul Symbol** (sigur): Python are codificarea proprie Symbol (π, −, ≥, ∆ …; tabelul `_SYMBOL`) când `BaseFont`
  se potrivește cu `(?:[A-Z]{6}\+)?Symbol(?:MT)?(?:,.*|-.*)?`, fontul nu e Type0 și nu are `/BaseEncoding`. OS citește
  fonturile „Symbol”/„Dingbats” ca WinAnsi (exact greșeala reparată în pdftext 1.7: „p” în loc de „π”).
- **ToUnicode** (sigur): Python îl citește doar dacă `/ToUnicode` e o referință; din `bfchar` / `bfrange` doar perechile
  `<hex>` (o destinație `/nume` nu e citită și strică perechile de după); **un cod sursă de ≥ 4 cifre hex face tot fontul pe
  2 octeți**, și la fonturile simple; destinația se citește UTF-16BE strict (invalidă → „”); la `bfrange` cu `<…>` se adună
  k la **toată** valoarea (cu transport), nu doar la ultima unitate. OS: lungimile din `codespacerange`, „?” la UTF-16 stricat.
- **Codurile fără hartă la 2 octeți** (sigur): Python → „” (nimic); OS → „?”.
- **Lățimile** (sigur): Python — Type0: `DW` (implicit 1000) și `W`; simple: `FirstChar`/`Widths`, iar lățimea implicită =
  `MissingWidth` dacă e ≠ 0, altfel **mediana** lățimilor (`v[len // 2]` din lista sortată), altfel 500. OS: 500 (600 la
  Courier) și jumătate pentru codul 32. Lățimile mută pozițiile, deci și spațiile puse la așezare.

## 3. Operatorii de text
- **`q` / `Q`** (sigur): Python salvează **doar matricea `cm`**; fontul, mărimea, Tc, Tw, Tz, TL, Ts rămân cele mai noi și
  după `Q`. OS salvează toată starea textului (ca standardul). De urmat Python în modul R4.
- **Fără font** (sigur): un `Tj` înainte de orice `Tf` sau cu un font care nu e în resurse: Python scrie octeții ca cp1252,
  lățimea 500; OS nu scrie nimic. Mărimea de pornire: Python 10, OS 12 (și la fiecare obiect `/Form`).
- **Operanzii** (sigur): Python ia **ultimele** numere de pe stivă (`nr[-2]`, `nr[-1]`, `nr[-6:]`), OS primele; la conținut
  bine format e același lucru. Numerele: cu `.` → real, altfel întreg; ce nu se citește devine operator. O eroare într-un
  operator se sare (doar operatorul acela).
- **Locul și mărimea unei litere** (sigur): Python — `m = ([mărime·Tz, 0, 0, mărime, 0, Ts] × Tm) × CTM` (în ordinea asta:
  rotunjirile diferă dacă se înmulțește întâi Tm × CTM, cum face OS), x = m[4], y = m[5], înălțimea = |m[3]|, sau |m[1]| dacă
  e 0, sau mărimea. OS: `hypot(trm[2], trm[3])` și sare literele cu mărimea ≤ 0,1. **Capătul literei** = poziția după
  avans, cu Tc și Tw incluse (Python), față de x + lățimea glifei fără Tc/Tw (OS).
- `Tw` se adaugă la codul 32 doar la fonturile pe un octet (cu regula „2 octeți” a lui Python de mai sus).
- **Obiectele `/Form`** (probabil la fel): citite pe loc la `Do`, matricea lor × CTM, resursele proprii sau ale celui care
  cheamă, cel mult 8 niveluri, fără cercuri (Python ține obiectele în lucru; OS doar adâncimea).

## 4. Așezarea în rânduri (`_aseaza`; de scris ca funcție separată — OS `page_lines` are altă regulă) (sigur)
1. Bucățile `[x, y, x_capăt, h, text]` sortate după (−round(y, 1), x) — `round` cu jumătatea la par, pe valoarea exactă.
2. Fiecare bucată intră în primul dintre **ultimele 6 rânduri** cu care intervalele [y, y + h] se suprapun pe ≥ jumătate din
   înălțimea mai mică (h ≥ 1); rândul ia y și h ale celei mai înalte bucăți din el. Altfel rând nou.
3. Rândurile sortate după −y (stabil); în rând, bucățile după x. Un text alb (`str.isspace()`: și `\t`, U+00A0 …) pune un
   singur spațiu (dacă rândul nu e gol și nu se termină deja cu spațiu); altfel se pune un spațiu când x − capătul cel mai
   din dreapta de până acum > 0,15 · h. Rândul = `strip()`; rândurile goale se sar.
4. Rândurile unite cu `\n`; paginile cu `\f` (și paginile goale rămân, ca `""`).
OS: rânduri după prima literă (|Δy| ≤ 0,4 · mărimea), spațiu la gol > 0,2 · mărimea, capătul = ultima literă (nu maximul),
doar `trim_end`.

## Cum s-ar proba
Python e determinist: `citeste_pdf` pe aceleași fișiere trebuie să dea aceiași octeți. Propun aceeași probă ca la
celelalte crate-uri: PDF-uri mici făcute de un program (fonturi simple cu/fără `/Differences`, Symbol, Type0 cu ToUnicode pe
1 și 2 octeți, `q`/`Q` cu `Tf` înăuntru, `Tc`/`Tw`, `/Form`, RC4, Flate stricat), textul lui `citeste_pdf` ca vector, plus
fișierele de probă din `examene/r4/program/test_r4.py` (`test_citeste_pdf_propriu`, `test_criptat_rc4_si_flux_de_obiecte`,
`test_symbol_fara_tounicode`, `test_semnele_de_control_nu_se_scriu` …). Pe subiectele adevărate, proba de aur e suma lui
`itemi_r4.jsonl` din `MANIFEST.json`, pe mașina unde stau PDF-urile (nu în hub).
