# Predicție R15-1 (scrisă 2026-12-24 22:57, înaintea primei linii de cod)

Fișiere atinse: 3 (`construieste-r4.rs`, `note-examene.rs`, `note-r4.rs`), doar funcția care scrie fișierul.
1. Codul de azi: cu două rulări la rând și câte o pană în fiecare, există o combinație după care **nu mai rămâne nicio copie întreagă** (95 %), la toate trei.
2. Codul nou (vechiul → `.vechi`, `.part` → nume, `.vechi` șters; la pornire `.vechi` își ia numele înapoi): nicio combinație de două pene nu pierde copia (90 %).
3. Fără pene: ieșirea și ecranul la fel ca înainte la toate cazurile probelor (95 %).
Regula: „fără copie” = nici `X`, nici `X.vechi`, nici `X.part` nu conține întreg vreunul dintre conținuturile bune (vechi sau nou), deși la început `X` exista.

## Ce a ieșit (scris după rulare; predicția de sus neschimbată)
1. **Da**: codul de azi pierde copia la 21 de combinații la fiecare din cele trei programe. 2. **Da**: 0 la codul nou. 3. **Da**: 40 / 40, 60 / 60, 28 / 28.
O greșeală a mea pe drum: discul simulat nu înțelegea `/./` în căi (7 cazuri `note-r4` „diferite” la prima rulare, și pe codul vechi); îndreptat în banc, nu în programe.

# A doua predicție (scrisă 2026-12-24 23:56, înaintea primei linii de cod): R16-1 și R16-2, apoi totul în legări
Ce fac: R16-2 (fără fișier vechi, `.part` rămâne la redenumirea picată, ca înainte), apoi reparația intră în cele trei `legare.diff`.
Proba primește un disc mai apropiat de FAT: numele arată spre un lanț; o redenumire poate fi tăiată **între** numele nou și ștergerea celui vechi
(două nume, un lanț); `remove` eliberează lanțul, iar fișierul următor ia primul lanț liber. Comutator: `remove` ca azi / cu R16-1.
1. `remove` de azi: și codul vechi, și cel nou au stări rele (alt fișier stricat sau `X` pe un lanț liber), la toate trei (85 %).
2. `remove` cu R16-1: la codul nou, 0 stări rele cu două tăieri la rând (85 %); la codul vechi rămân cele „fără nicio copie întreagă” (90 %).
3. Fără pene: 40 / 40, 60 / 60, 28 / 28 = Python, și după R16-2 (97 %).
4. Cele trei `legare.diff` refăcute: doar secțiunea programului lor se schimbă, restul la octet (97 %).
Stare rea = după două rulări tăiate, una întreagă și un fișier străin scris la urmă: `X` nu e cel bun, un alt fișier s-a schimbat, sau un nume arată spre un lanț liber.

## Ce a ieșit la a doua predicție (scris după rulare; predicția neschimbată)
1. **Da**: `remove` ca azi: 13 / 63 vechi și 24 / 123 nou la `note-r4` și `note-examene`; 281 / 5.765 și 586 / 11.903 la `construieste-r4`.
2. **Da**: cu R16-1, 0 la codul nou, la toate trei; la codul vechi rămân fără nicio copie întreagă 2 combinații la fiecare.
3. **Da**: 40 / 40, 60 / 60, 28 / 28. 4. **Da**: doar secțiunea programului lor.
