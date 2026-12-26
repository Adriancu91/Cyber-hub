# Rețeta `legi-ue` — actele UE în română din DGT-Acquis (B4; Î9, Î55) — **CIORNĂ, NU SE RULEAZĂ până la răspunsul la Î55**
Scrisă de sesiunea `biblioteca`, 26 dec 2026, seara. Fișa: `rafturi/legi.md` §10; catalog 9.3. Nicio descărcare făcută
(doar o cerere `HEAD` pentru mărime). Raft separat „drept UE (traducere oficială)”, niciodată pe treapta 1, în niciun set
fără hotărârea lui Adrian.

## 1. Sursa și licența
- Pagina: `https://joint-research-centre.ec.europa.eu/language-technology-resources/dgt-acquis_en` (citită 26 dec 2026):
  cesiune gratuită „for all kinds of use” după Decizia Comisiei din 12 dec. 2011 (JO L 330/39). **Ce se scrie lângă date și
  în fișa setului:** adresa de mai sus, data ultimei actualizări a fișierului (antetul serverului: 15 mar. 2024) și
  mențiunea „datele DGT-Acquis sunt proprietatea Comisiei Europene”.
- Fișierele (pachetul „paragraph level in column-file format”, legate pe pagină), pe serverul `wt-public.emm4u.eu`,
  dosarul `/Resources/DGT-Acquis-2012/`: `data.ro.txt.zip` — **96.284.001 octeți** (MĂSURAT, `HEAD`, `etag 65f454eb-5bd2d61`);
  `data.a1.txt.zip` — „1MB” (SCRIS DE SURSĂ; de măsurat). SHA-256: **de scris la prima aducere** (pagina nu dă sume).
- **Oprirea:** `robots.txt` al acestui server răspunde 403 → Î55 (1). Fără „da” la Î55 (1 a) nu se aduce nimic de aici.

## 2. Pașii (pe TUF, după „da”; ~93 MB, sub un minut de program)
```sh
# 1. aducerea celor două arhive (o singură dată, cu pauză între ele), sumele SHA-256 scrise în manifest
# 2. dezarhivarea; în fiecare arhivă trebuie să fie un singur fișier, data.ro.txt / data.a1.txt
cd $H/biblioteca/unelte/dgt_acquis && cargo build --release --offline && cargo test --release --offline   # 4 teste
./target/release/dgt_acquis --ro $D/data.ro.txt --a1 $D/data.a1.txt --iesire $D/ue --persoane
python3 -I $H/biblioteca/retete/legi-ue/martor/dgt_martor.py $D/data.ro.txt $D/data.a1.txt $D/ue-martor --persoane
cmp $D/ue/docs.jsonl $D/ue-martor/docs.jsonl && cmp $D/ue/afara.tsv $D/ue-martor/afara.tsv   # trebuie: la fel
```
`--persoane` (DA4) doar dacă centrul spune „da” la Î55 (3 b). În hub vin doar `ue/numaratori.json` și sumele.

## 3. Ce urmează după prima rulare (unealta 0.2, după ce văd forma numelor din `a1`)
Seria (L / LM / C / CA / CE) și anul din numele fișierului (Î55 (3 a), (3 d)); dublurile cu `curata --dubluri`
(`e25-note`); `ALTA_LIMBA`; proba de 30 citită de mine, cu `MASINA` și `NUME` urmărite; apoi „gata” cerut centrului.

## 4. Predicția (scrisă ÎNAINTE de orice cifră din date)
- `randuri` = **4.900.254** în amândouă fișierele (pagina: „4,900,254 segments”, un tabel); altă cifră → oprire, scris centrului.
- `randuri_ro_goale`: **20–50 %** din rânduri (SOCOTIT: româna e limbă a UE din 2007, colecția începe în mai 2004; pentru
  2004–2006 poate fi doar ediția specială); sub 10 % sau peste 60 % → oprire.
- `reluate`: **0** (un fișier sursă = un bloc de rânduri la rând); peste 1 % din documente → oprire (aș fi înțeles greșit `a1`).
- Cuvinte scrise: **30–90 de milioane** (SOCOTIT din raportul 92 / 144 MB față de engleză, 98 mil. cuvinte).
