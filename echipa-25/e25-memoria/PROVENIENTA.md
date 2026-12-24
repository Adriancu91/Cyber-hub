# e25-memoria — proveniența

- **Codul** din `numarari/` (Rust), `oracol/` și `cod/` (Python) e scris de noi, pe 24 dec 2026, fără cod copiat sau tradus.
- **Standarde publice folosite:** SHA-256 după FIPS 180-4 (NIST); vectorii de probă `""`, `"abc"` și cel de 448 de biți sunt exemplele publicate ale standardului.
- **Idei publice folosite doar ca idee:** numărarea „ce urmează” după contexte de câteva simboluri (modele n-gram, idee veche); netezirea prin amestec recursiv cu distribuția contextului mai scurt (felul „Dirichlet” / interpolare cu un singur parametru) și coborârea la contextul mai scurt; amestecul liniar la ieșire, cerut de `SARCINA.md` și de `idei/2026-12-23-adrian-memoria-numarata/PASUL-2.md`.
- **Cod al echipei folosit prin import, neschimbat:** `e25-sim-a/cod/bpe.py` (vocabularul) și `e25-sim-a/cod/model.py` (modelul comun 4 × 256). `oracol/aduce_vocab.py` repetă împărțirea pe articole din `e25-sim-a/cod/aduce.py` (aceeași sămânță 25, aceleași praguri), ca textul să fie același; fișierele de 4.096 ies identice cu cele ale lui e25-sim-a (verificat cu `cmp`).
- **Text:** Wikipedia în română, instantaneul 2023-11-01, prin setul public `wikimedia/wikipedia` (`20231101.ro/train/0000.parquet`), licența **CC BY-SA 4.0**; SHA-256 `3caae45c…653a`, 272.311.539 octeți (verificat în program). Textul nu e în hub; îl aduc `e25-sim-a/cod/aduce.py` + `oracol/aduce_vocab.py`. Manifestele: `rezultate/MANIFEST-v4096.json`, `rezultate/MANIFEST-v16384.json`.
- **Unelte:** Rust 1.97 (cargo), Python 3.13, NumPy 2.5, PyArrow, PyTorch 2.16 (pe procesor).
- Niciun alt AI nu a fost folosit ca profesor, nucleu sau judecător. Notele sunt biți pe octet pe text scris de oameni.
- **Pasul 4:** vecinii vin din `e25-sim-b/cod/sim6.py` (scris de e25-sim-b), **rulat neschimbat** dintr-o copie (`cod/lant4.sh`); formula p_vecini din `e25-sim-b/cod/note6.py` e citită și scrisă din nou în `cod/sim4_note.py`. Ideea vecinilor e a lucrării publice citate de e25-sim-b (Khandelwal și alții, arXiv 1911.00172); această sesiune n-a deschis lucrarea.
- **Legătura C** (`numarari/legatura/`, cdylib, depinde doar de `numarari`) e doar o unealtă de probă pentru Python (ctypes), scrisă de noi.
