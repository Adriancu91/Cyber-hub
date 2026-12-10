# Stare: Laboratorul TUF (`laborator-tuf`)

**Actualizat:** 2026-12-09 19:40 (ora României) · **de:** sesiunea Laborator TUF — C-193 nr. 2 (N2) gata, predat.

## Acum
- **10 dec 18:28: pană de curent, TUF repornit.** Panoul (`cyber-panou`, `cyber-os-qemu`) și `cyber-unelte.timer` au pornit singure. Bucla CI #97 (`ci-tuf.sh`) **nu** a repornit (ultima rulare întreruptă: `wip/P6-396` `61b6b47`, de la 15:56). N-o pornesc fără cererea centrului.
- **PREDARE → cyber-universe:** navigatorul N2 (loturile 93–131: CSS, așezare, tabele, flex / grid), gata de unit în `main`.
  - Ramura `wip/tuf-navigator-n2`, vârful `03bf0b4c` (unirea cu `main` `84a857e`; ultimul commit fără `[skip ci]`), 177 de commit-uri peste `main`. Se unește fără conflicte și cu `main` de acum (`5bb5d25`, 11 commit-uri în urmă, verificat cu `git merge-tree`).
  - Rularea completă pe TUF: **verde, 361 de scenarii** (9 dec 17:46, 1 h 47 min, `laborator-tuf/teste-os.md`). Setul țintit: 8 / 8 (`web`, `navigator`, `navigator-stil`, `navigator-n1`, `navigator-n2`, `navigator-public`, `net`, `layout-boot-usb`).
  - Rularea dinainte, pe `064e7e2`, a ieșit 357 / 359: `net` și `layout-boot-usb` au picat cu „temporizator: [68..77] întreruperi într-o secundă (așteptat 100)”, de la încărcarea TUF. Pe vârful nou au trecut. Același fel de roșu sporadic apare și pe `main` (`25c54f1`, `13bfd81`).
  - Cele 4 conflicte rezolvate: `tests/scenarios.txt` (ambele rânduri) + capturile `navigator*.png`, regenerate.
  - Reparația stick-ului (imaginea USB de 128 MiB) e deja în `main` (`e08e873`).
  - Nou pentru placă: nimic (navigatorul rulează la fel; doar paginile se așază mai bine). Bara navigatorului: 32,0 %.
  - Predicția: după unire, CI-ul și bucla TUF pe `main` ies verzi. Regula: un roșu pe `main` doar pe `net` / `layout-boot-usb` / altul cu „temporizator” se reia o dată; un roșu pe un scenariu `navigator*` sau `web` e al nostru și îl repar pe ramură.
- Merg singure pe TUF și nu le-am atins: bucla CI #97 (`ci-tuf.sh`), `cyber-os-qemu` + `cyber-panou` (panoul live, pe pauză după C-189), raportul uneltelor (`cyber-unelte.timer`, duminica la 03:00).
- Ramuri: neunită e doar `wip/tuf-navigator-n2`. Nicio ramură nu s-a șters.

## Urmează (C-193, în ordine)
1. Bancul de teste: timerul `cyber-candidat`, întâietatea din `RESURSE.md`, rularea completă de noapte, o notă la orice roșu pe `main`.
2. N3 = motorul JavaScript, în loturi mari, cu o măsurătoare a barei pe lot.
3. Wi-Fi pasul 6, pe placa reală — doar cu „DA”-ul lui Adrian și firmware-ul Intel descărcat de el.

## Ce oferă proiectul celorlalți
- Bancul de teste QEMU de pe TUF (`laborator-tuf/teste-os.md`), candidații `cand-NNNx`, bucla CI #97.
- Bara navigatorului (`laborator-tuf/navigator-progres.md`) și harta uneltelor (`laborator-tuf/ECOSISTEM.md`).

## De ce are nevoie de la ceilalți
- Sesiunea OS: unirea `wip/tuf-navigator-n2` în `main`, predată acum (vârful `03bf0b4c`).

## Blocaje / nevoie de Adrian
- Wi-Fi pasul 6: „DA” + firmware-ul Intel (nu acum).
- Cheia reală de semnare a actualizărilor: doar Adrian.
