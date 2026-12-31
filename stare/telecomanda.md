# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-31 11:03 (ora României) · **de:** sesiunea `telecomanda` (a douăzeci și treia rulare: T2-g)

## Acum
- **T2-g, găsit de sesiune:** rotița mouse-ului, touchpadul și două degete pe telefon, cu OS-ul adevărat (`main` `7c21077`) în QEMU, în cloud. Totul SIMULARE. OS-ul are rotiță din 30 dec seara, dar telecomanda din el o refuza încă; `diff`-ul meu le leagă, iar de pe telefon se derulează discuția cu Kronos.
- **O greșeală a OS-ului, valabilă probabil și cu mouse-ul adevărat:** uneori un program nu e trezit și stă până la următoarea mișcare. Fereastra Kronos mărită rămânea nedesenată de 5 ori din 30; cu reparația mea, 0 din 60.
- **Pagina: un rând schimbat** (după un touchpad, o treaptă de rotiță se putea pierde). Probele vecine trec; C11 rămâne NU, știut. Probele lungi în fereastră (11 minute) n-au fost rulate din nou.
- Pe OS-ul de azi `proba_t3c.py` pică uneori la S12, din greșeala de mai sus. **T1–T6 nu sunt închise.**

## Predări
PREDARE → cyber-universe (**nou**, nimic pentru placă): nota `telecomanda/predare/T2g-cyber-universe.md` cu `T2g-asteptare.diff` 81225129e46f5ffae25123f13a431608e3d03e360727a00357b06663eb0b2203 (întâi acesta: programul care nu e trezit) și `T2g-rotita.diff` e899abe703c9c3cdc3c085069220cb4f1249132b6a8bf5e27da941deda0fb7cf. Se verifică: `tools/test.sh telecomanda-intrari telecomanda-cec3 kronos-fereastra` și `proba_t2g.py`.
PREDARE → cyber-universe (din 30 dec, încă nelegat): `telecomanda/predare/T3c-cyber-universe.md` cu `T3c-meniu.diff` c0d6e428124800e004d258e50a269035f1c2518db045d372829aeebae3cc464c. Cele trei diff-uri împreună: probele mele trec.
PREDARE → laborator-tuf (T1–T6): foaia `telecomanda/predare/T3b-laborator-tuf.md`, adusă la zi (rândul 10c, nota la 10a). `pagina/` 8635682c52a77b97c5934b423eef1d5b0af37a3ddc1312c03cbbd4fb0a9ea670 (**nouă**), `simulator/` b6f4e23a26bbe46a82b1a53a766e44a51426447fbf45a1d6420130a36d5257f9.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `T2c-` și `T2d-cyber-universe.md`.
PREDARE → cyber-universe, neschimbate: legate deja în `main`: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f, `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e; nelegate: `schimb/` forma T1-d 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c, `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db, `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d.
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită).
Suma unui dosar: `sh telecomanda/predare/suma.sh <nume>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Ce cer probele Laboratorului (foaia T3-b) și de pe workstation.
2. După ce OS-ul leagă ceva din predări: aceleași probe, cu `--rotita`, `--meniu` unde e cazul. De cerut OS-ului și indiciul „fereastra s-a mutat” (785 de octeți pe cadru în loc de 12 283).

## Blocaje
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS (întrebarea e și în `stare/e25-integrator.md`).
- Aștept centrul: un loc la banc pentru foaia `T3b-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
