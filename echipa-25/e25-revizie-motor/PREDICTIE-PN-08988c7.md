# Predicția mea pentru proba de 200 de pași pe pachetul nou (lista `40351365…893b`) — scrisă înainte

Scrisă 2026-12-30 23:30 (ora României), sesiunea 76, în cloud, **fără placă și fără nicio cifră a probei** (pachetul lui Kronos nu există încă).
Pe `cand-908i` (`c00fdea`) sau `cand-908j` (`08988c7`); pentru rândul plăcii cele două sunt la fel (vezi `P705-08988c7.md` §2).
Regula de judecată rămâne a Cyber-GPU (PN-0…PN-8, `integrare/cyber-gpu/C-216/regula_C-216_proba_pachet_nou.md`); aici doar ce cred eu că iese, din cod.

| # | Ce cred că apare în raport | Cât de sigur |
|---|---|---|
| Q-1 | `antrenare verifica-pachet: /disk/antrenare/pachet: BUN: pachetul se poate folosi pentru noapte` în primele ~2 minute | 85 % (depinde de pachet, nu de cod) |
| Q-2 | `forma din reteta pachetului (L2, P6-605): 16 straturi x E 768, 12 capete, context 512 (modelul marit de Kronos in Windows)` — cu acest capăt de rând, nu „DOAR PROBA” (acela e doar pentru 20 / 24) | 90 % |
| Q-3 | **niciun** rând `marit (--mareste-16 …)` și **niciun** rând `proba DP (P6-601, bratul …)`; în locul lui: `pierderea pasului 1 … (biti 0x…; referinta probei DP, P6-601)` | 90 % |
| Q-4 | poarta se scrie cu cuvântul `forma din reteta (L5, P6-605)` (nu `marit`) și spune `INCAPE` | 90 % |
| Q-5 | rândul pașilor se încheie cu `(fara --punct-513: niciun punct de control)`; niciun rând `punct de control dupa pasul …` | 95 % |
| Q-6 | `liber dupa arena` = cel al martorului C7 (1.280 MiB) ± 2 | 85 % |
| Q-7 | `antrenare punct-513` la ambele capete: aceeași sumă; niciun fișier nou în `/disk/antrenare/punct-513/` (niciun `model_513_pas_200.kgr`) | 99 % |
| Q-8 | pierderea pasului 1 diferă de martor (alt start); sumele RP-1 diferă de martor | 95 % |
| Q-9 | pasul întreg median în ±1 % de martorul C7 (347,995 ms) | 80 % |
| Q-10 | lista se încheie `GATA` (0 refuzate) | 85 % (legat de Q-1) |

Dacă Q-1 iese REFUZ: pe `cand-908i` rândul plăcii arată întâi `in lucru (inceput)` și apoi `NU A RULAT: pachetul noptii REFUZAT …`; pe `cand-908j` doar `NU A RULAT …` (RO73-2). În ambele: nimic trimis, Q-7 rămâne DA, lista ESUAT.
