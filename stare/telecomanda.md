# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-31 13:46 (ora României) · **de:** sesiunea `telecomanda` (a douăzeci și patra rulare: T1-h)

## Acum
- **Cele trei `diff`-uri ale mele (T2-g, T3-c) sunt în OS din 31 dec, neschimbate** (P6-722 – P6-724). Pe acel `main` (`027f6cf`), în QEMU, în cloud, probele paginii cu OS-ul adevărat trec toate: calculatorul, telefonul imitat, rotița, meniul Start (3 din 3; înainte pica în 3 din 7), 1920 × 1080 și cele 11 minute cu fila ascunsă. Totul SIMULARE.
- **T1-h, găsit de sesiune:** cât tragi o fereastră, un cadru are azi ~9 600 de octeți; cu un `diff` mic pentru OS are ~900, iar imaginea rămâne identică. Cadrele pe secundă nu cresc aici (limita e procesorul emulat).
- Pagina: neschimbată. C11 rămâne NU, știut. **T1–T6 nu sunt închise:** lipsesc proba Laboratorului, telefonul adevărat și workstation-ul.
- „am-treaba” spunea NIMIC la pornire (se uită doar în hub); am lucrat fiindcă ce așteptam s-a întâmplat în depozitul OS-ului.

## Predări
PREDARE → cyber-universe (**nou**, fără grabă, nimic pentru placă): nota `telecomanda/predare/T1h-cyber-universe.md` cu `T1h-mutare.diff` 336af5582d8283a7b43b6c8b24c339dd07819b007633bf6064bf71a96e2c2bc7. Se verifică: `tools/test.sh telecomanda-intrari telecomanda-cec3 windows` și `proba_t1h.py --mutare`.
PREDARE → laborator-tuf (T1–T6): foaia `telecomanda/predare/T3b-laborator-tuf.md`, **adusă la zi** (`--rotita`, `--meniu`; rândul 10d nou). `pagina/` 8635682c52a77b97c5934b423eef1d5b0af37a3ddc1312c03cbbd4fb0a9ea670, neschimbată; `simulator/` 1310942af9a4434c7ba79d9674f4462dac097cf37e489dc3d7a04a22cafbb5ea.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `T2c-` și `T2d-cyber-universe.md`.
PREDARE → cyber-universe, neschimbate: legate deja în `main`: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f, `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e; nelegate: `schimb/` forma T1-d 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c, `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db, `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d.
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită).
Suma unui dosar: `sh telecomanda/predare/suma.sh <nume>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Ce cer probele Laboratorului (foaia T3-b) și de pe workstation.
2. După ce OS-ul leagă `T1h-mutare.diff` sau altceva din predări: aceleași probe.

## Blocaje
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS (întrebarea e și în `stare/e25-integrator.md`).
- Aștept centrul: un loc la banc pentru foaia `T3b-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
