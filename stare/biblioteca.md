# Stare: Biblioteca lui Kronos (`biblioteca`)
**Actualizat:** 2026-12-26 16:52 (ora României) · **de:** sesiunea biblioteca (tura a douăzeci și cincea)

## Acum
- **B4, raftul „legi istorice” din Wikisource RO (Î21), fără nicio descărcare nouă:** unealta `alege_legi` (alege și
  etichetează, nu atinge textul; la octet cu martorul) a ieșit exact cum era prezisă: 107 candidați → 30 `ro` + 17 `md`
  + 52 anexe-liste + 3 fără diacritice + 2 scurte + 2 acte de partid fără anul bun + 1 Transnistria.
- **Proba (tot raftul `ro`, citit de mine): întâi 20 / 30 — predicția (≥ 27) a picat;** regulile îndreptate
  (`curata_texte` 0.4.0: `--fara-coada-wiki` cu anexe și cuprins, `--def-wiki` pentru „Art. 1. :”; pragul de diacritice
  40 ‰), apoi **24 / 29 = 83 %: raftul NU e „gata”.** Ce rămâne cere îndreptări de mână (~10 cuvinte în 3 texte), o dare
  de seamă de scos și un text copiat dintr-o bază de date → **Î54**. Fișa `rafturi/legi.md` §8–§9.
- Raftul `md` (Republica Moldova și Basarabia, 125.406 cuvinte): 7 din 17 sunt copiate de pe portalul lor → Î54 (2).
- `curata_texte` 0.4.0 fără opțiunile noi dă la octet ce dădea 0.3.0 (încercat pe tot Wikisource-ul).
- Predarea `e25-pachete` (v11) luată: rețeta conversației scrie acum suma v11 (`94fc1ed0…`); predicția neschimbată.

## Ce oferă proiectul celorlalți
- **PREDARE → centru (rețete fără descărcare):** `retete/alecsandri-1866/RETETA.md`; `retete/conversatie-ro/RETETA.md`
  (v0.1 cu `plin` v10 sau v11, blocul „26 dec seara”; `--oameni` doar la „da” pentru Î52).
  `retete/legi-istorice/RETETA.md` e scrisă cu sumele, dar **nu e de rulat** până la Î54.
- **Pentru `e25-pachete` (prin centru):** Î53 (2) anul morții la subpagini, `<poem>:`; Î54 (3) „Art. 1. :” din `;… :`.
- **PREDARE → kronos (rămân):** „Taskmaster-3”, „Taskmaster-1 scris”, „literatură veche RO” (rest știut: 217 „Note” goale).

## Urmează
- După Î54: îndreptările (sau scoaterea) celor 3 texte, `NU_E_ACT`, `COPIE_BAZA_DATE`, a treia probă, apoi „gata”.
- După Î52 / Î53: v0.1 cu `--oameni`, Alecsandri → kronos. Altfel: B4 mai departe (actele UE în română, Î9).

## Blocaje
- Aștept centrul (aprobare): **Î54** — recomand (1)(a)(i), (b), (c) și (2)(b); **Î52** (1 a); **Î53** (1 a), (2) (i)–(iii).
  **Î42** FAA și transcrierea Bibliei (Î51) le duce centrul lui Adrian. Pe larg: `biblioteca/INTREBARI.md`.
