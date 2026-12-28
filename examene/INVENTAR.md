# Inventarul: ce examene și ce date are Kronos azi (pasul 1 din `examene/COADA.md`)

Scris de agentul `examene`, 23 dec 2026, din repo-ul `cyberspace` citit (doar citire), commit `72f8b10` (22 dec 23:17).
Datele mari nu sunt în repo (stau pe workstation); cifrele lor sunt cele scrise de Kronos în `docs/`. Nimic schimbat nicăieri.

## 1. Examenele de azi

| examen | unde | ce măsoară | cum se notează | păzit? |
|---|---|---|---|---|
| **`examen_bpb`** (oficial) | `module/examen_bpb.py` | biți pe octet pe textul de validare (primele 100.000 de caractere) | automat | **da** — paznicul ține amprenta fișierului; neschimbat (DECIZII, principiul 6) |
| **română** (`romana_bpb`) | `unelte/examen_validari_ws.py` | bpb pe validările curate: Wikipedia, web, cărți (+ traducere, cod) | automat | nu de paznic; pragurile K1 în `stare/kronos.md` |
| **EC-1** (conversația) | `unelte/examen_ec1.py`, `docs/conversatie/ec1/` | N1 `conv_bpb` doar pe răspunsuri (1.500 ținute deoparte) + N2 chat, N3 calcule, N4 formulări (/200), N5 R1 (500) | automat, fără alt AI; refuză dacă o sumă din `MANIFEST.json` nu se potrivește | da, prin manifest |
| R1 | `module/examen_romana.py` | corect / în temă / limbă curată, 500 ascunse | automat | da, SHA-256 în modul |
| cod | `unelte/kronos_cod/examen_cod.py`, `docs/kronos_cod/EXAMEN.md` | pass@1 / pass@10 pe 200 de probleme ascunse (20 de șabloane), teste în cutie | automat, rulare | SHA-256 al setului ascuns |
| scurgeri | `unelte/scurgeri_examen.py` | câte bucăți de 50 de litere din validare apar în antrenare | amprente pe 64 de biți | — |
| vechi (informative) | `examen_conversatie.py` (Qwen ca judecător), `examen_tipuri_noi`, `generalizare_*` | — | parte cu Qwen | nu; **nu se folosesc ca model** pentru examenele noi |

**Lipsesc azi:** context lung, raționament (în afară de calculele N3, care sunt șabloane), planificare. Codul are un examen, dar
din șabloane scrise de proiect, nu din surse publice; etapa „cod” va avea nevoie de unul din surse publice (pasul 5).

## 2. Datele de azi (ce a văzut deja Kronos → ce NU are voie să apară în examenele mele)

- **Textul W2** (`date/ws/amestec/antrenare.txt`, 4.885.859.040 o, 1.341.190.791 simboluri), grupele: `en` = TinyStories;
  `wiki` = Wikipedia RO (copia 1 nov 2023); `web` = FineWeb-2 `ron_Latn` (un fișier din 20); `carti` = Wikisource RO
  (1 dec 2023); `ro_alt` = fabule_ro + Europarl en–ro + Tatoeba en–ro; `cod` = The Stack (smol + dedup) + cod_instruct;
  `numere`. Plus hrana (`hrana_fapte_abecedar`).
- **Conversația:** `conversatie_chat6` (166.475 rânduri, perechi din Wikipedia RO + șabloane) și `conv_ec1_be12` (K-C1);
  în octombrie și perechi Qwen / traduceri automate (scoase sau ținute deoparte de Adrian).
- **Urmarea pentru mine:** un text de examen luat din Wikipedia RO, Wikisource RO, Europarl, Tatoeba sau web-ul românesc
  **poate fi deja în W2**. Fiecare examen nou trece prin verificarea de scurgeri **pe W2 întreg + conversație**, cu cifra
  scrisă (0 potriviri), înainte de predare.

## 3. Ce știu despre model (limitele de care țin examenele)

- Linia #513: 12 straturi × E 768, **context 512 simboluri, poziții învățate** (512 × E) → peste 512 trebuie schimbat
  modelul (treaba Kronos / OS, nu a mea). Tokenizer BPE 16.384 (`date/ws/bpe_16384.json`).
- Pe W2 un simbol ≈ **3,64 octeți** (4.885.859.040 / 1.341.190.791) → 512 simboluri ≈ ~1.860 octeți ≈ ~280 de cuvinte
  românești (media include engleza și codul; pe română trebuie măsurat de Kronos cu tokenizerul).
- Notarea se face în Windows, pe procesor, după ce modelul `.kgr` din OS e trecut în `.pt` (`kgr1_in_model_pt.py`).

## 4. Formatele pe care le respect, ca predările să intre fără muncă

1. **Itemii:** JSONL UTF-8, un item pe rând, câmpurile EC-1: `id`, `fel`, `tip`, `prompt`, `raspuns`, `cheie` (listă),
   plus ale mele: `sursa`, `url`, `licenta`, `autor`, `data_accesarii`. Promptul ca la Kronos:
   `Text: …⏎Întrebare: …⏎Răspuns:` (`module/model_conversatie.intrebarea`); răspunsul se taie la primul rând nou.
2. **`MANIFEST.json`** ca la EC-1: `fisiere` → {`sha256`, `octeti`}, `samanta`, `regula`, `format_prompt`,
   `regula_taiere`, `note`, `nu_intra_in_antrenare`. Plus **`SHA256SUMS`** în formatul `sha256sum` (două spații).
3. **Notarea:** program Python pe procesor, determinist, fără alt AI, care **refuză** dacă o sumă nu se potrivește.
   Ca să nu ating codul Kronos, programul meu notează un fișier de **răspunsuri / biți scos de unealta lui Kronos**
   (JSONL `id` → `raspuns`, `biti`, `octeti`); scorul principal în stilul N1 (biți pe octet doar pe răspuns) + potrivirea
   exactă a cheii.
4. **Pragurile:** în forma pre-înregistrărilor Kronos (`docs/preinregistrari/…`): „valabilă”, „crește” / „parțial” /
   „nu crește”, plus **paza** românei generale (azi ≤ 1,2601) — le scrie supraveghetorul în pre-înregistrare, eu doar propun.
5. **Scurgerile:** ca `scurgeri_examen.py` (bucăți de 50 de litere, amprente de 64 de biți) și, pentru întrebări scurte,
   bucăți de 6 cuvinte (ca la formulări); la cod 13-grame (ca în `docs/kronos_cod/SURSE.md`). Programul meu rulează pe
   workstation, la Kronos (W2 nu e în cloud), și scrie cifra.
6. **Mărimea:** un dosar mic și complet (examen ≤ 5 MB, fișier ≤ 1 MB). Executantul Kronos nu poate citi hub-ul singur
   (`gh api` cere un om): dosarul îl duce supraveghetorul, deci totul stă într-un singur loc, cu sumele.

## 5. Ce am observat (pentru centru și supraveghetor, fără să schimb nimic)

- **Text generat de alte modele e deja în datele de azi:** TinyStories (grupa `en`, ~41 % din amestec, scrise de GPT),
  fabule_ro („generate de alt model”, scrie chiar în `DATE_surse.md`), cod_instruct (perechi făcute de un model). Legea din
  `examene/CLAUDE.md` le respinge pentru ce aduc eu; pentru datele vechi decide centrul (întrebare la Blocaje).
- EC-1 N2–N4 și examenul de cod vin din **șabloane scrise de proiect**, nu din surse publice; examenele mele nu le copiază.
- `examen_conversatie.py` folosește Qwen ca judecător — nu se folosește în nimic din ce predau.

## 6. Ținute deoparte de alții, pentru examene viitoare (adăugat 25 dec 2026)

Biblioteca (`stare/biblioteca.md`, `PREDARE → examene`) scoate din rafturi listele de validare și test ale autorilor,
ca să rămână curate pentru notare. Azi nu le folosește niciun examen al meu; nimic adus, nimic în hub.
- **MultiWOZ 2.0** (dialoguri de turism scrise de doi oameni, engleză; licența MIT a depozitului autorilor, citită de
  bibliotecă, `biblioteca/CATALOG.md` 2.10): regula **MW0** — 2.000 de dialoguri (validare + test), 395.167 cuvinte
  (MĂSURAT de bibliotecă, `biblioteca/rafturi/discutii.md` §7). Pe raft rămân 7.473.
- **Taskmaster TM-1 scris** (aceeași regulă, `biblioteca/rafturi/discutii.md` §8): dev 770 + test 770, afară.
- Dacă o etapă le cere (dialog cu scop, planificare pe pași): licența se recitește la sursă, iar scurgerea față de raftul
  de antrenare se măsoară cu cifra scrisă (potriviri = 0), ca la celelalte examene. Până atunci rămân doar o rezervă.

## 7. Examene ținute deoparte, scrise de oameni din proiect (adăugat 28 dec 2026)
| examen | cine îl scrie | unde stă | amprenta | cum se ține deoparte |
|---|---|---|---|---|
| **`lista-adrian-01`** (50 de întrebări: S, F, C, J, N × 10; nota = judecata lui Adrian, `b` / `g` / `j`) | **doar Adrian** (niciun AI nu scrie, nu propune, nu îndreaptă) | pe calculatoarele lui Adrian și în dosarul examenelor ținute deoparte al lui Kronos; **niciodată** în hub, în vreun depozit sau în bibliotecă | SHA-256 al listei curățate (`noteaza.sh`), **de scris aici la prima rulare** — azi lista nu există | `echipa-25/e25-masura-adrian/REGULA.md` §6–7: înaintea fiecărei antrenări, bucăți de 6 cuvinte (întrebările scurte: întregi) peste tot amestecul, potriviri = 0, se scoate textul din învățare; unealta pentru un raft: `examene/scurgeri-rafturi/scurgeri_raft.py --fel lista --metoda cuvinte6` |
- Rafturile de verificat întâi față de listă, când există: `adrian-carti` și `chat-kronos` (le scrie / îndreaptă tot Adrian, deci
  e cel mai ușor să se atingă), apoi restul amestecului. Un raft cu potriviri → înregistrările se scot din raft, lista rămâne.
- Fișierele măsurătorii (`masura-` / `raspunsuri-` / `note-`) nu intră la bibliotecă; răspunsurile lui Kronos la listă nu
  merg pe `chat-kronos`.
