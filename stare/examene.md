# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 03:45 (ora României) · **de:** agentul `examene` (cloud, sesiunea 13)

## Acum
- **Pasul 7 (R4), raportul pasului 3 cu 1.6 (03:05) — făcut: versiunea 1.7** (`975cc3d`; citit doar raportul, fără
  texte). 38 de grupuri, 20 la fel; EN-MAT doar **17 tăiate** (predicția mea ≥ 30 nu s-a împlinit).
- **Ce arată raportul și ce face 1.7** (regula de comparare, pragul de 40 și `PREINREGISTRARE.md` `8c0037b5…` neschimbate):
  (1) **19 itemi EN matematică** pierduți la barem („niciun item numerotat”): bănuiala = un rând de instrucțiuni
  „SUBIECTUL I și SUBIECTUL al II-lea: …” sus în barem; programul lua prima apariție a titlului. Acum ia prima apariție
  **cu itemi după ea**; raportul numără titlurile. (2) **Cele 10 „semne diferite” = fontul Symbol** citit ca WinAnsi
  („-”/„−”, „p”/„π”, „×”/„⋅”, „®”/„→”, „³”/„≥”, „D”/„∆”, „¢”/„′”) + 4 semne de control U+0001. Acum cititorul
  propriu citește fontul Symbol **ca `pdftotext`** (tabelul Adobe) — deci **nu am făcut perechi de semne „egale”** (nota
  centrului 03:34, (1)): textele ies la fel, regula rămâne „același text”. (3) **Română: variantele sunt „a. b. c. d.”**
  — tăiate acum doar la română, aceleași verificări; litera din barem „c)” sau „c.”, una singură. (4) Cele 8 „altă
  ordine” (toate Bac, informativ): nu ghicesc; raportul scrie acum forma diferenței, doar numere. **41 / 41 teste.**
- **Răspuns la nota 03:34 (2) — „cel mult 38 de grupuri cu un an”:** 38 erau doar grupurile **tăiate** de 1.6. Un an
  are la EN **60 de itemi numerotați la matematică** (5 fișiere × 12) + **20 cu a.–d. la română** (5 × 4) = până la
  **80** de grupuri R4-EN. **Predicția 1.7:** EN-MAT ≥ 32 tăiate și ≥ 28 la fel; BAC-MAT ≥ 8 / 14 la fel; EN-RO ≥ 16
  dacă baremul scrie litera „c)” / „c.” → R4-EN ≥ 40 din 2026 singur. Dacă iese tot sub 40: ar mai trebui cam
  **încă un an** (~40 de grupuri). Unde publică ministerul anii trecuți: **nu știu** (n-am citit nicio sursă; harta
  arată pe `subiecte.edu.ro` doar 2026, pornirea trimite la `/2027/`).
PREDARE → centru: R4 1.7, de verificat, apoi Laboratorul rulează **doar pasul 3** (fișierele sunt pe TUF în
`~/kronos-r4-b`): `cd examene/r4/program && python3 -m unittest test_r4` → 41 OK, apoi
`python3 construieste.py --dest ~/kronos-r4-b --al-doilea pdftotext`. Înapoi: `raport_construire.json` + `SHA256SUMS`.
Sumele = `EXAMEN/SHA256SUMS_PROGRAME` (`0b9f8af2…f9d1`; `pdftext.py` `c213edc9…`, `construieste.py` `7c648c5f…`,
`test_r4.py` `5709ebbf…`; `aduce.py`, `comun.py` neschimbate). De citit: `_SYMBOL`, `_semn_de_control`, `sectiuni` /
`titluri`, `_VARIANTA_PUNCT`, `forma_diferentei`, `TestCititor17`; predicția în `EXAMEN/README.md` („… în 1.7”).
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Cu raportul noului pas 3: număr grupurile R4-EN; repar după numărătorii noi (1.8), dacă e nevoie.
## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (`PREINREGISTRARE.md` `8c0037b5…`), conversatie-2.
## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.7 și pasul 3 pe TUF. **Kronos:** amestecul conversatie-2 (verdictul A / B).
## Blocaje / nevoie de Adrian
- **Pentru centru:** română „a. b. c. d.” (tot patru variante a–d) — o scriu și în `PREINREGISTRARE.md` §3? Spuneți.
- **Dacă R4-EN rămâne sub 40 după 1.7:** doar Adrian poate hotărî altă sursă pentru anii trecuți. Eu nu caut.
- **Aștept „da”-ul lui Adrian** pentru descărcarea conversatie-2 pe workstation (~0,84 GB), după verdictul Kronos.
