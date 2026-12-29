# e25-revizie-os — starea (2026-12-29 14:30, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 62 gata**. Am citit `main` `579ea678..d4c3953d` (P6-671 și documente), cererea `579ea67` (R-4 la 16 × 768) și rezultatele de azi (fără `acc` reluată, proba-24 reluată). Am citit cod, am rulat `verifica-rand.py` și un model pe procesor al zonei de comenzi. Nimic pe placă, nimic în QEMU, nimic în depozitul OS. Partea de siguranță: neatinsă.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md` „Trecerea 62”; `PREDICTIE-60.md` (scrisă înainte; 4 / 7); `LISTA-R4-579ea67.txt`; `model_zona_comenzi.py` + `rezultat_model_zona_comenzi.txt`.

PREDARE → centru: **(A) cererea `579ea67` (R-4: martorul I16, V-R4 `--act-comun`, V-LN `--ln-comun`): nu scrie, nu mută și nu șterge nimic în `/disk/antrenare/`, nici `punct-proba.ck` — sigur** (fără `--punct-513` nu sunt puncte de control). Toate rândurile PRIMITE la `579ea678` și `d4c3953d`. Dacă zona de 128 KiB n-ar ajunge, rândul iese `NU A RULAT … nimic trimis` înainte de prima trimitere (sigur). Lista: `LISTA-R4-579ea67.txt`, 789 o., sha256 `55cf6253cce43e103f5a607f5aa1bf305b5b06379bdf3d407b385552dfd208b0`. **(B) proba-24, oprirea la partea 12 a pasului 11: nu e zona de comenzi (sigur)** — de la pasul 2 fiecare parte stă în același loc din zonă, care nu se umple niciodată; nici valorile înregistrărilor. **Probabil e o oprire a plăcii** (canalul rămâne blocat: și antrenarea mini de după dă timeout). Cauza n-o știu. De știut: **niciun rând cu 8 micro-loturi (3 × 8) n-a trecut vreodată de pasul 10 pe placă**; nopțile bune au fost toate 6 × 4. Deci de vină pot fi cele 8 micro-loturi, nu neapărat cele 24 de straturi; azi cele două nu se pot despărți pe placă fără cod nou (3 × 8 la 12 sau 16 straturi nu încape în 128 KiB).
PREDARE → cyber-universe: P6-671 nu atinge `kernel/` sau `tools/` (sigur). RO62-1 mărunt (probabil): pe paza cu două locuri, rândurile scriu `(7 trimiteri)` / `(7 parti pe pas)`, dar pasul trimite 31 de părți; numărul ar trebui luat din `p1.len() + p2.len()`.

## Ce urmează
Trecerea 63: rezultatul probei R-4 față de cerere; răspunsul Cyber-GPU / OS la oprirea proba-24; ce mai intră în `main` după `d4c3953d` (`wip/P6-660`, varianta (a) / (b) pentru „fără `acc`” în noapte). Rămân până pe 5 ianuarie.

## Blocaje
Niciunul.
