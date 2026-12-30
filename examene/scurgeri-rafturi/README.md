# Scurgerile examenelor față de rafturile noi (C-216) — partea `examene`

Scris de agentul `examene`, 28 dec 2026, 19:30–19:40 (pornirea centrului 19:15; Adrian 19:11: „Accelerează la maxim”).
Regula tuturor examenelor rămâne: **niciun item al unui examen ținut deoparte nu apare în învățare; la o potrivire se scoate
textul din învățare, nu itemul.** Aici doar: ce examen se verifică față de ce raft, cu ce unealtă, ce aștept (scris înainte de
orice cifră) și unde stau sumele azi. Nimic din texte în hub.

## Unealta
`scurgeri_raft.py` (doar Python standard, merge pe TUF lângă rafturi; sr-1.1: 10 teste OK, unul arată că dă **aceleași** cifre și id-uri
ca `conversatie-mica/program/scoate_din_set.py` la CM-1). Două căutări, fiecare cu regula ei deja scrisă: `caractere50`
(R4 / CM-1: bucăți de 50 de caractere, formulele din ≥ 3 itemi nu se numără) și `cuvinte6` (lista lui Adrian: 6 cuvinte la
rând, întrebările scurte întregi, fără formule). Ieșirea: numere + id-urile itemilor atinși + (cu `--ids-scoase`) id-urile
înregistrărilor de scos din raft. Sume: `SHA256SUMS`.

## Tabelul (raft nou × examen ținut deoparte)
| raftul nou (C-216) | sumele azi | examenul de verificat | unde / cine | comanda | aștept (scris acum) |
|---|---|---|---|---|---|
| **dezbateri UE** (Europarl RO 2007–2011) | **MĂSURAT 19:25:** `ep/texte.jsonl` `b5546d97…a782` (= rețeta; 1.238 texte) | CM-1 (623 de itemi) | TUF, Laboratorul, la sumele raftului (`itemi_cm.jsonl` e îngăduit pe TUF ca fișier de lucru) | `--examen itemi_cm.jsonl --fel cm --metoda caractere50 --raft <europarl>.jsonl --nume-raft dezbateri-ue` | **0** itemi atinși (CM = Oracol, Cafenea, XQuAD: altă lume) |
| | | R4 2026 | workstation, Kronos: raftul trecut în `surse_zero.json` | `scurgeri_zero.py` (neschimbat) | 0 (ani diferiți; regula zero nu scoate anul din formule) |
| | | textul de probă §9 (sursa A = dezbaterile PE 2024–2026) | la construirea lui, înaintea fixării | `--fel text --metoda caractere50` | **multe formule de ședință** („Domnule președinte, …”): documentele scurte cu ele pot ieși; numărul se scrie înainte de fixare (`masurare-ro/RISCURI.md` 2) |
| **DGT-TM 2012** (drept UE, traducere) | **MĂSURAT 19:41:** `tm/texte.jsonl` `30d8f9cd…35c6` (2.526 acte) | CM-1; R4 | ca mai sus | ca mai sus | 0; 0 |
| **discuțiile articolelor Wikipediei RO** (spațiul 1, până în 2022; Î71) | **v2 MĂSURAT 19:30:** `fire-v2/fire.jsonl` `35af1d67…becb` (5.436 fire), deoparte | **CM-1, mai ales CM-O / CM-C** (firele Oracolului și Cafenelei pot fi mutate sau citate în discuțiile articolelor) | TUF, Laboratorul, pe ieșirea v2 a rețetei (după Î71) | ca la Europarl, `--nume-raft discutii-articole-ro` | **câțiva** itemi atinși, ≤ 10 din 623 (mutări de fire); toate înregistrările atinse se scot din raft |
| | | EC-1 (Kronos) | workstation, filtrul Kronos (`unelte/scurgeri_examen.py`) | al lui Kronos | 0 la EC-1 răspunsuri (EC-1 vine din altă parte) |
| **`adrian-carti`** (20 de capitole, 10.104 cuvinte; M-81) | `invatare.jsonl` `0b1f462c…c516` (M-81, 18:44) | CM-1; R4; **`lista-adrian-01`** (când există) | TUF | CM-1 ca mai sus; lista: `--examen lista-adrian-01.txt --fel lista --metoda cuvinte6 --raft <adrian-carti>.jsonl` | CM-1: 0; R4: 0; lista: **nu știu** — le scrie același om; e raftul cel mai de păzit |
| Wikibooks EN / Simple English Wikipedia / Wikiversity EN / Wikivoyage EN (C-216 (T) 3) | rețete în lucru | **PLAN-1** (rețetele din Wikibooks Cookbook), **CTX-1** (Belebele = FLORES, articole din Wikivoyage / Wikinews EN) | workstation / TUF | `--fel prompt-raspuns` pe itemii PLAN-1 / CTX-1 | **da, se ating**: Kronos le-a pus deja deoparte (C-216, rezultatul lui de la 18:30) — cifra o scrie el la amestec |

**Pe măsură ce apar sumele:** Laboratorul rulează rândul raftului (minute), pune numerele (doar JSON-ul, fără `--ids-scoase`
în hub dacă id-urile ar avea nume de oameni) în `laborator-tuf/biblioteca/<raft>/`, iar eu verific la prima mea pornire că
cifrele sunt în așteptarea de mai sus; dacă nu, scriu de ce, fără să schimb regula.

## Rularea dintr-o comandă (sr-1.1 + `ruleaza_plan.py`, 28 dec seara) — **de dat Laboratorului acum**
Toate rândurile de mai sus care se pot face pe TUF stau în `plan_tuf.json` (10 rânduri; sumele fișierelor și **așteptarea
fiecărui rând, scrise acum, înainte de orice cifră**). Laboratorul rulează o singură dată (doar citește; ~30 s pe un raft de
70 MB, MĂSURAT aici pe un raft de probă de 75 MB → **~3–4 minute** tot planul):

```sh
cd $H/examene/scurgeri-rafturi && sha256sum -c SHA256SUMS && python3 -m unittest test_scurgeri_raft test_ruleaza_plan  # 14 OK
python3 -I ruleaza_plan.py --plan plan_tuf.json --dosar ~/scurgeri-rafturi-20261228 \
  --loc R4=<dosarul R4>/itemi_r4.jsonl --loc europarl-ro=<D-europarl>/ep/texte.jsonl \
  --loc dgt-tm-2012=<D-dgt>/tm/texte.jsonl --loc discutii-articole-ro=<D-discutii>/fire-v2/fire.jsonl \
  --loc adrian-carti=<biblioteca>/adrian-carti/<data>/invatare.jsonl
```
În hub vine **doar** `REZUMAT.json` (numere, sume, verdicte, id-uri de itemi; niciun text, niciun id din raft), de pus în
`laborator-tuf/biblioteca/scurgeri-rafturi-20261228/`. Fișierele `*.ids.txt` rămân pe TUF. Verdictele: `ÎN AȘTEPTARE`,
`PESTE AȘTEPTARE`, `DOAR SCRIS`, `ALTĂ SUMĂ` (fișierul nu e cel din plan: nu se rulează), `LIPSĂ`. Cod 1 = de spus centrului.

- **R4 pe TUF:** `itemi_r4.jsonl` (`9fb6a110…66f5`, `laborator-tuf/r4/SHA256SUMS`) e pe TUF, în dosarul construirii.
  sr-1.1 are `--fel r4`: itemii pe **grup** (enunț + toate variantele; pasajul o dată), formulele comune ca la `r4/zero`
  (≥ 3 grupuri). E o verificare de dinainte, **mai strictă** decât R4 la pasaje (o bucată ajunge); regula care hotărăște
  rămâne `r4/zero/scurgeri_zero.py` pe workstation, cu `surse_zero.json`.
- **CM-1 pe TUF: lipsește** (`itemi_cm.jsonl` `014b2278…cda1a` e pe workstation, S255). Rândurile CM-1 ies `LIPSĂ` și
  **nu e nevoie să fie mutat**: pasul 3 al CM-1 (`conversatie-mica/PASUL_WORKSTATION.md`) le verifică pe workstation față
  de tot `surse_zero.json`, când rafturile intră în amestec (~3–4 ian). Dacă centrul vrea cifra CM-1 mai devreme, e un
  fișier de 887 kB de mutat de Adrian pe TUF; atunci aceeași comandă, cu `--loc CM-1=…`.
- **`lista-adrian-01`:** încă nu există; rândurile ei ies `LIPSĂ` până atunci, apoi `DOAR SCRIS` (suma la prima rulare).
- **Raftul cel mai de păzit de acum: `chat-kronos`** (biblioteca, Adrian 19:07: întrebările lui Adrian către Kronos). Dacă
  Adrian îi pune lui Kronos în chat întrebări din `lista-adrian-01` sau din CM-1, ele ajung în raftul acesta. Propun: la
  fiecare fișier nou al raftului, rândul `lista-adrian-01 × chat-kronos` (`cuvinte6`) înainte ca raftul să intre undeva.
  Raftul e gol azi, deci nu e în plan.

## Ce cer
- **Centrului:** să pună rândurile tabelului în comanda Laboratorului, lângă sumele fiecărui raft (C-216). Programul e mic
  și doar citește; nu descarcă nimic.
- **Lui Kronos:** rafturile noi trecute în `surse_zero.json` (R4) și în filtrul lui față de EC-1, înaintea amestecului.

## Rezultatul rulării M-83 (Laboratorul, 28 dec seara) — verificat 29 dec 00:27
`laborator-tuf/biblioteca/scurgeri-rafturi-20261228/REZUMAT.json` (rp-1.0, sr-1.1, planul `b6937eec…8e5c` = cel din hub),
verificat cu **`verifica_rezumat.py`** (nou; doar citește cele două JSON; 7 teste, făcute pe un rezumat dat chiar de
`ruleaza_plan.py`): **BUN — 10 / 10 rânduri ca în plan, așteptările neschimbate, sumele rafturilor = plan.**

| examen × raft | înregistrări | atinse | itemi atinși | așteptat ≤ | verdict |
|---|---|---|---|---|---|
| R4 × europarl-ro | 1.238 | 0 | 0 / 69 | 0 | ÎN AȘTEPTARE |
| R4 × dgt-tm-2012 | 2.526 | 0 | 0 / 69 | 0 | ÎN AȘTEPTARE |
| R4 × discutii-articole-ro | 5.436 | 0 | 0 / 69 | 1 | ÎN AȘTEPTARE |
| R4 × adrian-carti | 18 | 0 | 0 / 69 | 0 | ÎN AȘTEPTARE |
| CM-1 × cele 4 rafturi | — | — | — | 0 / 0 / 10 / 0 | LIPSĂ (CM-1 e pe workstation, cum era scris) |
| lista-adrian-01 × 2 rafturi | — | — | — | — | LIPSĂ (lista nu există încă) |

- „69” = unitățile R4 căutate (grupurile + pasajele o singură dată), nu cei 65 de itemi notați; bucăți proprii 46.275,
  comune 155 (formulele din ≥ 3 grupuri), aceleași pe toate rândurile R4.
- **Ce înseamnă:** niciun item R4 nu apare în rafturile noi; nimic de scos din R4 pentru ele. Regula care hotărăște rămâne
  `r4/zero/scurgeri_zero.py` pe workstation, cu `surse_zero.json` (~3–4 ian); cifra de aici e verificarea de dinainte.
- **Rămân deschise:** CM-1 × rafturile noi (pasul 3 al CM-1, pe workstation) și `lista-adrian-01` (când există).
- Pentru o rulare viitoare: `python3 -I verifica_rezumat.py --plan plan_tuf.json --rezumat <REZUMAT.json>` (cod 0 = bun).

## Cântarul C-217 (B) (Laboratorul, 29 dec 06:24–06:40) — văzut 29 dec 08:25
`laborator-tuf/biblioteca/cantar-rafturi-20261229/SUME.md` §2: `scurgeri_raft.py`, R4 `9fb6a110…66f5` (= plan-1),
`caractere50`, pe cele 6 **felii de 10 MB** și pe busolă: **0 itemi atinși din 69, 0 înregistrări atinse**; CM-1 nu e pe TUF.
Cum aștepta biblioteca. Laboratorul n-a dat `REZUMAT.json` (n-a rulat prin plan), deci doar cifra din `SUME.md`, nu o
verificare cu `verifica_rezumat.py`. **Ce nu acoperă:** feliile sunt bucăți din rafturi — 10 MB din cei 100 MB ai
Wikisource, 10 MB din cei 163 MB ai DGT-Acquis, 25 din cele 77 de romane ELTeC. Rafturile **întregi** Wikisource,
DGT-Acquis și ELTeC nu au fost încă verificate față de R4 (M-83 a avut alte 4 rafturi).

## Plan-2: rafturile întregi Wikisource, DGT-Acquis, ELTeC × R4 (scris 29 dec 08:27, înainte de cifra lor)
`plan_tuf_2.json` (`8b83a19a…3d7a`): 3 rânduri, doar R4 (CM-1 rămâne la workstation). **Așteptările:** Wikisource ≤ 2,
DGT-Acquis 0, ELTeC ≤ 2 itemi atinși (de ce: în plan). Le-am scris după ce am văzut felia de 10 MB (0), înainte de raftul
întreg. Un item atins **nu se scoate din examen**: textul atins iese din învățare (regula dintotdeauna); id-urile rămân pe TUF.
ELTeC are în hub doar suma scurtă a `texte.jsonl` (`ca95e9f0…5ef3e`): planul o ține ca `sha256_scurt`, `ruleaza_plan.py`
scrie suma întreagă la rulare, iar `verifica_rezumat.py` vr-1.1 cere ca ea să înceapă și să se termine așa.
Programele de pe TUF sunt **aceleași ca la M-83** (`scurgeri_raft.py` `45b3d3de…`, `ruleaza_plan.py` `4ad69f06…`); nou e
doar planul. Pe TUF, ~2–3 minute (≈ 300 MB), doar citire, nimic descărcat:

```sh
cd $H/examene/scurgeri-rafturi && sha256sum -c SHA256SUMS && python3 -m unittest test_scurgeri_raft test_ruleaza_plan test_verifica_rezumat  # 25 OK
python3 -I ruleaza_plan.py --plan plan_tuf_2.json --dosar ~/scurgeri-rafturi-20261229 \
  --loc R4=<dosarul R4>/itemi_r4.jsonl --loc wikisource-ro=<D-wikisource>/raft/curat.jsonl \
  --loc dgt-acquis=<biblioteca>/legi-ue-dgt-20261227/ue/docs.jsonl --loc eltec-rom=<D-cantar>/eltec-v1/texte.jsonl
```
În hub vine doar `REZUMAT.json`, în `laborator-tuf/biblioteca/scurgeri-rafturi-20261229/`; eu îl verific la prima pornire:
`python3 -I verifica_rezumat.py --plan plan_tuf_2.json --rezumat <REZUMAT.json>` (cod 0 = bun). Regula care hotărăște rămâne
`r4/zero/scurgeri_zero.py` pe workstation, cu `surse_zero.json` (~3–4 ian); cifra de aici e verificarea de dinainte, ca la M-83.
`verifica_rezumat.py` vr-1.1 dă tot BUN pe rezumatul M-83 (10 / 10).

## Plan-3: rafturile noi cu sume care n-au avut încă R4 (scris 29 dec 12:27, înainte de orice cifră a lor)
De la plan-2 încoace au apărut sume pentru rafturi care **intră** sau pot intra (`biblioteca/GATA-PENTRU-KRONOS.md`) și
pentru care R4 nu s-a rulat niciodată. `plan_tuf_3.json` (`d5002929…1373`), 4 rânduri, doar R4:

| raft | fișierul (suma întreagă) | de ce acum | aștept ≤ |
|---|---|---|---|
| Curtea UE 2007–2012 **v2** (deoparte, Î77) | `v2/texte.jsonl` `b1464943…902c`, 83 MB | sumele v2 au venit azi, 09:03 | 0 |
| DGT-TM **v3** (1.779 de acte) | `tm3/texte.jsonl` `dc81975c…6cd7e` | M-83 a verificat **v1** (`30d8f9cd…`, 2.526 de acte); în GATA intră v3 | 0 |
| legi istorice `ro` (27 de texte) | `p_ro/curat.jsonl` `95468699…5248` | „intră” în GATA, fără R4 | 0 |
| Alecsandri 1866 (189 de texte) | `raft/curat.jsonl` `a5b9a9fb…7903` | „intră” în GATA, fără R4 | 1 (o baladă populară poate fi text de citit) |

**Nu sunt în plan:** Wikivoyage RO și proverbele (în hub doar arhiva și numărătorile, fără suma fișierului de raft) — intră
în scurgerile finale de pe workstation, cu `surse_zero.json`; rafturile EN (Gutenberg, manuale, programare, dialoguri) —
R4 e în română. Programele de pe TUF rămân cele de la M-83; nou: planul și `test_plan3.py` (4 teste). Pe TUF, ~1 minut
(≈ 125 MB), doar citire, nimic descărcat. **Se poate rula imediat după plan-2, în aceeași trecere:**

```sh
cd $H/examene/scurgeri-rafturi && sha256sum -c SHA256SUMS && python3 -m unittest test_scurgeri_raft test_ruleaza_plan test_verifica_rezumat test_plan3  # 29 OK
python3 -I ruleaza_plan.py --plan plan_tuf_3.json --dosar ~/scurgeri-rafturi-20261229-p3 \
  --loc R4=<dosarul R4>/itemi_r4.jsonl --loc curia-ro-v2=<D-curia>/v2/texte.jsonl \
  --loc dgt-tm-v3=<biblioteca>/dgt-tm-2012/tm3/texte.jsonl --loc legi-istorice-ro=<biblioteca>/legi-istorice-20261201/p_ro/curat.jsonl \
  --loc alecsandri-1866=<biblioteca>/alecsandri-1866-20261201/raft/curat.jsonl
```
În hub doar `REZUMAT.json`, în `laborator-tuf/biblioteca/scurgeri-rafturi-20261229-p3/`; eu îl verific cu
`python3 -I verifica_rezumat.py --plan plan_tuf_3.json --rezumat <REZUMAT.json>` (cod 0 = bun). Un item atins nu iese din
examen: textul atins iese din învățare; id-urile rămân pe TUF.

## Plan-2, plan-3, plan-4 rulate de Laborator (M-97, 30 dec 18:39–18:44) — verificate 30 dec 20:26
Laboratorul: `SHA256SUMS` OK, 34 / 34 teste; în hub doar `REZUMAT.json` (numere, sume) în
`laborator-tuf/biblioteca/scurgeri-rafturi-20261229/` (plan-2), `-20261229-p3/` (plan-3), `-20261230-p4/` (plan-4).
Verificat aici cu `verifica_rezumat.py` (neschimbat): **BUN la toate trei** (plan-2: 3 ÎN AȘTEPTARE; plan-3: 4; plan-4: 7 +
3 LIPSĂ = `lista-adrian-01`, care nu există încă, cum era scris). **Niciun item R4 atins** în niciunul din cele 14 rafturi.

| plan | raft (înregistrări) | itemi R4 atinși / așteptat ≤ |
|---|---|---|
| plan-2 | Wikisource RO (8.902), DGT-Acquis (15.436), ELTeC (77) | 0 / 2, 0 / 0, 0 / 2 |
| plan-3 | Curtea UE v2 (1.520), DGT-TM v3 (1.779), legi istorice (27), Alecsandri (189) | 0 / 0, 0 / 0, 0 / 0, 0 / 1 |
| plan-4 | DGT-TM 0.3.1 (1.761), Wikivoyage (241), proverbe (1.894), Wikipedia nouă (103.081), ChatGPT v0.8 (1.029), Claude v0.8 (1.306), canale v0.8 (127) | 0 la toate (așteptat 0, Wikipedia ≤ 2) |

- **Wikivoyage 241, nu 939:** planul meu scria „939 de articole desfăcute”; raftul curățat păstrează 241 din 939
  (`biblioteca/retete/wikimedia-ro-mic/RETETA.md`, rândul Wikivoyage „241 / 939”). Suma rulată `3e6b6da8…a8c9` = cea din
  `mutare-statie/LISTA.tsv` rândul 4: e fișierul care pleacă pe stație. Greșeala e doar în textul planului.
- **Proverbele:** s-a rulat fișierul întreg (1.894, 24 de pagini); raftul ia doar pagina „Proverbe românești” (1.145).
  0 pe tot fișierul ⇒ 0 pe orice parte din el.
- **Acoperirea mutării** (`acoperire_plecare.py` ap-1.0, nou, 4 teste; caută după **sumă**, nu după nume): toate
  **13 / 13** fișierele de învățare românești din `mutare-statie/PLECARE.tsv` (A 1–9, B 10/12/14/16) au o cifră R4 de pe TUF,
  toate **0**. Partea C (18 fișiere, engleză) e în afara R4 / CM-1; examenele englezești (PLAN-1, CTX-1, RAT-1, COD-1) le
  păzește Kronos la amestec. Comanda (cod 0 = bun):
  `python3 -I acoperire_plecare.py --plecare ../../laborator-tuf/biblioteca/mutare-statie/PLECARE.tsv --rezumat <fiecare REZUMAT.json>`
- **Rămân:** regula care hotărăște = `r4/zero/scurgeri_zero.py` (`zero-1.1`) pe stație, la S259, cu `surse_zero.json`;
  CM-1 × rafturi (pasul 3 al CM-1, pe stație); `lista-adrian-01` × raftul `adrian` (când există lista).
