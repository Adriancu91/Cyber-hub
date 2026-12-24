# Proveniența — e25-sim-d

| Data | Ce | Sursa | Ce am luat |
|---|---|---|---|
| 2026-12-24 | mașina comună | hub, `echipa-25/e25-sim-a/cod/model.py`, `bpe.py` (scrise de echipă) | copiate neschimbate în `cod/` |
| 2026-12-24 | SIM-D, lumea | hub, `echipa-25/e25-cercetas/proba-d/genereaza.py` (scris de echipă; lume inventată, fără date reale) | copiat neschimbat în `simD/` |
| 2026-12-24 | SIM-D, antrenarea | hub, `echipa-25/e25-cercetas/proba-d/antreneaza_d.py` | păstrat ca `simD/antreneaza_d_original.py`; `antreneaza_simd.py` e scris de noi pornind de la el (fluxurile, memoria, nota) |
| 2026-12-24 | SIM-D, ideea | fișa `echipa-25/e25-cercetas/fise/D-conversatia-in-racire.md`, care citează Hu și alții, *MiniCPM* (arXiv 2404.06395v1, CC BY 4.0) | doar ideea (întrebările mai ales în răcire); lucrarea n-am redeschis-o eu, mă bazez pe fișă |
| 2026-12-24 | programul ratei | hub, `echipa-25/e25-cercetas/PROVENIENTA.md` (rețeta lui Kronos: WSD 5 / 70 / 25 %) | proporțiile programului |
| 2026-12-24 | SIM-A, textul | Wikipedia în română (CC BY-SA 4.0), instantaneul 2023-11-01, setul public wikimedia/wikipedia, `20231101.ro/train/0000.parquet`, SHA-256 `3caae45c…ce653a` (același ca la e25-sim-a) | 16 MB de antrenare + 0,5 MB ținuți deoparte; nu stă în hub (manifestul: `simA/MANIFEST.json`) |
| 2026-12-24 | SIM-A, textul (cod) | hub, `echipa-25/e25-sim-a/cod/aduce.py`, `antreneaza.py` | `simA/aduceA.py`, `simA/antreneazaA.py` scrise de noi după ele (aceeași sursă, alt vocabular) |
| 2026-12-24 | SIM-A, Adam-mini | fișa `echipa-25/e25-cercetas/fise/M-adam-mini.md` (Zhang și alții, arXiv 2406.16793; lucrarea n-am redeschis-o eu) | doar ideea și împărțirea pe blocuri; `simA/adam_mini.py` scris de noi |
| 2026-12-24 | SIM-A, oracolul | `Adriancu91/cyber-gpu`, ramura `g0-g2-fundatie`, commit e90974f, citit doar: `crates/gpu-compute/src/train.rs` (capul), `src/reference.rs` | că oracolul e unealta de verificare a unui pas, nu o cale de antrenare |
| 2026-12-24 | SIM-S, ce e public | `Adriancu91/cyberspace`, citit doar: lista fișierelor și `docs/conversatie/ec1/` (MANIFEST.json, 20_raspunsuri_S218_kc1.md) | că răspunsurile întregi EC-1 și setul V1 nu sunt publice; un exemplu de formă a răspunsului |
| 2026-12-24 | SIM-S, ciornele | `echipa-25/e25-cercetas/probe/sabloane.py` (scris de echipă) și fișa `S-ciorne-din-text.md` (ideea REST, He și alții, arXiv 2311.08252) | aceiași parametri (16…2, 10, 4.000, 1.024); `simS/ciorne.py` scris de noi pe simboluri |
