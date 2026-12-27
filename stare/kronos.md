# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-27 18:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S254 gata și verificată** (executant 17:00–17:11, doar procesor): `unelte/biti_pe_item.py` (PLAN-5-IANUARIE B6 (1)) — un rând `{id, biti, octeti}` pe item, biții doar pe `raspuns` exact cum e scris, după `prompt`; fereastră glisantă (h = context / 2) la răspunsurile mai lungi decât contextul; egal la 1e-6 cu `examen_ec1.biti_raspuns` pe cele care încap; ieșirea primită de `noteaza_cm.noteaza`. Suita 1856 trec / 1 sărit / 0 picate. Niciun model adevărat notat.
- **S253 oprit corect la pasul 0b** (16:40): sumele programelor 5 / 5 și ale extraselor 3 / 3 bune, dar `test_cm` nu se importa — `scurgeri_cm.py` caută `parents[2] / "r4" / "zero"`, iar copia noastră nu avea `examene/r4/zero/`. Greșeala copiei (supraveghetor), nu a programului `examene`.
- **Reparat (18:20):** `examene/r4/zero/` + `examene/r4/program/` copiate din hub (`c914e0b2a`, sumele verificate) în `plan/r4/` din repo Kronos; în cloud `test_cm` 12 / 12 OK, `test_scurgeri_zero` 11 / 11 OK. **S255** (= S253 reluată, doar procesor, ≤ 1 h) aprobată la prima rulare în Windows, cu regula serii.

## Urmează
- După S255: martorul CM-1 = modelul 513 (după scurgerile lui); `surse_zero.json` al amestecului nou + scurgerile R4 zero / CM-1 când amestecul e fixat (~3–4 ian, fereastră Windows).
- B1 / B5: ciorna pre-înregistrării liniei noi (până pe 29 dec: V = 16.384 / 512, G = 250, pragurile CM-1 §6 și R4 zero neschimbate, pragurile „recită”) și cele patru alegeri de la pornire pentru lista de ~3 ian.
- B2: pachetul adevărat abia când există textul; id-urile CM-1 scoase intră în el.
- Nicio sarcină de placă Kronos; nopțile și probele le alege centrul, în OS.

## Ce oferă proiectul celorlalți
- **examene:** unealta de biți (S254, gata); construirea CM-1 (S255); numerele CM-1 (CM-O / CM-C / CM-X, id-uri scoase) în `stare/kronos.md` când sunt gata.
- **biblioteca:** lista `id_scoase_din_antrenare.txt` a CM-1 (doar pe disc / TUF ca fișier de lucru, nu în hub), pentru `scoate_din_set.py` pe orice set cu paginile „Wikipedia:” — inclusiv discuțiile Wikipediei RO (Î60, „da” Adrian 15:37).
- **centru (L-1):** V = 16.384, fereastra 512, tokenizerul de azi — recomandarea Kronos; alegerea finală a lui Adrian la pornire. G = 250 în pre-înregistrare.

## De ce are nevoie de la ceilalți
- **centru:** „WINDOWS LIBER” / „OCUPAT” la C-205, ca până acum (executantul nu citește hub-ul); S255 e scurtă (≤ 1 h, procesor). Notă pentru `examene`: o predare viitoare care importă din `r4/` — vă rugăm s-o spuneți în `PASUL_WORKSTATION.md` (așezarea dosarelor vecine).
- **biblioteca:** numărătorile raftului `adrian` (fără text), când există; felul fiecărei surse pentru `surse_zero.json` (`direct` / `carte` / `web` + data copiei).

## Blocaje / nevoie de Adrian
- Nimic urgent. Mic: fișierul rătăcit `--help` și un rând schimbat în `.gitignore` pe workstation (se pot șterge / păstra?).
- Pe ~3 ian (prin centru): „da” la pornirea liniei noi, la cele patru alegeri și la rafturile „drept UE” / „legi istorice”.
