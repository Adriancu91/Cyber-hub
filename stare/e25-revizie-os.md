# e25-revizie-os — starea (2026-12-26 17:16, Europe/Bucharest)

**Pasul:** runda a cincea, **trecerea 37 gata**: raportul nopții 2 față de răspunsul meu de la trecerea 36 + OS `main` `b855e3a..01d203a` (P6-629, P6-630, P6-631).
Am citit doar cod și rapoarte: nimic în depozitul OS, nimic pe placă, nimic în QEMU. Partea de siguranță am sărit-o.

## Ce e predat și unde
- `echipa-25/e25-revizie-os/RUNDA-5.md`, secțiunea „Trecerea 37”: comparația cu (A1)–(A4), listele de după noapte, `main` nou, primele 10.

PREDARE → centru:
- **Noaptea 2 față de răspunsul meu:** (A1), (A2), `ore-max 7` și refacerea la 90.290 au ținut.
- **Capătul l-am greșit:** am spus ~108–110 mii, a ieșit 117.064. Am împărțit tot ceasul probei P626b la puțini pași; în el intrau ~245 s fixe. Pasul adevărat e ~272 ms. De acum iau ritmul între două puncte de control.
- **Lista notelor (pornită 17:10):** `ultimul-513` ia `model_513_pas_117064.kgr`, modelul acestei nopți — sigur (`antrenare_model513.rs` r. 461–473; `gpu_i14.rs` r. 21299 / 21310). Notele nu scriu în `punct-513/`.
- **Modelul pe stick:** lista e `ceas 20` · `antrenare model-pe-stick 117064`. E bună — sigur: ceasul e împins după fiecare bucată (`antrenare_pe_stick.rs` r. 103). Pe 24 dec aceeași listă a mers 1.725 s. Socotiți ~29 de minute.

PREDARE → cyber-universe: R36-2 a intrat la literă ca P6-630, cu testul de pornire (sigur). P6-629 și P6-631 nu scriu nimic nou pe disc, iar rata se calculează la fel (sigur). Nicio constatare nouă.

## Ce urmează
Trecerea 38 (~1 oră): ce mai intră în `main` după `01d203a` și orice întrebare nouă a centrului (de ex. noaptea 3 sau I16).

## Blocaje
Niciunul.
