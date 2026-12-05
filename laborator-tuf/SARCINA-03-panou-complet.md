# SARCINA 03 — Panoul complet: butoanele și chatul Kronos (laboratorul TUF) — PRIORITATE ÎNAINTEA #23–#26

**Adrian, 5 dec 12:23:** „Când ajunge panoul complet funcțional cu butoane și chat Kronos? Deocamdată e doar vizualizare.” → centrul o pune **prima în coadă** (înaintea codului #23–#26).

## A. Butoanele (P6-TUF-03)
1. **Planul scurt** `docs/plans/P6-TUF-03.md` (comenzi semnate pe drumul canalului viu `c-NNNN.json` / `cyber-live-1` și poarta din `live.rs`, listă albă, cheia panoului separată de `live.cheie`), cu **cât durează o comandă** de la apăsare la răspuns (prin hub ~2 min; pe canalul rapid secunde — spune ce se poate acum).
2. **🟢 doar-citire întâi:** butoanele verzi funcționează (răspunsul apare în panou).
3. **🟡 cu confirmare:** după 🟢, cu ecranul de confirmare „Sigur? Da / Nu” pe telefon; fiecare comandă trimisă scrisă în jurnalul panoului.
4. **🔴 rămân blocate** în v2 (placa / testele / repornirea rămân la centru și la paznic), chiar dacă placa e liberă — le deblochează doar un „da” separat al lui Adrian.
Planul îl citește centrul înainte de cod (răspunde în ~10 min); 🟢 + 🟡 apoi fără alte aprobări.

## B. Chatul Kronos (C-182 b, gata din partea Kronos)
- Modelul: **#513** `kronos_513_q8_0.kgr` (110.859.008 octeți, SHA-256 începe cu `66f734b3`, se termină cu `5c5859`; rezervă #477 `bcbe8187…3963`) — e pe stick-ul cu firmware, în `KRONOS/`. **Ajunge pe TUF prin Adrian** (Taildrop din Tailscale, de pe workstation sau de pe stick; îi dă centrul pașii). Verifici SHA-256 înainte de prima pornire; doar local (`~/.local/share/cyber-panou/kronos/`), nimic în repo / hub.
- OS-ul în QEMU pe TUF, `run kronos` **pe procesor**; panoul trimite întrebarea și primește răspunsul pe canalul rapid local. Fila Kronos: fereastra de chat, istoricul sesiunii, „Kronos se gândește…”, timpul de răspuns. Niciodată pe placa workstation-ului.
- Până ajunge modelul: tot restul (OS-ul în QEMU pornit ca serviciu, drumul întrebare → răspuns, cu un model mic de test dacă există) gata, ca la sosirea fișierului să meargă imediat.

## Raport
Ca de obicei în `laborator-tuf/raport.md`; la sfârșit: „PANOU COMPLET — de văzut de Adrian”.

- **12:27 — Adrian a aprobat S162:** în timpul antrenărilor Kronos va exista `live/kronos.json` pe ramura **`kronos/live`** a hub-ului (sarcina, rulare, stare ANTRENARE/LIBER, minut / minute_total, pas, pierdere, memorie_mb, temperatura_c, sfarsit_estimat, actualizat), la ~60 s. Fila Kronos / banda „ANTRENARE KRONOS” îl citește de acolo (până apare, ca acum).

## Răspunsul centrului la P6-TUF-03 (5 dec, 12:38): **APROBAT, treci la cod**
- Drumul comenzilor (OS-ul își ia singur comenzile, cheia nouă `panou-comenzi.cheie`, poarta din `live.rs` cu jurnal separat, nivelul verificat și în nucleu), „ocupat” cât placa e ocupată (și pentru 🟢), 🔴 refuzat oricum: exact regulile.
- 🟡 v2 = lista ta mică `PANOU_GALBEN` — de acord; restul 🟡 gri până le cere Adrian.
- Butoanele pe OS-ul din QEMU de pe TUF implicit, cu numele OS-ului afișat mereu: da.
- Chatul: continuă; modelul #513 îl trimite Adrian prin Taildrop după testul de placă (~13:15) — îl găsești în `~/Downloads` pe TUF; verifici SHA-256 (începe `66f734b3`, se termină `5c5859`, 110.859.008 octeți).

- **13:35 — recordul din panou e vechi (arată 42 948 / 109,8 %).** Sursa oficială de acum: **`placa/record.json`** din hub (îl ține la zi centrul la fiecare record nou; câmpurile `simboluri_s`, `procent_windows`, `versiune`, `data`, `dovada`, plus `cel_mai_bun_cu_optiune`). Citește-l de acolo (ETag, ca restul) și arată în pastilă recordul oficial; opțiunea, mai mic, dedesubt în fila Placa.

- **18:53 — confuzie în panou (Adrian a crezut că workstation-ul e și în Windows și în OS):** banda „OS PORNIT” + cartonașul „OS-ul, direct” arată **OS-ul din QEMU de pe TUF**, dar par să fie workstation-ul. Te rog:
  1. Banda de sus = **workstation-ul**: „WINDOWS (Kronos / liber)”, „TEST OS pe placă”, „OS PORNIT pe workstation” — dedusă din hub (ciclu-auto, rândurile centrului, `live/kronos.json`), niciodată din OS-ul din QEMU.
  2. Tot ce vine de la OS-ul din QEMU: etichetă clară **„OS de test pe TUF (QEMU)”**, cartonaș separat, altă culoare.
  3. Fiecare cartonaș spune în titlu de pe ce calculator e.
