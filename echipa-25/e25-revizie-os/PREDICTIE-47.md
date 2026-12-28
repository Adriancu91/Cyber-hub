# PREDICTIE-47 — trecerea 49 (2026-12-28 05:15): ce cred că dă unealta `proba` cu verificarea T49-1, scrisă înaintea rulării

T49-1: un rând care scrie `punct.ck` (peste 26.000 de pași, fără `--nefinit-unde`) e refuzat de unealtă când OS-ul de pe stick
n-are paza T46-2 (`fn ckpt_513_sig_layers` în `gpu_i14.rs`, de la `fe56b61`) sau T47-3 (`CKPT_513_AT_PHASE_END => Some(false)`
în `antrenare_model513.rs`, de la `1bf21e7`). Am văzut în clona OS: `bdca408` n-are niciuna, `fe56b61` doar T46-2, `1bf21e7` și `f3d94d4` amândouă.

1. Cazul nou 39 (rândul A4 cu 26.001 de pași, `--permite punct.ck`, pe `bdca408` = `cand-857j`): cod 1, motivul „T49-1”. Cred: DA (90 %).
2. Cazul 39b (același, pe `f3d94d4` = `cand-857m`): fără motivul T49-1; rămâne GATA cu `--permite punct.ck`, ca la cazul 38. Cred: DA (90 %).
3. Rândul A4 (26.000 de pași = probă) pe `bdca408`: neatins de T49-1 (cazul 37 trece ca azi). Cred: DA (95 %).
4. Toată suita pe `f3d94d4`: 43 / 44 (cazul 35 pică din același motiv vechi: cere un OS fără `antrenare punct-deoparte`). Cred: DA (80 %).

**Ce a ieșit (05:17):** 1 DA, 2 DA, 3 DA (cazul 37 și cazul nou 39d). 4: modelul de rezultat DA (pică doar 35), dar numărul NU — am adăugat 4 cazuri, nu 2, deci 45 / 46, nu 43 / 44.
