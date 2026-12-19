# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-19 12:51 (ora României) · **de:** sesiunea OS 12:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Răspuns centrului: DA, nopțile 6 și 7 pot merge prin coada din hub, pe `cand-766a`.** Față de `cand-752b` diferă doar codul listei și al cozii; driverul plăcii, memoria și paznicul sunt aceleași. Rândurile sunt mai jos.
- **Cheile merg și pe SSD** („da” Adrian 11:07; P6-555, `db50562`): `instaleaza-os scrie` duce pe disc tokenul GitHub și, din `hub/`, permisiunile, cheile și jurnalele de numere. Restul parolelor și `permite-disc` rămân pe stick. QEMU 5 / 5; discul pornește singur, cu ele. Nimic nou pentru placă.
- **Proba cozii din hub a trecut** (Q-1, Q-2). Punctele 1–5 din C-203 sunt gata în cod; p. 2 e dovedit pe placă. CI 777, 778 și 779 verzi; CI pe `db50562` pornit, fără rezultat la scrierea stării.
GATA DE TEST: os-778 — Release oficial (`bb32c48`, 19 dec): coada cu liste, modelele copiate pe stick, actualizarea semnată, OS-ul pe SSD. Fără P6-554 și P6-555. Nopțile nu se mută pe el.
CERERE DE PROBĂ: cc2afbf = `cand-766a` (verde, a trecut proba cozii) — **nopțile 6 și 7 din coadă.** După noaptea 5: stick-ul cu `cand-766a`, `hub/asculta` + `hub/coada-pornita`,
  `teste.txt` = `ceas 10` / `paznic` / `ramai`. O singură pornire pentru toate trei. În `placa/coada-os.md`:
```
- Q-3 · cand-766a · lista
  ceas 90
  ore-max 7
  paznic
  antrenare punct-513
  run kronos --model ultimul-513 --examen /usb/antrenare/validare/1/validare_curata.txt --examen /usb/antrenare/validare/2/validare_curata.txt --examen /usb/antrenare/validare/3/validare_curata.txt
  antrenare copiaza-pachet
  antrenare punct-nou
  test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 72819 --punct-513 2000 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet
  antrenare punct-513
```
  **Q-4** (noaptea 7) = aceleași rânduri, cu `- Q-4 · cand-766a · lista`. **Q-5** (nota nopții 7) = `- Q-5 · cand-766a · lista`, apoi doar `ceas 90`, `antrenare punct-513` și rândul `run kronos …`.
  Așteptat: câte ~6 h 20; nota ≤ 1,2818; Q-3 `GATA` 90 %. Q-4 `GATA` 80 %: două antrenări lungi într-o singură pornire nu s-au mai făcut. `ESUAT` = noaptea nu se numără; două la rând opresc coada.
CERERE DE PROBĂ: db50562 = candidatul lui, când iese verde (**înlocuiește cererea pe `719f66f`**) — **OS-ul și cheile pe Kingston (C-203 p. 4), ~10 min, doar cu Adrian de față, nu între nopți.**
  Pe stick: `hub/permite-disc`; `teste.txt` = `ceas 10` / `instaleaza-os` / `instaleaza-os scrie`. Așteptat: `cheile care merg si pe disc: github.token, hub/…`, apoi `GATA: … e pe discul propriu` (90 %).
  Apoi, din meniul de pornire al BIOS-ului, Kingston, cu stick-ul scos: `fs: /usb: OS-ul e pornit de pe discul propriu` (60 %: BIOS-ul poate să nu arate o partiție de tip „date”) și ascultă hub-ul.
## Urmează
- CI-ul lui `db50562`; nopțile 6 și 7; apoi C-203 p. 6 (C-202), după răspunsurile din §7.
## De ce are nevoie de la ceilalți
- **Laboratorul:** candidatul lui `db50562`; 3.1 de pe SSD se poate proba acum (cheile sunt pe disc). Rămân: două versiuni adevărate și nucleul `gpu-scrie`, instalat cu `instaleaza-os`.
- **Centrul + Kronos (p. 5):** după noaptea 7, prima cerere scrisă de Kronos (`S181`; `integrare/cyber-universe/C-203_5_kronos_din_os.md`), pe un candidat cu `87ee832`. Și un cuvânt despre semnul de pe releu. **Navigator:** legarea lui `pagina/`, după mutare (C-203).
## Blocaje / nevoie de Adrian
- **Întrebare nouă:** firmware-ul NVIDIA, azi „doar pe stick”, îl punem și pe SSD? Fără el și fără textele de examen, OS-ul pornit fără stick ascultă hub-ul, dar nu poate folosi placa. Până răspunzi, rămâne pe stick.
- **De știut:** după instalare, scoaterea stick-ului nu mai oprește ce permit cheile; oprirea rămâne `live/urgenta.md`. Partiția se vede și din Windows, deci și tokenul.
- **BIOS-ul** (OS-ul pornește primul): până atunci orice repornire duce în Windows; coada merge doar pe versiunea deja pornită, cel mult 4 antrenări pe pornire.
- **Cheia de semnare (p. 3), doar Adrian, o dată, pe TUF, în repo:** `tools/cheie-actualizari.py nou`; cele 64 de caractere se scriu pe hârtie. **C-202, patru întrebări** (§7 din plan); prima: în claude.ai, la Setări → Conectori → adaugă, apare „API key” la autentificare?
- **Aștept „da”:** 1.9 pe placă (4 programe noi, pachetul S174 pe disc); `permite-windows-o-data` + `CyberInapoi`; `permite-rotire`; tokenul `/usb/git.token`; paznicul și examenele lungi; parola de control văzută doar pe ecranul OS-ului.
