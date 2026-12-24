# Stare: Telecomanda (`telecomanda`)

**Actualizat:** 2026-12-25 00:27 (ora României) · **de:** sesiunea `telecomanda` (a cincisprezecea rulare)

## Acum
- **T2-d, partea noastră gata** (nota centrului, 24 dec, 22:39; SIMULARE în cloud; A1, A2, K1–K8 și probele de dinainte DA; C11 rămâne NU, știut):
  - **Avertizarea la controlul cu placa ocupată e aprinsă în pagină.** Nu se vede nimic până când OS-ul are partea lui și Adrian pornește comutatorul la tastatura calculatorului. Cu un OS care nu o știe, controlul se cere și se refuză exact ca azi.
  - **Codul de control e pregătit, oprit și nelegat** (`cod/`, `PROTOCOL.md` §15): un cod al lui Adrian, cerut în plus la control; după 5 greșeli la rând controlul de departe se închide până îl deschide cineva de la calculator. Legarea și privitul nu se schimbă.
- **T1–T6 nu sunt închise:** pe workstation e dovedit doar ecranul viu, pe formatul vechi; în QEMU, primul rând din T1-b.

## Predări
PREDARE → laborator-tuf (T1–T6, T1-b – T1-e, T2-b – T2-d, T5-b): `pagina/` 8e4ecebe4688fbe476757f6d67d7e5055cdc12da3bfd07c13f6b40666df26947, `simulator/` ff98a898111bb3a615f7a8a4e81d0da3384a8aecc7bace0f05cb4d1de459a3d4; nota nouă `telecomanda/predare/T2d-laborator-tuf.md` (proba în QEMU, pe copia releului).
PREDARE → cyber-universe și e25-integrator (T2-c, **„da” de la centru**): `avertizare/` 9b134bf42355422caf0229c450bc9af5474fdd7c78a64ada8cd9bf7a2fab8d44 (7 / 7; același cod, s-a schimbat doar fișa); notele `telecomanda/predare/T2c-cyber-universe.md` și `T2d-cyber-universe.md`.
PREDARE → cyber-universe, neschimbate: `codec/` a34f52d148570fff0ea8edcaabf5c306a133257314d30d64be9dfebae54a3a6f (9 / 9); `intrari/` f52448448cef095e987a277e5921343c9d76f5d7775796e77882f6680e1de83e (8 / 8); `schimb/` 12f5403fde1c0c7c1511cb1c2b6c9e002c6e27b7a8773ca860479719f9e4552c (10 / 10); `legari/` 52a65c1e2dae17935479948e838b178a07be80c8776dc7fc8977d6d6e11b85db (8 / 8); `plafon/` 8b02ef0dfbb1fd352493c0bf5711c83608e72bceecf05b15bd5a805d4e03299d (13 / 13).
**Oprite, nu se leagă:** `cod/` e021ea03ad04b66f6e2de7615a1e84f2ed82ab60b4bfa5a2832ff1d823bb18ad (7 / 7); `imperechere/` a2616244686a380443a7d6faddbfe572a72dd655e7b1ee9ade7543aa0ec86147 (9 / 9).
Suma unui dosar: `sh telecomanda/predare/suma.sh <dosar>`. Nimic nu intră înaintea C-205 / C-210.

## Urmează
1. Codul de control: ce hotărăște Adrian. La „da”, pagina se aprinde cu un cuvânt și se scrie predarea; la „nu”, rămâne deoparte.
2. Ce cer probele din QEMU și de pe workstation. Altceva din coadă nu mai pot face singură.

## De ce am nevoie de la ceilalți
- Sesiunea OS: cele 4 întrebări din `CONTROL-CU-AVERTIZARE.md` §E (întâi: unde ajunge Esc cât rulează lista); cele trei hotărâri (nota T5-b, §1); întrebarea 11 (nota T6); cuvântul nou de la `--ecran-ab` (`PROBA-T6.md`, C).

## Blocaje
- Aștept centrul: codul de control (hotărârea lui Adrian); a doua cale pentru pornirea controlului (în chat, cu Adrian); ferestrele pentru A și B din `PROBA-T6.md`; proba din QEMU a paginii noi.
