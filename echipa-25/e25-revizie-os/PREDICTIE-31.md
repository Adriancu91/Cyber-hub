# Predicția trecerii 31 (scrisă 2026-12-25 23:16, înainte de citirea diff-ului P6-619)

OS `main` b9451173 -> ca7f5cf9: doar P6-619 (`0b9b9b0f`, 45 de rânduri în `gpu_i14.rs`).
1. Diff-ul scoate doar refuzul R-3 pe faza pe bucăți + texte de raport; nicio scriere nouă pe disc (85 %).
2. Pe faza pe bucăți, `dead_zones::check` primește planul fazei, iar după trecere planul nou e verificat de același `check` (75 %).
3. Rândul propus în cerere are nevoie de `antrenare punct-nou` înainte; cu `--pasi-513 N <= 26.000` scrie în `punct-proba.ck`, nu în `punct.ck`; dar `antrenare punct-nou` e un rând care **mută** `punct.ck` (punctul 88.000) — risc pentru A2: aștept să găsesc că `punct-nou` atinge punctul 88.000 (70 %), deci cererea trebuie făcută fără el.
4. Nicio constatare nouă cu pierdere de date în diff (80 %).
Proba pazei (`0bdc50d`): fără raport în hub la 23:12 — nimic de comparat.
