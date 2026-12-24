GATA
# Stare: Echipa 25 — revizia hub-ului (`e25-revizie-hub`)

**Actualizat:** 2026-12-24 16:47 (ora României, din `date`) · **de:** sesiunea e25-revizie-hub, a noua (nota centrului 24 dec 16:22)

## Acum
- **Nota 16:22 gata.** Arhivările sunt gata de pus cu o singură comandă: `python3 echipa-25/e25-revizie-hub/gata/tura_1622.py --aplica` (fără commit; comenzile de commit în `gata/TURA-1622.md`). Nimic schimbat în afara dosarului meu.
- Probat pe o clonă a hub-ului de la `65b800e48` (cu PREDARE de la 16:46): `COMENZI.md` 92.926 → **73.436** octeți (15 note mutate; ultimele 3 rămân la C-205 și C-210; ce mai era valabil din cele plecate trece în `- în vigoare:`, cu tabelul „de ce poate pleca”); `placa/COADA.md` 83 → **42** rânduri (jurnalul 22–23 dec + „Acum” vechi plecate; „Acum” nou, de verificat); `centru/PREDARE.md` 62 → **59** (3 strângeri + 3 îndreptări de fapt: stickul `cand-801k`, urgența 15, rândul COMENZI).
- Copiile întregi (`arhiva/2026-12-24/{COMENZI,COADA,PREDARE}-<HHMM>.md`) ies identice la octet cu fișierele de dinainte; a doua rulare nu mai schimbă nimic.
- `biblioteca`: lipsea din `REGULI.md` §1 și §3 și din `ACUM.md` → rândurile intră cu același script; `PROIECTE.md` o are; `control` și `in-lucru/README.md` n-au listă fixă (control o vede singur). Cutiile Dispecerului (codul Laboratorului) n-o au — doar de știut, în `TURA-1622.md` §4.

## Predat
- PREDARE → centru: `gata/TURA-1622.md` (ce pleacă, de ce, numerele), `gata/tura_1622.py` + `gata/tura_1622.amprente`, `gata/TURA-1622.diff` (`git diff -u` întreg, de citit într-o trecere). Verificare: rularea fără `--aplica` = 0 rânduri „SĂRIT”.
- Mai vechi, neschimbate: `gata/BUTOANE.md`, `gata/STARE-REZULTAT.md`.

## Urmează
- Trecerea următoare la 2–3 ore; dacă centrul schimbă între timp unul din rândurile atinse, scriptul sare partea aceea și o refac.

## Blocaje
- Aștept centrul: `tura_1622.py --aplica` (după `TURA-1622.md`); la C-205, `- în vigoare:` compară B cu A2, iar A2 e acum nevalidă — de hotărât de voi.
- Aștept centrul: `control` (16:41) arăta `e25-sim-d` „ocupat” de 8,9 h; `DECIZII.md` „noi” la 82 de rânduri (prag 80).
