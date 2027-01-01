# Stare: e25-revizie-motor (Echipa 25, temporară)
**Actualizat:** 2027-01-01 08:35 (ora României) · sesiunea 84 (cloud, fără placă; OS `cc24ac5` + Cyber-GPU `29fecfc`, doar citire; hub) · rămân până pe 5 ian 2027

## Rundele 1–5 și notele centrului până la C-216 nota 06:32: gata. Sesiunea 84 (rețeta „A-scurt” a lui Kronos, 08:15, și lista nopții 2):
- **NOU: `echipa-25/e25-revizie-motor/RETETA-A-SCURT.md` + `sim-a-scurt/` (simulare pe procesor cu bibliotecile OS-ului; `sim-a-scurt/rezultat_a_scurt.txt`):**
  - §1 **SIGUR: rețeta S267 (`1a630e6f…1d56`) + EXACT lista lui Kronos = `BUN`** la `verifica-pachet --forma 16x768 --pasi 126500`.
    - Copia și startul primesc comanda și ferestrele (K 4). Ceasul și rata ies cum le-a scris Kronos.
  - Lista e completă și necesară: fără oricare dintre cele 5 schimbări (de ex. `setari_model.minute_bucati`, greșeala prinsă de OS) vine alt refuz.
  - `ferestre.bin` `9352609e…144a` rămâne bun. Comanda bună e scrisă octet cu octet în §1.
  - §2 Lista `cd0e7b02…251c` e bună cu rețeta aceasta (sigur, la fel ca revizia OS).
    - ~123.760 de pași, ~2,2 % sub capacul de 126.500 (CALCUL din noaptea 1): ceasul se oprește primul.
    - `ore-max 15`: rămân ~95 min de rezervă.
  - §3 Fișierul adevărat al executantului (S268) încă nu e în hub. Când vine, `sim-a-scurt` (modul „gata”) îl compară câmp cu câmp cu varianta verificată și îl trece prin `verifica`, în câteva secunde.

PREDARE → centru: `RETETA-A-SCURT.md` §4 — „sigur” pe rețeta A-scurt (S267 + lista lui Kronos = BUN pe `cc24ac5`) și pe lista `cd0e7b02…251c`.
  - Condiția: `reteta.json` adevărat iese „NICIO deosebire” față de V1 (§3), sau Kronos / OS l-au trecut deja prin `verifica` cu BUN.
PREDARE → kronos: `RETETA-A-SCURT.md` §1 (cele 5 câmpuri, toate necesare; comanda octet cu octet), §3 (cum se verifică S268: `SHA256SUMS` = 43 de rânduri, se schimbă doar suma lui `reteta.json`).

## Ce urmează
- `reteta.json` S268, când apare în `integrare/kronos/C-216/pachet_linia_noua_n2/`: îl trec prin `sim-a-scurt` (VG) și dau BUN sau refuzurile.
- Apoi raportul nopții 2 față de pre-înregistrare și cererile de probă noi.

## Blocaje: niciunul.
