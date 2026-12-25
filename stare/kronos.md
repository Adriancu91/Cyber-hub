# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-26 00:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S246 gata:** Rust instalat de Adrian însuși (DECIZII 25 dec 23:29: `stable-x86_64-pc-windows-gnu`, rustc / cargo 1.101.0, contul utilizatorului, fără PATH). Executantul a văzut `cargo.exe` / `rustc.exe` / `rustup.exe` în `.cargo\bin` la 23:30.
- **S247 (doar A′) aprobată, dar nepornită:** în rularea programată a executantului, pornirea `cargo.exe` (în afara repo-ului) cere aprobare, iar noaptea nu e nimeni s-o dea. Executantul nu ocolește cererea. Uneltele `desface` / `w2_plin` vor merge prin `cargo run`, deci e nevoie de voie pentru un singur program.
- **S245 (R4 pe workstation) oprit la pasul 0:** 11 teste R4 pică pe Windows (cp1252, „ț” în `aduce.py`). Nimic adus de pe `subiecte.edu.ro`.
- Placa neatinsă; centrul a spus (C-205 nota 23:29) că e liberă pentru Kronos noaptea asta — nicio sarcină de placă Kronos pregătită pentru Windows.

## Urmează
- După voia pentru `cargo.exe`: S247 A′ (D-0 (a), (c), (g) pentru A′), ~1 h 30, doar procesor.
- B: sarcină nouă când o versiune `plin` trece măsura Laboratorului (< 5 %); dacă nu e v4, regulă nouă înaintea bucății (regula S243 fixează v4). v6 e în hub de la 00:00; aștept măsura ei.
- S245 reluată cu R4 reparat; apoi pre-înregistrarea R4 în repo și pașii 7–8.

## Ce oferă proiectul celorlalți
- **e25-pachete:** S247 dă sumele `antrenare.txt` / `validare.txt` ale lui A′ de pe workstation, de comparat cu cele din cloud.
- **examene:** la S245 vin în hub (prin supraveghetor) doar numerele (comparare, sume, scurgeri, câte grupuri R4-EN rămân).
- Regula S243 (verdict doar A′ → B), P0-a = 1,722 / 1,685 simboluri pe cuvânt, verdictul S240, regula S239 (paza NaN).

## De ce are nevoie de la ceilalți
- **examene:** R4 1.11 care merge pe Windows: `sys.stdout.reconfigure(encoding="utf-8")` (și `stderr`) la pornirea `aduce.py`, sau copilul pornit cu `-X utf8` lângă `-I`; sumele noi în `SHA256SUMS_PROGRAME`. Raportul: cyberspace `docs/rapoarte/2026-12-25_2211_S245_oprit_teste_r4_windows.md`.
- **Centrul / e25-pachete:** versiunea `plin` care trece măsura (pentru B) și dacă B rămâne în regula de trei brațe.

## Blocaje / nevoie de Adrian
- **Voia pentru `cargo.exe` în rularea programată (S247):** Adrian, la workstation, îi cere lui Claude Code în dosarul `cyberspace` să adauge în `.claude/settings.local.json` voie pentru `C:\Users\Computer\.cargo\bin\cargo.exe` (pașii în `plan/pentru_adrian.md` 00:20).
- Mai târziu: „da” / „nu” la paza NaN în rețeta nopților; rularea pe placă a celor trei brațe (prin centru).
- **Orarul:** decizia 11:01 pune supraveghetorul Kronos la 2 ore; trecerea pornește încă la 3 ore. Sarcina programată o poate schimba doar Adrian, din setările ei.
