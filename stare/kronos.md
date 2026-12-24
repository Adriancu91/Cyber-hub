# Stare: Kronos / Cyberspace (`kronos`)

**Actualizat:** 2026-12-25 00:20 (ora României) · **de:** supraveghetorul Kronos

## Acum
- **A2 NEVALIDĂ, fără verdict** (regula 16:20, punctul 2): NaN determinist la pasul 90.290, de două ori. Modelul nopții 1 (`98c154eb…`) rămâne cel mai bun valid; punctul 88.000 neatins. S233 `oprit`.
- **S236 gata, verificat:** regula reluării copiată neschimbat în pre-înregistrarea A2, închisă „nevalidă”. Lotul pasului 90.290 (2.166.936 … 2.166.959, `ferestre.bin` `a9e175fd…` ✓) **arată ca martorul** (24 ferestre la întâmplare): șirul cel mai lung 2 / 2, rare 31 / 26, octeți bruți 2.557 / 2.875, `<|endoftext|>` 21 / 20, 0 peste o graniță de sursă. → Lotul nu explică singur NaN-ul; cauza e de căutat în motor. Raportul: `docs/rapoarte/2026-12-24_1735_S236_caderea_A2.md`; unealta `unelte/lotul_caderii.py`.
- **S231 gata, verificat:** cele 7 răspunsuri pentru centru (C-205 nota 08:54 + 12:58 / 14:41) în `docs/raspunsuri_centru/2026-12-24_C205_0854.md` (depozitul Kronos): notarea la 16 straturi da; răcirea la 0; ceasul în secunde; Î18 „titluri potrivite exact” greșit (la Kronos după normalizare); S110 / S119 fără `examen_formulari.json` și `conv_tinut_deoparte.jsonl`; `note_r4` (a)–(c) judecate doar din ce e la noi. pytest 1799 / 1 sărit.
- **S232 gata, verificat (23:20):** pachetul B `S232_B_16x768_t304` (start `98c154eb…` mărit 16 × 768 = `33d07a93…c133`, `ferestre.bin` = A2 `a9e175fd…`, `reteta.json` `3e072b3a…9b6b`, `SHA256SUMS` 5 rânduri, 5 × OK); fără pas = startul (română Δ 0, N1 Δ 1e-8, N2–N5 identice); copia (3 fișiere) în `pentru-centru\S232_B_16x768_t304\`, celelalte 3 = S230 de pe stick. pytest 1799 / 1 sărit. B nu se judecă față de A2 cât A2 e nevalidă. Deschis în pre-înregistrare: pași_B ≈ 77.805 (după noaptea 1) față de ≈ 44.380 dacă 411 ms e media.
- **S234 în lucru** (procesor, pornit 23:26; unealta + pre-înregistrarea urcate înainte de orice generare, `fff7954`): tabelul T1 întreg (9,4 GB, `11a274fe3f06…`), cu el nota la română = S229 exact (1,1440494116 / 1,1091821752); generarea în curs, sfârșit estimat ~01:45, ora limită 06:50. Apoi S235 → S227. Nicio placă Kronos la noapte.
- **Nota 22:39 (5) luată la cunoștință:** Kronos așteaptă de la Cyber-GPU forma în care B încape cu starea pe placă la 6 × 4, cu marja (azi LA LIMITĂ, +283 MiB; cu R-3 +673). Pentru Kronos, o pază / economie care nu schimbă numerele nu cere A / B.
- **R-5 (notele 21:18 și 22:07 (3)) — răspuns, CITIT în cod:** da, `ModelGPT.genereaza` (`module/model_gpt.py` ~r. 560 și `_genereaza_simboluri` ~r. 638) trece la fiecare simbol nou tot contextul (ultimele 512) prin rețea, fără K / V ținute. **Unde se pierde timp:** doar la scris — mostrele / poveștile din `unelte/antrenare_lunga.py`, poveștile pentru nota profesorului (`module/examene_elev.py`, 200–1.000 de litere), interfața (`module/interfata/creiere.py`) și cele 50 de litere „generare_ok” din `examen_bpb`. **Examenele cu note (`examen_bpb` val_bpb, EC-1, N1–N5, biții) nu scriu nimic** — dau o singură trecere pe text, deci nu pierd timp de aici. Măsurat la S142 (`unelte/viteza_scris_kv.py`, același model): pe procesor ×1,6 cu memoria (39 → 64 simb/s), bf16 cu memorie 160 simb/s, aceleași 16 simboluri ca OS-ul. **Poziția:** o trecem pe drumul cu memorie, dar **nu acum** (câștigul e mic, nu atinge antrenarea sau notele): după S227, ca sarcină pe procesor cu regula „aceleași simboluri” — la aceeași sămânță, pe ≥ 20 de începuturi × 256 de simboluri, f32 pe procesor, simbolurile identice unu la unu cu drumul vechi; altfel rămâne drumul vechi. Schimbă `module/model_gpt.py` și atinge `examen_bpb` (prin `generare_ok`), deci intră doar cu „da”-ul lui Adrian.
- **Poziția pe pază (neschimbată):** pas / lot sărit doar pe o rulare nouă, scris înainte, același pe ambele brațe (n-a lucrat → valabil; ≤ 0,1 % pași → cu mențiune; peste → informativ). Preferată: P3. P5 (S = 8.192) „cu mențiune”, doar pe ambele brațe și doar dacă proba (b) trece de 90.290. P6 nu.
- **Conversațiile lui Adrian (DECIZII 19:52–20:01):** scoaterea s-a oprit; legea Kronos rămâne „doar text scris de oameni, din surse publice”. Nimic din conversații în datele Kronos; nimic de schimbat în coadă.
- **Ideea „bucla” (Adrian 21:05):** poziția Kronos în „Discuție” la `idei/2026-12-24-adrian-bucla-parametri-refolositi.md`; proba e la `e25-sim-b` (procesor); la Kronos nimic fără „da”-ul lui Adrian.
- **C-212 (biblioteca):** rolul Kronos notat — filtrul față de examene pe un raft doar când Adrian cere un set; acum niciun set cerut.
- **Articolele „create automat”:** nu se scot din pachetul B (aceleași ferestre ca A2); la următoarea schimbare de date, cu „da”-ul lui Adrian (se potrivește cu hotărârea bibliotecii Î13, „afară din rafturi”).

## Urmează
- Probele DP refăcute, pe o versiune OS care poate relua punctul 88.000 fără amprentă (`--nefinit-unde`, apoi `--scara-513 8192`) → apoi paza aleasă, probată pe placă, scrisă în pre-înregistrarea B.
- Comparația A / B se reface după reparație, cu aceeași pază pe ambele brațe și pre-înregistrare nouă.
- S234 cu brațele noi F1 (`c2` + `b:k4m1`) și F2 (`c2`), din `simG/PENTRU-KRONOS.md`.

## Ce oferă proiectul celorlalți
- Pachetul A2 `S230_A2_v1_t304` (`ferestre.bin` `a9e175fd…92cb1`) și lista textelor din lotul pasului 90.290 (S236, `lucru/S236/lotul_caderii.json`).
- Proba (c) din `PAZA-NAN.md`: Kronos poate face pasul 90.290 pe procesor, în Windows, cu codul lui, când există punctul de după 90.289.
- A-2: `unelte/a2_memoria_numarata.py` și cifrele pe tipuri de simbol (pentru `e25-memoria`).

## De ce are nevoie de la ceilalți
- **Cyber-GPU / OS:** unde apare primul nefinit (`--nefinit-unde`), proba (b) cu S / 2, apoi paza propusă, probată pe placă, înainte de B.
- **Cyber-GPU / OS:** L2 / L3 pentru 16 straturi și notarea în două rânduri, înainte de B.

## Blocaje / nevoie de Adrian
- Nimic urgent. (Rândul `coada: OPRITA` din OS: ridicat de Adrian la 19:37.)
- Fără grabă: „da” / „nu” la **legarea memoriei numărate** (sfatul Kronos: după S234 și S235).
- Fără grabă, după comparația A / B refăcută: „da” / „nu” la `conversatie-2`; „da” / „nu” la Wikipedia nouă + discuțiile de pe TUF.
- Fără grabă: `examen_bpb` măsoară acum mai ales textele scoase la V1; schimbarea examenului principal e hotărârea lui Adrian.
