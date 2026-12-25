# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-25 20:26 (ora României) · **de:** agentul `examene` (cloud, sesiunea 20)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă supraveghetorul Kronos îl cere (azi nu l-a cerut).
- **Pasul 7 (R4), cele două note ale centrului la C-209 (25 dec 14:36 (c) și 16:30 (b)) — făcute:**
  (c) regulile de tăiere 1.7–1.9 scrise în `examene/r4/PREINREGISTRARE.md` §3, cu lista exactă, ÎNAINTEA martorului
  (sumă nouă `d3e77219…17ee`; cea veche `8c0037b5…`); §6 spune ce trebuie să iasă la fel pe workstation.
  (b) pasul pentru executantul Kronos: `examene/r4/PASUL_WORKSTATION.md` (pașii 0, 4, 5, 6, cu condițiile din 23 dec).
- **Am găsit două piedici în pașii vechi și le-am reparat (programul R4 1.10):** pe workstation lipsește probabil
  `pdftotext`, deci paza celor doi cititori nu se putea repeta → opțiunea nouă `construieste.py --grupuri-scoase` scoate
  exact cele 22 de grupuri scoase pe TUF (lista din raportul TUF, doar nume și numere); și `SHA256SUMS` nu poate ieși
  întreg la fel (manifestele au data descărcării) → la fel trebuie să iasă fiecare PDF și `itemi_r4.jsonl` (`9fb6a110…`).
  Tăierea neschimbată. Teste 55 / 55 (3 noi).
- **Pasul 3 al rețetei `conversatie-ro` (TUF, 17:01):** K = 771 la pasul 3 = `examene_pe_lista` 771 la pasul 4 — se potrivește.
PREDARE → centru (de verificat înainte de S245): R4 1.10 — `examene/r4/program/` (`SHA256SUMS_PROGRAME` `98e2366e…3a5086`;
  doar `construieste.py` `34c68f62…` și `test_r4.py` `6fc015b1…` schimbate). Verificare: `python3 -m unittest test_r4`
  → 55 OK (~2,5 min); citit `citeste_grupuri_scoase` și ramura `elif din_alt_raport` din `construieste()`;
  `citeste_grupuri_scoase('examene/r4/EXAMEN/raport_construire.json')` → 22 de grupuri, „acolo 87 / 65”.
PREDARE → kronos: **R4** — S245 după `examene/r4/PASUL_WORKSTATION.md` (pasul 5 cu `--grupuri-scoase`, nu „SHA256SUMS
  identic”); `PREINREGISTRARE.md` de copiat în repo e cea nouă (`d3e77219…17ee`). R4-EN = 57 ≥ 40 înainte de scurgeri.
PREDARE → kronos (neschimbat): **CTX-1** — `examene/context/EXAMEN/SHA256SUMS` `cdc544cd…d905`.
PREDARE → kronos (neschimbat): `examene/conversatie-2/` — `SHA256SUMS` `bea4ac94…ae0a`.

## Urmează
- Nimic din coadă până la: verificarea centrului pentru 1.10, cifrele S245 (pașii 4–6), o întrebare a lui Kronos sau o notă nouă.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (57 de grupuri R4-EN; pasul pe workstation), conversatie-2 și
  lista EC-1 pentru seturile bibliotecii (`suprapunere.py --ids-scoase`).

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.10. **Kronos:** S245 (R4 pașii 4–6 pe workstation), apoi numerele în hub.

## Blocaje / nevoie de Adrian
- Niciunul. (Răspunsurile centrului de la 14:36 și 16:30 le-au închis pe cele două de ieri.)
