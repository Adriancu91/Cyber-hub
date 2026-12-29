# T60 — RO60-1: un rând #513 refuzat înainte de primul pas încheie lista cu GATA

**Față de:** `main` `9bad9c83` (= `fc010394` P6-666 în `kernel/`). Diff: `reparatie.diff` (+8 / −1, un singur fișier, `gpu_i14.rs`).

## Ce se întâmplă azi (sigur, urmărit de două ori)
- `train_513_resident` întoarce `Ok(false)` pe 12 drumuri de refuz dinaintea primului pas (faza pe bucăți REFUZATĂ, trecerea la simboluri REFUZATĂ, `--din-deoparte`, `--nefinit-unde` R10-1, `--faza-bucati` cu ambele faze gata, punctele de control C-201 p.1 = și T46-2, GG-4, Z4-2 disc plin, poarta P-A pe ambele faze). Fiecare scrie un rând `… REFUZAT(A) … nimic trimis`, dar **niciun rând de verdict**.
- Singurul apelant (`gpu_i14.rs` r. 13851) aruncă valoarea (`…?;`).
- `ciclu.rs` `train_verdicts` (r. 5723) ia doar rândurile cu `: TRECE (`, `: NU TRECE (`, `: NU A RULAT`, `: NU A TERMINAT`, `: oprita: `: refuzul nu e printre ele. Rezumatul spune doar `antrenare mini pe placa (arena in VRAM): TRECE`.
- `coada_lista.rs` `verdict` (r. 148) caută `NU A RULAT`, `REFUZAT la ` …: nu le găsește → **GATA**.
- P6-666 a închis exact asta doar pentru drumul `oprita:` (proba-24). Punctul (3) din nota centrului de la 04:11 rămâne deschis pentru refuzuri.

**Ce se poate întâmpla:** o noapte din coadă refuzată (de exemplu T46-2 fără `antrenare punct-nou`, sau disc plin Z4-2) apare GATA. Coada trece la rândul următor (examenul) ca și cum noaptea ar fi rulat, iar cele „2 eșecuri la rând” nu numără refuzul. **Gravitate:** blocaj (o noapte pierdută fără semn în rezumat). Nu se pierd date: refuzul nu scrie nimic.

## Reparația
La apelant: dacă rândul a întors `false` și nu a scris singur un verdict #513, se adaugă `antrenare #513 pe placa: NU A RULAT: refuzat inainte de primul pas (vezi randul de mai sus); nimic trimis`. Rândurile care au rulat și au scris `NU TRECE (` nu primesc nimic în plus.

**Ce NU schimbă:** nimic pentru placă (niciun program, registru sau trimitere), nimic pe disc, niciun refuz nou. Rularea cu verdict rămâne neschimbată.

## Proba pe procesor
`python3 -I t60.py <clona OS>`. Modelul citește listele `ends` / `BAD` și textele refuzurilor din sursă: azi **13 PICĂ** (12 refuzuri + un rând prins în plus de căutare, „cursa mm”, care nu e refuz: nu încurcă), iar cu reparația **TOATE TREC** (`IESIRE.txt`). `cargo check` și `cargo check --features test-gpu-sim` trec cu reparația (45 / 108 avertismente, ca fără ea).

## Ce mai trebuie în QEMU (sesiunea OS)
`ghpush` (testele lui `train_verdicts` / `verdict`) și un scenariu de refuz deja existent (`antrenare-punct-bucati` sau `-513-trecere-proba`). Pe ieșire trebuie să apară în plus rândul `NU A RULAT: refuzat inainte de primul pas`, iar lista să se termine ESUAT. Scenariile care cer doar textul refuzului trec și acum.
