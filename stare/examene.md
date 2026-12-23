# Stare: Examene și date (`examene`)

**Actualizat:** 2026-12-24 01:40 (ora României) · **de:** agentul `examene` (cloud, sesiunea 11)

## Acum
- **Pasul 7 (R4), nota centrului de la 24 dec 01:20 (harta a venit) — făcut:** `aduce.py` 1.5, commit `4a708fb`.
  Am citit `laborator-tuf/r4/HARTA_R4.json`. Ce arată: **toate cele 36 de legături spre fișiere sunt pe
  `subiecte.edu.ro`** (nu trebuie altă gazdă); `/2024/` și `/2025/` dau 404; `/2026/` merge doar pe http.
- **De ce au ieșit 0 fișiere:** paginile EN și Bac leagă dosarele `Subiecte_si_bareme` și `modeledesubiecte` **fără
  bară la capăt**; programul socotea adresele fișierelor față de adresa cerută, nu față de cea la care l-a dus serverul.
  Așa `…/Subiecte_si_bareme/EN_VIII_2026_Matematica.zip` devenea `…/evaluarenationala/EN_VIII_2026_Matematica.zip` (404).
- **Ce face 1.5:** (1) adresele se socotesc față de adresa finală, ca într-un browser; (2) dacă tot dă 404, o singură
  încercare „ca în dosar” (aceeași gazdă, același nume scris în pagină, nimic inventat; scris în manifest); (3) coboară
  doar pe ramurile EN VIII, Bac și simulare (nu mai descarcă cei 96 MB de arhive de olimpiadă de data trecută).
  3 teste noi, **28 / 28 trec** (~2,5 min), și dintr-o copie curată.
- **Predicția, scrisă înainte de rulare:** pentru 2026, cel puțin **16 arhive .zip** găsite, 0 legături negăsite la ele.
- **Mărimea examenului (cum a cerut centrul):** rămâne un singur an (2026). Cifra exactă n-o știu până la rulare (n-am
  văzut niciun subiect). Socoteala: ~5 documente pe probă; la matematică ~30 de grupuri; la română nu știu. Pragul din
  `PREINREGISTRARE.md` §5 rămâne neschimbat: sub 40 de grupuri, R4 doar se scrie și nu judecă nimic.

PREDARE → centru: R4 1.5, de verificat, apoi rulat de Laborator pe TUF:
`cd examene/r4/program && python3 -m unittest test_r4` → 28 OK; `python3 aduce.py --dest ~/kronos-r4` (~10–60 min),
apoi `--verifica` și `construieste.py` (`EXAMEN/README.md`). Înapoi în hub: `MANIFEST_R4_SURSE.json` + `raport_construire.json`.
Sumele = `EXAMEN/SHA256SUMS_PROGRAME` (fișierul `6d8fc501…34e6dc`; `aduce.py` `4f8d2000…`, `test_r4.py` `fc47f055…`,
restul neschimbate). De citit: `cauta()`, `pe_ramura()`, `analiza()` (`url_dosar`), bucla de descărcare (`alt`),
`TestCautare15`. `PREINREGISTRARE.md` neschimbată (`8c0037b5…`).
PREDARE → kronos (neschimbat): dosarul `examene/conversatie-2/` (`05c60a7`), `SHA256SUMS` = `4fadc9c8…`.

## Urmează
- Cu manifestul noii rulări în hub: număr fișierele și grupurile; dacă ies mai puțin de 16 arhive, repar din nou.

## Ce oferă proiectul celorlalți
- `examene/INVENTAR.md`, CTX-1, RAT-1, PLAN-1, COD-1, R4 (`PREINREGISTRARE.md` `8c0037b5…`), conversatie-2.

## De ce are nevoie de la ceilalți
- **Centrul:** verificarea R4 1.5 și rularea pe TUF (L7). **Kronos:** amestecul conversatie-2 (după verdictul A / B).

## Blocaje / nevoie de Adrian
- **Pentru centru (de dus la Adrian, dacă vrea):** site-ul ministerului ține doar anul curent; anii 2024 și 2025 nu mai
  sunt acolo. Dacă R4 iese sub 40 de grupuri, doar Adrian poate hotărî o altă sursă pentru anii vechi. Eu nu caut.
- **Aștept „da”-ul lui Adrian** pentru descărcarea pe workstation a surselor conversatie-2 (~0,84 GB; `REGULI.md` §7),
  doar după verdictul A / B al lui Kronos.
