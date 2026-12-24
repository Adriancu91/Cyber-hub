# Formatul fișierului tabelului de numărări (`MEMNUMv1`)

Scris de `e25-memoria`, 24 dec 2026. Îl scriu la fel crate-ul Rust (`numarari/src/lib.rs`, `construieste`) și referința Python (`oracol/numarari_ref.py`, `serializeaza`); proba din `rezultate/pasul1/identic.json` arată că ies **aceiași octeți** pe trei texte.

Toate numerele sunt **little-endian**. Fiecare tablou din conținut e completat cu zerouri până la un multiplu de 8 octeți (`pad8`).

## Antetul (96 de octeți) și suma
| Poziția | Mărime | Ce |
|---|---|---|
| 0 | 8 | semnătura `MEMNUMv1` (ASCII) |
| 8 | u32 | versiunea = 1 |
| 12 | u32 | V = mărimea vocabularului (1 … 65.536) |
| 16 | u32 | K = cel mai lung context (1 … 4) |
| 20 | u32 | rezervat, 0 |
| 24 | u64 | N = câte simboluri au fost numărate |
| 32 | 4 × u64 | `nctx[k]` = câte contexte distincte de lungime k (k = 1 … 4; 0 pentru k > K) |
| 64 | 4 × u64 | `npair[k]` = câte perechi (context, următorul) distincte |
| 96 | 32 | **SHA-256** (FIPS 180-4) a conținutului: a tuturor octeților de la 128 până la sfârșit |
| 128 | … | conținutul |

## Conținutul
1. `uni`: u32 × V — de câte ori apare fiecare simbol în tot șirul.
2. Pentru fiecare k = 1 … K, cinci tablouri, în ordinea aceasta:
   - `chei`: u64 × nctx — contextele, **strict crescătoare**. Cheia lui (c₁ … c_k), cu c₁ cel mai vechi: `c₁·2^(16(k−1)) + … + c_k` (cel mai vechi simbol în biții de sus).
   - `start`: u32 × (nctx + 1) — perechile contextului j sunt `start[j] … start[j+1]−1`; `start[0] = 0`, `start[nctx] = npair`.
   - `tot`: u32 × nctx — suma numerelor contextului j (de câte ori apare contextul urmat de ceva).
   - `urm`: u16 × npair — simbolurile care urmează, **strict crescătoare** în fiecare context.
   - `cnt`: u32 × npair — de câte ori (≥ 1).

Numărarea: pentru fiecare poziție i ≥ k din șir, contextul `s[i−k … i−1]` și următorul `s[i]`. La nivelul k sunt deci N − k perechi numărate (0 dacă N ≤ k).

## Citirea fără copiere
`Tabel::deschide(&[u8])` nu copiază nimic: ține doar referința la octeți și pozițiile celor 5·K + 1 tablouri, calculate din antet. La deschidere verifică: semnătura, versiunea, lungimea exactă a fișierului, cheile crescătoare și în limită, `start` crescător, `urm < V` și crescător, `cnt ≥ 1`, `tot` = suma, totalurile pe nivel = N − k, `uni` însumat = N. `Tabel::deschide_verificat` mai verifică și SHA-256. Un fișier stricat e refuzat (testul `fisier_stricat_e_refuzat`), nu citit greșit.

## Prezicerea (aceeași formulă în Rust și în Python, aceeași ordine a operațiilor f64)
```
p₋₁ = 1 / V
p₀  = (uni[y] + α·p₋₁) / (N + α)
p_k = (cnt_k(ctx_k, y) + α·p_{k−1}) / (tot_k(ctx_k) + α)      k = 1 … K
```
`ctx_k` = ultimele k simboluri dinaintea poziției. **Coborârea:** dacă `ctx_k` nu e în tabel (sau contextul dat e mai scurt de k), ne oprim și rămâne `p_{k−1}` (dacă lipsește `ctx_k`, lipsesc sigur și cele mai lungi). α > 0.

**Amestecul la ieșire:** `p = (1 − λ)·p_model + λ·p_tabel`; cu λ = 0 funcția întoarce **exact** `p_model` (testul `lambda_zero_da_exact_modelul`).

## Mărimea
Octeți ≈ 128 + 4V + Σ_k (16·nctx_k + 6·npair_k) (plus completări). La 1 M simboluri de Wikipedia RO: 41,8 MB (V = 4.096), 49,5 MB (V = 16.384) — vezi `REZULTAT-PASUL-1.md`.

---

# Versiunea 2: tabelul tăiat (`MEMNUMv2`, SIM-T)

Scris de `e25-memoria`, 24 dec 2026. Îl scriu la fel `numarari/src/v2.rs` (`construieste2`, `uneste`) și oracolul `oracol/numarari_ref2.py` (`serializeaza2`); proba: `rezultate/simT/identic2.json` (și `identic3.json` pentru bitul 4). Little-endian, fiecare tablou completat cu zerouri până la multiplu de 8 octeți. **Fără tăieri, v2 dă aceleași probabilități la bit ca v1**, doar în mai puțini octeți.

## Ce e altfel față de v1
- Contextele stau ca **arbore**. Un context de lungime k, (c₁ … c_k) cu c₁ cel mai vechi, ține doar **c₁** (u16). Părintele lui e (c₂ … c_k), contextul de lungime k − 1 al acelorași poziții. Copiii aceluiași părinte stau la rând, crescător după c₁; tabloul `fii` al părintelui spune unde.
- Ordinea contextelor de lungime k = după **cheia întoarsă** `c₁ + c₂·2^16 + … + c_k·2^(16(k−1))` (cel mai **nou** simbol în biții de sus). Așa, părintele = cheia >> 16 și copiii unui părinte ies la rând.
- Tăierile, scrise în antet: (a) contextele de lungime ≥ L cu totalul inițial 1 scoase (`singur_de_la` = L; dacă un context lipsește, lipsesc și toți copiii lui); (c) doar primele k urmări ale fiecărui context (după număr descrescător, la egalitate simbolul mai mic; apoi puse înapoi crescător după simbol); (b) numărătorile pe 8 biți, pe trepte.
- `tot` = **suma numărătorilor păstrate** (după tăieri și trepte), deci distribuția rămâne întreagă (însumează 1).
- **Steagul „masa” (bitul 4, adăugat pe 24 dec la 12:40, „c reparat”):** cu el, `tot` = totalul **tuturor** urmărilor contextului de dinaintea tăierii „primele” (pe trepte, dacă bitul 3 e pus: suma `TREPTE[cod(n)]` peste toate urmările), iar la căutare masa tăiată r = `tot` − suma celor păstrate trece la coborâre: p = (c + (α + r) · p_scurt) / (`tot` + α). Distribuția rămâne întreagă. Fără „primele”, r = 0 și probabilitățile sunt aceleași la bit ca fără steag. Fișierele fără bitul 4 se citesc exact ca înainte.

## Treptele (b)
Codul c (u8) are valoarea `TREPTE[c]`: c = 0 … 15 → 1 … 16 exact; apoi `TREPTE[c] = TREPTE[c−1] + max(1, TREPTE[c−1] >> 4)` (numai numere întregi; cea mai mare valoare ≈ 3,1·10⁷). Un număr n se scrie cu treapta cea mai apropiată (la egalitate, cea de jos): eroarea e cel mult ~3 %.

## Antetul (104 octeți) și suma
| Poziția | Mărime | Ce |
|---|---|---|
| 0 | 8 | `MEMNUMv2` |
| 8 | u32 | versiunea = 2 |
| 12 | u32 | V |
| 16 | u32 | K (1 … 4) |
| 20 | u32 | steaguri: biții 0–2 = `singur_de_la` (0 = fără), bitul 3 = trepte, bitul 4 = masa (vezi mai sus); ceilalți 0 |
| 24 | u32 | `primele` (0 = toate) |
| 28 | u32 | rezervat, 0 |
| 32 | u64 | N = câte simboluri au fost numărate |
| 40 | 4 × u64 | `nctx[k]` (contexte păstrate) |
| 72 | 4 × u64 | `npair[k]` (perechi păstrate) |
| 104 | 32 | SHA-256 al conținutului (octeții de la 136 până la sfârșit) |
| 136 | … | conținutul |

## Conținutul
1. `uni`: u32 × V (netăiat).
2. Pentru fiecare k = 1 … K:
   - `sim`: u16 × nctx — c₁ al fiecărui context, în ordinea cheii întoarse;
   - `start`: u32 × (nctx + 1) — perechile contextului j sunt `start[j] … start[j+1]−1`;
   - `tot`: u32 × nctx — suma numărătorilor păstrate ale contextului (cu bitul 4: totalul de dinaintea tăierii „primele”);
   - `fii`: u32 × (nctx + 1), **doar pentru k < K** — copiii contextului j sunt contextele `fii[j] … fii[j+1]−1` de la nivelul k + 1;
   - `urm`: u16 × npair — urmările, crescător în fiecare context;
   - `cnt`: u32 × npair, sau **u8 × npair** (codul treptei) când bitul 3 e pus.

## Căutarea
La nivelul 1 se caută c_k (cel mai nou simbol) în tot `sim`; la nivelul k + 1 se caută simbolul următor înapoi doar printre `fii[j] … fii[j+1]−1` ai contextului găsit. Când un context lipsește, ne oprim (coborârea din v1). Formula e cea din v1, cu `cnt` = valoarea păstrată (sau `TREPTE[cod]`) și `tot` din tablou.

## Verificarea la deschidere
`Tabel2::deschide`: semnătura, versiunea, steagurile, lungimea exactă; `sim` < V și strict crescător între copiii aceluiași părinte; `fii` și `start` crescătoare, de la 0 la total; fiecare context are cel puțin o pereche (și cel mult `primele`); `urm` < V, strict crescător; `cnt` ≥ 1; `tot` = suma (cu bitul 4 și exact `primele` perechi: suma ≤ `tot`); `uni` însumat = N. `deschide_verificat` mai verifică SHA-256.

## Mărimea
Octeți ≈ 136 + 4V + Σ_k (2 + 4 + 4 [+ 4 dacă k < K])·nctx_k + (2 + 4, sau 2 + 1 cu trepte)·npair_k.

---

# Feliile (`MEMFELv1`): construirea pe bucăți, cu memorie mărginită

Pentru textul mare (1,35 miliarde de simboluri) tabelul nu se poate număra dintr-o bucată (`construieste2` ține un tablou de 16 octeți pe poziție și pe nivel). Atunci: (1) se împarte șirul în bucăți de ținte [a, b) la rând (a₀ = 0, bᵢ = aᵢ₊₁, b_ultim = N); (2) fiecare bucată se numără singură într-o **felie** (fișier pe disc); (3) `uneste` citește feliile pe rând, câte `BUC` = 4.096 de înregistrări deodată din fiecare, adună numărătorile egale, taie și scrie fișierul v2. **Iese același fișier la octet** ca `construieste2` pe tot șirul (testul `felii_unite_dau_acelasi_fisier`, plus `identic2.json`).

## O felie
Antetul (72 de octeți), apoi SHA-256 al conținutului (32), apoi conținutul (de la 104):
| Poziția | Mărime | Ce |
|---|---|---|
| 0 | 8 | `MEMFELv1` |
| 8 | u32 | versiunea = 1 |
| 12 | u32 | V |
| 16 | u32 | K |
| 20 | u32 | rezervat, 0 |
| 24 | u64 | a = prima țintă a feliei |
| 32 | u64 | b = după ultima țintă |
| 40 | 4 × u64 | `nrec[k]` = câte înregistrări are nivelul k |
| 72 | 32 | SHA-256 al conținutului |

Conținutul: `uni` (u32 × V, numărat pe s[a … b−1], completat la 8), apoi nivelurile k = 1 … K la rând, fiecare cu `nrec[k]` **înregistrări de 16 octeți**: cheia întoarsă (u64), următorul (u16), 2 octeți zero, numărul (u32). Înregistrările unui nivel sunt strict crescătoare după (cheie, următorul). Ținta i (a ≤ i < b, i ≥ k) se numără cu contextul s[i−k … i−1], care poate începe înainte de a (felia citește cel mult K simboluri din bucata dinainte).

## Unirea
- Verifică: semnăturile, V și K la fel, bucățile la rând de la 0, lungimea fiecărei felii, ordinea strictă a înregistrărilor, octeții zero, suma `uni` = N. Nu verifică SHA-256 al feliilor (ar cere citirea lor de două ori); cine le mută între mașini o verifică separat.
- Memoria: fișierul v2 rezultat + cheile păstrate ale nivelului de dinainte (8 octeți pe context, cât lucrează la nivelul următor) + câte 64 KB pe felie. Nu ține feliile în memorie (`Sursa` citește din fișier).
- Tăierile (a) se fac **după** unire (un context văzut o dată într-o felie poate fi văzut de mai multe ori în total).
