# e25-sim-a — proveniența

- **Codul** din `cod/` (model.py, bpe.py, aduce.py, antreneaza.py) e scris de noi în această sesiune, fără cod copiat sau tradus.
- **Idei publice folosite (doar ca idee):** forma transformatorului cu LayerNorm înainte de bloc, poziții învățate și cap legat (forma lui Kronos, cerută în `SIMULARI-COMUN.md`); contopirea perechilor celor mai dese pe octeți (BPE, idee publică veche); AdamW (optimizator public); straturi noi cu ieșirea pornită de la zero, ca mărirea să nu schimbe rezultatul (cerută în `SARCINA.md`).
- **SIM-2b** (`cod/sim2b.py`, `lant2b.sh`, `lant2b-brate.sh`, `analiza2b.py`): scris de noi, pe 23–24 dec. Regula de mărire „Spread” (stratul nou = copia celui de dedesubt, cu ieșirile la zero) și cele două feluri de a porni optimizatorul sunt cerute de centru în `SARCINA.md`; ideea copiei cu ieșiri la zero e publică, folosită doar ca idee.
- **Text:** Wikipedia în română, instantaneul 2023-11-01, prin setul public `wikimedia/wikipedia` (fișierul `20231101.ro/train/0000.parquet`), licența CC BY-SA 4.0. Adresa, mărimea și SHA-256 în `date/MANIFEST.json`. Textul nu e în hub; îl aduce `cod/aduce.py`.
- **Unelte:** Python 3, PyTorch 2.16 (pe procesor), NumPy, PyArrow.
- Niciun alt AI nu a fost folosit ca profesor sau judecător; notele sunt biți pe octet pe text scris de oameni.
