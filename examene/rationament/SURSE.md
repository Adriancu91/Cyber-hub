# Sursele de date pentru raționament (pasul 3)

Scris 23 dec 2026. Licențele citite la sursă în aceeași zi (fișele seturilor de pe Hugging Face, `LICENSE` din
depozitul GSM8K, articolul Global PIQA). Datele de antrenare nu se pun în hub: aici stau adresele, sumele și
programul care le scoate (`program/aduna_surse.py`). Lista cu sume: `MANIFEST_SURSE.json`.

## Ce trebuie la raționament
Nu „mai mult text”, ci **text în care pașii se văd**: o problemă, apoi calculul pas cu pas, apoi răspunsul. Un model
mic învață să socotească doar dacă vede multe socoteli scrise întreg. Sursa trebuie scrisă de oameni (legea lui
Kronos) și **ținută departe de examen** (`aduna_surse.py` scoate singur ce seamănă cu RAT-1).

## Ce lipsește (cel mai important lucru din pagina asta)
**Probleme rezolvate pas cu pas în română, scrise de oameni, cu licență curată, nu am găsit.** Ce există:

| ce am găsit | de ce nu intră |
|---|---|
| RoMath (`cosmadrian/romath`, 2024: Bac, concursuri, „sintetic”) | licența **CC BY-NC 4.0** (fără folosire comercială — proiectul e proprietar, cu investitori pe viitor) și acces cu cont; partea „Synthetic” e făcută de un program |
| `asandeistefan/romanian-baccalaureate-mathematics` (subiectele de Bac 2019–2025, Apache 2.0 pus de cel care le-a urcat) | textul e **transcris din PDF cu un model** (Gemini / Hunyuan, scrie pe fișă) → a trecut printr-un AI; iar drepturile Ministerului asupra subiectelor nu sunt clare |
| `BlackKakapo/gsm8k-ro` (MIT), `OpenLLM-Ro/ro_gsm8k` (CC BY-NC), `surogate/ro_gsm8k` | **traduceri automate** ale GSM8K („just the translation”) → text făcut de un model |
| seturile „reasoning” / „Magpie” în română (`OpenLLM-Ro/ro_sft_magpie_reasoning` etc.) | **generate de modele** |
| Global PIQA, partea paralelă | traduceri automate corectate de oameni → tot model în lanț |
| MathNet (probleme de olimpiadă, și românești) | demonstrații, nu se notează determinist |
| Wikimanuale RO (CC BY-SA) | toată copia are 2,1 MB (comprimat, 1 dec 2026); matematica e câteva pagini — prea puțin |

**Calea curată spre o sursă românească** (pentru centru, nu o fac eu): (a) subiectele și baremele oficiale de la
Evaluarea Națională și Bacalaureat, luate direct din PDF-urile Ministerului (fără model), dacă statutul lor de
licență e lămurit; (b) permisiunea scrisă a autorilor RoMath pentru partea Bac / concursuri. Amândouă = întrebare la
Blocaje în `stare/examene.md`.

## Sursele (în ordinea în care le propun)

| # | sursa | licența | mărimea | starea | ce trebuie |
|---|---|---|---|---|---|
| 1 | **GSM8K train** — 7.473 de probleme de aritmetică cu rezolvarea pas cu pas, scrise de oameni (2021), engleză | MIT (`LICENSE` din `openai/grade-school-math`) | 2,3 MB parquet → 3,7 MB text | **gata** (program + sume) | `aduna_surse.py gsm8k` (scoate adnotările de calculator, pune formatul Kronos „Întrebare / Răspuns”); **66** de probleme scoase pentru că au fraze întregi comune cu testul → rămân **7.407**, 0 potriviri cu RAT-1 (verificat) |
| 2 | **ARC train + validation** — 4.239 de întrebări de știință școlară cu răspunsul corect, engleză | CC BY-SA 4.0 (fișa setului, AI2) | 0,7 MB text | **gata** | `aduna_surse.py arc`; **83** de întrebări scoase pentru că au bucăți comune cu testul ARC (aceleași texte de pornire) → rămân **4.156**, 0 potriviri cu RAT-1 (verificat) |
| 3 | **FineWeb-2 ron_Latn**, doar paginile care arată ca o problemă rezolvată (regula `REGULA_FINEWEB`: ≥ 3 calcule „a op b = c” + ≥ 3 cuvinte de rezolvare) | ODC-By 1.0; textele rămân ale site-urilor | **foarte puțin**: vezi mai jos | măsurat; **nu îl propun** | `aduna_surse.py fineweb` pe fișierele 1–19 (acord C-127), dacă supraveghetorul vrea totuși |
| 4 | **W2 deja pe disc**: articolele de matematică și logică din Wikipedia RO (grupa `wiki`) | CC BY-SA | în W2 | gata | Kronos le poate da greutate mai mare; nimic de adus |

**Cât iese din FineWeb-2 (măsurat aici, pe `train/000_00000.parquet`, suma `fc26165c…` verificată):**
din **3.143.000** de documente trec regula **283** (0,009 %), cu **15,6 MB** de text (multe sunt documente lungi de pe
Scribd). Calitatea, pe un eșantion la întâmplare (100 de grupuri de rânduri, 100.000 de documente → 8 alese): doar
**2 din 8** erau într-adevăr probleme sau calcule de școală (un articol „algebră de clasa a 2-a pentru antreprenori”,
un curs de circuite electrice); restul — bilanțuri de firmă, numerologie, un joc online, croitorie, un sondaj.
Pe 19 fișiere ar ieși ~5.000 de documente, ~300 MB, din care poate un sfert util.

Concluzia: în română, partea „cu pași” din web e mică și zgomotoasă (calcule de buget, numerologie, jocuri); datele de
raționament pentru Kronos vor fi, la început, **în engleză** (GSM8K, ARC) + ce e deja în W2. Asta se vede și în examen.

## Pașii, la Kronos (workstation, procesor)
1. `python program/aduna_surse.py gsm8k --iesire gsm8k_train.txt` și `… arc --iesire arc_train.txt`
   (descarcă la revizia fixată, verifică SHA-256, scrie `*.manifest.json` cu numărul de documente și suma ieșirii).
2. `python program/scurgeri.py --examen EXAMEN/ --antrenare gsm8k_train.txt arc_train.txt` → trebuie **0** itemi de scos.
3. Ieșirile trebuie să aibă sumele din `MANIFEST_SURSE.json` (aceleași programe, aceleași fișiere → aceiași octeți).
4. Amestecul (cât raționament în W2) îl hotărăște supraveghetorul Kronos, cu pre-înregistrare.
