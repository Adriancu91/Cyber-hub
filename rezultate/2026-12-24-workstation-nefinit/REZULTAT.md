# Proba de diagnostic `--nefinit-unde` pe placă — 24 dec 2026, 20:58–21:06: NU A RULAT (refuzată înainte de primul pas)

**Versiunea:** `cand-834b` (`be9219b`). **Lista:** `ceas 30` · `ore-max 4` · `reia 2` · `antrenare punct-513` · rândul nopții A2 + ` --nefinit-unde` · `antrenare punct-513`. **Rapoartele:** `rezultate/os-automat/2026-12-24/ciclu-auto-20261224-2102.txt`; raportul listei `raport-20261224-2058.txt` (pe stick, citit de centru).

## Ce a ieșit
- Rândul de antrenare a fost **refuzat înainte de primul pas** (r. 286 din raportul listei; r. 262 din `…-2102.txt`): `trecerea la simboluri (P6-519 pasul 4) REFUZATA inainte de primul pas: in /disk/antrenare/punct-513/punct.ck nu e punctul fazei pe bucati incheiate a aceleiasi retete: punctul de pe disc e fara amprenta datelor (scris inainte de K5): nu se reia, rularea porneste de la pasul 1; nimic trimis, punctul neatins`.
- Deci **locul primului număr stricat nu a fost aflat.** Niciun rând `unde e primul nefinit`.
- **Punctul 88.000: neatins, dovedit** — `antrenare punct-513` la început și la sfârșit: `pasul 88000 din 170000`, pierderea 2.319762, **sha256 `e01eb2b4f55cdf0f4742b96915f6f1e6f843b75ad76dbd164c2d8a35794fde9a`** la amândouă (r. 14 și 329). Acoperă și capătul lipsă al probei M-1.
- Lista M-1 tăiată de ceas a fost notată singură „INTRERUPT” de OS (P6-470), cum era de așteptat.

## De ce
Punctul de la pasul 88.000 a fost scris de OS-ul nopții (`cand-801k`, `36dee32`), dinaintea reparației K5, care pune în punct „amprenta datelor”. OS-ul nou (`be9219b`) cere amprenta ca să reia faza de simboluri și, negăsind-o, nu reia. Cele două revizii au citit drumul `--nefinit-unde` pentru scrieri (corect: nimic scris), dar nu potrivirea dintre punctul vechi și OS-ul nou; nici centrul nu a întrebat asta.

## Ce urmează (sesiunea OS, C-210)
Una din două, la alegerea ei: (1) `--nefinit-unde` pus peste versiunea nopții (`36dee32` + doar citirea de diagnostic), care știe să reia punctul acesta; (2) OS-ul nou primește, doar pentru o rulare cu `--nefinit-unde` (care nu scrie nimic), un punct fără amprentă, când semnătura rândului e a punctului. Apoi candidat nou și proba din nou. Timp pierdut pe placă: 8 minute.
