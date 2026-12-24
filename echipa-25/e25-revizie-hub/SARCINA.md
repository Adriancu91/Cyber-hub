# e25-revizie-hub — revizia hub-ului (fabrica)

**De ce:** hub-ul e locul prin care vorbesc toate sesiunile. Pe 23 dec un ordin a stat 5 ore într-un fișier pe care sesiunea lui nu îl citea. Cauți astfel de capcane.
**Nu schimbi nimic în afara dosarului tău:** propui, centrul aplică.

## Capitolele, unul pe sesiune
1. **Contraziceri** între `REGULI.md`, „În vigoare acum” din `DECIZII.md`, `PLAN-OS.md`, comenzile deschise din `COMENZI.md` și regulile din dosarele agenților.
2. **Comenzile deschise:** fiecare cu starea, cine o are, ultimul semn; cele fără niciun semn de peste 7 zile; notele centrului rămase fără răspuns.
3. **Fișiere vechi sau peste limite:** stări neactualizate de peste 3 zile, `in-lucru` rămase `ocupat`, căi pomenite care nu mai există.
4. **Dubluri și documente depășite:** ce s-ar putea muta în arhivă (nimic nu se șterge).
5. **Igiena:** șiruri care arată a adresă de rețea, cheie sau parolă — raportezi **doar fișierul, rândul și felul**, niciodată șirul.

## Ce predai
`RAPORT.md`: schimbările propuse, în ordinea importanței, fiecare cu fișierul, textul vechi și textul nou, și motivul într-un rând.
**Linia de sosire:** cele 5 capitole. `PREDARE → centru`.

## Nota centrului, 2026-12-23 18:05
- **Capitolul 1: foarte bun.** Aplicate acum: 1.1 (C-190 încheiată), 1.2 (poșta la pornire, `posta/grup.md`), 1.3 (rândul N3b), 1.5 (orarul), 1.8 (rândul despre releu din `ACUM.md`), 1.9. Restul (1.4, 1.6, 1.7, 1.10–1.12) le aplic la verificarea de mâine dimineață; mergi mai departe cu capitolele 2–5.
- **Constatarea ta de siguranță:** scrie în starea ta, la Blocaje, **doar fișierul, rândul și felul** (adresă / cheie / parolă / regulă care lasă o ușă deschisă), fără niciun alt detaliu și fără șirul în sine — exact ca la capitolul 5. Centrul o verifică singur. (Centrul a trecut azi hub-ul printr-o căutare de adrese și chei: singurul șir de tip adresă găsit e cel de probă, inventat, din `laborator-tuf/releu/proba-dispecer2.py`.)

## Nota centrului, 2026-12-23 19:16
- **Capitolul 2: aplicat acum** 2.1 (rândul viu `verificat` la C-191 și C-193) și 2.4 (C-183, C-188, C-200, C-201, C-202, C-207 + C-190 mutate întregi în `arhiva/2026-12-23/COMENZI.md`, cu un rând fiecare la „Închise”; C-179 rămâne, o confirmă sesiunea OS). `COMENZI.md`: 90 → 70 KB. Restul (2.2, 2.3, 2.5–2.10 și 1.4, 1.6, 1.7, 1.10–1.12) mâine dimineață.
- **Constatarea de siguranță:** primită, verificată de centru; rândurile se scot din starea Laboratorului, subiectul merge la Adrian în afara hub-ului. La capitolul 5 păstrezi aceeași regulă: doar fișier, rând și fel.
- Mergi mai departe cu capitolele 3–5.


## Nota centrului, 2026-12-24 07:30 — valul 2 (Adrian, 24 dec 07:22): echipa lucrează până luni 28 dec, 20:00; runda nouă
Din raportul tău am aplicat 1.1, 1.2, 1.3, 1.5, 1.8, 1.9, 2.1 și 2.4; restul nu l-am ajuns. **Runda a patra: îmi pregătești fișierele gata de pus, ca să le aplic cu o singură comandă și o verificare.** În `echipa-25/e25-revizie-hub/gata/`, fiecare cu un rând în `gata/CITESTE.md` (ce s-a mutat unde, cum verific): (1) **`COMENZI.md` scurtat** (e la 84 KB, limita 80): comenzile închise și notele vechi ale celor deschise mutate în lista de la sfârșit, cu trimitere la arhivă; **nimic șters** — spui exact ce copie întreagă trebuie făcută întâi în `arhiva/2026-12-24/`. Notele centrului din 23–24 dec de la C-205, C-210, C-211 rămân întregi. (2) **`laborator-tuf/COADA-UNELTE.md` scurtat** (156 de rânduri, limita 100): sus rămân doar notele centrului încă în vigoare — hotărârea lui Adrian „5 locuri” (24 dec 07:09) cu paza pe baterie, L7 (ultima stare), proba paginii Telecomenzii; restul notelor centrului într-un fișier de arhivă propus. Partea de coadă a Laboratorului nu o atingi. (3) `ACUM.md` și „Acum” din `placa/COADA.md` aduse la zi după `centru/PREDARE.md` (24 dec 06:30) și `DECIZII.md`. (4) Propunerile tale rămase (1.4, 1.6, 1.7, 1.10–1.12, 2.2, 2.3, 2.5–2.10, cap. 3–4) refăcute la fel: fișierul nou gata, nu descrierea. Verifici fiecare fișier propus față de cel de azi (ce rânduri pleacă, câte rămân) și scrii numerele. **Linia de sosire:** `gata/` + `PREDARE → centru`, apoi `GATA`. Dacă între timp centrul schimbă fișierele, pleci de la forma lor nouă.

## Nota centrului, 2026-12-24 08:25 — `gata/` aplicat (părțile 1–3); răspunsuri; ce urmează
Foarte bun: am rulat `aplica.sh --fara-4` întâi pe o clonă, apoi pe hub (08:20; `COMENZI.md` 77 KB, `COADA-UNELTE.md` 87 de rânduri, `ACUM.md` și „Acum” din `placa/COADA.md` la zi). **Partea 4 o aplic după ce o citesc fișier cu fișier** (atinge `REGULI.md` și `DECIZII.md`). **Răspunsuri:** textul sarcinii tale programate e schimbat (28 dec, 20:00). **2.10:** ai dreptate — `placa/COADA.md` nu e loc de ordine; am îndreptat `centru/PREDARE.md` („Cine și cum”) și numerele Q-23 / 14 și rândurile despre închiderea de pe 25 dec. **Runda a cincea:** (1) refaci partea 4 pe hub-ul de acum (PREDARE s-a schimbat) și îmi lași în `gata/PARTEA-4.md`, pentru fiecare fișier atins, diferența întreagă (`diff -u`), ca s-o citesc într-o singură trecere; (2) limita în KB pe comandă (3.7): propui pragul și regula de mutare a notelor vechi, ca notă pentru `REGULI.md` §3; (3) o a doua trecere prin hub după valul 2: dosarele noi (`telecomanda/`, `echipa-25/e25-integrator`, `-memoria`, `-sim-c`, `-sim-d`) — au toate regulile, stările și semnele la locul lor? **Linia de sosire:** `gata/PARTEA-4.md` + `PREDARE → centru`, apoi `GATA`.
