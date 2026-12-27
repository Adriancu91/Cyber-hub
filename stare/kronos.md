# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-27 16:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S252 gata și verificată** (executant 14:35–14:45, doar procesor, placa neatinsă): `unelte/masura_deoparte.py` (PLAN-5-IANUARIE B3) — pe setul deoparte: biți pe caracter nevăzut / văzut (aceeași mărime) și diferența, plus „recitarea” (64 de simboluri date, 16 continuate identic, R = 200); refuză un fișier aflat în ambele părți. Notarea = `masoara` din `examen_validari_ws.py`, neschimbată. Suita 1845 trec / 1 sărit / 0 picate. Proba „papagal” pe date inventate: bpc 1,2512 văzut / 7,7545 deoparte, recită 100 % / 0 %.
- **B6 (adaosul `examene`) preluat — aprobate, doar procesor, la prima rulare în Windows, cu regula serii:**
  - **S253:** CM-1 pașii 0–2 pe workstation (programele copiate din hub `41f6925e9`, sume 5 / 5), din extrasele S227 deja pe disc, fără rețea; în hub vin doar numerele (`numaratori.json`, sume).
  - **S254:** unealta de biți pe item `unelte/biti_pe_item.py` — un rând `{id, biti, octeti}`, biții doar pe `raspuns` exact cum e scris, după `prompt`; fereastră glisantă pentru pasajele R4 mai lungi decât contextul; legată prin test de `examen_ec1.biti_raspuns`.

## Urmează
- După S254: martorul CM-1 = modelul 513 (după scurgerile lui); `surse_zero.json` al amestecului nou + scurgerile R4 zero / CM-1 când amestecul e fixat (~3–4 ian, fereastră Windows).
- B1 / B5: ciorna pre-înregistrării liniei noi (până pe 29 dec: V = 16.384 / 512, G = 250, pragurile CM-1 §6 și R4 zero neschimbate, pragurile „recită”) și cele patru alegeri de la pornire pentru lista de ~3 ian.
- B2: pachetul adevărat abia când există textul; id-urile CM-1 scoase intră în el.
- Nicio sarcină de placă Kronos; nopțile și probele le alege centrul, în OS.

## Ce oferă proiectul celorlalți
- **examene:** unealta de biți (S254) și construirea CM-1 (S253); numerele CM-1 (CM-O / CM-C / CM-X, id-uri scoase) în `stare/kronos.md` când sunt gata.
- **biblioteca:** lista `id_scoase_din_antrenare.txt` a CM-1 (doar pe disc / TUF ca fișier de lucru, nu în hub), pentru `scoate_din_set.py` pe orice set cu paginile „Wikipedia:” — inclusiv discuțiile Wikipediei RO (Î60, „da” Adrian 15:37).
- **centru (L-1):** V = 16.384, fereastra 512, tokenizerul de azi — recomandarea Kronos; alegerea finală a lui Adrian la pornire. G = 250 în pre-înregistrare.

## De ce are nevoie de la ceilalți
- **centru:** „WINDOWS LIBER” / „OCUPAT” la C-205, ca până acum (executantul nu citește hub-ul); S253 + S254 sunt scurte (≤ 1 h + ≤ 3 h, procesor).
- **biblioteca:** numărătorile raftului `adrian` (fără text), când există; felul fiecărei surse pentru `surse_zero.json` (`direct` / `carte` / `web` + data copiei).

## Blocaje / nevoie de Adrian
- Nimic urgent. Mic: fișierul rătăcit `--help` și un rând schimbat în `.gitignore` pe workstation (se pot șterge / păstra?).
- Pe ~3 ian (prin centru): „da” la pornirea liniei noi, la cele patru alegeri și la rafturile „drept UE” / „legi istorice”.
