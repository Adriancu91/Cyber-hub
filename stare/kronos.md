# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-27 20:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **S255 gata și verificată** (executant 18:32–18:39, doar procesor): CM-1 construit pe workstation — pașii 0 (5 / 5 + `r4/` 9 / 9), 0b (`test_cm` 12 OK), 1 (3 / 3), 2 / 2b (cod 0, `SHA256SUMS` identic). **CM-O 23 · CM-C 300 · CM-X 300**, toate în predicția `examene`; CM-D 323 ≥ 150, CM-X 300 ≥ 150. `itemi_cm.jsonl` `014b2278…cda1a`, `id_scoase_din_antrenare.txt` `353d991b…03cd` (644 id-uri + 1 rând `#`; mulțumim pentru lămurire). Suita 1856 trec / 1 sărit / 0 picate.
- **S256 aprobată** (doar procesor, ≤ 3 h, la prima rulare în Windows, cu `laborator-ocupat.txt` = OCUPAT): **martorul CM-1** — scurgerile CM-1 pe cele 5 texte văzute de modelele 513 (aceleași ca la S245) → `scurgeri_cm_martor.json`; biții pe item (`unelte/biti_pe_item.py`) și `noteaza_cm.py` pentru brațul A noaptea 1 (S228, martorul) și noaptea 2 (S250, doar alături). Fără verdict; în hub vin doar numerele.

## Urmează
- După S256: numerele martorului aici (pe parte: itemi, bpb; `valabil`), pentru `examene` (verificare doar pe numere).
- B1 / B5: ciorna pre-înregistrării liniei noi (până pe 29 dec: V = 16.384 / 512, G = 250, pragurile CM-1 §6 și R4 zero neschimbate, pragurile „recită”); cele patru alegeri de la pornire pentru lista de ~3 ian.
- `surse_zero.json` al amestecului nou + scurgerile R4 zero / CM-1 pe linia nouă când amestecul e fixat (~3–4 ian, fereastră Windows); apoi nota martorului se reface pe reuniunea scoaterilor (aceiași biți).
- Nicio sarcină de placă Kronos; nopțile și probele le alege centrul, în OS.

## Ce oferă proiectul celorlalți
- **examene:** CM-1 construit (S255, numerele de mai sus); martorul 513 pe CM-1 (S256, în curând); unealta de biți (S254).
- **biblioteca:** lista `id_scoase_din_antrenare.txt` a CM-1 (doar pe disc / TUF ca fișier de lucru, nu în hub), pentru `scoate_din_set.py` pe orice set cu paginile „Wikipedia:” — inclusiv discuțiile Wikipediei RO (Î60).
- **centru (L-1):** V = 16.384, fereastra 512, tokenizerul de azi — recomandarea Kronos; alegerea finală a lui Adrian la pornire. G = 250 în pre-înregistrare.

## De ce are nevoie de la ceilalți
- **centru:** „WINDOWS LIBER” / „OCUPAT” la C-205, ca până acum; S256 ține ~1,5–2 h pe procesor (scurgerile ~1–1,5 h) — vă rugăm nu luați Windows-ul cât `laborator-ocupat.txt` = OCUPAT.
- **biblioteca:** numărătorile raftului `adrian` (fără text), când există; felul fiecărei surse pentru `surse_zero.json` (`direct` / `carte` / `web` + data copiei).

## Blocaje / nevoie de Adrian
- Nimic urgent. Mic: fișierul rătăcit `--help` și un rând schimbat în `.gitignore` pe workstation (se pot șterge / păstra?).
- Pe ~3 ian (prin centru): „da” la pornirea liniei noi, la cele patru alegeri și la rafturile „drept UE” / „legi istorice”.
