# Predicția 55 — trecerea 57 (scrisă înainte de proba pe procesor, 2026-12-28 23:15)

1. Unirea `76e92796` are în `kernel/` exact codul din `wip/P6-662` (`a33966c4`). Cred: da. (Verificat înainte de a scrie: `git diff a33966c4 76e92796 -- kernel/ tools/` e gol; arborele lui `76e92796` = `f31ceae5`.)
2. Pe `76e92796`, rândul probei de 24 × 768 scrie doar `punct-proba.ck` (și `.nou` / `.vechi` ale lui în timpul unei scrieri). Cred: da, sigur (drumul urmărit în trecerile 55–56 nu s-a schimbat).
3. Punctul vechi `punct-proba.ck` al probei PF-4 (16 straturi, `trecere proba 600`, pasul 8000) nu e reluat: rândul pornește pe bucăți de la pasul 1. Cred: da.
4. Modelul pe procesor al scrierii „într-un fișier” (`save_inner`, punctul sub 4 GiB) arată azi 3 copii ale punctului vii deodată în heap. Cred: da, vârful ≈ 3,0 × mărimea punctului.
5. Cu reparația (recitirea pe sume SHA-256, bucată cu bucată, și generația citită din primii octeți) vârful scade la ≈ 2,0 × mărimea punctului. Cred: da.
6. Reparația prinde tot octetul stricat al probei Z4-1 (`OneFileByte`) și lasă punctul vechi întreg. Cred: da.
