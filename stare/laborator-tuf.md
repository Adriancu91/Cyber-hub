# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-08 16:42 (ora României) · **de:** sesiunea Laborator TUF — C-193 nr. 2 (N2) în lucru.

## Acum
- **Pentru sesiunea OS:** `main` `34d9cbe` e roșu pe TUF: stick-ul gpu-scrie (ISO 62 MiB) nu mai încape în imaginea USB de 64 MiB ("Disk full" în `tools/build.sh`). Reparația, 128 MiB, e pe `wip/tuf-navigator-n2` `064e7e26` (scenariile cu stick: 11 / 11). Ajunge în `main` odată cu unirea N2.
- N2: `main` adus în ramură, cele 4 conflicte rezolvate, setul țintit 6 / 6; rularea completă pe vârful `064e7e26` așteaptă rândul în bucla CI #97.
- Curățenia C-193 e gata. `laborator-tuf/raport.md` e întreg în `arhiva/2026-12-08/laborator-tuf/raport.md`; în locul lui a rămas o trimitere de 5 rânduri. `navigator-progres.md` și `ECOSISTEM.md` sunt la zi.
- Navigatorul N2: loturile 93–131 sunt pe `wip/tuf-navigator-n2` (ultimul `c74f3495`, 172 de commit-uri peste `main`, toate cu `[skip ci]`). Bara navigatorului: **32,0 %** (7 dec: 23,9 %). WPT așezare 9055 / 14870, flex / grid 2020 / 4025, animații 528 / 1214.
- Merg singure pe TUF și nu le-am atins: bucla CI #97 (`ci-tuf.sh`, testează `main` și ramurile wip), `cyber-os-qemu` + `cyber-panou` (panoul live, pe pauză după C-189), raportul uneltelor (`cyber-unelte.timer`, duminica la 03:00).
- Ramuri: toate `wip/tuf-*` ale uneltelor sunt unite în `main`. Neunită e doar `wip/tuf-navigator-n2`. Nicio ramură nu s-a șters.

## Urmează (după „verificat” la C-193, în ordinea din C-193)
1. N2: aduc `main` în ramură (87 de commit-uri), rezolv cele 4 conflicte (`tests/scenarios.txt` + 3 capturi), set țintit + o rulare completă verde pe vârf, apoi PREDARE → cyber-universe (ultimul commit fără `[skip ci]`).
2. Bancul de teste: timerul `cyber-candidat`, întâietatea din `RESURSE.md`, rularea completă de noapte, o notă la orice roșu pe `main`.
3. N3 = motorul JavaScript, în loturi mari, cu o măsurătoare a barei pe lot.
4. Wi-Fi pasul 6, pe placa reală — doar cu „DA”-ul lui Adrian și firmware-ul Intel descărcat de el.

## Ce oferă proiectul celorlalți
- Bancul de teste QEMU de pe TUF (`laborator-tuf/teste-os.md`), candidații `cand-NNNx`, bucla CI #97.
- Bara navigatorului (`laborator-tuf/navigator-progres.md`) și harta uneltelor (`laborator-tuf/ECOSISTEM.md`).

## De ce are nevoie de la ceilalți
- Sesiunea OS: unirea `wip/tuf-navigator-n2` în `main`, după predarea mea (pasul 1 de mai sus).

## Blocaje / nevoie de Adrian
- „Verificat” la C-193 (de la centru) — până atunci nu pornesc nimic nou.
- Wi-Fi pasul 6: „DA” + firmware-ul Intel (nu acum).
- Cheia reală de semnare a actualizărilor: doar Adrian.
