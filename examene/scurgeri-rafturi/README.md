# Scurgerile examenelor față de rafturile noi (C-216) — partea `examene`

Scris de agentul `examene`, 28 dec 2026, 19:30–19:40 (pornirea centrului 19:15; Adrian 19:11: „Accelerează la maxim”).
Regula tuturor examenelor rămâne: **niciun item al unui examen ținut deoparte nu apare în învățare; la o potrivire se scoate
textul din învățare, nu itemul.** Aici doar: ce examen se verifică față de ce raft, cu ce unealtă, ce aștept (scris înainte de
orice cifră) și unde stau sumele azi. Nimic din texte în hub.

## Unealta
`scurgeri_raft.py` (doar Python standard, merge pe TUF lângă rafturi; 8 teste OK, unul arată că dă **aceleași** cifre și id-uri
ca `conversatie-mica/program/scoate_din_set.py` la CM-1). Două căutări, fiecare cu regula ei deja scrisă: `caractere50`
(R4 / CM-1: bucăți de 50 de caractere, formulele din ≥ 3 itemi nu se numără) și `cuvinte6` (lista lui Adrian: 6 cuvinte la
rând, întrebările scurte întregi, fără formule). Ieșirea: numere + id-urile itemilor atinși + (cu `--ids-scoase`) id-urile
înregistrărilor de scos din raft. Sume: `SHA256SUMS`.

## Tabelul (raft nou × examen ținut deoparte)
| raftul nou (C-216) | sumele azi | examenul de verificat | unde / cine | comanda | aștept (scris acum) |
|---|---|---|---|---|---|
| **dezbateri UE** (Europarl RO 2007–2011) | „doar sumele lipsesc” (`biblioteca/GATA-PENTRU-KRONOS.md` §2) | CM-1 (623 de itemi) | TUF, Laboratorul, la sumele raftului (`itemi_cm.jsonl` e îngăduit pe TUF ca fișier de lucru) | `--examen itemi_cm.jsonl --fel cm --metoda caractere50 --raft <europarl>.jsonl --nume-raft dezbateri-ue` | **0** itemi atinși (CM = Oracol, Cafenea, XQuAD: altă lume) |
| | | R4 2026 | workstation, Kronos: raftul trecut în `surse_zero.json` | `scurgeri_zero.py` (neschimbat) | 0 (ani diferiți; regula zero nu scoate anul din formule) |
| | | textul de probă §9 (sursa A = dezbaterile PE 2024–2026) | la construirea lui, înaintea fixării | `--fel text --metoda caractere50` | **multe formule de ședință** („Domnule președinte, …”): documentele scurte cu ele pot ieși; numărul se scrie înainte de fixare (`masurare-ro/RISCURI.md` 2) |
| **DGT-TM 2012** (drept UE, traducere) | pe drum (aducere + unealtă Rust) | CM-1; R4 | ca mai sus | ca mai sus | 0; 0 |
| **discuțiile articolelor Wikipediei RO** (spațiul 1, până în 2022; Î71) | aduse pe TUF (M-76: 1.038.668.976 o., `SHA256SUMS` OK), deoparte | **CM-1, mai ales CM-O / CM-C** (firele Oracolului și Cafenelei pot fi mutate sau citate în discuțiile articolelor) | TUF, Laboratorul, pe ieșirea v2 a rețetei (după Î71) | ca la Europarl, `--nume-raft discutii-articole-ro` | **câțiva** itemi atinși, ≤ 10 din 623 (mutări de fire); toate înregistrările atinse se scot din raft |
| | | EC-1 (Kronos) | workstation, filtrul Kronos (`unelte/scurgeri_examen.py`) | al lui Kronos | 0 la EC-1 răspunsuri (EC-1 vine din altă parte) |
| **`adrian-carti`** (20 de capitole, 10.104 cuvinte; M-81) | primite pe TUF (M-81, 18:44) | CM-1; R4; **`lista-adrian-01`** (când există) | TUF | CM-1 ca mai sus; lista: `--examen lista-adrian-01.txt --fel lista --metoda cuvinte6 --raft <adrian-carti>.jsonl` | CM-1: 0; R4: 0; lista: **nu știu** — le scrie același om; e raftul cel mai de păzit |
| Wikibooks EN / Simple English Wikipedia / Wikiversity EN / Wikivoyage EN (C-216 (T) 3) | rețete în lucru | **PLAN-1** (rețetele din Wikibooks Cookbook), **CTX-1** (Belebele = FLORES, articole din Wikivoyage / Wikinews EN) | workstation / TUF | `--fel prompt-raspuns` pe itemii PLAN-1 / CTX-1 | **da, se ating**: Kronos le-a pus deja deoparte (C-216, rezultatul lui de la 18:30) — cifra o scrie el la amestec |

**Pe măsură ce apar sumele:** Laboratorul rulează rândul raftului (minute), pune numerele (doar JSON-ul, fără `--ids-scoase`
în hub dacă id-urile ar avea nume de oameni) în `laborator-tuf/biblioteca/<raft>/`, iar eu verific la prima mea pornire că
cifrele sunt în așteptarea de mai sus; dacă nu, scriu de ce, fără să schimb regula.

## Ce cer
- **Centrului:** să pună rândurile tabelului în comanda Laboratorului, lângă sumele fiecărui raft (C-216). Programul e mic
  și doar citește; nu descarcă nimic.
- **Lui Kronos:** rafturile noi trecute în `surse_zero.json` (R4) și în filtrul lui față de EC-1, înaintea amestecului.
