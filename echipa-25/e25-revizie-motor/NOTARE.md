# Pasul 7 — Notarea în OS (`--note-kronos`) față de notarea lui Kronos din Windows: ce adaug la `e25-note`

**e25-revizie-motor · 23 dec 2026, runda a doua · citire de cod plus o măsurătoare pe procesor (tabelele Unicode).**
`e25-note` a urmărit deja textele, tăierea, ferestrele, primul simbol, octeții și rotunjirile (`echipa-25/e25-note/CINCI-NOTE.md`).
Acolo sunt la fel, afară de cele 6 diferențe scrise la §6. **Nu le repet.** Mai jos e doar ce nu e acolo: partea de **motor**
(împărțirea în simboluri, rețeaua care dă logiții, fișierul modelului notat).
Codul: OS `6a08c8b` (`user/src/bin/kronos.rs`, `user/src/kgr.rs`, `user/src/unicode.rs`, `kernel/src/drivers/gpu_i14.rs`).
Kronos `main` (`module/tokenizer_bpe.py`, `module/model_gpt.py`). Raportul notelor: `rezultate/os-automat/2026-12-23/ciclu-20261223-1303.txt`.

## T1 — SIGUR (MĂSURAT): OS-ul împarte textul după Unicode 15.1, Kronos după Unicode 15.0

- Kronos taie textul în bucăți înainte de BPE cu `re` din Python (`tokenizer_bpe.py:53-58`, `[^\W\d_]`, `\d`, `\s`). Clasele
  acestea vin din tabelele Unicode ale Python-ului folosit. La Kronos e **Python 3.12.10** (`docs/integrare_kronos/VITEZA_513_WINDOWS.md:41`,
  `PAS_DE_AUR.md:177`), adică **Unicode 15.0.0**. Aceeași versiune a măsurat-o și `e25-note` (`note_ec1/src/tabele.rs:1-4`).
- OS-ul are tabelele scrise de un program din **Python 3.13.18, Unicode 15.1.0** (`user/src/unicode.rs:1-5`; raportul: „tokenizer Ws: …
  (Unicode 15.1.0)”).
- **Măsurat aici** (Python 3.13.18 și 3.12.13 pe procesor, toate cele 1 114 112 puncte de cod, aceleași reguli ca `unicode.rs:3`):
  tabelele OS-ului sunt **exact** cele din 3.13 (LITERĂ, CIFRĂ, SPAȚIU: identice). Față de 3.12 diferă **622 de caractere,
  toate litere: U+2EBF0–U+2EE5D** (ideogramele CJK, Extensia I). Cifrele și spațiile sunt la fel.
- **Ce se poate întâmpla:** un text care are vreunul dintre cele 622 de caractere e tăiat altfel în OS decât la Kronos. Atunci
  simbolurile, deci biții, diferă fără nicio eroare. În textele celor cinci note (română, TinyStories, cod, fabule, numere) e
  **probabil** zero (n-am avut fișierele de verificat). Contează mai mult acolo unde OS-ul ar face singur pachetul de antrenare
  (`e25-pachete`): datele web și cod pot avea, rar, astfel de caractere.
- **Propunerea:** tabelele OS-ului refăcute din Python 3.12 (sau o listă de excepții de 622 de caractere). Pe rândul
  tokenizer-ului din raport să apară versiunea Unicode a lui Kronos. Proba: textul „U+2EBF0” codificat în OS și la Kronos trebuie să dea aceleași simboluri.

## T2 — SIGUR: eticheta modelului notat spune „date sintetice”, deși a fost antrenat pe ferestrele pachetului

- `gpu_i14.rs:21571-21581` (`ckpt_513_signature`) scrie „date reale S141” sau „date **sintetice**”, după `--date-reale`. Rularea
  de azi nu are `--date-reale` (are `--ferestre-pachet`), așa că `sursa` modelului notat spune „lot 6 x 512; **date sintetice**; …;
  ferestre pachet”. Vezi raportul notelor, r. 28 și 31. Datele au fost cele reale ale pachetului (1 350 104 642 de simboluri, raport 1114 r. 303).
- **Ce se poate întâmpla:** nimic în calcul. Dar cine citește modelul (Kronos, examenele, un tabel) poate trage o concluzie greșită.
  Și se leagă de K5: semnătura nu are amprenta datelor.
- **Propunerea:** „date: ferestre pachet <SHA-256 al lui `ferestre.bin`>” în locul cuvântului „sintetice” (repară și K5).

## T3 — SIGUR: numărul de parametri afișat la notare e mai mic cu 9 216

- `kgr.rs:1498-1503` (`parameters`) adună pe strat 12·E vectori, dar stratul are 13·E: 2 LayerNorm × 2, apoi 3E, E, 4E, E.
  De aceea raportul scrie **98 022 912** (`ciclu-20261223-1303.txt` r. 30), iar antrenarea are **98 032 128** (raport 1114 r. 303).
  Diferența e 12 × 768.
- **Încărcarea e corectă:** toți cei 16 tensori ai stratului sunt citiți (`kgr.rs:1445-1458`), deci notele nu sunt atinse.
- **Ce se poate întâmpla:** o verificare „e același model?” după numărul de parametri ar da greș, sau ar învăța lumea să ignore diferența.
- **Propunerea:** `4 * e` pentru cele două LayerNorm (în loc de `3 * e`), plus o verificare: numărul = suma lungimilor tensorilor din fișier.

## T4 — PROBABIL: rețeaua care dă logiții la notare (ce mai lipsea din comparație)

- **LayerNorm:** ε citit din fișier, altfel 1e-5 (`kgr.rs:1424-1428`), ca `nn.LayerNorm`. **Atenția:** scara 1/√d (`kgr.rs:1566`),
  fereastra fără memorie, ca la Kronos. **Capul:** legat de înglobări, obligatoriu (`kgr.rs:1440-1442`). **GELU:** forma cu erf
  (`kgr.rs:1297-1302`), ca `nn.GELU()`. La fel, sigur pentru regulă.
- **Calculul:** produse f32 cu AVX2 + FMA (raport r. 31: „vectori AVX2+FMA”), altă ordine a adunărilor decât PyTorch pe procesor.
  Asta se adaugă la abaterea de ~10⁻⁶ găsită de `e25-note` (§3). Mărimea, probabil sub 10⁻⁵ pe notă.
- **Fișierul notat:** `model_513_pas_117204.kgr`, f32, 374 MiB (raport r. 25 și 30) = greutățile w ale ultimului pas, nu un
  fișier pe 8 biți. Corect. Atenție doar la implicitul `kronos` fără `--model`: caută întâi fișiere `*_q8_0.kgr`
  (`kronos.rs:17-18, 224-264`). Un rând de coadă fără `--model` ar nota un model pe 8 biți, cu altă notă.

## T5 — MĂSURAT (din raport), doar viteză: notarea merge pe un singur fir

- Raportul: „reglaj: niciun fisier pentru `Intel-R-Core-TM-i9-10980XE…`; valorile implicite” și „1 fir” (r. 29 și 31).
  Prima validare a luat **957 550 ms**, iar tot ciclul de note **6 154 s** (r. 11, 42).
- Procesorul are mai multe nuclee. `--fire N` sau fișierul de reglaj (`kronos-calcul --cauta`) ar scurta notarea de câteva ori.
  **Înainte de folosire**, trebuie probat că biții notelor rămân aceiași cu mai multe fire. Probabil da, dacă fiecare rând e
  socotit de un singur fir. Dar nu am verificat, deci nu e „sigur”.

## Pe scurt
| # | Ce | Sigur / probabil | Strică notele? |
|---|---|---|---|
| T1 | tabelele Unicode 15.1 (OS) față de 15.0 (Kronos): 622 de litere CJK | sigur, măsurat | doar dacă textul le are (probabil nu, la cele cinci) |
| T2 | „date sintetice” în eticheta modelului antrenat pe date reale | sigur | nu (eticheta înșală) |
| T3 | numărul de parametri afișat −9 216 | sigur | nu (doar afișarea) |
| T4 | rețeaua de notare: aceleași reguli, alt calcul (FMA, ordine) | probabil | ~10⁻⁶ |
| T5 | notarea pe 1 fir (6 154 s) | măsurat | nu (doar timpul) |
