# Rețeta `europarl-ro` v0 — dezbaterile Parlamentului European în română (2007–2011) — **CIORNĂ: NU SE RULEAZĂ ÎNAINTE DE Î68**
Scrisă de sesiunea `biblioteca`, 28 dec 2026 (tura a treizeci și șaptea), după nota centrului din 28 dec 14:58 (text în
română). Fișa: `rafturi/europarl-ro.md`; întrebarea: `INTREBARI.md` Î68; manifestul: `manifeste/europarl-ro.json`.
Raft separat **„dezbateri UE (traducere oficială)”**, cu eticheta anilor 2007–2011, în niciun set fără hotărârea lui Adrian.

## 1. Sursa
Un singur fișier, o singură cerere: `https://www.statmt.org/europarl/v7/ro-en.tgz` — **38.180.223 o.**, SHA-256
`c7006977734fd6411ddc9275941eab38faa35d62657ad05448334cb5ddaace5f` (MĂSURAT 28 dec; serverul: din 16 mai 2012).
Înăuntru se folosește doar `europarl-v7.ro-en.ro` (66.351.705 o., `a1e93417…850d`). Altă sumă → oprire, scris centrului.
Licența și ce se scrie lângă date: fișa §2 (de completat după Î68 (1)).

## 2. Pașii (pe TUF; `H` = hub-ul la commitul acestei rețete; `D` = un dosar nou, gol, al bibliotecii)
```sh
cd $D && curl -fsS -o ro-en.tgz https://www.statmt.org/europarl/v7/ro-en.tgz && sha256sum ro-en.tgz   # = §1
tar xzf ro-en.tgz europarl-v7.ro-en.ro && sha256sum europarl-v7.ro-en.ro                             # = §1
python3 -I $H/biblioteca/retete/europarl-ro/martor/europarl_martor.py $D/europarl-v7.ro-en.ro $D/ep   # ~30 s, <1 GB memorie
sha256sum $D/ep/*                                                                                     # = §3
```
(După Î68: unealta Rust `biblioteca/unelte/europarl_ro` + `cmp` cu martorul, ca la celelalte rețete.)
În hub vin doar `ep/numaratori.json` și sumele. `texte.jsonl` rămâne pe TUF.

## 3. Ce trebuie să iasă (MĂSURAT aici, 28 dec 2026, martorul de la commitul rețetei)
| fișier | octeți | SHA-256 |
|---|---|---|
| `ep/texte.jsonl` | 66.535.913 | `98915cf41e553fef00c510ce973222958542dcd159b2e97b018cfc61e215dd71` |
| `ep/numaratori.json` | 362 | `08aabe1deb26b27334fd5cfc444d64426da6353970402a0e6d6d0f254d109cd7` |

**Raftul: 1.238 de texte, 9.573.237 de cuvinte** (numărate cu `split()` din Python; `wc` dă 9.628.010 la intrare).

## 4. Regulile (scrise în `martor/europarl_martor.py`; niciun cuvânt nu se rescrie)
- **EP0** rândurile goale ies (78 + 2 rămase goale după EP2–EP3).
- **EP1** sedila → virgula (ş ţ Ş Ţ → ș ț Ș Ț), ca DA12 la `legi-ue`: aceeași literă, altă codare veche.
- **EP2** eticheta limbii originale de la începutul rândului („(DE) ”, cele 24 de limbi ale UE) iese — e marcaj, nu text.
- **EP3** restul rolului vorbitorului rămas după ce sursa a scos numele („în scris. - ”, „membră a Comisiei - ”,
  „raportor. - ”, „în numele Grupului … - ”, „președinte în exercițiu al Consiliului. ”) iese, doar la începutul rândului;
  **EP3b** la fel pentru alt început cu literă mică, de cel mult 70 de semne, care are un cuvânt de rol (grup, comisie,
  consiliu, raportor, autor, supleant, deputat, parlament, președinte, membru, comisar) și se termină cu „ - ” urmat de
  literă mare sau „(”. EP2 și EP3 se încearcă de două ori (pot sta în orice ordine).
- **EP4** granițele: un text nou începe la „Următorul punct pe ordinea de zi…” sau la un rând de titlu care se termină cu
  „(dezbatere)” / „(prezentare succintă)”; un text se încheie după „Dezbaterea a fost închisă.”.
- **EP5** textele sub 100 de cuvinte ies (titluri și liste de procedură): 430 de bucăți, 5.627 de cuvinte.
- **EP6** un text identic cu unul de dinainte iese (0 azi).
- **Alegerea:** nimic ales „după gust”; ce s-ar scoate pentru politică sau nume hotărăște Î68 (2)–(3).
