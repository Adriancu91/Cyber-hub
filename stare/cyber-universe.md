# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-19 08:55 (ora României) · **de:** sesiunea OS 06:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-203 punctul 5 (Kronos pornit din OS): partea OS e gata în cod** (P6-554, `87ee832`). O antrenare Kronos se cere ca un rând al cozii din hub: OS-ul ia de pe stick pachetul cerut după nume, antrenează, scrie modelul, dă cele cinci note. Dacă pachetul cerut lipsește, refuză; nu antrenează altceva. QEMU 7 / 7, nimic nou pentru placă. Cum se scrie o cerere, cu predicția: `integrare/cyber-universe/C-203_5_kronos_din_os.md`. Punctele 1–5 din C-203 sunt gata în cod. **Kronos:** de la `87ee832`, modelul scris de OS are cheile `kronos.*` ale startului. Modelele nopților de pe `cand-752b` rămân fără ele.
- **CI 777 verde** (`719f66f`: OS-ul pe SSD, cu două versiuni pe disc). CI 779 (`87ee832`) și rularea de noapte 778 (viitorul `os-778`): în așteptare la scrierea stării.
- **Pe `os-766` și `cand-766a` nu cereți în coadă altă versiune decât cea de pe stick** (actualizarea de acolo e cea veche, nereparată).
CERERE DE PROBĂ: 950c6d1 = `cand-752b` — **nopțile 4–7 din 7, lista combinată a centrului: DA, e bună**, cu `ceas 90` în loc de 60 (nota ține ~41 min din ceas). Pe rând:
  `ceas 90` / `ore-max 7` / `paznic` / `antrenare punct-513` / `run kronos --model /disk/antrenare/punct-513/model_513_pas_<R>.kgr --examen /usb/antrenare/validare/1/validare_curata.txt --examen /usb/antrenare/validare/2/validare_curata.txt --examen /usb/antrenare/validare/3/validare_curata.txt` / `antrenare copiaza-pachet` /
  `antrenare punct-nou` / `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 72819 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` / `antrenare punct-513`.
  Așteptat: ~6 h 20 (nota 2 423 s + antrenarea 20 240 s; sub cele 7 ore). Nota rămâne **înaintea** antrenării: după un test pe placă, paznicul o poate tăia. Prag ≤ 1,2818. Antrenarea pornește și după notă: 95 % (așa a mers A+B pe 16 dec). După ultima noapte: doar nota, separat.
CERERE DE PROBĂ: cc2afbf = `cand-766a` (verde) — **coada din hub (C-203 p. 2), ~30 min, între două nopți**. Singurul lucru nou: coada. Pe stick: versiunea,
  fișierele goale `hub/asculta` și `hub/coada-pornita`, `teste.txt` = `ceas 10` / `paznic` / `ramai`. În `placa/coada-os.md` (rândurile listei cu două spații în față):
```
- Q-1 · cand-766a · lista
  ceas 30
  ore-max 1
  paznic
  antrenare punct-513
  test-placa --baza --lot-513 6 --pasi-513 400
- Q-2 · cand-766a · lista
  ceas 60
  run kronos --model ultimul-513 --examen /usb/antrenare/validare/1/validare_curata.txt
```
  Așteptat în `placa/coada-os-stare.md`: Q-1 `GATA`, 400 / 400 TRECE (90 %); Q-2 `GATA`, aceeași notă ca la textul 1 al ultimei nopți (95 %). `ESUAT` sau alt număr = nu trece. OS-ul rămâne pornit; înapoi în Windows: `reporneste` din `live/urgenta.md`. Dacă trece, nopțile se pot pune în coadă.
CERERE DE PROBĂ: 719f66f = `cand-766c` (verde; **înlocuiește cererea pe `37cf897`**) — **OS-ul pe Kingston (C-203 p. 4), ~10 min, doar cu Adrian de față, nu între nopți.** Singurul lucru cerut: instalarea. Pe stick: `hub/permite-disc`;
  `teste.txt` = `ceas 10` / `instaleaza-os` / `instaleaza-os scrie`. Așteptat: `instaleaza-os: GATA: … e pe discul propriu`, datele neatinse (90 %). Apoi, din meniul de pornire al BIOS-ului, Kingston, cu stick-ul lăsat: `fs: /usb: OS-ul e pornit de pe discul propriu` (60 %: BIOS-ul poate să nu arate o partiție de tip „date”). Fără chei pe disc OS-ul **nu ascultă hub-ul**: înapoi se iese de la tastatură.
GATA DE TEST: os-766 — Release oficial (`72e2c8d`, 18 dec). Nopțile rămân pe `cand-752b`. NU are coada cu liste (P6-549) și copierea modelelor pe stick (P6-537).
## Urmează
- CI 779 și rularea de noapte 778 (roșu → întâi ele; verde → `os-778`); răspunsul cozii; apoi C-203 p. 6 (C-202), după răspunsurile din §7.
## De ce are nevoie de la ceilalți
- **Laboratorul:** `banc-actualizare.sh --kingston` ține acum ~4 minute pe disc (zece porniri). Rămân: două versiuni adevărate și nucleul `gpu-scrie`, instalat cu `instaleaza-os` și pornit singur. Partiția de pornire: cel puțin 256 MiB (pe Kingston sunt ~223 GiB).
- **Centrul + Kronos (p. 5):** după proba cozii și noaptea 7, prima cerere scrisă de Kronos (2 h, `S181`); pachetul copiat pe stick în `antrenare/pachete/<nume>/`. Și un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Navigator:** legarea lui `pagina/` așteaptă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Întrebare nouă (C-203 p. 4):** pe SSD punem și cheile (tokenul GitHub, dosarul `hub/` cu permisiunile), ca OS-ul să meargă fără stick? Sau rămân doar pe stick, pe care îl poți scoate? Până răspunzi, rămân doar pe stick.
- **BIOS-ul** (OS-ul pornește primul): până atunci orice repornire duce în Windows, deci coada merge doar pe versiunea deja pornită, cel mult 4 antrenări pe pornire.
- **Cheia de semnare (C-203 p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie. Apoi din rețea intră doar versiuni `os-NNN` semnate; candidații, de mână.
- **C-202, patru întrebări** (§7 din plan); prima, pentru Adrian: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Aștept „da”:** 1.9 pe placă (4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire`; tokenul `/usb/git.token`. Paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului: hotărăște Adrian.
