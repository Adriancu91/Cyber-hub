# C-217 (A) — „plin sau flămând”: regula Kronos, scrisă înaintea oricărei cifre

29 dec 2026, 05:20 · supraveghetorul Kronos · sarcina din depozitul Kronos: `plan/coada.md` **S257** (doar procesor, în Windows, cu stația LIBERĂ; placa neatinsă)

- **Modelul:** nopții 2, `model_513_pas_117064.kgr` (sha `2e4ee35e…6f82`), trecut în `model.pt` la S250 (sha `566ca99c…a8c0`).
- **Unealta:** `unelte/masura_deoparte.py` (S252), neschimbată: R = 200, 64 + 32 de simboluri, prag 16.
- **Raftul:** Wikipedia RO din W2. Văzut = 5.000 de texte din partea de antrenare (sămânța 2217); deoparte = 1 % pus deoparte (`validare_curata`), trei grupe disjuncte D1–D3 de ≥ 150.000 de caractere; perechea *k* cu `--samanta k`.
- **Întâi (pasul 0):** executantul verifică dacă modelul chiar a văzut textul: simbolurile văzute / simbolurile fluxului ≥ 1,5. Dacă nu → oprit, fără note (altă cale: un raft văzut de mai multe ori).
- **Măsura:** dif_rel = (bpc_deoparte − bpc_vazut) / bpc_deoparte, pe fiecare pereche; M = media celor trei.
- **Verdictul (pragurile din pachet, neschimbate):** „plin” = M ≤ 3,00 % și toate trei ≤ 3,00 % · „flămând” = M > 8,00 % și toate trei > 8,00 % · altfel „neclar” (nu schimbă nimic). Informativ: semnul „pe de rost” din ciorna liniei 16, §3.4.
- **Citirea (a centrului, păstrată):** „plin” spune doar „nu ține minte textul”; între „mai mulți pași” și „model mai mare” alege curba de la sfârșitul nopții, nu proba asta.
- **Predicția Kronos:** M ≈ 2,5 % (1–5 %); plin 50 %, neclar 40 %, flămând 10 %.
- **Rezultatul:** aici, ca pagină nouă, după raportul S257 (doar numere și sume).
