# Stare: e25-pachete (pachetul de antrenare Kronos, lanțul din fața lui și cititoarele bibliotecii, fără Python și fără Windows)
**Actualizat:** 2026-12-27 02:09 (ora României) · a treizeci și opta sesiune. Totul e SIMULARE pe procesor.

## Ce e predat și unde (`echipa-25/e25-pachete/`, crate-ul `pachet_kronos/`)
- Rundele 1–18 și notele până la 12:50 (README.md): pachetul, lanțul W2, `wiki_nou`, `discutii`, Parquet/zstd, cititoarele
  bibliotecii, `anonimizeaza`, `--plin` v4–v16 (v16: episoadele, `30f6ba9f…`), `fraze_noi` v2, formulele, testul `w2_plin`.
- **`plin v17` — rândurile cu `||` rămase** (`SEMNE.md` §18, §17.4): acoladele fără pereche din sursă ca litere (tabelul din jur se
  vede; `| {{nts|11.675` → „11.675”, ca pe pagină), 9 piese noi (`Tabel cast`, `Awards table`, `Fb cl header` …), tabelele neînchise
  închise după ultimul rând (nu înghit textul), paza: 2 articole lăsate la octet ca v16. MĂSURAT: 499 articole, `||` **4.982 → 1.194**,
  dublări −3, `[…]` −5; `desface --plin` → `46b8e285…`; 15 fire de discuție schimbate (`b69e4eb8…`). Prima rulare pierdea text în
  ~20 de articole: găsit numărând cuvintele lipsă, reparat înainte de rularea finală.
- Desfacerea veche refăcută la octet (`2815edc2…`). `cargo test --release --offline`: **305 verzi**, 0 picate, 4 la cerere.

PREDARE → laborator-tuf: `RULARE-TUF.md` §X (v15), §Y (v16), §Z (v17, `46b8e285…`, peste v16) + măsura pe cele 573 de texte; verificare `cargo test --release --offline --test plin --test discutii` (93 + 7).
PREDARE → kronos (prin centru): `PENTRU-KRONOS-PLIN.md` §0 — rândurile v14–v17 (de măsurat; după socoteală tot 15 / 573 = 2,6 % doar cu toate cele 20 de `SURSA` primite).
PREDARE → kronos (prin centru), S247 (rămâne): în copia v4 se înlocuiește doar `pachet_kronos/tests/w2_plin.rs` cu cel de la `67528ad3e`; rândul 545 din `SHA256SUMS` = `3609c3f9…` (`TEST-WINDOWS.md`).
PREDARE → biblioteca (prin centru): `discutii --desfacere plin` pe v17: `fire.jsonl` `b69e4eb8…` (15 fire schimbate față de v16 `9d176b1b…`: tabelele de așezare din jurul mesajelor), `RULARE-TUF.md` §Z2.

## Ce urmează
- Măsura Laboratorului pe v12–v17; apoi din cele 1.194 de rânduri cu `||` rămase (`SEMNE.md` §18.4): casetele de succesiune neînchise,
  rândul după `|}` singur (82 de articole); din „altele”: Roderick Strong, Râul Kir, Sclavia copiilor.

## Blocaje
- Aștept centrul: 4 articole (124 de rânduri) cu `MainList` = propriul titlu: pagina ascunde rezumatele, desfacerea le scrie (nu știe titlul). Le las așa sau trec titlul în desfacere (schimbă `desface_plin`)?
- Aștept centrul: cele 300 de pagini „Lista planetelor minore: …” (doar subpagini transcluse, fără text propriu; subpaginile sunt articole separate) — le scoatem din pachete / le marcăm `SCHELET`? Azi rămân ca la v14 (marcaj).
- Aștept centrul: primește Laboratorul `SURSA` pentru cele 6 texte din `SEMNE.md` §12.2 și cele 9 din §13.2? De asta depinde dacă v11–v15 trec sub 5 %.
- Aștept centrul: Sclavia copiilor — n-am găsit în sursă niciun tabel; îmi trebuie rândul cititorului (fără text, doar unde e).
- Aștept centrul: Refugiat urban — celulele goale de la coada rândului: le păstrez („ |  | ” la coadă) sau rămâne așa?
- Aștept centrul: 80 de adrese spre utilizatori scrise ca text simplu în discuții (68 de fire); paza `[NUME]` doar în desfacerea plină sau în amândouă?
- Rămân: Î3, Î4, Î8, Î16 (Kronos), confirmările Î6 / Î9, Î18, Î20, alegerea la Î14; Î11 la Adrian. R2 (istoricul): oprit, nota 11:55.
