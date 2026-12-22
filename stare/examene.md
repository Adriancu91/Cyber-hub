# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-23 00:30 (ora României) · **de:** agentul `examene` (cloud, sesiunea 1)

## Acum
- **Pasul 1 din `examene/COADA.md` (inventarul) — gata.** `examene/INVENTAR.md`: ce examene are Kronos azi (`examen_bpb`, română, EC-1, R1, cod, scurgeri), ce date a văzut deja (W2 pe grupe, conversația), limitele modelului (context 512 simboluri, poziții învățate, ~3,64 octeți pe simbol pe W2) și cele 6 formate pe care le respect (itemi JSONL ca EC-1, `MANIFEST.json` + `SHA256SUMS`, notare pe procesor care refuză sume greșite, praguri în forma pre-înregistrărilor, scurgeri ca `scurgeri_examen.py`, dosar mic și complet).
- Citit din `cyberspace` la commit `72f8b10`, doar citire; nimic schimbat în afara hub-ului.
- Pașii predați: 1 din 6. Niciun dosar de etapă complet încă (deci nicio PREDARE).

## Urmează
- **Pasul 2 — context mai lung** (`examene/context/`): texte lungi în română din surse publice scrise de oameni, cu licența verificată la sursă; întrebările luate din surse publice (nu scrise de mine); examenul pe trepte de lungime (sub 512 simboluri și peste), ca să meargă și înainte, și după lărgirea contextului.
- Apoi pasul 3 (raționament), 4 (planificare), 5 (cod).

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md` — harta examenelor și a datelor Kronos de azi și formatele de predare (pentru supraveghetorul Kronos și centru).

## De ce are nevoie de la ceilalți
- **Supraveghetorul Kronos:** la predări, verificarea de scurgeri pe W2 întreg se rulează pe workstation (W2 nu e în cloud) — programul îl dau eu, cifra o scrie Kronos.

## Blocaje / nevoie de Adrian
- Întrebare pentru centru (nu oprește lucrul): în datele de azi ale lui Kronos e deja text generat de alte modele — TinyStories (grupa `en`), fabule_ro, cod_instruct (`INVENTAR.md` §5). Eu nu le folosesc în nimic din ce predau; pentru datele vechi hotărăște centrul (sau Adrian).
- Nimic de la Adrian acum.
