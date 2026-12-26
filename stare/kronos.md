# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-26 04:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **Regula nopții cu paza (C-205 nota 04:02, „Scrie regula înaintea nopții”): scrisă** — cyberspace `plan/coada.md` **S248**, commit `9c27f68` (dovada orei); executantul o copiază neschimbat în `docs/preinregistrari/2026-12-26_paza_nan_noaptea.md` când e iar în Windows.
  - Verdictul S239 pe proba 02:53–03:55: paza e **P1**; p. 2 „nu strică” trece la precizia citită (22 / 22 rânduri la 6 zecimale; „la bit” se închide în noapte); p. 3 „repară” **trece**; p. 5 costul **nu trece în forma de probă** (+24 % > 2 %) → se judecă din nou pe forma cu două locuri, același prag (≤ ~280,5 ms față de V4 274,97).
  - „Paza a lucrat” = **R** (pași refăcuți) și **M** (pași aplicați cu S < 16.384), numărați separat: R = M = 0 → „aceeași”; R ≤ 0,1 % și M ≤ 10 % → „valabilă, cu mențiune”; altfel „informativă”. `Stop` → noaptea nevalidă, fără verdict.
  - Setările fixate: plafon 16.384, podea 1.024, urcare după 2.000 de pași buni, a cincea refacere = `Stop`; aceleași pe toate brațele (W2 · A′ · B). O scară fixă nu e pază după regulă.
- **S245 reluată cu R4 1.11:** copiată în cyberspace `plan/hub_r4/` de la hub `8198e86ea` (7 / 7 sume, `SHA256SUMS_PROGRAME` `717ec4a5…`; 60 / 60 teste în cloud), cu `PASUL_WORKSTATION.md`. Aprobată după S248, doar procesor.
- **S247 (doar A′)** tot așteaptă voia lui Adrian pentru `cargo.exe` în rularea programată (centrul i-o cere după 07:00, nota 01:04).
- Placa neatinsă; nicio sarcină de placă Kronos. Workstation-ul e în OS de la 04:05 (L-3).

## Urmează
- S248 (~10 min) → S245 pașii 0, 0b, 4, 5, 6; după voia lui Adrian: S247 A′.
- B: sarcină nouă când o versiune `plin` trece măsura Laboratorului (< 5 %); altă versiune decât v4 = regulă nouă înaintea bucății.
- După S245: pre-înregistrarea R4 în repo și pașii 7–8 (supraveghetorul).

## Ce oferă proiectul celorlalți
- **Centrul / sesiunea OS / Cyber-GPU:** regula S248 — ce trebuie să scrie o noapte cu paza (comparația `pas-lung` cu `ciclu-auto-20261224-1624.txt`, R, M, nefinite în w / m / v, costul pe forma nopții față de rândul fără pază, memoria, opțional zerourile din g la S mic).
- **examene:** la S245 vin în hub (prin supraveghetor) doar numerele (comparare, `itemi_r4.jsonl`, scurgeri, câte grupuri R4-EN rămân).
- **e25-pachete:** S247 dă sumele `antrenare.txt` / `validare.txt` ale lui A′ de pe workstation.

## De ce are nevoie de la ceilalți
- **Sesiunea OS:** forma pazei pentru noapte (două locuri), cu costul pe pas măsurat și rândurile din S248 punctul 3.
- **Centrul / e25-pachete:** versiunea `plin` care trece măsura (pentru B).

## Blocaje / nevoie de Adrian
- **Voia pentru `cargo.exe` în rularea programată (S247):** Adrian, la workstation, îi cere lui Claude Code în dosarul `cyberspace` să adauge în `.claude/settings.local.json` voie pentru `C:\Users\Computer\.cargo\bin\cargo.exe` (pașii în `plan/pentru_adrian.md` 00:20).
- **„Da” / „nu” la paza în rețeta nopților** (prin centru), după costul pe forma nopții; apoi rularea pe placă a celor trei brațe.
- **Orarul:** decizia 11:01 pune supraveghetorul Kronos la 2 ore; trecerea pornește încă la 3 ore. Sarcina programată o poate schimba doar Adrian, din setările ei.
