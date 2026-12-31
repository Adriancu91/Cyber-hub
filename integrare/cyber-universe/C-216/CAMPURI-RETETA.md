# `reteta.json` al pachetului nopții: TOATE câmpurile pe care le citește OS-ul (C-216, nota centrului 31 dec 09:54 (2))

Scris de sesiunea OS, 31 dec 2026 ~11:00, citit în codul de pe `main` (`0b8b984c` + P6-719): `pachet_kronos/src/noapte.rs`
(`verifica_reteta`), `reteta.rs` (`argv_din`, `setari_model`), `kernel/src/shell/antrenare_pachet.rs` (`copiaza-pachet`),
`antrenare_pachet_refa.rs`, `antrenare_mini.rs` (`--start-pachet`), `gpu-compute` `run_recipe.rs` (`KronosArgs::from_command`).
**Răspuns la `integrare/kronos/C-216/reteta_os_S264_kronos.md` §2: lista lui Kronos e întreagă** (punctele 1–6); mai jos, câmp cu
câmp, plus regulile de valori care n-au intrat acolo (§3) și răspunsul despre ceas (§5).

## 1. Câmpurile fără de care verificarea REFUZĂ (de la P6-719, `verifica-pachet` le numește pe toate deodată)
| câmp | cine îl citește | ce trebuie să fie |
|---|---|---|
| `argumente` (obiect) | verifica-pachet, pachet-refa | cele 27 de chei ale `laborator_date.parser()`; obligatorii pentru verificare: `reteta`, `minute`, `k`, `minute_bucati`, `samanta`, `straturi`, `capete`, `n_emb`, `context`, `lot`, `adunare`, `rata`, `incalzire_minute`, `racire_minute` |
| `comanda_windows` (text) | **toate** (verifica-pachet, copiaza-pachet, `--start-pachet`, `--rata-kronos` al rulării) | exact `python -X utf8 unelte/laborator_date.py ` + `argv_din(argumente)` (§3) |
| `setari_model` (obiect) | verifica-pachet | `n_straturi`, `n_capete`, `n_emb`, `context`, `lot`, `rata_invatare`, `dropout` 0.0, `tokenizer` "bpe", `samanta`, `adunare_loturi`, `abatere_incorporari` 0.02, `incalzire_secunde` = incalzire_minute × 60, `racire_secunde` = racire_minute × 60, `k_bucata` = K, `minute_bucati` (= `setari_model(argumente)`; `cale_tokenizer` și `dispozitiv` nu se compară) |
| `faze` (obiect) | verifica-pachet | `buget_secunde` = minute × 60, `k_bucata` = K, `bucati_secunde` = minute_bucati × 60; dacă sunt scrise: `lungime_fereastra_bucati` = context + K, `lungime_fereastra_simboluri` = context + 1 |
| `ferestre` (obiect) | verifica-pachet, pachet-refa | `fisier` "ferestre.bin", `pasi` = pașii din antetul KFE1, `ferestre` = numărul de începuturi; dacă e scris, `pe_grupe` = numărate în `ferestre.bin` (grupa 255 nu intră) |

Nu refuză dacă lipsesc, dar se verifică dacă sunt: `sha256` (fiecare nume = un fișier din dosar, cu aceeași sumă), `sir`
(`simboluri_total`, `sha256_tot` = ale lui `index.json`), `date.harta.sha256` și `amestec.text` (doar `pachet-refa`).
Nu le citește OS-ul deloc (se pot pune, ca la `pachet_os.py`): `ce_este`, `din_rulare`, `samanta` de sus, `optimizator`, `precizie`,
`la_sfarsit`, `amestec.ponderi`, `referinta`, `start`, `date.bucati`.

## 2. Ce trebuie să iasă pentru pachetul `linia_noua_16x768` (argumentele din S264 §3)
`reteta` 1 · `straturi` 16 · `capete` 12 · `n_emb` 768 · `context` 512 · `lot` 6 · `adunare` 4 · `k` 4 · `minute` 625 ·
`minute_bucati` 250 · `incalzire_minute` 31.25 · `racire_minute` 156.25 · `rata` 0.0006 · `samanta` 20261231 →
`faze.buget_secunde` 37500, `faze.bucati_secunde` 15000, `setari_model.incalzire_secunde` 1875, `racire_secunde` 9375,
`lungime_fereastra_bucati` 516, `_simboluri` 513; `ferestre.pasi` 196607, `ferestre.ferestre` 4718568 (= 196607 × 4 × 6);
antetul KFE1 al lui `ferestre.bin` = adunare 4, lot 6, context 512, K 4. `--forma 16x768` cere 16 × 768; startul: 16 straturi,
12 capete, 768, context 512 (`copiaza-pachet` le compară cu comanda). Rândul plăcii mai cere: 12 capete, E 768, context 512 și
16 straturi (12 / 16; 20 / 24 doar pe un rând-proba).

## 3. Regulile de valori (refuz dacă nu se țin)
1. **`comanda_windows`:** un singur șir, fără `\` (OS-ul refuză orice caracter scăpat) și **fără spații într-o valoare**
   (cuvintele se despart la spații: o valoare cu spațiu = un cuvânt necunoscut = refuz). `argv_din`: întâi `--reteta <v>`, apoi cheile
   din `argumente` **în ordinea lor**, doar cele diferite de implicite (`--iesire` mereu), `_` → `-`, `true` → doar steagul, `null` /
   `false` → nimic, numerele ca în Python (`625`, `31.25`, `0.0006`).
2. **Cuvintele primite de OS** (`KronosArgs` = `comanda_os`): `--reteta` (0 / 1, obligatoriu), `--minute`, `--k`, `--minute-bucati`,
   `--straturi`, `--capete`, `--n-emb`, `--context`, `--lot`, `--adunare`, `--rata`, `--incalzire-minute`, `--racire-minute`,
   `--secunde-intre-randuri`; cu valoare, neluate în seamă: `--iesire`, `--harta`, `--amestec`, `--samanta`, `--dispozitiv`,
   `--memorie-max-gb`; steaguri neluate în seamă: `--martori`, `--fara-r1`, `--fara-examene`. **Refuzate:** `--amestec-2`,
   `--minut-schimb` și orice alt cuvânt — deci `qk_norm` = false, `ferestre_trepte` = null, `amestec_2` = null, `minut_schimb` = null.
3. Noaptea (`--faza-bucati`): `reteta` 1, K de la 2 la 4 care împarte contextul (K ≠ 4: atenționare); mărimile > 0, `n_emb` se
   împarte la `capete`, `minute` > 0.
4. `comanda_windows` citită de OS = `argumente` (aceleași 10 numere); `--minute` și forma din afară (`--forma`) trebuie să se potrivească.

## 4. Verificarea fișierelor lui Kronos (nota 09:54 (2), a doua parte)
La 11:00 `integrare/kronos/C-216/pachet_linia_noua/` **nu există încă**. Sesiunea OS următoare care le găsește le trece prin
`noapte::verifica` pe procesor (cu un start de probă de aceeași formă) și scrie aici BUN / toate refuzurile. Pentru Kronos, înainte:
`antrenare verifica-pachet` de pe un candidat cu P6-719 numește acum toate câmpurile din §1 care lipsesc, într-o singură trecere.

**Rezultatul (sesiunea OS 31 dec 12:35, pe `main` `c7e78b4`): BUN, 0 refuzuri.** `reteta.json` (`2e86d0a4…`) și `index.json` (`e54b86c8…`) ale lui Kronos
(11:15) trecute pe procesor prin `noapte::verifica` (biblioteca `pachet_kronos` a OS-ului, cu forma 16 × 768, vocabularul 16.384, `pasi` 196.607) și prin
`KronosArgs::from_command` + `RunConfig::from_kronos` (Cyber-GPU `29fecfc`, revizia din nucleu). Am refăcut proba revizorului `echipa-25/e25-revizie-motor/sim-p78/`
(doar căile schimbate): ieșirea e **la octet** cu `rezultat_p78.txt` — 43 / 43 de sume, 38 de bucăți, `ferestre` 196.607 × 4 × 6, toate cele 40 de câmpuri
din §1, comanda = `argumente` (cheia o dată, fără `\`), buget 37.500 s, bucăți 15.000 s, `check_windows` Ok. Singurul `ATENTIE` (textul vechi „doar 12 × 768”)
nu schimbă verdictul. Ce nu arată: startul (`ferestre.bin` e făcut din rețetă, nu cel adevărat) și dacă pe stick ajung exact aceste fișiere → repetarea probei.

## 5. Întrebarea din S264 §3 (ceasul nopții)
**Da, așa e.** Ceasul rețetei (`--rata-kronos`, fără `--rata-pe-pas`) = secundele adevărate de la primul pas al acestei porniri
**plus secundele punctului din care s-a reluat** (`gpu_i14.rs`: `clock_base_s = resume.secs`), **fără** timpul scrierii punctelor de
control (P6-435 h: o rulare cu puncte are aceleași rate și același buget de antrenare ca una fără). Deci ceasul curge peste nopți,
din punct în punct; cele ~10,4 h de placă sunt timp de antrenare, iar scrierea punctelor se adaugă pe deasupra.
