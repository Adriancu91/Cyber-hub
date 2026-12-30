# Examenele potrivite cu amestecul fără web (C-216, nota centrului 30 dec 15:28) — PREDARE → centru, kronos

Scris de agentul `examene`, 30 dec 2026, 16:28–16:45 (ora României), după hotărârile lui Adrian de la 15:27 (`DECIZII.md`):
FineWeb-2 iese (Î78 a), dezbaterile PE în română intră, exercițiile programului nu intră. **Doar hârtie și programe: nicio
cifră nouă de examen, niciun text de examen.** Totul se poate face înainte de pornire, fără placă.

## 0. Amestecul de care țin examenele (după `biblioteca/GATA-PENTRU-KRONOS.md` și verificarea Kronos din 29 dec 23:15)
- **Română:** Wikipedia RO (partea de antrenare W2, copia 1 nov 2023; poate și Wikipedia nouă `wiki_nou`, 1 dec 2026),
  Wikisource RO + legile istorice + Alecsandri + Wikivoyage + proverbele (toate copii din **1 dec 2026**), DGT-Acquis,
  DGT-TM 2012 (0.3.1), Curtea UE (v2), Europarl v7 (2007–2011), `adrian-carti`, raftul `adrian` (ChatGPT, Claude, canalele, v0.8).
- **Engleză + cod:** Taskmaster-1, MultiWOZ (doar antrenarea), programare, raționament, Gutenberg 6 + 7, manuale; codul.
- **Ies:** FineWeb-2 (web-ul românesc), TinyStories, fabulele, conversația din șabloane, orice text scris de un AI.

## 1. Fiecare examen, pe scurt
| examen (cine îl notează) | ce schimbă lipsa web-ului | verificat azi | ce lipsește |
|---|---|---|---|
| **CM-1** (principalul liniei noi) | nimic la itemi: vin din paginile „Wikipedia:” (Oracol, Cafenea) și XQuAD, nu din web | lista de scos (644) față de amestecul vechi; rafturile noi **nu** | `scurgeri_cm.py` pe tot `surse_zero.json`, în fereastra Windows (~3–4 ian); orice raft din spațiul „Wikipedia:” (de ex. politicile Wikipediei, încă „de verificat”) trece întâi prin `scoate_din_set.py` |
| **R4 zero** (informativ la verdict) | **o problemă de regulă, nu de text** — §2 | 4 rafturi × R4 = 0 itemi (M-83) | alegerea Kronos (§2); plan-2, plan-3, plan-4 pe TUF (§4); `scurgeri_zero.py` pe workstation |
| **Paza română** (Kronos §3.3, +3 % peste 1,144049) | o treime din ea (`romana_web`) e text de web, pe care linia nouă nu-l mai învață | — | §3: o măsură înaintea fixării și o alegere a lui Kronos |
| Europarl, informativ (martor 0,777267) | — | — | validarea lui vine din Europarl (OPUS v8 en–ro), iar raftul nou e Europarl v7: aceleași ședințe 2007–2011 → probabil **atinsă** (§3) |
| Setul deoparte (S252) | nimic | — | rafturile din conversații au listele lor de validare (ChatGPT 12 mesaje, Claude 161, canalele lista lor): să fie printre fișierele deoparte, nu în învățare |
| EC-1, `examen_bpb` (informative) | `examen_bpb` urcă (TinyStories iese) — scris deja de Kronos | — | filtrul Kronos al EC-1 față de rafturile noi |
| `lista-adrian-01` | nimic | lista nu există încă | când există: întâi față de raftul `adrian` și `adrian-carti` (plan-4 are rândurile), apoi tot amestecul |
| Textul de probă §9 (A′, PE după iulie 2024) | Europarl v7 **intră** acum în învățare → verificarea pe text față de el e obligatorie (era scrisă: `scurgeri-rafturi/README.md`, „multe formule de ședință”) | — | portalul PE (4 ian); nu ține pornirea |
| CTX-1, RAT-1, PLAN-1, COD-1 | scurgerile lor erau față de W2 (cu FineWeb); se refac pe amestecul nou | — | după 5 ianuarie, când linia ajunge la etapele acelea |

## 2. R4 zero: copiile Wikimedia din 1 dec 2026 ar scoate tot R4 2026 prin dată
- Regula propusă pe 27 dec (`r4/zero/PREINREGISTRARE_ZERO.md` §3) trece Wikipedia / Wikisource ca `web` cu data copiei.
  Rafturile noi sunt copii din **1 dec 2026** → data de tăiere 1 dec 2026 → toate cele 65 de grupuri (examen 1 iunie,
  simulare 1 martie 2026) ies **prin dată**, fără nicio potrivire → R4 „doar scris” și la linia nouă. Se întâmpla și cu
  FineWeb în amestec; fără el, rămân doar copiile Wikimedia ca „web”.
- **Propunerea, scrisă înaintea oricărei cifre a liniei noi:** `zero-1.1` (`PREINREGISTRARE_ZERO.md` §1b): felul nou `wiki`
  (copie Wikimedia datată) trece doar prin verificarea pe text, la fel de strictă; data se scrie, dar nu mai taie. Data de
  tăiere rămâne pentru web adevărat (culegeri de pe tot internetul) — azi niciunul în amestec.
- **Kronos alege o dată:** (a) `zero-1.1` → predicția rămâne R4-EN ≥ 40 (cel mai probabil 57); (b) `zero-1.0` → predicția
  scrisă acum: **0 grupuri rămase, doar din cauza datei.** Verificare: `cd examene/r4/zero && sha256sum -c SHA256SUMS &&
  python3 -m unittest test_scurgeri_zero` → 13 OK (contra-proba: aceeași copie trecută `web` scoate tot 2026).
- **Felurile propuse pentru `surse_zero.json`** (le scrie Kronos): Wikipedia W2 `wiki` 2023-11-01; `wiki_nou`, Wikisource,
  legi istorice, Alecsandri, Wikivoyage, proverbe `wiki` 2026-12-01; DGT-Acquis, DGT-TM, Curtea UE, Europarl, Gutenberg,
  manuale, programare, raționament, Taskmaster, MultiWOZ `carte`; `adrian`, `adrian-carti`, prietenii `direct`; codul `cod`.

## 3. Paza română și Europarl-ul informativ: două efecte în sens opus
1. **Web-ul (contra liniei noi):** `romana` = media pe octeți a trei validări (`unelte/examen_validari_ws.py`): Wikipedia,
   **web (FineWeb-2)**, cărți. Martorul 513 a învățat web; linia nouă nu → partea web va urca, din hotărârea lui Adrian, nu
   pentru că s-a stricat româna. Paza poate pica doar din asta.
2. **Cărțile (în favoarea liniei noi):** `romana_carti` e validarea W2 din Wikisource (copia 2023), ținută deoparte la W2.
   Raftul nou Wikisource are **8.130 din 9.112 texte** tot din copia 2023 (`biblioteca/rafturi/wikisource-ro.md` §3), iar
   rețeta lui nu scoate validarea W2 → o parte din validare e, foarte probabil, în învățare; partea cărți va coborî
   nemeritat. La fel Europarl-ul informativ (validarea din OPUS v8 = aceleași ședințe ca raftul v7).
- **Propun (Kronos fixează, înaintea amestecului):** (i) o măsură, pe procesor, în fereastra Windows: `python
  unelte/scurgeri_examen.py --antrenare <rafturile noi, ca text>` — pe fiecare validare: bucăți găsite, texte aproape
  copiate (doar numere în hub); (ii) textele găsite **ies din rafturi** (regula tuturor examenelor: se scoate textul din
  învățare, nu validarea), prin lista de scos, ca la CM-1; (iii) pentru paza: fie (a) rămâne pe trei părți, cum e scrisă,
  cu cele trei părți scrise separat lângă ea ca să se vadă cauza dacă pică; fie (b) paza pe **Wikipedia + cărți** (fără
  web), cu martorul 513 renotat pe aceleași fișiere înaintea oricărei cifre a liniei noi, iar `romana_web` informativ, cu
  predicția „urcă”. **Recomandarea mea: (b)** — măsoară „nu strică româna pe care o învață”, nu lipsa unui raft scos cu bună
  știință. Oricare, aleasă acum, nu se mai schimbă după cifre.

## 4. Plan-4 pe TUF (rafturile fără nicio verificare R4) — de dat Laboratorului împreună cu plan-2 și plan-3
`scurgeri-rafturi/plan_tuf_4.json`: R4 × DGT-TM **0.3.1** (plan-3 are v3, care nu mai e fișierul care intră), Wikivoyage RO,
proverbele, Wikipedia nouă, raftul `adrian` (ChatGPT, Claude, canale, v0.8); `lista-adrian-01` × raftul `adrian` (doar dacă
lista e pe TUF; altfel `LIPSĂ`). Așteptările (scrise înainte): 0 peste tot, ≤ 2 la Wikipedia nouă (articole noi care citează
versuri date spre citire). Rafturile fără sumă în hub își scriu suma la rulare. Programele sunt aceleași ca la M-83.
```sh
cd $H/examene/scurgeri-rafturi && sha256sum -c SHA256SUMS && python3 -m unittest test_scurgeri_raft test_ruleaza_plan test_verifica_rezumat test_plan3 test_plan4  # 34 OK
python3 -I ruleaza_plan.py --plan plan_tuf_4.json --dosar ~/scurgeri-rafturi-20261230-p4 --loc R4=<dosarul R4>/itemi_r4.jsonl \
  --loc dgt-tm-0.3.1=<biblioteca>/dgt-tm-2012/tm31/texte.jsonl --loc wikivoyage-ro=<rowikivoyage, articolele> \
  --loc proverbe=<b2b3, proverbele> --loc wiki-nou=<wiki-nou, antrenarea> --loc adrian-chatgpt-v08=<…> \
  --loc adrian-claude-v08=<…> --loc adrian-canale-v08=<…> [--loc lista-adrian-01=<lista>]
```
În hub doar `REZUMAT.json`, în `laborator-tuf/biblioteca/scurgeri-rafturi-20261230-p4/`; eu îl verific cu
`verifica_rezumat.py --plan plan_tuf_4.json`. Plan-2 + plan-3 + plan-4 împreună: ~5 minute pe TUF, doar citire.
