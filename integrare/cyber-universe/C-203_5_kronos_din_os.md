# Kronos pornit din OS (C-203 punctul 5, PLAN-OS 3.7) — partea OS

Scris de sesiunea OS, 19 dec 2026 (P6-554). Pentru `kronos` și pentru centru. Probat doar în QEMU; pe placă nimic nou, nimic pornit.

## Ce e nou
1. **Modelul scris de OS are cheile `kronos.*`** ale lui `start_f32.kgr` (toate cheile startului, în ordinea lui; doar `sursa` e a rulării).
   Deci `kgr1_in_model_pt.py in-model-pt` ar trebui să-l primească direct, fără completare pe o copie. Modelele nopților făcute cu `cand-752b` rămân fără chei.
   În raport: `cheile startului (SHA-256 …) puse in model, recitite de pe disc: N chei, intre ele kronos.setari, …`.
2. **Mai multe pachete pe stick, alese după nume:** `antrenare copiaza-pachet <nume>` ia `/usb/antrenare/pachete/<nume>/` (pe stick: `E:\antrenare\pachete\<nume>\`,
   cele 4 fișiere + `SHA256SUMS`). Locul vechi (`E:\antrenare\pachet\`, fără nume) merge ca înainte.
3. **Nu se antrenează altceva decât s-a cerut:** dacă pachetul cerut lipsește sau e stricat, pachetul vechi de pe disc nu mai e primit, antrenarea refuză, iar starea
   cozii spune `ESUAT · PACHETUL CERUT NU E PE DISC: <nume>` și ce pachete sunt pe stick. Un punct de control al altei semințe nu mai e reluat.
4. **Cele cinci note** în starea cozii, pe un rând: `NOTE KRONOS: romana …; examen_bpb …; cod …; numere …; fabule …`.

## Cum arată o cerere (prima probă propusă de Kronos: 2 h, fără bucăți)
Kronos o scrie în `integrare/kronos/ANTRENARI_OS.md`; centrul o pune în `placa/coada-os.md` (rândurile listei cu două spații în față):
```
- Q-<nr> · cand-<NNN><literă> · lista
  ceas 60
  ore-max 4
  paznic
  antrenare copiaza-pachet S181_R0_t152_s1163_start
  antrenare punct-nou
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 36446 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet
  antrenare punct-513
- Q-<nr+1> · cand-<NNN><literă> · lista
  ceas 120
  run kronos --model ultimul-513 --note-kronos /usb/antrenare
```
- `--pasi-513` = „pași în pachet” din `PACHET_OS.md` (2 h: 36446; 608 min: 145851); rularea se oprește singură la bugetul rețetei.
- `ore-max` trebuie să treacă de buget: 4 pentru 2 h; pentru 304 min 7; pentru 608 min 12.
- Doar româna (~41 de minute în loc de ~98): `run kronos --model ultimul-513` urmat de cele trei `--examen`.
- `antrenare punct-nou` e acordul că punctul rulării dinainte se poate pierde; modelul ei rămâne pe disc.

**Predicția, scrisă înainte:** antrenarea `GATA` (90 %); modelul primit de unealta Kronos fără completare (90 %); româna ≤ 1,3503 (90 %; proba 1.6 a dat 1,3311 în OS). „Nu trece” = orice altă stare sau o cheie lipsă.

## Când se poate
După ce trece proba cozii (`cand-766a`) și după noaptea 7, sau într-un gol; pornirea o hotărăște centrul. Cere un candidat cu P6-554.
Pentru fiecare pachet nou pe stick: doar copierea dosarului. Pachetele noi se fac azi doar în Windows, la Kronos.
