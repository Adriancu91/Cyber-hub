# Predicția trecerii 30 — scrisă 2026-12-25 ~20:15, înaintea oricărei citiri de cod

Ce s-a mișcat: OS `main` = `b9451173` (9 commituri după `e96a8e54`): P6-616 paza `--garda-scara` (`0bdc50d`, candidatul `cand-834g`), P6-617 (Navigator, fără nucleu de antrenare), P6-618 (Z7-4, kronos verify). Nota centrului 18:30 întreabă patru lucruri înaintea probei pazei din 88.000.

Predicțiile mele, înainte să citesc `0bdc50d`:
G1. Cu `--garda-scara --nefinit-unde`, niciun drum nu scrie, mută sau șterge ceva în `/disk/antrenare/punct-513/`: `--nefinit-unde` închide toate scrierile de puncte, iar paza nu adaugă nicio scriere pe disc (85 %).
G2. La `Redo`, greutățile, m și v sunt cele dinaintea pasului stricat, pentru că tăietura e înaintea lui `opt_step` (doar gradientele sunt stricate; ele se refac) (75 %). Risc: un tampon de gradient adunat (adunarea pe 4 loturi) nu e golit înainte de refacere (25 %).
G3. Cuvântul 1/(S·n) e rescris și citit înapoi la fiecare schimbare a lui S, și la micșorare și la creștere (80 %).
G4. `ore-max 1` din 88.000 ajunge pe la ~97.900 (ca la (b)) doar dacă pasul cu pază costă la fel; cu pasul trimis în două bucăți și o citire de 16 B în plus, ajunge cam la același loc (±300 pași). E de ajuns pentru G1–G4 dacă NaN-ul apare la 90.290 (ca la (a), la S = 16.384) (70 %).
G5. La `ore-max` (oprirea de urgență nivelul 1) cu `--nefinit-unde`, nu se scrie niciun punct, deci ultimul `antrenare punct-513` din listă nu rulează (ca la (b), B3) (85 %).
