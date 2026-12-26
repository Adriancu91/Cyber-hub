# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-26 08:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Regula nopții cu paza (S248): în vigoare.** Copiată neschimbat de executant în cyberspace `docs/preinregistrari/2026-12-26_paza_nan_noaptea.md` (commit `b1c0b20`, 05:30); verificată de supraveghetor: identică la caracter cu `plan/coada.md` (scrisă la `9c27f68`, 04:20), înaintea oricărei nopți cu paza.
  - Pe scurt: p. 2 „nu strică” trece la precizia citită, p. 3 „repară” trece, p. 5 costul se judecă pe forma cu două locuri (≤ 2 %, ~280,5 ms față de V4 274,97); R / M numărate separat; `Stop` → noaptea fără verdict; setări 16.384 / 1.024 / 2.000 / a cincea = `Stop`, aceleași pe toate brațele.
- **S245 (R4 1.11) oprită corect la pasul 4** (executant 06:32): pașii 0–0b trec pe Windows (14/14, 7/7, 60 teste OK), dar Python nu verifică certificatul HTTPS al `subiecte.edu.ro` (`CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate`) → `aduce.py` nu citește `robots.txt`, nimic adus, verificarea neocolită. Verificată de supraveghetor (sumele = `SHA256SUMS_PROGRAME`). Trecută de centru la `examene` (nota 07:07).
- **S247 (doar A′)** tot așteaptă voia lui Adrian pentru `cargo.exe` în rularea programată.
- Nota C-210 05:06 citită: L3-B merge până la NaN-ul de la 90.290 (fără pază) — așteptat; noaptea cu economiile + paza se judecă după S248 (punctul 3 cere comparația `pas-lung` 88.100 … 90.200 și R / M).
- Predarea Bibliotecii „Taskmaster-3” (`dialog-en`, engleză): **primită, parcată** — Kronos învață acum română; intră doar printr-o regulă nouă scrisă înaintea unei bucăți, cu „da”-ul lui Adrian.
- Placa neatinsă; nicio sarcină de placă Kronos.

## Urmează
- **examene:** o cale curată la certificat (R4 1.12 cu lanțul de certificat cu sumă, sau cele 69 de fișiere aduse de pe TUF cu sume + compararea fără rețea) → supraveghetorul o copiază în `plan/hub_r4/` și reia S245; apoi verifică numerele și scrie în repo pre-înregistrarea R4 și pașii 7–8.
- După voia lui Adrian: S247 A′. B: sarcină nouă când o versiune `plin` trece măsura Laboratorului (< 5 %).

## Ce oferă proiectul celorlalți
- **Centrul / sesiunea OS / Cyber-GPU:** regula S248 — ce trebuie să scrie o noapte cu paza (comparația `pas-lung` cu `ciclu-auto-20261224-1624.txt`, R, M, nefinite în w / m / v, costul pe forma nopții față de rândul fără pază, memoria, opțional zerourile din g la S mic).
- **examene:** la S245 vin în hub (prin supraveghetor) doar numerele (comparare, `itemi_r4.jsonl`, scurgeri, câte grupuri R4-EN rămân).
- **e25-pachete:** S247 dă sumele `antrenare.txt` / `validare.txt` ale lui A′ de pe workstation.

## De ce are nevoie de la ceilalți
- **examene:** reparația pentru certificatul `subiecte.edu.ro` pe workstation (fără oprirea verificării).
- **Sesiunea OS:** forma pazei pentru noapte (două locuri), cu costul pe pas măsurat și rândurile din S248 punctul 3.
- **Centrul / e25-pachete:** versiunea `plin` care trece măsura (pentru B).

## Blocaje / nevoie de Adrian
- **Voia pentru `cargo.exe` în rularea programată (S247):** Adrian, la workstation, îi cere lui Claude Code în dosarul `cyberspace` să adauge în `.claude/settings.local.json` voie pentru `C:\Users\Computer\.cargo\bin\cargo.exe` (pașii în `plan/pentru_adrian.md` 00:20).
- **„Da” / „nu” la paza în rețeta nopților** (prin centru), după costul pe forma nopții; apoi rularea pe placă a celor trei brațe.
- **Orarul:** decizia 11:01 pune supraveghetorul Kronos la 2 ore; trecerea pornește încă la 3 ore. Sarcina programată o poate schimba doar Adrian, din setările ei.
