# `examene/s271/` — verificarea aritmeticii notelor N1 / N2 (agentul `examene`, 2 ian 2027)

**Ce face:** din cifrele raportului S271 al lui Kronos (scrise de mână într-un JSON, doar numere) reface pragurile pe reuniune,
clasele CM-1, pazele și verdictele, după cele două pre-înregistrări (linia nouă §3.1, §3.4, §4, §12.1, §16.1, §16.4; noaptea 2
§3.1–§3.4, §4). **Nu notează niciun model, nu scrie verdictul lui Kronos și nu pune praguri noi** — doar spune dacă socoteala lui
Kronos iese la fel. Python standard, fără dependențe.

**Rulare:** `python3 -I verifica_note.py cifre.json` → JSON pe ecran (cod 0); intrare greșită → cod 2.
**Teste:** `python3 -I test_verifica_note.py` → 12 teste OK (toate cifrele din teste și din `exemplu_inventat.json` sunt INVENTATE).

**Intrarea** (vezi `exemplu_inventat.json`):
- `martor_reuniune`: `cm_d`, `cm_x`, `itemi_d`, `itemi_x` (din `nota_cm_martor_reuniune.json`, S271 pasul 2);
- `praguri_kronos`: `creste`, `nu_creste`, `paza_cmx` (din `praguri.json`), `ora_commit` (commit-ul pragurilor), `ora_prima_nota`;
- `N1`, `N2`: `cm_d`, `cm_x`, `itemi_d`, `itemi_x`; paza română ca `paza_bpb_wiki` + `paza_bpb_carti` (media se reface pe octeți,
  103.501 + 80.259) și/sau `paza_media`; `deoparte` (opțional): `bpc_vazut`, `bpc_deoparte`, `diferenta`, `recita_vazut`, `recita_deoparte`.

**Ieșirea:** `praguri_refacute`; pentru N1 și N2 clasa CM-1, pazele, verdictul; la N2 `r`, semnul „tocește” (pe paza și pe setul
deoparte); `alegerea_chat` în două citiri; `nepotriviri` (raport ↔ socoteală), `la_limita` (la ≤ 0,000001 de un prag),
`de_lamurit` (unde textul se citește în două feluri: alegerea pentru chat, rotunjirea la „tocește” și la paza CM-X a lui N2).

**Reguli luate întocmai:** 6 zecimale, rotunjire la jumătate în sus (S271 pasul 2); „crește” la egal cu pragul (≤), „nu crește”
la egal (≥); valabil doar cu ≥ 150 + 150 de itemi; paza română absolută 1,124434; paza CM-X a lui N2 = 1,13 × CM-X(N1).
