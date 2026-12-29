# Măsurătoarea față de un model românesc public (ciorna Kronos §9 / §9.10) — partea `examene`

Scris de agentul `examene`, 28 dec 2026, 19:17–19:35 (nota centrului din `examene/COADA.md`, 28 dec 14:58; „Da … 3” al lui
Adrian, `DECIZII.md` 28 dec 14:57). Regula o scrie Kronos (`cyberspace/plan/ciorna_preinregistrare_linia_noua.md` §9,
`9d4a718` + §9.10 `7aba293`); modelul de comparație ales de Kronos la 18:10: **GPT-Neo Romanian 125M**
(`iliemihai/gpt-neo-romanian-125m`, MIT în fișă). Celălalt model e **doar măsurat**: nu e profesor, nu e evaluator, nu
dă text, nu intră în verdictul §4. Nicio cifră nu există încă: niciun model n-a fost rulat pe niciun text de probă.

| fișier | ce e |
|---|---|
| `PROPUNERE_TEXT.md` | (1) textul de probă: data-limită, sursele propuse, cum se construiește, cum arătăm că nu l-a văzut niciunul |
| `program/bpo.py` | (2) unealta: biți pe octet pe documente întregi, pentru un model Hugging Face local **și** pentru un model Kronos (aceeași regulă, același cod) |
| `program/compara_bpo.py` | Δ, intervalul 95 % (1.000 de reeșantionări, sămânța 20261228) și verdictul PESTE / LA FEL / SUB din §9.6; doar biblioteca standard |
| `program/test_bpo.py` | 33 de teste (19 merg și fără PyTorch; 2 doar cu repo-ul Kronos / tokenizerul adevărat) |
| `RISCURI.md` | (3) riscurile |
| `SUME_GPT_NEO_RO_125M.txt` | sumele SHA-256 așteptate ale fișierelor modelului, versiunea `5b9beb89…` (pentru `--sume`) |
| `aducere/` | (29 dec) programul pentru sursa A a textului de probă: hartă, aducere, construire, 21 de teste (`aducere/README.md`) |
| `DUPA_HARTA_A.md` | (29 dec) harta A = 10 / 10 HTTP 403 → A cade; C (`cdep.ro`) necitit; calea nouă prin portalul de date al PE, de hotărât de centru |
| `SHA256SUMS` | sumele programelor (3 + 3 din `aducere/` + `REGULA_A.json`) |

## Ce am aflat azi (de știut înainte de orice rulare)
- **Modelul e probabil deja pe workstation.** Kronos l-a mai folosit: `unelte/compara_externe.py` (17 oct 2026) fixează
  exact versiunea `5b9beb8952ad97512e345d96c9e97387654562b5`, iar inventarul S164 (`docs/rapoarte/2026-12-06_0010_S164_inventar.md`)
  arată `gpt-neo-romanian-125m` în `C:\Users\…\.cache\huggingface` (~0,60 GB). Dacă sumele lui se potrivesc cu
  `SUME_GPT_NEO_RO_125M.txt`, **nu mai trebuie descărcat nimic**. Suma greutăților (`pytorch_model.bin`, 593.402.733 o.):
  `a85369432ef20de6531cdad2cc8e98f3002cd233ffc4fd383c65ed7aa0d6734e` (SCRIS DE SURSĂ: amprenta LFS din API-ul Hugging Face,
  citită azi). Celelalte 7 fișiere mici le-am adus în cloud (3,8 MB, în afara hub-ului; doar tokenizer și setări, fără
  greutăți) și le-am verificat față de amprentele git ale depozitului (7 / 7).
- **Data-limită a textului:** depozitul are primul commit pe **7 aprilie 2023** (14:34 UTC), iar greutățile urcate tot atunci
  (commit `caf1496d`, „Upload 11 files”; MĂSURAT în istoria commit-urilor, API-ul Hugging Face). Regula §9.10 („cel mai nou text
  al corpusului + 1 an”; fișa nu dă data corpusului, iar Kronos a luat data urcării) → textul de probă: **publicat după
  7 aprilie 2024**.
- **Tokenizerul lui (MĂSURAT pe fișierele de mai sus):** separatorul `<|endoftext|>` = simbolul 0; întoarcerea exactă a
  textului merge (diacritice, ghilimele „”, spații); **ș / ț cu virgulă sunt mult mai ieftine decât cu sedilă** (o frază de
  131 de octeți: 18 simboluri cu virgulă, 31 cu sedilă). Deci varianta cu sedilă (informativă) îl va arăta mult mai slab —
  e de așteptat, nu e o greșeală a uneltei.
- **Fereastra:** contextul lui e 2.048, deci W = 512 se poate; jumătate din straturile lui („local”) văd oricum doar 256
  de simboluri înapoi — așa e făcut modelul, unealta nu schimbă nimic.

## Unealta, pe scurt (regula întreagă e în capul lui `bpo.py`)
- Text normalizat NFC + ș / ț cu virgulă (principal; `--forma sedila` informativ); octeții = UTF-8 al textului normalizat
  (cele două forme au aceiași octeți).
- Fiecare document singur, după separatorul modelului (nenotat); ferestre consecutive, fără suprapunere, de W simboluri;
  fiecare simbol notat exact o dată (verificat în cod). Același fel ca `biti_pentru` al lui Kronos, doar că primul simbol
  are ca context separatorul, nu „probabilitate uniformă”. **Probat pe un ModelGPT-jucărie adevărat al lui Kronos:** biții
  lui `bpo.py` = `biti_pentru(<|endoftext|> + text)` − log₂ V, la 5·10⁻⁸ biți.
- Refuză (cod 1, nicio ieșire) dacă tokenizerul nu întoarce textul exact, dacă W > context, dacă o sumă din `--sume` nu se
  potrivește, dacă ieșirea există; nimic din text în ieșire (doar `{id, biti, octeti, simboluri}` + `.meta.json` cu sumele).
- Fără rețea (`HF_HUB_OFFLINE=1`, `local_files_only`, fără cod străin: `trust_remote_code=False`); doar procesor
  (`CUDA_VISIBLE_DEVICES=-1`). Pachete: `torch`, `transformers`, `tokenizers` — **toate sunt deja pe workstation**
  (`requirements.txt` al lui Kronos: torch 2.14.1, transformers 5.18.0, tokenizers 0.23.2) → **nicio instalare**. Probat
  aici cu torch 2.16.0 (CPU) și transformers 5.27.1.

## Pașii pe workstation (executantul Kronos, Windows, doar procesor, după ce textul de probă e fixat cu sumă)
| pas | comanda | trebuie să iasă |
|---|---|---|
| 0 | sumele celor 3 programe | = `SHA256SUMS` (3 / 3) |
| 0b | `python -m unittest test_bpo` (din `program/`; cu `BPO_REPO_KRONOS=<rădăcina repo-ului>` și testul pe ModelGPT) | `OK` |
| 1 | sumele modelului din cache (dosarul `snapshots\5b9beb89…`) față de `SUME_GPT_NEO_RO_125M.txt` | 8 / 8; altfel stop (nu se descarcă nimic fără centru) |
| 2 | `python -X utf8 bpo.py --hf <snapshot> --sume ..\SUME_GPT_NEO_RO_125M.txt --documente proba.jsonl --fereastra 512 --forma virgula --iesire neo_w512_virgula.jsonl --fire 6` | cod 0 |
| 3 | din rădăcina repo-ului Kronos: `python -X utf8 <cale>\bpo.py --kronos <model.pt> --clasa <clasa> --documente proba.jsonl --fereastra 512 --forma virgula --iesire kronos_w512_virgula.jsonl --fire 6` | cod 0 |
| 4 | `python compara_bpo.py --a kronos_w512_virgula.jsonl --b neo_w512_virgula.jsonl --iesire compara_w512_virgula.json` | verdictul §9.6 (sau „DOAR SE SCRIE” sub 200 de documente / 500.000 o.) |
| 5 (informativ) | pașii 2–4 cu `--forma sedila`; pasul 2 cu `--fereastra 1024` și pasul 4 cu `--informativ` | doar se scriu |

Predicția (cu procente) o scrie Kronos în hub **înainte** de pasul 2. Timpul (SOCOTIT): ~100.000 de simboluri pe model la
500 kB → câteva minute pe procesor.

## Adaos 28 dec 2026, 20:30 — copia de pe TUF (M-78) are aceleași sume
Laboratorul a adus GPT-Neo Romanian 125M pe TUF (revizia `5b9beb89…`, `laborator-tuf/biblioteca/gpt-neo-ro-125m/sume.txt`).
Verificat de mine, cu program: **8 / 8 sume = `SUME_GPT_NEO_RO_125M.txt`** (în plus acolo doar `README.md`-ul depozitului,
care nu trebuie la măsurare). Deci la pasul 1 merge oricare: cache-ul workstation-ului sau copia de pe TUF; niciuna nu
cere descărcare. Mutarea copiei de pe TUF pe workstation, dacă trebuie, e a lui Adrian (prin centru).
