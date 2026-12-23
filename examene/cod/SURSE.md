# Sursele de date pentru cod (pasul 5)

Scris 23 dec 2026. Licențele citite la sursă în aceeași zi (`LICENSE` din depozitele HumanEval, google-research și
Exercism la reviziile fixate; fișa MBPP a Google pe Hugging Face). Datele de antrenare nu se pun în hub: aici stau
adresele, sumele și programul care le scoate (`program/aduna_surse.py`). Lista cu sume: `MANIFEST_SURSE.json`.

## Ce trebuie la cod
Text în care **o cerință e urmată de codul care o rezolvă** (și, ideal, de teste): exerciții rezolvate, documentație
cu exemple, cod cu docstring-uri bune. Sursa trebuie scrisă de oameni (legea lui Kronos), **de dinainte de 30 nov
2022** (lansarea modelelor de chat; Kronos-Cod a propus chiar 29 iun 2021, apariția Copilot) și ținută departe de
examen (`aduna_surse.py` aruncă orice text cu un 13-gram comun cu COD-1).

## Ce e deja în W2 (grupa `cod`, `docs/DATE_surse.md` din Kronos)
- The Stack smol (Python, 10.000 de fișiere) + 3 fișiere din The Stack dedup (Python): cod de pe GitHub, licențe
  permisive pe fișier, **0,68 GB** după curățare. Scris de oameni, dar fără date; o parte poate fi de după 2021.
- `cod_instruct` = self-oss-instruct-sc2 (50.000 de perechi): **generat de un model** (StarCoder2), moștenit — după
  nota centrului din 23 dec 08:31 nu se folosește în nimic nou. L-am folosit **doar ca să caut scurgeri** (e în W2).
- Kronos-Cod are deja un plan mare de cod scris de oameni (`docs/kronos_cod/SURSE.md`: arhivele PyPI și crates.io de
  dinainte de 29 iun 2021, depozite mari, FreeBSD; ~3 miliarde de simboluri, licențe MIT / Apache / BSD verificate de
  două ori). **Nu îl dublez:** e sursa mare potrivită dacă etapa „cod” vrea mult cod; Kronos-Cod e parcat
  (`DECIZII.md`, „Parcate”), deci pornirea lui o hotărăște centrul / Adrian.

## Sursele noi (mici, dar exact în forma „cerință → cod”)

| # | sursa | licența | mărimea | starea | ce trebuie |
|---|---|---|---|---|---|
| 1 | **MBPP fără partea de test** (problemele 1–10 și 511–974: exemple, validare, antrenare — împărțirea autorilor), în formatul autorilor (cerința + 3 teste + `[BEGIN]` cod `[DONE]`), 2021 | CC BY 4.0 (fișa Google); depozitul: Apache-2.0 | **345 de probleme, 187 KB** | **gata** (program + sume) | `aduna_surse.py`; **129** din 474 aruncate pentru un 13-gram comun cu COD-1 (MBPP are probleme aproape la fel între părți: am văzut 32 de probleme de test atinse de restul MBPP) → 0 potriviri |
| 2 | **Exercism, pista Python**, copia din **29 nov 2022** (`9f7befe`): 148 de exerciții (129 „practice” + 19 „concept”): introducerea + cerința (`.docs/*.md`) + soluția model a autorilor (`.meta/example.py` / `exemplar.py`) | MIT („Copyright (c) 2021 Exercism”, `LICENSE` la revizia fixată) | **146 de exerciții, 568 KB** | **gata** (program + sume) | `aduna_surse.py` (cere `git`); 2 aruncate (`etl`, `say`) pentru 13-grame comune cu COD-1. Testele Exercism nu intră: sunt făcute dintr-un generator pe șabloane |

Împreună: **~0,75 MB** — puțin lângă cele 0,68 GB de cod din W2. Rostul lor nu e mărimea, ci forma: învață modelul
legătura „cerință în cuvinte → funcție”, exact ce cere COD-1. Kronos le poate da greutate mai mare în amestec.

## Ce lipsește (cel mai important lucru din pagina asta)
**Probleme de programare în română, scrise de oameni, publice, cu teste și cu licență curată, nu am găsit.**

| ce am căutat / știu | de ce nu intră |
|---|---|
| pbinfo.ro, infoarena.ro (probleme de olimpiadă în română) | site-uri cu drepturi proprii; nu am găsit azi o licență deschisă (nu le-am putut citi din cloud) → îndoială = nu intră; de verificat dacă centrul vrea |
| Subiectele oficiale de Bacalaureat la informatică (pagina ministerului) | „da”-ul lui Adrian (23 dec 10:48) e **doar pentru examen**, nu pentru antrenare; și cer C/C++/Pascal pe hârtie, fără teste |
| Documentația Python în română | nu știu de o traducere oficială în română (nu am putut verifica azi la sursă); oricum licența PSF e pe lista „necesită Adrian” a Kronos-Cod |
| Rosetta Code (aceeași problemă rezolvată în multe limbaje) | licența (GFDL) nu am putut-o citi azi la sursă (rosettacode.org nu e la îndemână din cloud) → nu intră; de verificat |
| CodeContests, APPS (probleme de concurs) | enunțurile vin de pe Codeforces / AtCoder etc., cu drepturi neclare ale site-urilor → nu intră |
| Seturi „instruct” / „sintetice” de cod (Magicoder, OSS-Instruct, Evol-Instruct, Code Alpaca …) | **generate de modele** |
| HumanEval+, MBPP+, HumanEval-X, MultiPL-E | copii ale examenului (cu teste în plus sau traduse în alte limbaje) — **interzise în antrenare** (`MANIFEST.json`) |

Dacă etapa „cod” trebuie să fie și în română, singura cale curată pe care o văd: cerințe în română scrise de
**oameni** (Adrian sau voluntari) — asta cere „da”-ul lui Adrian și nu e treaba mea.

## Programul
`python program/aduna_surse.py --surse surse/ --examen EXAMEN/ --iesire date_cod/ --manifest MANIFEST_SURSE.json`
→ `cod_mbpp_rest.txt` (`49a12970…`), `cod_exercism.txt` (`73ca83a3…`), `aruncate_surse.json`. Texte despărțite de
două rânduri goale. Rulează de la zero în ~2 s (plus clonarea Exercism).
