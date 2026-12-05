# os-590 — proba D3 (`--mm-tc --mm-s8-desparte --mm-s8-d3`, C-169 §70 R4) — workstation, 5 dec 2026

Pornit ca `urmatorul-test` după S159 (paznic 02:31). Jurnal `rezultate/os-automat/2026-12-05/gpu-jurnal-459.txt` (rezumat în `ciclu-auto-20261205-0246.txt`). Un rând.

- Seturi mici: **17 / 17 TREC** (D0 și D3 = aceiași biți; D2 C neatins). Forme mari măsurate 8 / 8. `mm_tc` 6 / 6. Lanț fără erori (10 792 scrieri).
- Medianele pe formă (µs, D0 → D3, diferența):

| Forma | D0 | D3 | D3 − D0 | Prezis (Cyber-GPU R4) |
|---|---|---|---|---|
| inainte-qkv | 172,6 | 173,5 | +0,8 | −15…−40 ✗ |
| dx-qkv | 125,9 | 127,6 | +1,7 | −4…−9 ✗ |
| dx-out | 60,0 | 58,8 | −1,2 | |
| dx-fc | 164,0 | 162,7 | −1,3 | −4…−9 (mai mic) |
| dw-qkv | 148,0 | 140,0 | **−8,0** | −4…−9 ✓ |
| dw-out | 70,0 | 68,2 | −1,8 | ±2 ✓ |
| dw-fc | 164,1 | 162,7 | −1,3 | −4…−9 (mai mic) |
| dw-proj | 169,9 | 163,6 | **−6,2** | −4…−9 ✓ |

- Totaluri × 12: **D0 = 12,892 ms, D3 = 12,685 ms → D3 − D0 = −0,207 ms** (prezis −0,4…−1,0). D1 = 3,147 ms, D2 = 2,060 ms (ca în os-582).

**Verdict:** D3 **nu e mai lent** → după regula din `GATA DE TEST: os-590` se trece la pas (`--pas-q8-pp`). Câștigul măsurat e însă **sub jumătate din prezis** și vine doar din dw-qkv / dw-proj; `inainte-qkv` și `dx-qkv` sunt puțin mai lente. Așteptare realistă pentru pas: ~−0,2 ms (sub pragul de 0,3 ms → probabil doar opțiune / renunțat). Pasul rulează ca `urmatorul-test` (martor / `-pp` / martor, peste `-wqa -cst`, fără `-csw`/`-lns`, care au ieșit NU).
