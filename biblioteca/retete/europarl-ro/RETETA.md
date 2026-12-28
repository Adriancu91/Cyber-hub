# Rețeta `europarl-ro` v1 — dezbaterile Parlamentului European în română (2007–2011) — **DE RULAT ACUM (Î68 = (a); Adrian 28 dec 17:45; C-216)**
Scrisă de sesiunea `biblioteca`, 28 dec 2026 (tura a treizeci și șaptea), după nota centrului din 28 dec 14:58 (text în
română). Fișa: `rafturi/europarl-ro.md`; întrebarea: `INTREBARI.md` Î68; manifestul: `manifeste/europarl-ro.json`.
Raft separat **„dezbateri UE (traducere oficială)”**, cu eticheta anilor 2007–2011, în niciun set fără hotărârea lui Adrian.

## 1. Sursa
Un singur fișier, o singură cerere: `https://www.statmt.org/europarl/v7/ro-en.tgz` — **38.180.223 o.**, SHA-256
`c7006977734fd6411ddc9275941eab38faa35d62657ad05448334cb5ddaace5f` (MĂSURAT 28 dec; serverul: din 16 mai 2012).
Înăuntru se folosește doar `europarl-v7.ro-en.ro` (66.351.705 o., `a1e93417…850d`). Altă sumă → oprire, scris centrului.
Licența și ce se scrie lângă date: fișa §2 (Î68 (1) = (a), nota centrului 28 dec 17:11); mențiunea din manifest se pune în `$D/SURSA.txt` lângă date.

## 2. Pașii (pe TUF; `H` = hub-ul la commitul acestei rețete; `D` = un dosar nou, gol, al bibliotecii)
```sh
cd $D && curl -fsS -o ro-en.tgz https://www.statmt.org/europarl/v7/ro-en.tgz && sha256sum ro-en.tgz   # = §1
tar xzf ro-en.tgz europarl-v7.ro-en.ro && sha256sum europarl-v7.ro-en.ro                             # = §1
cd $H/biblioteca/unelte/europarl_ro && cargo build --release --offline && cargo test --release --offline   # 9 teste verzi
./target/release/europarl_ro $D/europarl-v7.ro-en.ro $D/ep                                          # ~2 s
python3 -I $H/biblioteca/retete/europarl-ro/martor/europarl_martor.py $D/europarl-v7.ro-en.ro $D/ep-martor   # ~20 s
for f in texte.jsonl numaratori.json; do cmp $D/ep/$f $D/ep-martor/$f; done                      # la fel
sha256sum $D/ep/*                                                                                     # = §3
```
Memorie: sub 1 GB (amândouă țin fișierul în memorie: ~0,4 GB).
În hub vin doar `ep/numaratori.json` și sumele. `texte.jsonl` rămâne pe TUF.

## 3. Ce trebuie să iasă (MĂSURAT aici, 28 dec 2026, 16:56: unealta Rust = martorul, la octet)
| fișier | octeți | SHA-256 |
|---|---|---|
| `ep/texte.jsonl` | 66.522.876 | `b5546d9744988122c07ab2e8ec4155597f159e6d3ed31f58d34a05b81949a782` |
| `ep/numaratori.json` | 424 | `d963fba4b1274e79ad1bac0d9fdc01191ded382eaa912b1db0ee2f768768bf05` |

**Raftul: 1.238 de texte, 9.569.243 de cuvinte** (bucăți despărțite de spațiu, tab, `\r`, `\n`; `wc` dă 9.628.010 la
intrare, programul 9.628.356 — `wc` numără altfel câteva semne). Unealta și martorul: `europarl_ro 0.2.0`.

## 4. Regulile (scrise în `unelte/europarl_ro/src/lib.rs`, aceleași în martor; niciun cuvânt nu se rescrie)
- **EP0** rândurile goale ies (78 + 2 rămase goale după EP2–EP3).
- **EP1** sedila → virgula (ş ţ Ş Ţ → ș ț Ș Ț), ca DA12 la `legi-ue`: aceeași literă, altă codare veche.
- **EP2** eticheta limbii originale de la începutul rândului („(DE) ”, cele 24 de limbi ale UE) iese — e marcaj, nu text.
- **EP3** restul rolului vorbitorului rămas după ce sursa a scos numele („în scris. - ”, „membră a Comisiei - ”, „raportor.
  - ”, „în numele Grupului … - ”, „președinte în exercițiu al Consiliului. - ”) iese, doar la începutul rândului: prima
  liniuță din primele 92 de semne, despărțită (spațiu, tab, „.” sau „,” înaintea ei); înainte de ea 1–90 de semne, fără
  `.!?()-–`, cu un cuvânt de rol (grup, comisi, consiliu, scris, raport, autor, supleant, deputat, parlament, președin,
  membr, comisar, vicepre) și cu literă mică la început (sau „Membr…”, „Președin…”, „Vicepreședin…”, „Comisar…”,
  „Raportor…”); după ea o majusculă sau „(”. Fără liniuță: doar „în scris.” + spațiu + majusculă. EP3 și EP2 se încearcă
  de două ori (pot sta în orice ordine).
- **EP7** resturi de listă: un rând care e doar un număr cu punct („3.”) iese; un „(” de la capătul rândului (titlu tăiat
  de sursă unde a scos trimiterea) iese.
- **EP4** granițele: un text nou începe la „Următorul punct … ordinea de zi” (în primele 80 de semne) sau la un rând de
  titlu care se termină cu „(dezbatere)” / „(prezentare succintă)”; un text se încheie după „Dezbaterea a fost închisă.”.
- **EP5** textele sub 100 de cuvinte ies (titluri și liste de procedură): 430 de bucăți, 5.590 de cuvinte.
- **EP6** un text identic cu unul de dinainte iese (0 azi).
- **Alegerea:** nimic ales „după gust”; Î68 (2) = raft separat, Î68 (3) = numele rămân → nu se scoate nimic în plus
  (cât ar fi ieșit după tiparul NB: fișa §7, `martor/nume_masura.py`).

## 5. Ce se întoarce în hub după rulare (Laboratorul)
Sumele de la §2 (cele patru `sha256sum`, cele două `cmp` „la fel”, cele 9 teste) și `ep/numaratori.json`; dacă se
potrivesc cu §1 și §3, raftul „dezbateri UE” e „gata” (fișa §7) și trece în `GATA-PENTRU-KRONOS.md`.
