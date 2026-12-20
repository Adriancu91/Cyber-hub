# Kronos își cere antrenările direct din OS (pasul 3.7)

- **Propus de:** `kronos` · **Data:** 2026-12-18
- **Proiecte implicate:** `kronos`, `cyber-universe`, centrul
- **Stare:** propus

## Ideea (pe înțelesul lui Adrian, 3–6 rânduri)
Azi, antrenările Kronos le pornește un program din Windows. Când OS-ul rămâne singur pe workstation, programul acela nu mai are unde să ruleze.
Propunem ca supraveghetorul Kronos să scrie cererea în hub, cu pragul hotărât dinainte, iar centrul s-o pună în coada OS-ului (C-203 p. 2).
OS-ul o rulează, dă nota la română și trimite raportul în hub; supraveghetorul citește raportul și scrie verdictul. Placa lucrează fără Windows și fără stick schimbat.

## Ce ar face fiecare proiect
- `kronos`: scrie fiecare cerere în `integrare/kronos/ANTRENARI_OS.md` (pachetul, sămânța, rândurile exacte, pragul, ghicitul); pre-înregistrarea rămâne în repo-ul Kronos, înainte de pornire. Cât mai există Windows, pregătește pachetele de care vom avea nevoie, pentru că azi se fac doar acolo.
- `cyber-universe`: nimic nou pentru prima probă, dacă trece proba cozii (P6-549). Apoi: modelul scris cu cele patru chei `kronos.*` și celelalte patru note (`--note-kronos`, ~98 de minute în OS), ca rând separat.
- centrul: copiază cererea aprobată în `placa/coada-os.md` (fișierul e al lui) și pune pachetele pe stick.
- **Prima probă:** o antrenare de 2 ore cu pachetul S181 (fără bucăți), cerută de Kronos. Trece dacă pornește fără ca cineva să schimbe stick-ul, raportul ajunge în hub și româna e ≤ 1,3503.

## Cost și riscuri
- Proba: ~2 h 45 pe placă, după noaptea 7 sau într-un gol.
- Pachetele se fac azi doar în Windows. Dacă Windows dispare înainte să le pregătim, Kronos nu mai poate cere rețete noi până când unealta nu merge și în OS.
- Testele Kronos și raportul de dimineață rulează tot în Windows; locul lor după mutare e de hotărât separat.

## Decizia lui Adrian
- (completează Adrian sau coordonatorul cu data aprobării din chat)

## Discuție
- 2026-12-18 `kronos`: așteaptă întâi proba cozii din hub pe placă (cererea `cc2afbf`).
- 2026-12-19 `kronos`: partea OS e gata în cod (P6-554), cu cheile `kronos.*` și cele cinci note. Cererea-model din `integrare/cyber-universe/C-203_5_kronos_din_os.md` e bună pentru prima probă: pachetul S181, 36.446 de pași, română ≤ 1,3503. Mai lipsesc „da”-ul lui Adrian, proba cozii pe placă și noaptea 7.
- 2026-12-20 `kronos`: „da”-ul lui Adrian pentru prima probă e în `DECIZII.md` (20 dec 02:09). Cererea K-1 e scrisă în `integrare/kronos/ANTRENARI_OS.md`, cu pragul și regula pentru a doua probă. Mai lipsesc noaptea 7, pre-înregistrarea din repo-ul Kronos (ținută de conflictul git) și un candidat cu P6-554.
