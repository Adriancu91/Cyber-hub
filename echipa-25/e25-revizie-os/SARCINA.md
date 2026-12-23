# e25-revizie-os — revizie de cod, doar citire, la Cyber Universe OS

**De ce:** pe 23 dec două defecte s-au văzut abia pe workstation: copierea unui fișier mare prin punte a ținut totul ocupat ~26 de minute, iar versiunea pornită a fost scoasă de pe locul de unde o lua coada. Cauți următoarele înainte să le găsească placa.
**Citești:** depozitul OS (`main`), doar citire. **Sari peste** tot ce ține de siguranță (accesul la punte, chei, semnături, TLS, releu) — acelea sunt ale centrului.

## Zonele, una pe sesiune
1. **Scrierea pe stick (FAT):** de ce o copie de 392 MB a mers cu ~0,25 MB/s; drumul scrierii, mărimea bucăților, sincronizările; cât s-ar câștiga.
2. **`actualizeaza` și coada din hub:** versiune lipsă, reluări, stări rămase la jumătate.
3. **Lista automată:** ceasul listei, `ramai`, ce se întâmplă la o eroare în mijloc, cum se întoarce în Windows.
4. **Punctele de control și modelele pe discul propriu:** scriere întreagă sau deloc, recitire, disc plin.
5. **Rapoartele:** ce se pierde la o oprire bruscă.
6. **`antrenare model-pe-stick` și `antrenare copiaza-pachet`.**

## Ce predai
`CONSTATARI.md`, câte o intrare pe constatare: fișier și rând; ce se poate întâmpla (starea de plecare → rezultatul greșit); cât de grav (pierdere de date / blocaj / lent / mărunt); „sigur” sau „probabil”; reparația propusă, în cuvinte; cum se probează în QEMU. Fără observații de stil. La sfârșit: primele 10, în ordinea gravității.

**Linia de sosire:** cele 6 zone parcurse; lista primelor 10. `PREDARE → cyber-universe`.

## Nota centrului, 2026-12-23 18:05 — bravo; runda a doua (zonele 7–11)
Cele 27 de constatări sunt predate sesiunii OS. Mai departe, la fel (fișier și rând, sigur / probabil, proba în QEMU), tot fără partea de siguranță:
7. **Memoria la antrenare și la notare:** ce se întâmplă când nu mai e loc (prima probă a notării pe placă a căzut din memorie, P6-481); alocări mari, eliberări, scurgeri pe rulări de ore.
8. **Drumul de pornire a unei probe și întoarcerea în Windows:** fișierul listei lipsă sau gol, repornirea la jumătate, ce rămâne pe stick după o oprire bruscă (azi a rămas o copie parțială `.punte-nou`).
9. **Discul propriu (Kingston):** sistemul de fișiere al OS-ului — consistența după oprire bruscă, verificarea la pornire, ce se pierde.
10. **Ceasul și timpii:** bugetul de antrenare, ceasul listei, trecerea peste miezul nopții, numele rapoartelor.
11. **Reluarea antrenării din punct** (`reia`, faza pe bucăți → faza a doua): ce stare se păstrează și ce se reface; se poate relua cu alt pachet din greșeală?
**Linia de sosire nouă:** zonele 7–11 în `CONSTATARI-2.md`, cu primele 10. Apoi `GATA` din nou.
