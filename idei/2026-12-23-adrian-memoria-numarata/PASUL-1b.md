# „Memoria numărată” — pasul 1b: la mărimea lui Kronos, pe placa video a laptopului TUF (SIMULARE)

**Scris de centru la 2026-12-23 17:05, înaintea oricărei rulări.** „Da”-ul lui Adrian pentru placa laptopului, cu limită de temperatură sau putere: 23 dec 17:04. Pragurile nu se schimbă după ce se văd cifrele. Pasul 1 (trei mărimi mici, pe procesor) rulează în proiectul de studii al lui Adrian; acesta îl completează cu **forma lui Kronos**.
**Cine:** Laboratorul TUF, cu unelte obișnuite de simulare (PyTorch pe placa laptopului). Nu e motorul nostru și nu e Kronos: e o probă de studiu.
**Limitele plăcii și oprirea:** cele din `laborator-tuf/COADA-UNELTE.md` („Placa video a laptopului pentru simulări”). Fără ele nu pornește nimic.

## Ce se rulează
- **Codul:** cel din `PACHET.md` (§6), adaptat pentru placă; „fără propria apariție” + scos la întâmplare 30 %, împreună.
- **Textul:** Wikipedia în română (public, CC BY-SA), vocabular propriu de 16.384, fereastră 512. Împărțit pe **articole întregi**: **A** = ce citește modelul; **B** = text în plus, de cel puțin 3 ori cât A, văzut doar de tabel; **probă** = articole nevăzute nici de model, nici de tabel.
- **Mărimile:** întâi **8 × 512** (încălzire și zgomot: B0 cu 2 semințe), apoi **12 × 768** (forma lui Kronos, ~98 de milioane de parametri).
- **Brațele la fiecare mărime:** **B0** fără tabel; **T2** cu tabelul numărat pe A + B. Același număr de pași la ambele; fiecare braț cel mult 3 ore la 12 × 768 (cu limitele de putere).
- **Ce se notează:** biți pe octet pe probă, la T2 **cu tabel și fără tabel**, la 25 %, 50 % și 100 % din pași; timpul pe pas cu și fără tabel; mărimea tabelului în RAM; jurnalul de temperatură și putere.

## Pragurile (la 12 × 768, la 100 % din pași)
- **P1 (ajută):** T2 cu tabel e mai bun decât B0 cu **cel puțin 2 %** și cu cel puțin de două ori zgomotul măsurat la 8 × 512.
- **P2 (merge și fără):** T2 rulat fără tabel e cel mult **1 %** mai slab decât B0.
- **De raportat, fără prag:** cum se schimbă câștigul de la 25 % la 100 % din pași (dacă se topește pe măsură ce modelul învață, rezultatul se scrie ca „câștig de început”, nu ca dovadă).

## Ce cred dinainte (centrul)
La 12 × 768: T2 cu tabel −3…−8 % la 100 % din pași, mai mare la 25 %; fără tabel între −2 % și +1 %. Timpul pe pas: +5…+15 % cu tabel.

## Ce nu spune proba
Modelul e antrenat doar câteva ore, deci e mult mai „crud” decât Kronos; un câștig aici e un semn bun, nu o promisiune pentru placa noastră. Acolo hotărăște doar proba pe motorul nostru.

## Ce a ieșit
(se completează după rulare)

## Paza liniei de bază (adăugată de centru, 23 dec 19:25, după greșeala găsită la pasul 1)
- **Pornirea greutăților e cea a lui Kronos, luată din codul lui (doar citire), nu din memorie** — mai ales pozițiile: la pasul 1 o pornire a pozițiilor de ~50 de ori prea mare a făcut ca linia de bază să nu învețe la mărimea mare și a umflat câștigul tabelului.
- **Înaintea oricărui braț cu tabel:** B0 la 8 × 512 trebuie să învețe normal (pierderea scade lin) și să fie **mai bun** decât un B0 de 4 × 256 la aceiași pași. Dacă nu: te oprești, cauți greșeala, scrii ce ai găsit. Un câștig al tabelului față de o linie de bază stricată nu se raportează.

