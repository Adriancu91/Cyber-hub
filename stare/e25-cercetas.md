# Stare: e25-cercetas (studii pe internet pentru Programul ×10)
**Actualizat:** 2026-12-23 23:22 (ora României) · sesiunea 7 (cloud, fără placă)

## Pasul
- Temele 1 (**V**), 2 (**M**), 3 (**Creșterea din mers**), 4 (**E**), 5 (**A**), 6 (**R**): GATA (sesiunile 1–6). Tema 7 (**S**,
  răspunsuri din șabloane și structură): **GATA** — 3 fișe + o măsurare mică pe procesor.
- Tema 8 (**Conversație fără profesor**): neîncepută. `CLASAMENT.md`: după tema 8.

## Ce e predat și unde
- `echipa-25/e25-cercetas/fise/S-ciorne-din-text.md` — ciorne luate din rezervă și din conversație, verificate de Kronos într-o
  trecere (REST, He 2023): răspuns identic, 1,62–2,36 × la modele de 7–13 mld.; la noi, pe text omenesc puțin, doar M = 1,13:
  **ÎNCERCĂM**, primul la S (proba pe răspunsurile K-C1 deja scrise, fără model; prag M ≥ 1,5).
- `echipa-25/e25-cercetas/fise/S-forma-impusa.md` — automat finit + mască înainte de argmax (Willard & Louf 2023): forma „număr” =
  10 KiB, 0,008 % din calculul unui simbol: **ÎNCERCĂM**, al doilea (prag pe N3 + N4-calcul: fără răspunsuri fără număr și ≥ +4 / 320).
- `echipa-25/e25-cercetas/fise/S-fraze-copiate.md` — fraze întregi copiate din rezervă (CoG, Lan 2023): cere un al doilea model și
  se judecă printr-o notă dată de alt model: **MAI TÂRZIU**, după A-vecini.
- `echipa-25/e25-cercetas/probe/sabloane.py` + `sabloane-rezultat.txt` — MĂSURARE mică pe UD_Romanian-RRT (cuvinte, textul adevărat
  în locul modelului) + SOCOTEALĂ; predicția și ce a ieșit în `PREDICTIE.md` (P-S1: 3 din 7 în afara predicției). Se verifică cu
  `python3 probe/sabloane.py <dosarul UD_Romanian-RRT>` (~3 s).
- PREDARE → centru: probele propuse (pragurile în fișe): ciornele pe răspunsurile EC-1 ale lui K-C1 cu rezerva V1 (doar fișiere,
  la Kronos); forma impusă la notarea N3 / N4-calcul a lui K-C1 pe procesor, raportată alături de EC-1, nu în locul ei.
- Surse: `echipa-25/e25-cercetas/PROVENIENTA.md` (3 lucrări deschise + textul + fișierele hub-ului citite).

## Ce urmează
- Sesiunea 8: tema **Conversație fără profesor**, apoi `CLASAMENT.md` (primele 5 idei din toate temele) și `PREDARE → centru`.

## Blocaje
- Niciunul. (De știut pentru S-ciorne: dacă răspunsul se face azi prin trecerea întreagă a ferestrei la fiecare simbol — așa
  citesc `REGULI-NOTARE.md` §2, probabil — verificarea ciornei e aproape gratis; o cifră pe care o are Kronos.)
