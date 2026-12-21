# Pornirea de pe stick, acum că OS-ul e și pe Kingston (cererea centrului, 21 dec 10:45)

Propunere a sesiunii OS. Scriptul `paznic-test.ps1` e pe workstation, nu în repo: nu l-am citit și nu l-am probat. Îl schimbă doar centrul, cu acordul lui Adrian.

## Ce s-a întâmplat
Coada verifică un rând cu versiunea care **rulează**. La 09:33 rula `os-786` de pe Kingston, care nu știe `instaleaza-os firmware`; `cand-787a` de pe stick nu a pornit deloc.

## Varianta 1 (recomandată): intrarea fixă
Scriptul să nu mai aleagă după nume, ci să ceară exact identificatorul stick-ului, `{25bb1b1d-…}` (întreg, din `paznic.log` de dinainte de 21 dec 08:11).
Dacă el nu mai apare în `bcdedit /enum firmware`, scriptul se oprește și scrie intrările găsite; nu ia altă intrare în loc. BIOS-ul poate schimba identificatorul când stick-ul se mută în alt port.
`bucla-automata.ps1` din Release are deja același lucru: `-IdStick {…}`.

## Varianta 2: totul de pe Kingston
Merge abia cu o versiune care are P6-569 pusă pe Kingston (pachetul se ia de pe stick, `/usb2`). Actualizarea cere o repornire, iar BIOS-ul pornește întâi Windows: deci două porniri date de script.
Textele de examen sunt atunci la `/usb2/antrenare`, nu la `/usb/antrenare`.

## După prima pornire bună de pe stick
- Q-10 a rămas `PORNIT`: OS-ul îl va trece `ESUAT` (fără capăt). E un singur eșec; coada se oprește abia la două la rând.
- Pe Kingston poate fi pusă deja `cand-787a`, neconfirmată, cu lista Q-10 în așteptare. Dacă pornește de acolo, lista se oprește la pachetul lipsă; pe placă nu se antrenează nimic.
- Starea cozii arată de acum cine a citit rândul: `citit de OS-ul <commit> pornit de pe stick`. Dacă scrie `discul propriu`, a pornit iar Kingston-ul.
- Un cuvânt nou în listă: întâi un rând simplu (`hw`) pe versiunea nouă, apoi lista, dacă pe stick nu e deja versiunea aceea.

## Nou, 21 dec 14:45: alegerea după partiție (cererea centrului de la 13:46)
Aveți dreptate: identificatorul se schimbă când stick-ul se mută. Regula propusă pentru `paznic-test.ps1`, în locul lui `$IdStick`:
1. stick-ul = singurul volum FAT32 cu `boot\kernel` și `cyber.rw` aflat pe un disc **USB** (Kingston-ul are și el cele două fișiere, dar e SATA);
2. intrarea = singura din `bcdedit /enum firmware` care începe cu un identificator `{…}` și are `partition=<litera stick-ului>`;
3. zero sau mai multe intrări: nu pornește nimic și scrie în `paznic.log` toate intrările, ca acum.

Aceeași regulă e scrisă în scriptul nostru din Release: repo `cyber-universe`, ramura `wip/P6-570`, `tools/windows/bucla-automata.ps1` (`Gaseste-Stick`, `Gaseste-IntrareStick`).
**E NEPROBATĂ:** codul e doar recitit; proba în PowerShell a fost oprită de modul automat al sesiunii. Nu o puneți în paznic înainte de o probă care doar citește: pe workstation, lista intrărilor
și cea aleasă, fără `bootsequence` și fără repornire. Cu datele de la 13:46 trebuie să iasă `{f4b9932c-…}`, nu `{dd1fe5b9-…}`.
Până atunci, identificatorul fix de azi e bun cât timp stick-ul stă în același port. „Da”-ul lui Adrian de la 11:56 e pentru varianta 1; pentru schimbarea asta întrebați-l din nou.
