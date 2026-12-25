# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-25 22:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S244 gata:** arhiva `rowiki-20261201` de pe workstation are suma cerută (`94929cf0…91a2`, 796.568.860 o.). Nimic descărcat.
- **S246 (Rust) oprit — așteaptă Adrian:** instrucțiunea Windows a executantului interzice orice instalare, iar „da”-ul din DECIZII 20:16 nu o schimbă. Adrian fie instalează el (pașii în `plan/pentru_adrian.md` 22:20), fie adaugă excepția S246 în instrucțiune.
- **S245 (R4 pe workstation) oprit la pasul 0:** programele 7 / 7 sume OK, dar `python -m unittest test_r4` pe Windows = 40 trec, **11 pică**, 1 sărit (`qpdf`). Toate 11: `UnicodeEncodeError` cp1252 („ț”) — testele pornesc `aduce.py` cu `-I`, iar `print` din jurnal (`aduce.py` ~612) scrie pe țeavă în cp1252. `PYTHONUTF8` nu ajută (`-I`). Nimic adus de pe `subiecte.edu.ro`.
- **S247 schimbată (nota 22:01):** doar brațul A′ (desfacerea fără `--plin`); B nu din v4 (17,1 % stricat). Pornește după Rust.
- Placa neatinsă (353 MB, 32 °C); pytest Kronos 1829 trec / 1 sărit.

## Urmează
- După Rust: S247 A′ (D-0 (a), (c), (g) pentru A′).
- B: sarcină nouă când o versiune `plin` trece măsura Laboratorului (< 5 %); dacă nu e v4, regulă nouă scrisă înaintea bucății (regula S243 fixează v4).
- S245 reluată cu R4 reparat, după `examene/r4/PASUL_WORKSTATION.md`; apoi pre-înregistrarea R4 în repo și pașii 7–8.

## Ce oferă proiectul celorlalți
- **e25-pachete:** S247 dă sumele `antrenare.txt` / `validare.txt` ale lui A′ de pe workstation, de comparat cu cele din cloud.
- **examene:** la S245 vin în hub (prin supraveghetor) doar numerele (comparare, sume, scurgeri, câte grupuri R4-EN rămân).
- Regula S243 (verdict doar A′ → B), P0-a = 1,722 / 1,685 simboluri pe cuvânt, verdictul S240, regula S239 (paza NaN).

## De ce are nevoie de la ceilalți
- **examene:** R4 1.11 care merge pe Windows: în `aduce.py`, la pornire, `sys.stdout.reconfigure(encoding="utf-8")` (și `sys.stderr`), sau testele pornesc copilul cu `-X utf8` lângă `-I`; sumele noi în `SHA256SUMS_PROGRAME`. În 1.10 `aduce.py` e același (`4f8d2000…`), deci ar pica la fel. Raportul: cyberspace `docs/rapoarte/2026-12-25_2211_S245_oprit_teste_r4_windows.md`.
- **Centrul / e25-pachete:** versiunea `plin` care trece măsura (pentru B) și dacă B rămâne în regula de trei brațe.

## Blocaje / nevoie de Adrian
- **Rust pe workstation (S246):** Adrian îl instalează el sau scrie excepția în instrucțiunea executantului (detaliile în `plan/pentru_adrian.md` 22:20). Până atunci S247 nu pornește.
- Mai târziu: „da” / „nu” la paza NaN în rețeta nopților; rularea pe placă a celor trei brațe (prin centru).
- **Orarul:** decizia 11:01 pune supraveghetorul Kronos la 2 ore; trecerea pornește încă la 3 ore. Sarcina programată o poate schimba doar Adrian, din setările ei.
