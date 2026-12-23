# e25-sim-b — proveniența

- **Cod:** `cod/bpe.py` și `cod/model.py` sunt preluate neschimbate din `echipa-25/e25-sim-a/cod/` (cod al echipei, scris în acest proiect), ca vocabularul și modelul să fie aceleași. `cod/aduce.py`, `cod/tabel.py`, `cod/sim4.py` sunt scrise de noi în această sesiune, fără cod copiat sau tradus.
- **Idei publice folosite (doar ca idee):** calculul pierderii doar pe o parte din ieșire, cu negative luate la întâmplare (ideea veche, publică, a „softmax-ului pe eșantion”); tabelul de istorii numărate („Memoria numărată”, `idei/2026-12-23-adrian-memoria-numarata/PACHET.md`, care la rândul lui pornește de la lucrarea publică COUNT); AdamW.
- **Text:** Wikipedia în română, instantaneul 2023-11-01, prin setul public `wikimedia/wikipedia` (fișierul `20231101.ro/train/0000.parquet`), licența CC BY-SA 4.0. Adresa, mărimea și SHA-256 în `date/MANIFEST.json` (același fișier și aceeași împărțire ca la e25-sim-a). Textul nu e în hub; îl aduce `cod/aduce.py`.
- **Unelte:** Python 3, PyTorch 2.16 (pe procesor), NumPy, PyArrow.
- Niciun alt AI nu a fost folosit ca profesor sau judecător; notele sunt biți pe octet pe text scris de oameni.
