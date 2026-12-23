# Legarea crate-ului `note_ec1` la motorul OS (pentru sesiunea `cyber-universe`)

Crate-ul e în `echipa-25/e25-note/note_ec1/` (no_std + alloc, fără dependențe; se construiește și pentru
`x86_64-unknown-none`). Sesiunea OS îl copiază în depozitul ei (de exemplu `user/note_ec1/`, cu `PROVENIENTA.md` alături);
nimeni din echipă nu scrie în depozitul OS.

## Ce dă motorul: trăsătura `note_ec1::Model`
| metodă | în OS (citit din `user/src/kgr.rs`, `user/src/bpe.rs`, commit `eea08362`) |
|---|---|
| `codifica(text)` | `Tokenizer::encode` (simbolurile speciale ca `<\|endoftext\|>` se recunosc în text) |
| `decodeaza(ids)` | `Tokenizer::decode` (octeții simbolurilor, UTF-8 cu înlocuire) |
| `context()` | `cfg.context` din fișierul `.kgr` |
| `urmatorul(fereastra)` | `forward(fereastra, false)` pe un cache golit + `kgr::argmax` (primul la egalitate, ca `torch.argmax`) |
| `nati(fereastra, n)` | `forward_rows(&fereastra[..len-1])` pe un cache golit; pe ultimele `n` rânduri, `max + ln Σ exp(l − max) − l[țintă]` în `f64`, ca `exam_positions`; ținta rândului `i` = `fereastra[i+1]` |

Atenție (probabil, de verificat de sesiunea OS): `forward` pornește de la `self.len` (cache-ul de chei/valori), deci fiecare
fereastră N1 și fiecare pas de generare trebuie să pornească de la cache gol sau să refolosească corect prefixul.

## Ce face crate-ul (gata, verificat pe vectori)
- N2 / N4: `raspunde(model, intrebare)` → răspunsul tăiat; `noteaza_chat` / `noteaza_formulari` pe `Examen`
  (citit de OS din `examen_chat.json` / `examen_formulari.json` cu `cyber_json`: câmpurile `id`, `parte`, `categorie`, `cheie`,
  `a`, `b`, `rezultat` și `cuvinte_cheie`).
- N1: `conv_bpb(model, &inregistrari)` pe `conv_tinut_deoparte.jsonl` (`id`, `fel`, `prompt`, `raspuns`).
- Octeții la N1 sunt octeții textului `" " + raspuns.strip()`, **nu** octeții simbolurilor (diferit de `--examen` din OS).

## Ce rămâne la OS
1. Verificarea SHA-256 a celor 6 fișiere din `MANIFEST.json` înainte și după notare (refuz la orice diferență).
2. O comandă, de exemplu `kronos --model … --note-ec1 <dosar>`, care scrie N1 (6 zecimale), N2 /200, N4 /200.
3. Proba de potrivire pe un model mic: aceleași N2 / N4 ca unealta din Windows pe același `.kgr` (N1: |Windows − OS| mic,
   pentru că Windows adună în `float32`; vezi `REGULI-NOTARE.md` §5).
4. Lista de cuvinte și excepțiile pentru N5 (`date/conversatie/cuvinte_ro.txt`, `exceptii_ortografie.txt`): nu sunt în
   `MANIFEST.json` (vezi `REGULI-NOTARE.md` §13); OS-ul le aduce cu sumele lor și le dă crate-ului ca text.

## Adăugat la pașii 5–6 (23 dec, 18:25)
- **N3:** `noteaza_calcule(&examen_calcule, raspuns)` (`examen_calcule.json`: `id`, `operatie`, `formulare`, `a`, `b`,
  `rezultat`, `intrebare`); răspunsul ca la N2 (`raspunde`, 80 de simboluri).
- **N5:** `noteaza_r1(&perechi, raspuns, &cunoscute, &exceptii)` pe `ascuns.jsonl` (`id`, `fel`, `prompt`, `raspuns`, `cheie`,
  `subiect`, `numar`); răspunsul = `completeaza_rand(model, &p.prompt, SIMBOLURI_R1)` (64, **netăiat**: crate-ul taie);
  `Cunoscute::din_lista(text)`, `n5::exceptii_din(text)` (fișier lipsă → `""`).
- **Fișierele:** `rezultate(Fel::Chat | Fel::Calcule | Fel::Formulari, "examen_….json", &examen, raspuns)`, apoi
  `raport_json(&Antet, &Note, &Secunde)` → textul de scris ca octeți (fără nimic adăugat) și
  `tabel_20(&model, &alege_20(&rez_n2, &rez_n4)?)` → `docs/conversatie/ec1/20_raspunsuri_<model>.md` (de scris doar dacă nu
  există). `Antet` = ce știe OS-ul: numele modelului, calea fișierului, SHA-256 înainte / după, `dispozitiv`, SHA-256 al
  manifestului, `cale_douazeci(model, windows)` (cu `\` dacă raportul trebuie să arate ca unul din Windows). `Secunde` =
  duratele netrunchiate de la ceasul OS-ului (crate-ul le rotunjește la 0,1 ca Python).
- Ordinea din unealtă (ca rezultatul să fie același): N1, N2, N3, N4, N5, cele 20, apoi a doua verificare a manifestului.

