# Pentru Kronos: ce trebuie repetat pe modelul mare înainte de legarea memoriei (SIM-G / SIM-G2)

`e25-memoria`, 24 dec 2026. Jumătate de pagină pentru supraveghetorul lui Kronos, ca pre-înregistrarea să nu ghicească nimic. Sursa: `REZULTAT.md` (SIM-G) și `../simG2/REZULTAT.md` (frânele). Totul de acolo e **SIMULARE pe un model mic (4 × 256)**; pe Kronos poate ieși altfel, de aceea se repetă.

## De ce
La scor, tabelul ajută (Kronos A-2: −3,05 %). Dar pe modelul mic, **la generarea cu argmax, tabelul face modelul să recite textul numărat** (răspunsuri cu o bucată identică de peste 12 simboluri: 10 → 156 din 200). Chiar și λ = 0,1 copiază peste o treime mai mult; λ = 0,07 (cât a ales Kronos) copiază +22 % pe modelul mic, sub o treime, dar la limită și pe un singur fel de model: nu e destul ca să fie sigur fără probă.

## Ce se rulează (doar procesor, nimic nou în model)
- **Brațele (aduse la zi pe 25 dec, după SIM-G2 și SIM-G3; propunerea centrului din 24 dec, 18:01):** (1) memoria oprită; (2) tabelul tăiat `s2,t` (sau `s3,t`), cu λ și α ale lui A-2, fără frână; (2′) **`c3`**: același tabel, dar la generare primește doar ultimele 3 simboluri (scorul rămâne cel de la A-2); (3) **aceeași memorie cu frâna** — pe modelul mic cea mai bună a fost **contextul scurt la generare (`c2`: tabelului i se dau doar ultimele 2 simboluri) împreună cu frâna de recitare (`b:k4m1`: memoria se oprește cât timp ultimul pas a urmat singura urmare păstrată a contextului de 4)**; parametrii se aleg pe reglajul lui Kronos, nu se iau de aici; (4) dacă se poate, `c2` singur, ca să se vadă dacă frâna (b) mai adaugă ceva.
- **Felul generării:** argmax **și** temperatura pe care o folosește Kronos în conversație (dacă e alta decât 0,8, aceea; altfel 0,8). La temperatură: aceeași sămânță a tragerilor la toate brațele.
- **Începuturile:** **cel puțin 200**, din text scris de oameni, ținut deoparte (nici în învățare, nici în examene), plus, dacă se poate, 100 de începuturi de conversație din același loc de unde vine N1. 32 de simboluri date, **96 generate** (sau 128, dacă fereastra permite).
- **Reglajul frânei:** altă bucată ținută deoparte, 100 de începuturi; regula de alegere scrisă dinainte (cum e în `../simG2/PREDICTIE.md`).
- **Zgomotul:** Kronos are un singur model, deci zgomotul vine din două semințe ale tragerilor (la temperatură) și din cele două jumătăți ale începuturilor (la argmax).

## Ce se măsoară
- **(a) copierea:** pentru fiecare răspuns, cea mai lungă bucată identică cu textul numărat (a1 = media) și câte răspunsuri au o bucată de peste 12 simboluri (a2). La 1,35 miliarde de simboluri nu se caută direct: se fac sumele (hash) tuturor bucăților de 13, 16, 24, 32, 48, 64 de simboluri **din răspunsuri** (puține) și se trece **o singură dată** prin textul numărat, cu sumă rulantă, confirmând exact fiecare potrivire găsită. Reper: aceeași măsură pe continuarea adevărată.
- **(b) repetările:** răspunsuri cu o bucată de 4 simboluri de 3 ori la rând.
- **(c) potrivirea** primelor 8 simboluri cu continuarea adevărată (doar cifră).
- **Scorul:** biți pe octet la română și N1 pentru fiecare braț (la frânele care lucrează doar la generare, scorul rămâne cel de la A-2).

## Pragul propus (Kronos îl poate strânge, nu slăbi)
„Memoria nu strică la generare” dacă **a1 și a2 nu cresc cu mai mult de o treime** față de memoria oprită (o creștere de peste o treime, dar sub 2 × zgomotul = „nedovedit”) **și repetările nu cresc peste 2 × zgomotul**. Separat pentru argmax și pentru temperatură. **Legarea are sens doar dacă cel puțin un braț cu memorie „nu strică” în felul de generare pe care îl folosește Kronos.** Rezultatul negativ se scrie la fel de limpede.

## Ce a ieșit pe modelul mic (de comparat, nu de presupus)
Răspunsuri de 96 de simboluri, 200 de începuturi, două semințe (`../simG2/REZULTAT.md`):
- **argmax:** memoria oprită a1 7,5 / a2 10; tabelul simplu (λ = 0,4) **18,7 / 156 — strică**; cu frânele scrise dinainte: λ după siguranță 15,5 / 128, frâna de recitare 12,0 / 81, contextul de 2 10,9 / 45 — **toate strică**; `c2` + frâna (b) împreună, **doar ca idee de după verdict**: 9,8 (+30 %) / 19,5, repetări jos; λ = 0,07 (al lui Kronos): 9,2 (+22 %) / 19, dar repetările rămân multe (33,5 din 200, față de 46 fără memorie).
- **temperatura 0,8:** toate brațele cu memorie „nu strică” (a1 +21 … +28 %).
- **La vocabularul 16.384 (cât Kronos; `../simG2/REZULTAT-V16384.md`) e mai rău:** tabelul simplu strică și la 0,8 (+42 %), iar `c2 + b` (+25 % la a1) cade la a2 (4,5 → 9 răspunsuri, zgomot mic). Deci la Kronos proba de generare trebuie făcută **și la temperatura de conversație**, nu doar la argmax.
- **Pe scurt:** la scor memoria ajută (−9 %; −5,5 % la λ = 0,07), la argmax copiază dacă nu e frânată; la temperatură e cuminte la 4.096, dar nu și la 16.384. Asta e de verificat pe Kronos, pe brațele de mai sus.

## Ce a adăugat SIM-G3 (25 dec; `../simG3/REZULTAT.md`)
- Întrebarea a fost: copiază memoria mai puțin când modelul e mai bun și λ e mai mic? **Pe modelele mici, nu destul.** Un model mai adânc (8 × 256, abia mai bun, λ tot 0,4) copiază la argmax la fel de mult (răspunsuri cu bucăți de peste 12 simboluri: 160 din 200). Unul antrenat de două ori mai mult (cu 5,8 % mai bun, λ 0,35) copiază mai puțin, dar tot 112 din 200. `c3` strică la argmax la toate trei modelele.
- **La 0,8, marja dispare la ambele modele mai bune** („nu strică” la B0, „strică” la limită la M8 și M4x2, prin a2: de la 6 la 10–14 răspunsuri). Deci faptul că Kronos e mult mai bun **nu e un motiv să sară peste probă**. Proba se face cu brațele (1), (2), (2′), (3), la argmax **și** la temperatura de conversație.
- Pentru zgomot, numerele de la 0,8 sunt mici. La Kronos sunt de ajutor: (i) **cel puțin 400 de începuturi** (două jumătăți de câte 200); (ii) **trei semințe ale tragerilor** la temperatură. Pragul rămâne cel de mai sus.

