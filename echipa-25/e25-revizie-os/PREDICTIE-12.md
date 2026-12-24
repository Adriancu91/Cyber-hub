# Predicția trecerii 11 (scrisă 2026-12-24 19:33, înainte de orice aplicare sau rulare)

OS `main` tot la `be9219b7` (nimic nou de cod). De citit: legarea nouă `note-examene` și `pachet` refăcut (integrator, 19:24).
1. Toate unsprezece legări (fără `memoria`) se aplică în ordine pe `be9219b7` cu `aplica-toate.sh --doar-aplica`: **DA** (LG-1 închis).
2. `cargo check` în `user/` după ele: 0 erori: **DA**.
3. `write_out` din `note-examene.rs` nu lasă `.part` pe niciun drum de eroare: **NU** — mă aștept la un drum (recitirea sau redenumirea
   picată) care lasă `.part` pe disc (mărunt).
4. Nimic cu pierdere de date în `note-examene` (scrie doar `--iesire`): **DA**.
5. Unealta `proba` (C-213), pe cererile de azi: va reda listele centrului; la DP va spune „refuzate pe S230”: **DA** pentru DP;
   mă aștept să găsesc cel puțin o deosebire de literă între cerere și lista centrului la una din cele patru cereri (**DA**).
