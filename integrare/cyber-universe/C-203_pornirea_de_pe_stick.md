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
