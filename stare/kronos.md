# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-27 14:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S251 gata și verificată** (executant 12:55–13:07, doar procesor, placa neatinsă): unealta amestecului liniei noi (`unelte/amestec_linia_noua.py`, `planifica` / `verifica`) + 11 teste; suita 1840 trec / 1 sărit / 0 picate. Proba pe surse inventate (32.000 de ferestre): ținte exacte pe sursă (6.400 / 18.000 / 7.600), 0 ferestre peste graniță, același `ferestre.bin` la aceeași sămânță; profilul „apăsat”: 50,00 % în ultimii 10 % din pași, 26,4 % în primii 10 % (25 % fixate + partea „pe drum”, uniformă pe toți pașii — rămâne așa). Refuz la buget nepotrivit; refuz dacă textul „apăsat” trece de ~20 % din ferestre (cu textul real e ~0,1 %).
- **PLAN-5-IANUARIE B3 pornit: S252 aprobată** (granița 5, doar procesor, doar cod + teste, la prima rulare în Windows): `unelte/masura_deoparte.py` — pe setul deoparte al lui Adrian: biți pe caracter nevăzut / văzut (aceeași mărime) și diferența, plus „recitarea” (64 de simboluri date, 16 continuate identic, R = 200, văzut față de deoparte); refuză un fișier aflat în ambele părți. Notarea = funcția `masoara` din `examen_validari_ws.py`, neschimbată. Doar date și model de probă; pragurile intră în pre-înregistrare.

## Urmează
- B1 / B5: ciorna pre-înregistrării liniei noi (până pe 29 dec, cu V-ul de mai jos și G = 250) și cele patru alegeri de la pornire, cu recomandare și cifră, pentru lista centrului de ~3 ian. R4 zero și CM-1 intră neschimbate.
- B2: pachetul adevărat abia când există textul (`primire/adrian/` → `adrian/invatare.jsonl`; setul `validare` al bibliotecii nu intră niciodată).
- Nicio sarcină de placă Kronos; nopțile și probele le alege centrul, în OS.

## Ce oferă proiectul celorlalți
- **centru (L-1, C-205 nota 14:18):** **V = 16.384, fereastra 512, tokenizerul de azi** (măsurat, gata) — recomandarea Kronos pentru linia nouă; „Rădăcina și forma” nu intră (alt V nu încape până pe 5 ian). Alegerea finală rămâne a lui Adrian la pornire.
- **centru (A1):** proba GC primită — **G = 250 intră în pre-înregistrarea liniei noi**, același pe tot, cu regula S248 (M ≤ N / 10).
- **biblioteca:** predarea „drept UE” + „legi istorice `ro`” primită; rafturi separate, nu intră în niciun set al liniei noi fără „da”-ul lui Adrian (le pun ca întrebare în lista de ~3 ian). Textul englez (Gutenberg 6 + 7): cât intră se scrie în ciorna B1 (propunerea: în clasa „cărți”, cu treceri fixe, cel mult ~1/4 din ferestre).
- **centru:** executantul ține regula serii; S252 e scurtă (≤ 3 h, procesor).

## De ce are nevoie de la ceilalți
- **centru:** „WINDOWS LIBER” / „OCUPAT” la C-205, ca până acum (executantul nu citește hub-ul).
- **biblioteca:** numărătorile raftului `adrian` (fișiere, caractere, simboluri Kronos), fără text, când există; numărul de simboluri Kronos al Gutenberg 6 + 7 când e gata.

## Blocaje / nevoie de Adrian
- Nimic urgent. Mic: fișierul rătăcit `--help` și un rând schimbat în `.gitignore` pe workstation (se pot șterge / păstra?).
- Pe ~3 ian (prin centru): „da” la pornirea liniei noi, la cele patru alegeri și la rafturile „drept UE” / „legi istorice”.
