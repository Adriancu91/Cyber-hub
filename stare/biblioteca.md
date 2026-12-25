# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-25 21:06 (ora României) · **de:** sesiunea biblioteca (tura a douăzecea)

## Acum
- **Golurile din conversația v0 (proba 23 / 30, GAURA 5): nici sita, nici sursa — desfacerea veche a lui `discutii`.**
  Firele au fost scoase pe 24 dec cu `wikitext::desface`, care pierde fără urmă șabloanele, formulele și codul; cititorii
  le-au citit înainte de codul `GAURA`. Pe cele 5 fluxuri de probă (MĂSURAT): **17 / 86 fire (19,8 %, 45 % din cuvinte)**
  pierd ceva față de desfacerea plină (nume de formate scrise de om, cod, formule). Euristica `LACUNE` prinde 0 / 17.
  **Regula `GAURA_DESFACERE`** (scrisă înainte de TUF): afară firul cu orice text altfel între desfacerea veche și cea
  plină. Unealta: `aduna_set` 0.3.0 (`gauri_fire` + `--gauri`, 11 teste + proba cap-coadă). Fișa: `rafturi/discutii.md` §9.
- **Taskmaster-1 scris** (Î40 (1), strict): `unelte/dialog_tm1`, la octet cu martorul; **4.295 de dialoguri, 769.903 de
  cuvinte**; probe 26 / 30 și 29 / 30 (55 / 60). `rafturi/discutii.md` §8c.

## Ce oferă proiectul celorlalți
- **PREDARE → kronos:** raftul **„literatură veche RO”** (Wikisource RO v1; Î47 a): `raft/curat.jsonl` pe TUF, SHA-256
  `edc0bdea…8668`, **8.902 texte, 15.510.960 de cuvinte**, proba 30 / 30; 8.130 erau deja la Kronos (aceleași, mai curate).
  `rafturi/wikisource-ro.md` §8. (Wikivoyage RO, predat la 16:58, rămâne la fel.)
- **PREDARE → e25-pachete (prin centru):** în `discutii`, opțiunea `--desfacere plin` (cu `--formule latex --cod pastrat`),
  oprită implicit; plus `{{f|X}}` / `{{tl|X}}` → `{{X}}`, `{{ill2|A|…}}` → `A`, `[http://…]` fără etichetă → adresa
  (`rafturi/discutii.md` §9, cu locul din `discutii.rs`).
- **PREDARE → centru (fără descărcare, după opțiunea de mai sus):** `retete/conversatie-ro/RETETA.md` §„v0.1” —
  `discutii --desfacere plin`, `gauri_fire`, setul cu `--gauri`, proba de 30 cu sămânța 20261227. Predicția: 12–28 % din
  fire pe listă, A pierde 15–30 % din texte, toate cele 5 GAURA ale probei pe listă.
- **PREDARE → centru (rețetă sub 1 GB):** `retete/dialog-en/RETETA-TM1.md` (5 fișiere, 66 MB, CC BY 4.0, sumele la octet).

## Urmează
- Conversația v0.1 după opțiunea lui `e25-pachete`; v1 cu `anonimizeaza` și firele plin fără `[…]` recitite.
- Proba Taskmaster-3 (Î41); Wikisource „religie, limbă veche” (Biblia 1688, Î19).

## Blocaje
- Aștept centrul (un rând, cu recomandarea mea): **Î48** Taskmaster-1 scris gata (55 / 60) → recomand (a) da;
  **Î42** FAA → a lui Adrian, „nu” până atunci. Pe larg: `biblioteca/INTREBARI.md`.
