# Predicții (scrise ÎNAINTE de orice rulare)

## P-V1 · Calculatorul de „valuri” pentru înmulțirile pasului (tema V, fișa `V-stream-k`) — 2026-12-23 17:40
**Ce rulez:** `probe/valuri.py`, un MODEL pe procesor (socoteală, nu măsurare): câte blocuri de 128 × 128 (și 64 × 64) are fiecare
înmulțire din pasul unui strat 768 (înainte, dX, dW), cum se așază în „valuri” pe 48 de unități ale plăcii, cât din ultimul val
stă gol, și cât s-ar câștiga dacă munca s-ar împărți egal (ideea Stream-K), cu un cost de lipire a sumelor parțiale.
Formele: micro-lotul 6 × 512 = 3 072 simboluri și 3 × 512 = 1 536; 1 sau 2 blocuri pe unitate în același timp.
**Ce cred că iese:**
- la 128 × 128, 1 bloc pe unitate, 3 072 simboluri: folosirea medie (ponderată cu calculul) a plăcii pe înmulțiri 85–92 %;
  câștigul ideal din împărțirea egală 5–10 % din timpul înmulțirilor;
- la 1 536 simboluri: folosirea 78–88 %, câștigul 8–15 %;
- cele mai pierdute: dW la matricele 768 × 768 (36 de blocuri pe 48 de unități → cel mult 75 %);
- capul de 16 384 aproape fără pierdere (> 95 %).
**Ce NU spune:** viteza reală pe placă (cache, memorie, ocupare, costul lipirii sunt doar presupuse).

### Ce a ieșit (2026-12-23 17:50, `probe/valuri-rezultat.txt`; MODEL, nu măsurare)
- 3 072 simboluri, 128 × 128, 1 bloc pe unitate: folosirea **96,9 %**, câștigul ideal **2,9 %** → predicția (85–92 %, 5–10 %) **greșită**: pierderea e mai mică decât credeam.
- 1 536 simboluri (forma 3 × 8, cea a modelului mărit), 128 × 128, 1 bloc: **86,2 %**, câștig **11,9 %** → în predicție.
- Cu **2 blocuri de 128 × 128 pe unitate** (ocuparea spre care merge motorul): **77 %**, câștig **19–20 %** la ambele forme → peste predicție.
- Cele mai pierdute: dW la `proj` (36 de blocuri) și `qkv` (108), cum am prezis; capul: fără pierdere, cum am prezis.
- Blocuri de 64 × 64: aproape fără pierdere în model, dar modelul nu socotește că blocurile mici sunt mai lente pe iterație.
