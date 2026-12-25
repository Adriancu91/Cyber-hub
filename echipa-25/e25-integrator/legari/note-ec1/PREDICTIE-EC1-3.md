# Predicția reparației EC1-3 (25 dec 2026, 02:01, scrisă înaintea codului)

Ce fac: `run kronos … --note-ec1` ține lângă raport un jurnal al rezultatelor motorului (fiecare simbol ales și fiecare sumă N1, câte 16 octeți, cu o
sumă de control peste fereastra de intrare). O rulare oprită la mijloc (ceasul listei, pana de curent) nu mai pierde tot: a doua rulare, cu aceeași
comandă, ia rezultatele din jurnal și calculează doar restul. Regulile notelor (crate-ul `note_ec1`) și forma raportului nu se schimbă.

| Ce | Ce cred |
|---|---|
| fișiere atinse | `user/src/ec1.rs`, unul nou (`user/src/ec1_reluare.rs`), un rând în `bin/kronos.rs`, proba (nucleu doar în `tests/`) |
| rulare omorâtă de două ori + un octet stricat în jurnal, apoi dusă la capăt | raportul = unealta Kronos, la literă, N1 ≤ 1e-5 (80 %) |
| rulările neîntrerupte | aceleași cifre ca înainte (95 %) |
| ce ar putea pica întâi | N1 după reluare, dacă memoria motorului nu e golită la trecerea de la jurnal la calcul; sau cadre pierdute la oprirea programului |
| cât costă | sub 1 % timp (o scriere la 30 s) (85 %); nemăsurabil pe modelul mic |
| martorul | cu reluarea scoasă (codul vechi) proba nouă pică: nu apare niciun jurnal |

## Ce a ieșit (scris după)
Trece la prima rulare, cu aceleași note; martorul pică la jurnalul care lipsește. În plus față de predicție: raportul scris ca `.part` (găsit la recitire, înainte de proba QEMU).
Costul, prezis sub 1 %: **nedecis**. Rulările neîntrerupte: cu jurnal 137,6 / 137,7 / 132,5 / 131,1 s (media 134,7); fără (martorul) 126,0 / 133,0 / 127,4 / 135,7 / 134,3 / 120,8 s
(media 129,5): +4 %, dar rulările aceluiași program se împrăștie cu 15 s. Cu `--examen-verifica`: 183,8 / 189,3 față de 148,4 / 180,1 s, la fel de împrăștiat.
