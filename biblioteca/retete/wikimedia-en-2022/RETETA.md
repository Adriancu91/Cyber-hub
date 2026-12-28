# Rețeta `wikimedia-en-2022` v0 — Simple English Wikipedia din 1 mai 2022 — **AMÂNATĂ** (Adrian 28 dec 18:09: întâi româna)
Scrisă de sesiunea `biblioteca`, 28 dec 2026 (tura a treizeci și opta), după C-216 (T) 3. Unealta și martorul sunt gata
și la octet; **nu se rulează** până nu vine rândul englezei (nota centrului din 18:09). Wikibooks / Wikiversity /
Wikivoyage EN: aceeași unealtă, dar fiecare cu proba ei de 30 (de făcut când vine rândul).

## 1. Sursa (copia dinainte de 2023; tăietura bibliotecii: 31 dec 2022, Î10 / Î17)
- `https://archive.org/download/simplewiki-20220501/simplewiki-20220501-pages-articles-multistream.xml.bz2` —
  **248.344.525 o.**, SHA-1 `b765cb32832c6ce20de887e478c74e48b56a49be` = cea scrisă de serverul Wikimedia în
  `dumpstatus.json` din același item (MĂSURAT 28 dec: aceeași și la Internet Archive). Indexul: 3.591.405 o.,
  SHA-1 `666c3643638155f5acd2b89d426a1422a12894ca` (MĂSURAT pe copia mea).
- `e25-surse-en` (`echipa-25/e25-surse-en/FISE.md`, Fișa 2) a ales copia din **20 dec 2021** (tăietura „dinainte de 2022”
  din sarcina ei). **De hotărât de centru** care tăietură ține (vezi `INTREBARI.md` Î70); regulile de aici merg pe amândouă.
- **Licența (citită azi):** `dumps.wikimedia.org/legal.html` — textul „GFDL și CC BY-SA 4.0”; aceeași pagină în copia ei
  de la Internet Archive (`archive.org/download/wikimediadownloads/legal.html`, din anii copiei) — „GFDL și CC BY-SA 3.0”;
  fișa itemului: „Attribution-Share Alike 3.0”. → **CC BY-SA 3.0 + GFDL**, cu „contribuitorii Simple English Wikipedia”
  și aceeași licență mai departe. Pagina avertizează că unele texte sunt puse prin „fair use” (de prins la probă).
  `archive.org/robots.txt` oprește doar `/control/` și `/report/`. Condițiile Internet Archive: **DE RECITIT** (se
  încarcă doar cu JavaScript; nici `e25-surse-en` n-a putut).

## 2. Pașii (pe TUF, în curgere, fără XML desfăcut pe disc)
```sh
cd $D && curl -fsSL -o sw.xml.bz2 <adresa de la §1> && sha1sum sw.xml.bz2      # = §1
P=$H/echipa-25/e25-pachete/pachet_kronos   # commitul a69bf23cb
desface --plin     sw.xml.bz2 > sw.plin.jsonl
desface --wikitext sw.xml.bz2 > sw.wt.jsonl
cd $H/biblioteca/unelte/curata_wiki_en && cargo test --release --offline        # 4 teste verzi
./target/release/curata_wiki_en $D/sw.plin.jsonl $D/sw.wt.jsonl $H/biblioteca/retete/wikimedia-en-2022/we8_sabloane.txt $D/sw
python3 -I $H/biblioteca/retete/wikimedia-en-2022/martor/wiki_en_martor.py $D/sw.plin.jsonl $D/sw.wt.jsonl \
  $H/biblioteca/retete/wikimedia-en-2022/we8_sabloane.txt $D/sw-martor
cmp $D/sw/texte.jsonl $D/sw-martor/texte.jsonl && cmp $D/sw/numaratori.json $D/sw-martor/numaratori.json
```
`we8_sabloane.txt`: 500 de rânduri, SHA-256 `2ecf3c41876288e3a2b68cb7d4e409eff612a1bb96d683cf5456b006746224b7`.

## 3. Proba (în afara hub-ului): 59 de fluxuri bz2 luate la întâmplare din 3.919 (sămânța 20261228, după index)
3.443 de articole, 597.947 de cuvinte la intrare → **1.243 de texte, 333.498 de cuvinte** (MĂSURAT; unealta Rust = martorul,
la octet: `texte.jsonl` `5330370f…b09b7`, `numaratori.json` `3931459c…b9f6`). **Toată arhiva: ~22 mil. de cuvinte
(SOCOTIT: × 3.919 / 59), ~82.600 de texte.** Proba 1 (30 de texte, sămânța 2026122804, regulile WE1–WE7): 27 / 30 (resturi:
un nume de limbă scris în română de `desface`, un tabel rupt, o frază de întreținere) → WE8–WE10. Proba 2 (30, sămânța
2026122805): **28 / 30** (resturi: coordonate scrise cu virgulă românească, un titlu „Gallery of images” la coadă) → WE8 cu
`{{coord`, „gallery of images” la WE3; amândouă locurile ies acum. Bănuială de text generat sau tradus automat: 0. Subiecte
delicate: ca la orice enciclopedie (politică, religie, medicină pe scurt, oameni în viață) — ca la Wikipedia RO.

## 4. Regulile (în `unelte/curata_wiki_en/src/lib.rs`, aceleași în martor)
- **WE1** dezambiguările afară (titlul „(disambiguation)” sau șabloanele lor în wikitext).
- **WE8** pagina afară dacă wikitext-ul are un șablon pe care `desface --plin` (făcut pentru Wikipedia RO) îl scrie în
  română: limbi (`{{lang…`, `{{fr|…`), țări (`{{FRA}}`, steaguri), numere (`formatnum`, `convert`), date, coordonate —
  lista în `we8_sabloane.txt`, luată din `plin.rs` / `plin_tari_cod.rs`. **Aruncă ~25 % din cuvinte** (856 din 3.443 de
  pagini în probă). Mai bine: un `desface --plin --limba en` (`PREDARE → e25-pachete`, prin centru), care le-ar păstra.
- **WE2** rândurile care sunt numele unei categorii a paginii ies. **WE3** de la primul titlu de coadă („References”,
  „Other websites”, „Related pages”, „See also”, „Gallery”… — lista în cod) până la sfârșit iese.
- **WE9** rândurile de tabel rupt (încep cu `|`, `!`, `{|` sau au `||`) ies. **WE10** frazele „you can help Wikipedia” ies.
- **WE5** rândurile goale la rând → unul. **WE4** 5 sau mai multe goluri `[…]` → afară. **WE6** sub 300 de litere → afară.
  **WE7** dublurile întregi afară.
