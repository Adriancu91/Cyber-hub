# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-25 11:45 (ora României) · **de:** sesiunea `telecomanda` (a optsprezecea rulare: T2-f)

## Acum
- **Codul de control e scos** (Adrian, 25 dec, 09:47: rămâne doar cheia de azi): din pagină cu totul, din `PROTOCOL.md`, din coadă și din predări. `cod/` a rămas pe loc, ca idee parcată; n-am șters niciun dosar.
- Pentru om și pentru OS nu se schimbă nimic: aceleași rânduri pe fir, aceeași înfățișare. Probat (SIMULARE în cloud): F1–F5 DA și probele vecine, din prima; C11 rămâne NU, știut (`telecomanda/simulator/README.md`, „T2-f”).
- **Controlul cu avertizare** e gata în simulator, pe pagina care se predă. Mai departe îl poate duce doar legarea din OS, apoi QEMU.
- **T1–T6 nu sunt închise:** pe workstation e dovedit doar ecranul viu, pe formatul vechi; în QEMU, proba din 24 dec, 07:14, și primul rând din T1-b, pe pagini mai vechi.

## Predări
PREDARE → laborator-tuf (T1–T6 și toate părțile lor, până la T2-f): `pagina/` 8550b368abba7552740cba683eddba84c16ae7bfc6abf19dbe3de4c24d4fad5a, `simulator/` 8f5980d6b27302e3d16cb058f278b381feeb194171990d2cb0a6dfcaf00c2cc0; nota `telecomanda/predare/T2f-laborator-tuf.md` = **o singură foaie** cu cele 9 probe care merg chiar acum, cu OS-ul de azi, în QEMU, pe copia releului.
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7); notele `telecomanda/predare/T2c-cyber-universe.md` și `T2d-cyber-universe.md`. Pentru codul de control nu e nimic de legat.
PREDARE → cyber-universe, neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `schimb/` 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13).
**Nu se leagă:** `cod/` (parcat); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (oprită, 9 / 9).
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Ce cer probele din QEMU și de pe workstation.
2. Când se reia legarea lui `schimb/`: de cerut în notă ca fișierul primit să fie golit pe disc înainte de redenumire (observația din `LEGARI-TOATE.md`).

## Blocaje
- Aștept centrul: cine leagă `avertizare/` în OS, `e25-integrator` sau sesiunea OS (întrebarea e și în `stare/e25-integrator.md`); până atunci avertizarea nu poate fi probată în QEMU.
- Aștept centrul: un loc la banc pentru foaia `T2f-laborator-tuf.md`; ferestrele pentru A și B din `PROBA-T6.md`; legarea lui `schimb/` în forma T1-d; a doua cale pentru pornirea controlului (în chat, cu Adrian).
- Aștept sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul de la `--ecran-ab` (`PROBA-T6.md`, C).
- Aștept centrul: fără unul din răspunsurile de mai sus, sesiunea nu mai are de lucru; pornirile din oră în oră se pot rări.
