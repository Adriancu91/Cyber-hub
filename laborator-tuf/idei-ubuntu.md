# Idei din Ubuntu pentru Cyber Universe OS

**Scris: 2026-12-04, noaptea** · sesiunea „Laborator TUF” · Ubuntu 24.04.5 LTS (GNOME 46) pe TUF

**Cum s-a făcut:** am explorat Ubuntu ca utilizator, **din terminal și citind setările**: aplicațiile instalate, panourile din Settings, programările de actualizare, preferințele din Files. N-am dat clic în interfață. **N-am schimbat nicio setare.**
**Clean-room:** totul e descris din **comportament**, fără cod copiat. Ubuntu/GNOME sunt GPL: se pot citi ideile, nu se copiază codul (vezi `CLEAN_ROOM.md`).
Am ținut cont de ce are deja OS-ul: `actualizeaza`, `desktop`, `editor`, `files`, `monitor`, `settings`, `terminal`, managerul de module.

**Greutate:** mic (zile) · mediu (1–2 săptămâni) · mare (luni).

| # | Idee | Ce face Ubuntu (din comportament) | De ce ne-ar ajuta | Greutate |
|---|---|---|---|---|
| 1 | **Actualizări de securitate automate** | O dată pe zi descarcă singur lista de actualizări și instalează **doar reparațiile de securitate**, în fundal, la o oră întâmplătoare (pe TUF: dimineața). Restul așteaptă acordul omului. | `actualizeaza` ar putea face la fel: reparațiile urgente singur, versiunile mari doar cu „da”. | mediu |
| 2 | **„Repornire necesară”** | După o actualizare care schimbă nucleul, apare o notificare care cere repornirea. | Un rând simplu după `actualizeaza`: ce s-a schimbat și dacă trebuie repornit. | mic |
| 3 | **Magazin de aplicații** | App Center: căutare, categorii, pagină cu descriere și poze, butoane „Instalează” / „Elimină”, lista celor instalate și a actualizărilor. | O față prietenoasă pentru managerul de module, pentru Adrian, fără comenzi. | mediu |
| 4 | **Aplicații cu permisiuni** | Pachetele „snap” rulează izolat. Fiecare are o listă de lucruri la care are voie (rețea, fișiere personale, cameră), vizibilă și modificabilă în Settings → Aplicații. | Modulele ar declara ce au voie, iar sistemul ar refuza restul. Important când Claude rulează programe în OS. | mare |
| 5 | **Revenire la versiunea anterioară** | Snap păstrează 2–3 versiuni vechi ale fiecărei aplicații și poate reveni la cea dinainte dacă cea nouă nu merge. | Pe stick: ultimele 2 versiuni de OS, cu alegere la pornire. Dacă un `os-NNN` pică pe placă, revii fără să rescrii stick-ul. | mediu |
| 6 | **Monitor de sistem mai bogat** | System Monitor: procese cu procesor/memorie (sortabile, cu buton „Oprește”), grafice pe ultimele 60 s pentru procesor, memorie și rețea, spațiul pe discuri. | `monitor` ar câștiga grafice în timp și oprirea unui proces blocat. | mic–mediu |
| 7 | **Hartă a spațiului pe disc** | Disk Usage Analyzer desenează dosarele ca inele: mărimea arată cât ocupă fiecare. | Vezi imediat ce umple stick-ul (modele Kronos, jurnale). | mic–mediu |
| 8 | **Vizualizator de jurnale** | Logs: toate mesajele sistemului, pe categorii (importante, aplicații, sistem, securitate, hardware), cu căutare și oră. | Jurnalul de panică și jurnalele testelor de pe placă, citite pe ecran, fără alt calculator. | mic |
| 9 | **Discuri** | Disks: lista discurilor și partițiilor, starea de sănătate a discului (SMART), formatare, creare și scriere de imagini de disc. | Măcar partea de citire: ce stick, ce partiții, cât spațiu, sănătate. Scrierea e riscantă și doar cu „da”. | mediu |
| 10 | **Căutare instantă în fișiere** | Un serviciu din fundal indexează numele (și conținutul) fișierelor. Căutarea din Files și din meniu răspunde pe loc. | Căutare rapidă în documente și jurnale, mai ales pe discuri mari. | mediu |
| 11 | **Lansator cu căutare** | Tasta Super deschide un ecran: scrii câteva litere și apar aplicații, setări, fișiere, chiar și un calcul. | Un singur loc din care pornești orice, foarte rapid din tastatură. | mediu |
| 12 | **Profiluri de putere** | Un comutator cu 3 poziții: Performanță / Echilibrat / Economie (pe TUF e pus pe Performanță). | Legat de paza termică: „Economie” pentru teste lungi pe placă, „Performanță” pentru antrenare. | mic (comutatorul) – mare (efectul real pe hardware) |
| 13 | **„Despre sistem”** | Settings → Despre: modelul calculatorului, procesorul, memoria, placa video, discul, versiunea sistemului. Separat, un serviciu verifică periodic firmware-ul componentelor. | O pagină care spune exact pe ce hardware rulează OS-ul. Utilă în rapoartele de test de pe placă. | mic |
| 14 | **Setări pe panouri, cu căutare** | ~25 de panouri: rețea, Wi-Fi, Bluetooth, afișaj, sunet, putere, confidențialitate, utilizatori, limbă și regiune, accesibilitate, aplicații implicite. Căsuța de căutare găsește setarea după nume. | `settings` organizat la fel, ca Adrian să găsească orice scriind un cuvânt. | mediu |
| 15 | **Confidențialitate** | Un panou cu ce aplicație are acces la cameră, microfon, localizare, istoric de fișiere, plus ștergerea fișierelor temporare și a coșului după X zile. | Transparență când Claude sau un modul cere acces la ceva. | mediu |
| 16 | **Coș de gunoi** | În Files, „Șterge” mută fișierul în Coș, de unde poate fi recuperat. Ștergerea definitivă e separată și ascunsă implicit. | Protejează de greșeli, mai ales când un agent șterge fișiere. | mic |
| 17 | **Files mai comod** | Bară de adresă în care poți scrie calea, previzualizare cu Space, sortare, fișiere ascunse la cerere, tab-uri, numărul de elemente din dosar. | Îmbunătățiri mici, dar zilnice, pentru `files`. | mic–mediu |
| 18 | **Seif pentru parole și chei** | Parolele și cheile (de exemplu token-ul GitHub) stau criptate și se deblochează la logare. Aplicațiile le cer de la seif, nu le citesc dintr-un fișier simplu. | Azi `gh-trimite` citește token-ul dintr-un fișier simplu (`/etc/github.token`). Un seif l-ar proteja. | mediu–mare |
| 19 | **Raport când o aplicație cade** | Când un program se închide brusc, Ubuntu salvează ce s-a întâmplat și propune trimiterea raportului. | Leagă de jurnalul de panică: fiecare cădere ar avea un raport gata de pus în hub. | mic–mediu |
| 20 | **Deschidere după tipul fișierului** | Dublu-clic pe un fișier îl deschide în aplicația potrivită (text → editor, poză → vizualizator). Lista se schimbă în Settings → Aplicații implicite. Bara laterală ține aplicațiile favorite. | `files` → `editor` / `web` automat, plus o bară cu aplicațiile preferate pe `desktop`. | mic–mediu |

**Primele 5 recomandate (raport bun între folos și efort):**
1. #16 Coș de gunoi
2. #8 Vizualizator de jurnale
3. #13 „Despre sistem”
4. #2 „Repornire necesară”
5. #5 Revenire la versiunea anterioară (cea mai utilă pentru placă)

**Doar propuneri.** Nimic nu intră în plan fără aprobarea lui Adrian (prin centru / `idei/`).
