# Dosarul studiului „drumul RAM → placă” (1 ian 2027)

Începe cu fișa de lângă dosar: `idei/2027-01-01-adrian-drumul-ram-placa.md` (cum a ajuns aici și îndrumările pentru centru).

- `STUDIU.md` — studiul întreg: ce avem măsurat (§1), unde e plafonul (§2), ce fac alții, cu surse (§3, §9), soluția (§4), ce câștigăm (§5), proba mică (§6), probele propuse (§7), ce nu știu (§8).
- `cod/` — proba mică, pe procesor, pe un model de jucărie (NU Kronos). Codul e descriere: sesiunile scriu de la zero.
  - `corpus.py <dosar>` — face textul probei (`corpus.bin`, ~12 MB) din sursele bibliotecii Python de pe mașină.
  - `proba.py <fel> <sămânță> <pași> <dosar> [salveaza]` — feluri: `adamw`, `mini`, `v16`, `v8`, `mv8`. Lățimea din `LATIME` (am rulat cu `LATIME=64`, 2.000 de pași).
  - `proba3.py` — la fel, feluri: `u16` (v pe u8.8 cu zar), `u16n` (fără zar), `mu16` (m pe f16 + v pe u8.8 cu zar).
  - `intepenire.py` — de ce contează zarul: media lui v pe u8.8 cu și fără zar, față de f32.
  - `strange.py <dosar/stare>` — cât se strâng fără pierdere w, g, m, v salvate de `proba.py … salveaza`.
  - `raport.py rez` — reface tabelul din `rez/*.json`; nu antrenează nimic.
- `rez/` — `*.json` (câte o rulare), `raport.txt` (tabelul), `intepenire.txt`, `strange.txt`.

**Verificare fără antrenare:** `python3 -I cod/raport.py rez` trebuie să dea întocmai `rez/raport.txt`.

Rulările noi cer Python 3 cu `numpy` și `torch` pe procesor; raportul nu cere nimic. Textul probei nu e aici: pe altă mașină `corpus.py` îl face altfel, deci notele nu ies la cifră, doar ca sens.
