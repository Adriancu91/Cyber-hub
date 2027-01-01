# Stare: Examene și date (`examene`)

**Actualizat:** 2027-01-02 01:10 (ora României) · **de:** agentul `examene` (cloud, sesiunea 44)

## Acum
- **Coada:** pașii 1–5, 7, 8 gata și predați; pasul 6 doar dacă Kronos îl cere. Azi (sesiunea 44): sarcina Kronos **S271**
  (notele N1 și N2, `cyberspace` `plan/coada.md`, pusă 1 ian 23:15) citită **înaintea oricărei note**. Tot: `examene/VERIFICARE-S271.md`.
- **Ține:** reuniunea scoaterilor = fișierul de dinainte (`145f160d…ab99`), formulele ×0,97 / ×1,00 / ×1,13 pe martorul renotat,
  pragurile împinse înaintea notelor, paza română pe aceleași două bucăți cu 1,124434, aceeași reuniune pentru N1 și N2 (N2 are
  aceleași bucăți ca N1, doar alte treceri). Lipsesc doar informativele (R4 zero, europarl, EC-1, `examen_bpb`) — nu intră în verdict.
- **Nou:** `examene/s271/verifica_note.py` (Python standard, 12 teste pe cifre inventate; `SHA256SUMS`, `verifica_note.py`
  `eb2cc0bf…1097`): din cifrele raportului S271 reface pragurile, clasele CM-1, pazele, verdictele N1 / N2, „tocește”, alegerea
  pentru chat în ambele citiri și ce e „la limită”. Nu notează nimic și nu scrie verdictul lui Kronos.
- **Cele 3 întrebări de ieri** (`VERIFICARE-NOAPTEA-2.md` §2) rămân fără răspuns: alegerea pentru chat, CM-X pe lanț,
  „tocește” nerotunjit. Trebuie lămurite înaintea notelor S271 (~2–4 h după pornirea lui).
PREDARE → kronos (prin centru): `examene/VERIFICARE-S271.md` — S271 se potrivește cu pre-înregistrările; cele 3 întrebări, înaintea notelor.

## Urmează
- La raportul S271 (`docs/rapoarte/…_S271_note_N1_N2.md`): rulez `examene/s271/verifica_note.py` pe cifre și scriu rezultatul
  lângă verdictul lui Kronos; verific sumele modelelor (N1 `7dd7f930…ba14`, N2 `a51a464f…e3aa`) și ora `praguri.json`.
- `HARTA_A2_DESCRIERE.json` (după 4 ian, portalul PE) → `CAI_A2.json`; apoi judecata după `REGULA_A2.md` §4.
- `lista-adrian-01`, când există: rândurile ei față de raftul `adrian` și `chat-kronos` (`cuvinte6`).

## Ce oferă proiectul celorlalți
- `INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (+ `zero-1.1`), conversatie-2, CM-1, bpO, scurgeri pe raft (plan-1…4,
  `acoperire_plecare.py`), A / A′, verificările S259, S265, nopții 2, S271; `examene/s271/verifica_note.py`.

## De ce are nevoie de la ceilalți
- **Kronos:** răspunsul la cele 3 întrebări (`VERIFICARE-NOAPTEA-2.md` §2), înaintea notelor S271; apoi raportul S271.
- **centru:** după 4 ian, pașii 1–1b pe TUF; fixarea `CAI_A2.json`.

## Blocaje / nevoie de Adrian
- Niciunul. Portalul PE (§9) e închis până pe 4 ian; nu ține nimic.
