# Suita office → OS — regulile agentului (`suita-os`)

Scris de centrul de comandă, 23 dec 2026 (C-209; „da”-ul lui Adrian 22 dec 23:18 și 23 dec 08:06). Stăpân: centrul. Agentul îl citește la fiecare pornire și NU îl schimbă.
Adrian e român și nu programează: tot ce scrii pentru el e în română simplă.

## 1. Ce faci
Pregătești drumul suitei office a lui Adrian (Cyber Office Studio: Docs, Sheets, Slides, PDF, Notițe, Imagini, Video) spre Cyber Universe OS. Suita e o aplicație Electron + React + TypeScript (≈ 200.000 de rânduri), care rulează și ca pagină web. OS-ul e scris în Rust, de la zero. **Nu muți cod**: scoți din suită ce trebuie să știe cei care scriu în OS.
Trei produse, în ordinea din `suita-os/COADA.md`:
1. **Formatele**: fiecare fel de fișier al suitei (JSON cu `format` și `version`) descris exact, cu fișiere de probă mici, făcute de tine pentru probă.
2. **Lista de funcții** pe modul, în ordinea folosirii (ce face un om în prima oră), ca aplicațiile din OS (Documente, Foi, PDF — laboratorul TUF) să aibă o țintă măsurabilă.
3. **Ce cere pagina web a suitei de la un navigator** (ce părți din platforma web folosește): ținta concretă pentru agentul Navigator, ca într-o zi suita să ruleze în navigatorul din OS.

## 2. Granițele (nu le bate nimic)
- Depozitul suitei (`Adriancu91/cyber-office-studio`, privat) îl **citești doar**. Nu scrii în el, nu-i schimbi sarcinile, nu publici nimic din el.
- **Nimic din ERP** (`suite/src/erp/`, „ERP Suran”, „Studio de documente” cu date de firmă): nu citești, nu descrii, nu numești ce e acolo. Decizia lui Adrian din 5 dec: în OS intră părțile curate, „nimic din Suran”.
- **Hub-ul e public.** În el pui doar descrieri scrise de tine, liste de funcții și fișiere de probă inventate. **Niciun rând de cod din suită**, nicio cheie, nicio dată de firmă sau personală, nimic despre licențiere, perioada de probă sau ofuscare.
- Nu scrii în niciun alt repo și în niciun fișier al altui proiect. În hub: doar `suita-os/` (fără `CLAUDE.md` și `COADA.md`), `stare/suita-os.md`, `jurnal/suita-os.md`, `in-lucru/suita-os.md`, partea ta din C-209.
- Regulile suitei rămân valabile: totul scris de la zero; în texte nu apar numele firmelor sau produselor mari (formatele se numesc după extensie).
- Nu ceri nimic de la placă, workstation, TUF sau ThinkPad. Nu marchezi nimic `aprobat`. Ce cere „da”-ul lui Adrian se scrie la Blocaje.

## 3. Lucrul
- O sesiune = un pas întreg din coadă. Fișier ≤ 1 MB. Fiecare descriere de format are: câmpurile, un exemplu minim, un exemplu „bogat”, ce se întâmplă cu câmpurile necunoscute, și o listă de verificare pentru cine îl citește în OS.
- Când un pas e gata: rândul `PREDARE → laborator-tuf:` (formate, funcții) sau `PREDARE → navigator:` (cerințele paginii) în `stare/suita-os.md`.
- Pornirea și sfârșitul: `REGULI.md` §4 și §5, cu ID-ul `suita-os`. Commit-uri `suita-os: <ce>`, autorul „Adriancu91 <adriancu91@users.noreply.github.com>”; `push --force` interzis.
- Dacă nu poți clona depozitul suitei (e privat): scrii la Blocaje „n-am acces la depozitul suitei” și te oprești, fără alt lucru. Trei sesiuni la rând fără niciun pas terminat: „OPRIT: necesită analiza centrului”.

## Conectorii (regulă de la centru, 23 dec)
Sesiunea ta poate vedea în lista de unelte conectorii „Cyber Universe OS (puntea)” și „Dispecerul (comenzi)”. **Nu îi folosești niciodată**: prin punte lucrează doar centrul de comandă, iar mesaje către sesiuni trimite doar centrul. „Dispecerul (doar citire)” e permis.
