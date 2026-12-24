# Predicție R15-1 (scrisă 2026-12-24 22:57, înaintea primei linii de cod)

Fișiere atinse: 3 (`construieste-r4.rs`, `note-examene.rs`, `note-r4.rs`), doar funcția care scrie fișierul.
1. Codul de azi: cu două rulări la rând și câte o pană în fiecare, există o combinație după care **nu mai rămâne nicio copie întreagă** (95 %), la toate trei.
2. Codul nou (vechiul → `.vechi`, `.part` → nume, `.vechi` șters; la pornire `.vechi` își ia numele înapoi): nicio combinație de două pene nu pierde copia (90 %).
3. Fără pene: ieșirea și ecranul la fel ca înainte la toate cazurile probelor (95 %).
Regula: „fără copie” = nici `X`, nici `X.vechi`, nici `X.part` nu conține întreg vreunul dintre conținuturile bune (vechi sau nou), deși la început `X` exista.

## Ce a ieșit (scris după rulare; predicția de sus neschimbată)
1. **Da**: codul de azi pierde copia la 21 de combinații la fiecare din cele trei programe. 2. **Da**: 0 la codul nou. 3. **Da**: 40 / 40, 60 / 60, 28 / 28.
O greșeală a mea pe drum: discul simulat nu înțelegea `/./` în căi (7 cazuri `note-r4` „diferite” la prima rulare, și pe codul vechi); îndreptat în banc, nu în programe.
