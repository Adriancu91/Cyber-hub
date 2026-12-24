# `pdf_text_r4` — textul unui PDF ca `pdftext.py` („propriu”), fără Python (pentru sesiunea OS și pentru Kronos)

*e25-note, 24 dec 2026, runda R5 (2). SIMULARE pe procesor / citire de cod: nimic pe placă. Programul urmat:
`examene/r4/program/pdftext.py` din hub, commit `975cc3da6` (pdftext 1.7, SHA-256 `c213edc9d57b82d8…`), funcția
`citeste_pdf`; regulile, pe larg, în `LEGARE-PDF.md`.*

## Ce face
`pdf_text_r4::citeste_pdf(octeti) -> Result<String, Eroare>` dă **același text la octet** ca `citeste_pdf(cale)` din
Python: aceleași litere, spații, rânduri (`\n`) și pagini (`\f`). Când Python se oprește, crate-ul se oprește la fel:
`Eroare::Necitit(mesaj)` = `PdfNecitit` cu **același mesaj** („nu e PDF”, „criptat AES (cititorul propriu știe doar
RC4)”, „criptat cu parolă de deschidere”, „filtru necunoscut DCTDecode”, „nicio pagină găsită” …) și
`Eroare::Python(nume)` = altă excepție Python care ar fi oprit tot (`KeyError`, `IndexError`, `error` pentru
`zlib.error` …). `no_std + alloc`, fără dependențe, ~2.700 de rânduri. Programul `pdf_text_r4 fisier.pdf` (cu `std`) scrie
textul ca `python pdftext.py fisier.pdf propriu` (verificat cu `cmp`).

Module: `obiect` (jetoane, obiecte, cu ciudățeniile lui Python), `doc` (obiectele găsite căutând `N G obj` fără `xref`,
RC4 R2–R4, fluxuri, ASCIIHex, predictorul PNG, fluxuri de obiecte, paginile), `font` (ToUnicode → `/Differences` +
Symbol → cp1252, lățimile, regula „4 cifre hex = 2 octeți”), `text` (operatorii, `/Form` pe loc, imaginile `BI … ID … EI`
scoase, așezarea în rânduri), `inflate` (Flate scris de noi după RFC 1950/1951, cu regulile lui `zlib` la flux tăiat /
stricat), `md5` (RFC 1321) + RC4, `py` (`float()` / `int()` pe texte, `round(x, 1)`, `isspace`, cp1252), `tabele`
(scrise de `unelte/gen_pdf_tabele.py` direct din `pdftext.py` și din Python 3.12).

## Ce s-a probat (toate trec; cifrele din rulări)
- `tests/vectori.rs` pe `vectori/pdf_r4_*.tsv`: **600 din 600** PDF-uri identice cu `citeste_pdf` adevărat (Python
  3.12.3): text simplu, două coloane, diacritice prin `/Differences` și ToUnicode, Type0 pe 2 octeți (bfchar, bfrange,
  liste, ligaturi), Symbol, lățimi, `Tc Tw Tz Ts TL TJ ' "`, `q`/`Q`, rotiri, exponenți, `/Form` (și în cerc), imagini în
  flux, Flate (cu predictor, tăiat, stricat), ASCIIHex, filtre necunoscute, fluxuri de obiecte, `Resources` moștenit,
  pagini fără arbore, pagini goale, RC4 R2/R3/R4, AES refuzat, parolă greșită, fișiere stricate la întâmplare, plus
  ciudățeniile lui Python (`[N true R]`, `M 0 /R`, chei repetate, o actualizare la urmă cu două cataloage, `/First` dincolo
  de date, un flux criptat fără `/Length` care se termină cu `\n`, bfrange cu transport, `XBI`).
- **Probe nesalvate** (aceeași unealtă, altă sămânță): 3737 × 2.000 → **2.000 din 2.000**; 3939 × 3.000 doar fișiere
  stricate (până la 60 de octeți schimbați / șterși / băgați) → **3.000 din 3.000** (după o reparație: `/W` care nu e
  listă — Python dă `KeyError` la un dicționar; acum la fel).
- Testele lui `examene/r4/program/test_r4.py` (52, neschimbate), cu `citeste_pdf` învelit (`unelte/capteaza_pdf_teste.py`):
  cele **16** PDF-uri pe care le citesc, **16 din 16** identice.
- `tests/zlib.rs` pe `vectori/zlib_r4.tsv` (1.200 de fluxuri) + probe nesalvate 6.000 și 20.000: desfacerea Flate dă
  exact ce dă `zlib` (aceeași ieșire la flux întreg / tăiat / cu octeți la urmă, aceeași eroare la flux stricat).
- **Proba de mutație:** 30 de greșeli puse pe rând în crate (fiecare pe o regulă a lui Python): **30 din 30** prinse.

## Limitele (se opresc cu `Eroare::Nesuportat`; nu au apărut în nicio probă)
Surogate Unicode singure (`uniD800` într-un nume de glifă: Python le ține în text, un `String` Rust nu poate; un text cu
ele nici nu s-ar putea scrie în UTF-8 de `construieste.py`); întregi peste 128 de biți; `bytes()` / `str()` pe valori
ciudate din `/Encrypt` și din mesajul „filtru necunoscut”; `/Differences` scris ca șir; poziții negative în `/ObjStm`.
De știut (probabil, nemăsurat): la `Tf` cu un nume de font care nu e nume / număr întreg (un șir, o listă, un real) Python
caută cheia `str(x)` în fonturi; crate-ul nu găsește niciun font — la fel, afară de un PDF care chiar are o cheie scrisă
ca `b'…'` sau `[…]`.

## Pentru sesiunea OS (legarea)
`pdf_text_r4` e un mod separat de cititorul OS (`user/src/pdf.rs`): nu-l înlocuiește, îl dublează doar pentru R4, ca
textul din care se taie itemii să fie același cu cel din pre-înregistrare. Se cheamă cu octeții fișierului; nu citește
disc, nu are stare. Pentru OS ar trebui doar un înveliș care citește fișierul și scrie textul (ca `src/bin`).
