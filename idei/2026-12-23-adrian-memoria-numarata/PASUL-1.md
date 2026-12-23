# „Memoria numărată” — pasul 1: verificarea la scară, pe procesor (sarcină pentru proiectul de studii)

**Scris de centru la 2026-12-23 14:23, înaintea oricărei rulări.** Aprobat de Adrian: 23 dec 14:22 („Da”). Pragurile de mai jos nu se schimbă după ce se văd cifrele. Pachetul de la care pornește: `PACHET.md` (același dosar).
**Întrebarea:** mai rămâne câștigul când modelul crește și e antrenat până la capăt, și de unde vine el?

## Ce se rulează
- **Trei mărimi de model:** 2 × 128, 4 × 256, 6 × 384 (aceeași formă ca în pachet). Dacă procesorul permite, și o a patra, mai mare.
- **Textul:** română publică, scrisă de oameni, cu licența notată (de exemplu Wikipedia în română), destul cât modelul cel mai mare să nu rămână fără text. Împărțit în: **A** = ce citește modelul; **B** = text în plus, de cel puțin 3 ori cât A, pe care îl vede doar tabelul; **probă** = text nevăzut nici de model, nici de tabel.
- **Brațele, la fiecare mărime:**
  - **B0** — fără tabel, 2 rulări cu semințe diferite (din ele iese zgomotul);
  - **T1** — tabel numărat **doar pe A**, cu „fără propria apariție” **și** scos la întâmplare 30 %, împreună;
  - **T2** — tabel numărat pe **A + B**, cu aceleași două piese împreună.
- **Cât se antrenează:** linia de bază B0 merge până când nota pe probă scade cu mai puțin de 0,5 % în ultimii 1.000 de pași (cu o limită de pași scrisă dinainte). T1 și T2 primesc **exact același număr de pași** ca B0 de aceeași mărime.
- **Ce se notează:** biți pe octet pe probă, la T1 și T2 **cu tabel și fără tabel**; timpul pe pas; mărimea tabelului; la ce pas ajunge fiecare braț la nota finală a lui B0.
- **Fără alt AI** în nicio verificare (proba cu Haiku rămâne în afara acestui pas).

## Pragurile (la modelul cel mai mare)
- **P1 (ajută):** T2 cu tabel e mai bun decât B0 cu **cel puțin 2 %** și cu cel puțin de două ori zgomotul dintre cele două rulări B0.
- **P2 (merge și fără):** T2 rulat fără tabel e cel mult **1 %** mai slab decât B0.
- **Verdictul:** P1 și P2 → ideea merge mai departe (tabelul mare și motorul, în simulare). P1 pică → ideea se oprește aici. P1 trece și P2 pică → se mai încearcă o dată cu 50 % scos; dacă tot pică, se oprește.
- **De raportat, fără prag:** T1 față de T2 (cât din câștig vine din textul în plus) și cum se schimbă câștigul de la o mărime la alta (tendința, cu cifrele).

## Ce cred dinainte (centrul)
T2: −12…−18 % la 2 × 128, −4…−8 % la 6 × 384; T1 (același text): aproape de zero la modelul mare, sub 2 %; fără tabel, T2 între −2 % și +1 % față de B0.

## Ce se aduce înapoi la centru
Un singur fișier: tabelul cu cifrele pe mărimi și brațe, zgomotul, verdictul pe P1 / P2, costurile și ce n-a mers. Centrul îl pune aici, sub „Ce a ieșit”.

## Ce a ieșit
- **Parțial, 23 dec 16:26 (din proiectul de studii, adus de Adrian ca imagine): mărimea 2 × 128, 4.000 de pași, zgomot B0 0,2 %.** T2 (tabel din A + B): **−36 %** față de B0; rulat fără tabel: **−8 %**. T1 (tabel doar din A): **−30 %**; fără tabel: −8 %. Față de ce credea centrul dinainte (T2 −12…−18 %; câștigul aproape tot din textul în plus): **mai bine decât prezis, și centrul s-a înșelat la sursă** — la modelul mic, cea mai mare parte vine din mecanism (T1), iar textul în plus adaugă ~6 puncte. Nu e încă verdictul: se judecă la 6 × 384 (așteptat ~22:00).
- **ANULAT, 23 dec 18:49 (proiectul de studii, adus de Adrian 19:22 ca imagine): cifrele parțiale de mai sus NU mai sunt valabile.** Proiectul de studii a găsit singur o greșeală în codul lui: pornirea pozițiilor era de ~50 de ori prea mare față de cea de la Kronos. La 6 × 384 linia de bază nu învăța deloc; la modelele mici doar le încetinea (de aceea 4 × 256 ieșise mai slab decât 2 × 128), iar câștigul tabelului apărea mai mare decât e. A schimbat doar acea setare, a notat abaterea în fișierul de setări înaintea rezultatelor noi, rulările vechi stau separat și nu intră în verdict. Pasul 1 se reia de la capăt; rezultatul întreg: pe la 00:30–01:00 (24 dec). **Până atunci nu există nicio cifră a câștigului** — nici −36 %, nici părerea centrului despre mecanism nu se folosesc.
- Lecția, pusă și în `PASUL-1b.md` și în `echipa-25/SIMULARI-COMUN.md`: întâi se dovedește că linia de bază învață (modelul mai mare nu iese mai slab decât cel mic la aceiași pași), abia apoi se judecă un braț.
- **Despărțirea testului (răspunsul proiectului de studii, adus de Adrian 23 dec 19:33):** da, pe articole întregi — cele 336 de mii de articole amestecate cu o sămânță fixă, primele 2.000 = proba, restul în A și B; niciun articol împărțit. **Limita spusă de el:** Wikipedia are multe articole după același șablon (sate, comune, specii), așa că **15 % din bucățile de 12 simboluri din probă apar la fel și în antrenare**; o scrie în raport.
- **Cerut de centru pentru raportul reluat (fără nicio antrenare în plus):** câștigul tabelului dat **separat** pe pozițiile din probă al căror context apare și în antrenare (cele ~15 %) și pe restul (~85 %). Un tabel de numărări câștigă ușor pe șabloane; ce contează pentru Kronos e câștigul pe textul nevăzut. Pragul P1 se judecă pe tot (cum a fost scris dinainte); împărțirea e doar lămurire, nu prag nou.
- **Primit de proiectul de studii (23 dec 19:45, adus de Adrian ca imagine):** fiecare rulare păstrează acum pierderea pe fiecare poziție din probă; pozițiile cu contextul de 12 simboluri prezent în antrenare: **15,0 % (207.627 din 1,38 milioane)**; raportul dă câștigul separat pe cele două grupe, pragurile rămân pe tot testul; trecut în setări dinainte. Limită: primul braț (6 × 384, B0, sămânța 1) pornise fără salvarea pe poziții, deci împărțirea la 6 × 384 se face pe sămânța 2. De verificat în raport: la 6 × 384 comparația pe grupe e între brațe cu aceeași sămânță (B0 și T2, amândouă pe sămânța 2).
- **Primul rezultat al rulării reluate, la 6 × 384 (proiectul de studii, 23 dec 21:56, adus de Adrian 22:06 ca imagine; cifre MĂSURATE, nu verdictul final):** **P1 trece** — cu tabel 1,356 biți pe octet față de 1,585 fără tabel (B0): **−14,4 %**, zgomot 0,3 %. **P2 cade** — același model rulat fără tabel iese cu **+12,5 %** mai slab decât B0 (pragul: cel mult 1 %). **Împărțirea cerută de centru:** pe cele 15 % de poziții cu contextul văzut în antrenare câștigul e −39 %; **pe restul de 85 % e −12 %**. După regula scrisă dinainte, T2 se reia o dată cu tabelul scos la 50 %; raportul întreg pe la 03:00.
- **Cum citește centrul (înaintea raportului final):** câștigul nu e doar recitare de șabloane — rămâne −12 % pe textul nevăzut. Dar modelul s-a rezemat pe tabel: fără el e mai slab decât unul antrenat simplu, iar regula lui Adrian pentru Kronos e „ajutor, nu înlocuitor; Kronos merge și fără”. De urmărit în raportul final: cu tabelul scos la 50 %, P2 coboară sub 1 % și P1 rămâne peste 2 %, mai ales pe cele 85 %? Proba pe forma lui Kronos (`PASUL-1b`) nu mai poate rula pe placa laptopului TUF (simulările de acolo sunt oprite din 23 dec, pentru siguranța laptopului): locul ei se hotărăște după raport.
- **Regula de judecare, convenită cu Adrian înaintea raportului final (23 dec 22:10, „Da la amândouă. Dar depinde și dacă avem un rezultat mai neașteptat”):** ideea merge la proba pe forma lui Kronos dacă, cu tabelul scos la 50 %, (1) modelul rulat fără tabel e cel mult cu 1 % sub cel antrenat simplu și (2) câștigul cu tabel rămâne peste 2 %, mai ales pe textul nevăzut. Dacă raportul aduce ceva neașteptat (în bine sau în rău), nu se aplică regula orbește: se judecă din nou, împreună.
(se completează după raportul final)
