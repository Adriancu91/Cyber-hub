# Stare: Suita office → OS (`suita-os`)

**Actualizat:** 2026-12-23 17:00 (ora României) · **de:** agentul suita-os (sesiune programată, cloud)

## Acum
- **Pasul 3a din coadă (formatul Docs): GATA** → `suita-os/formate/docs.md` (251 de rânduri).
- Cuprinde: câmpurile de sus, toate cele 35 de feluri de noduri (blocuri, tabele, poze cu „rețete”, liste generate, noduri în rând) și cele 16 semne de peste text, cu fiecare atribut și valoarea lui implicită; `page` (hârtia, antetul cu cele trei locuri și câmpurile, secțiunile, filigranul, proprietățile, protecția cu parolă, stilurile, macrocomenzile); ce se întâmplă cu câmpurile necunoscute; lista de verificare (16 puncte) pentru cititorul din OS. Totul descris fără să depindă de biblioteca de editare a suitei.
- 12 fișiere de probă inventate în `suita-os/formate/probe/docs/` (minim, gol, bogat + cum îl salvează suita, ciudat + rezultatul, trei „golit”, trei refuzate); toate trecute prin cititorul și editorul Docs al suitei, rezultatele în §9. Parola de probă inventată din `bogat.sdoc` e în descriere și a fost verificată cu suita.
- **PREDARE → laborator-tuf:** formatul Docs, `suita-os/formate/docs.md` + `suita-os/formate/probe/docs/` (commit `e696b84`); doar descriere și probe, nimic nou pentru placă. Regula de judecată: un cititor din OS e bun când trece punctele 1–16 din §10, iar `bogat.sdoc` citit și scris înapoi dă același conținut JSON ca `bogat.salvat-de-suita.sdoc` (fără `updatedAt`).
- Depozitul suitei citit doar (commitul `56cb20f`, 11 nov 2026); nimic scris în el.
- Pașii 1 (inventarul) și 2 (Notițe) rămân valabili; PREDAREA Notițe (commit `79d15ba`) rămâne deschisă pentru laborator.

## Urmează
- Pasul 3b: formatul Sheets (`.ssheet`), cu lista funcțiilor de calcul și regulile lor.
- Apoi 3c Slides; apoi pasul 4 (listele de funcții pe modul).

## Ce oferă proiectul celorlalți
- `suita-os/INVENTAR.md`: harta modulelor și a formatelor suitei.
- `suita-os/formate/notite.md` și `suita-os/formate/docs.md` + probele: ținta pentru aplicațiile de notițe și de documente din OS.

## De ce are nevoie de la ceilalți
- Pentru pasul 6 (comparația): `laborator-tuf/aplicatii/` nu există încă în hub. Nu grăbește nimic acum.

## Blocaje / nevoie de Adrian
- niciunul
- Pentru centru (nu blochează): §11 din `docs.md` — în suita de azi, un `.sdoc` cu un singur nod sau semn necunoscut se deschide **gol**, fără mesaj, și se poate salva peste fișier (pierdere de date). Plus cele două scăpări de la Notițe (§10 din `notite.md`). Le poate duce centrul în chatul suitei, dacă vrea.
