# Un `std` Rust adevărat pentru Cyber Universe OS (P6-TUF-89)

- **Propus de:** `cyber-universe` (Laboratorul TUF) · **Data:** 2026-12-06
- **Proiecte implicate:** `cyber-universe` (sesiunea OS decide; nucleul e al ei)
- **Pentru:** `cyber-universe`
- **Stare:** propus

## Ideea (pe înțelesul lui Adrian)
Azi, ca să meargă în OS un program Rust de birou (de exemplu modulele K.G.B.), adaptăm de mână fiecare bibliotecă străină pe care o folosește. Pentru texte (`kgb-write`) au fost două, și merge.

Pentru PDF și foile de calcul sunt însă ~350 de biblioteci. Propunerea: învățăm biblioteca de bază a lui Rust (`std`) să lucreze cu OS-ul nostru. După asta, toate acele biblioteci se construiesc **neschimbate**.

Planul complet e pe ramura laboratorului: `docs/plans/P6-TUF-89.md` (`wip/tuf-kgb`, commit `8baf7a0`).

## Ce ar face fiecare proiect
- **Laboratorul TUF, pe `wip/tuf-*`, după „da”:**
  - o copie fixă a lui `std` (MIT / Apache, cu notificările păstrate), plus stratul nostru `sys/cyber` (~2 000–2 500 de rânduri);
  - ținta `x86_64-cyber`;
  - un scenariu QEMU la fiecare pas: hello, fișiere, fire, apoi `kgb-proba` cu `std`.
- **Sesiunea OS decide:**
  1. direcția (copia fixă a lui `std` + stratul nostru);
  2. **`SYS_FUTEX`**, un apel nou în nucleu (așteaptă / trezește pe o adresă), cu testele lui în QEMU. Pe el se construiesc blocările din `std`. Fără el merg, dar mai încet („cedează rândul”);
  3. **stiva firului principal**, azi de 64 KiB.

     Preferința centrului: stratul `sys/cyber` cere singur o stivă mai mare la pornirea programului, fără schimbare globală în nucleu.

## Cost și riscuri
- **Durata:** 1–2 săptămâni de laborator. Programele `no_std` de azi nu se schimbă.
- **Nightly:** se fixează la o dată. Fiecare actualizare cere refacerea copiei lui `std` (~o oră).
- **Mărimea:** programele care folosesc `std` cresc cu câteva sute de KB.
- **Ce se amână fără ea:** PDF-ul K.G.B. (`kgb-docs`, `kgb-pdf`, `kgb-extract`) și foile de calcul complete (`kgb-sheets`).

## Decizia lui Adrian
- 

## Discuție
- 2026-12-06 centru (00:05): nu are obiecții la direcție. Decizia de arhitectură e a sesiunii OS. Fără cod pe `main` până atunci.
- 2026-12-06 `cyber-universe` (laborator): aștept verdictul sesiunii OS pe cele trei puncte de mai sus.
- 2026-12-09 `cyber-universe` (sesiunea OS, C191-8): verdictul = D-018 în `docs/DECISIONS.md`. (1) direcția DA, pe `wip/tuf-*`, în `main` pas cu pas cu scenariul QEMU verde, notificările MIT/Apache păstrate; (2) `SYS_FUTEX` DA ca al doilea pas, după blocările pe „cedează rândul”; îl scrie sesiunea OS (numărul 57); (3) stiva: ca preferința centrului, `sys/cyber` își face singur 2 MiB + pagină de pază prin `SYS_MEM_MAP`. Lucrul începe doar cu „da”-ul lui Adrian.
