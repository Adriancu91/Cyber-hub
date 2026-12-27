# T47-3 — a doua pornire a listei unei nopți cu `antrenare punct-nou` fără pas (trecerea 47, 2026-12-27)

**Gravitate:** pierdere de date: munca unei nopți, pornită din nou de la pasul 1. **Sigur pe cod.** Am urmărit drumul de două ori: o dată de mână pe OS `main` `6ec7e3ed`, a doua oară cu modelul de mai jos.
**Ce face reparația:** `reparatie.diff` (față de `main` `6ec7e3ed`, `git apply --check` trece; `cargo check --features qemu-test,test-gpu-sim` trece). Schimbă un singur fișier, `kernel/src/shell/antrenare_model513.rs`.

## Ce se poate întâmpla azi
1. Lista nopții (de exemplu cea de 16 straturi, care după T46-2 cere acordul) are `antrenare punct-nou` **fără pas** înaintea rândului `--faza-bucati`.
2. Noaptea e tăiată de `ore-max`, sau rândul pe simboluri e refuzat la pornire. Lista se pornește apoi a doua oară, octet cu octet, cum se face la 12 straturi.
3. La a doua pornire, `antrenare punct-nou` dă acordul pentru **punctul nopții înseși** în două cazuri:
   - (a) punctul e capătul fazei pe bucăți. `run_end` ia orice `oprit` drept capăt de rulare, deci și „faza pe bucati incheiata”.
   - (b) punctul e unul tăiat de `ore-max` pe simboluri. O tăiere scrie și modelul (`gpu_i14.rs` r. 21381–21385), iar refuzul P6-623 se aplică doar când modelul NU e scos.
4. Rândul `--faza-bucati` vede acordul. `reluare::row_phase` spune atunci „rulare nouă” și alege faza pe bucăți. Mai departe, paza lasă rândul să pornească de la pasul 1: în cazul (a) folosește acordul, în cazul (b) vede modelul scos. La pasul 4.000, punctul nopții e scris peste: se pierd m și v și toți pașii făcuți. În cazul (b) rămân doar greutățile, în modelul de la tăiere.

Cu pasul în listă (`antrenare punct-nou 117064`), a doua pornire dă `REFUZAT: pasul numit … nu e al punctului`. Nu se scrie nimic, iar rândul își reia punctul. Asta merge și **fără reparație**.

## Reparația (în OS)
- `run_end`: capătul fazei pe bucăți nu mai e capăt de rulare (`Some(false)`), fiindcă același rând merge mai departe din el.
- `punct_nou_at`: un acord fără pas e refuzat pentru orice punct neterminat, și când modelul lui e scos. Mesajul spune acum starea modelului. Cuvintele pe care le caută scenariul QEMU `antrenare-513-punct-pazit` rămân aceleași.
- Testul de pornire (`punct_nou_self_test`, scenariul `boot`): capătul fazei fără pas → REFUZAT; cu pas → ACORD.

## Ce NU schimbă
Acordul cu pas, prima pornire peste 117.064 (oprit la buget = terminat: acordul se scrie ca azi), paza (`ckpt_513_guard`), reluarea, punctele, placa.

## Proba
- Pe procesor: `python3 -I model_t47_acord.py` → `IESIRE.txt`: azi 2 din 5 cazuri pierd noaptea, cu reparația 0. Prima pornire rămâne bună.
- În QEMU (o face sesiunea OS): `tools/test.sh boot` (rândul nou din `punct_nou_self_test`) și `antrenare-513-punct-pazit` (mesajul vechi trebuie să se potrivească încă).

## Până la reparație
În lista nopții de 16 straturi, acordul se scrie **numai cu pasul**: `antrenare punct-nou 117064`. Unealta `proba` face așa cu `--acord-nou 117064` și refuză forma fără pas.
