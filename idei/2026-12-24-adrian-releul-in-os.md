# Idee (Adrian, 24 dec 2026, 10:14): releul direct în OS, să nu mai depindem de un al doilea calculator

**Vorbele lui:** „ca să nu mai depinde de tuf pentru releu să instalăm releul direct în os să pornească odată cu osul și nu mai depindem de un al doilea pc”.

**De ce acum:** laptopul TUF (pe care stau releul, Dispecerul și bancul) are bateria obosită: 98 → 95 % într-o noapte și o dimineață, alarmă la 09:37. Dacă se stinge, nu mai pornește fără Adrian — și atunci centrul nu mai ajunge la OS.

**Ce trebuie lămurit întâi (centrul):** releul nu e doar un program; e **locul cu adresă la care se poate ajunge din afară**. Workstation-ul stă în spatele routerului de acasă, deci OS-ul poate doar să sune el în afară. Releul mutat în OS ar avea nevoie de o adresă la care să ajungă legătura centrului și telefonul. De aici variantele de studiat, fiecare cu: de cine mai depindem, cât e de lucru, ce are de făcut Adrian, ce se deschide spre afară.
1. **OS-ul intră el în rețeaua privată** (un client scris de noi, de la zero, după descrierile publice ale protocolului): telefonul ar ajunge direct la OS, fără releu.
2. **OS-ul ascultă el direct** (server cu certificat adevărat + o ușă deschisă în router + nume): fără al doilea calculator, dar workstation-ul stă cu fața la internet.
3. **Un releu de rezervă**: OS-ul încearcă întâi releul de pe TUF, apoi al doilea (pe alt aparat care stă mereu pornit); nu scapă de „al doilea aparat”, dar scapă de „un singur punct care cade”. Cel mai puțin de lucru.
4. **Releul mutat de pe laptop pe un aparat mic, mereu în priză**, fără baterie care să obosească.

**Granițe:** amănuntele de siguranță ale releului nu se scriu în hub (depozit public); rămân la centru și la Adrian, în chat. Nimic nu se schimbă la releul de azi până nu hotărăște Adrian.

**Stare:** la studiu — `e25-cercetas` (ce există public, cât e de lucru la varianta 1) și sesiunea `telecomanda` (ce ar însemna pentru pagină și pentru OS). Centrul îi aduce lui Adrian variantele cu o recomandare.
- **24 dec 13:32 — fișa cercetașului** (`echipa-25/e25-cercetas/fise/R-releu-fara-al-doilea-calculator.md`, din surse publice): varianta 1 (OS-ul intră singur în rețeaua privată) ~8–13 sesiuni OS, o parte nedescrisă public; 2 (OS-ul ascultă direct) ~4–6, dar deschide workstation-ul; 3 (releu de rezervă) ~1; 4 (o cutie mică mereu pornită) 0. Verdictul fișei: **acum 4, apoi 3; 1 mai târziu; 2 nu.** De dus lui Adrian diseară.
