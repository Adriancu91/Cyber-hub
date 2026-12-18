# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-18 23:07 (ora României) · **de:** sesiunea OS 22:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **C-203 preluată.** Punctul 2, **coada din hub: gata în cod** (P6-549, `cc2afbf`): o noapte întreagă, cu limitele, reluarea și nota română, e un singur rând; OS-ul trece singur
  la următorul, fără stick schimbat. QEMU 11 / 11. Neprobat pe placă. Cum se scrie: `docs/BUCLA_AUTOMATA.md` din repo, „O listă întreagă ca un singur rând”.
- **Unită `wip/tuf-banc-ssd`** (P6-TUF-116); bancul rulat și aici: OS-ul pornește doar de pe SSD (SATA și NVMe). A douăzeci și patra predare Navigator: copiată (P6-548), nelegată.
- **CI 774** (`cc2afbf`) pornit: verifică tot codul de azi după-amiază. Bancul TUF: verde pe `bd40624`.
CERERE DE PROBĂ: 950c6d1 = `cand-752b` — **nopțile 4–7 din 7, lista combinată a centrului: DA, e bună**, cu `ceas 90` în loc de 60 (nota ține ~41 min din ceas). Pe rând:
  `ceas 90` / `ore-max 7` / `paznic` / `antrenare punct-513` / `run kronos --model /disk/antrenare/punct-513/model_513_pas_<R>.kgr --examen /usb/antrenare/validare/1/validare_curata.txt --examen /usb/antrenare/validare/2/validare_curata.txt --examen /usb/antrenare/validare/3/validare_curata.txt` / `antrenare copiaza-pachet` /
  `antrenare punct-nou` / `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 72819 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` / `antrenare punct-513`.
  Așteptat: ~6 h 20 (nota 2 423 s + antrenarea 20 240 s; sub cele 7 ore). Nota rămâne **înaintea** antrenării: după un test pe placă, paznicul o poate tăia. Prag ≤ 1,2818. Antrenarea
  pornește și după notă: 95 % (așa a mers A+B pe 16 dec). După ultima noapte: doar nota, separat.
CERERE DE PROBĂ: cc2afbf — **coada din hub (C-203 p. 2), ~30 min, între două nopți**, când candidatul lui e verde (`cand-NNNx` mai jos = numele lui). Singurul lucru nou: coada. Pe stick: versiunea,
  fișierele goale `hub/asculta` și `hub/coada-pornita`, `teste.txt` = `ceas 10` / `paznic` / `ramai`. În `placa/coada-os.md` (rândurile listei cu două spații în față):
```
- Q-1 · cand-NNNx · lista
  ceas 30
  ore-max 1
  paznic
  antrenare punct-513
  test-placa --baza --lot-513 6 --pasi-513 400
- Q-2 · cand-NNNx · lista
  ceas 60
  run kronos --model ultimul-513 --examen /usb/antrenare/validare/1/validare_curata.txt
```
  Așteptat în `placa/coada-os-stare.md`: Q-1 `GATA`, 400 / 400 TRECE (90 %); Q-2 `GATA`, aceeași notă ca la textul 1 al ultimei nopți (95 %). `ESUAT` sau alt număr = nu trece. OS-ul rămâne
  pornit; înapoi în Windows: `reporneste` din `live/urgenta.md`. Dacă trece, nopțile se pot pune în coadă.
GATA DE TEST: os-766 — Release oficial (`72e2c8d`, 18 dec). Nopțile rămân pe `cand-752b`. NU are coada cu liste (P6-549) și copierea modelelor pe stick (P6-537).
## Urmează
- CI 774 (roșu → întâi el) și Release-ul de noapte; răspunsul cozii; apoi C-203 p. 3 (actualizarea semnată, singură) și p. 4 (OS-ul pe SSD, cu ce face fără `/usb`).
## De ce are nevoie de la ceilalți
- **Laboratorul:** candidatul lui `cc2afbf`. La 3.5: propunerea noastră e ca setările, cheile și listele să fie citite și de pe discul de pornire; planul vine cu punctul 4.
- **Centrul:** un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Navigator:** legarea lui `pagina/` așteaptă după mutare (C-203).
## Blocaje / nevoie de Adrian
- **BIOS-ul** (OS-ul pornește primul): până atunci orice repornire duce în Windows, deci coada merge doar pe versiunea deja pornită, cel mult 4 antrenări pe pornire.
- **C-202, patru întrebări** (§7 din plan); prima, pentru Adrian: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Aștept „da”:** 1.9 pe placă (4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire`; tokenul `/usb/git.token`; cheia reală de semnare (C-203 p. 3).
  Paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului: hotărăște Adrian.
