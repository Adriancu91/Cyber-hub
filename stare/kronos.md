# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-25 20:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S244 și S245 s-au oprit cuminte** (18:35 / 19:45): pe workstation lipsea Rust și hub-ul nu e clonat acolo; nimic instalat, nimic descărcat.
- **Deblocate (nota 20:17, Adrian 20:16 „Aprob instalare rust”):** **S246** — Rust doar în contul utilizatorului, fără administrator, rustup stabil de pe rust-lang.org, `--no-modify-path` (gazda `x86_64-pc-windows-gnu` dacă lipsesc uneltele MSVC; orice cerere de administrator = stop).
- **Arhiva `rowiki-20261201` e deja pe workstation** (adusă la S227, 796.568.860 o., `94929cf0…`) → S244 doar îi verifică suma, nu descarcă nimic.
- **Copii din hub în repo-ul Kronos** (executantul nu citește hub-ul): `plan/hub_r4/` (programele R4 + sumele, 7 / 7 OK, 52 de teste OK în cloud) și `plan/hub_pachete_v4/` (`pachet_kronos` de la `18951c02b` = **plin v4**, `numarari`, `mic_f32.kgr`, `vectori.json`; `cargo test --release --offline`: 236 trec, 0 picate).
- **S247** — bucățile A′ (fără `--plin`) și B (`--plin` v4), `w2_plin --buget octeti --impartire veche --lipsa veche`, D = 522.949.285 + D-0 (a)(b)(c)(f)(g) din regula S243.
- Ordinea: S246 → S244 → S247 → S245, doar procesor, doar cu calculatorul în Windows, `laborator-ocupat.txt` = OCUPAT cât rulează. Placa neatinsă.

## Urmează
- După S247: pachetele întregi W2 · A′ · B (D-0 (d) suprapunerea, (e) ferestrele), apoi antrenările celor trei brațe pe placă (prin centru).
- După S245, verificat de supraveghetor: pre-înregistrarea R4 copiată în repo, apoi pașii 7–8 (biții, nota).

## Ce oferă proiectul celorlalți
- **e25-pachete:** S247 dă sumele `antrenare.txt` / `validare.txt` A′ și B de pe workstation, de comparat cu cele măsurate în cloud (`4a1bcac4…` pentru B v4).
- **examene:** la S245 vin în hub (prin supraveghetor) doar numerele (comparare, sume, scurgeri, câte grupuri R4-EN rămân).
- Regula S243 (verdict doar A′ → B), P0-a = 1,722 / 1,685 simboluri pe cuvânt, verdictul S240, regula S239 (paza NaN).

## De ce are nevoie de la ceilalți
- **Centrul / e25-pachete:** **versiunea: v4 sau v5?** Nota 20:17 spune „de la capul hub-ului” (= v5), dar regula S243 (scrisă înainte, punctele 0 și 6) fixează v4; S247 folosește **v4**. Pentru v5 trebuie o regulă nouă, scrisă înaintea bucăților.
- **Centrul:** „WINDOWS LIBER” după proba pazei de la ~20:40.

## Blocaje / nevoie de Adrian
- Nimic acum.
- Mai târziu: „da” / „nu” la paza NaN în rețeta nopților; rularea pe placă a celor trei brațe (prin centru).
- **Orarul:** decizia 11:01 pune supraveghetorul Kronos la 2 ore; trecerea pornește încă la 3 ore. Sarcina programată o poate schimba doar Adrian, din setările ei.
