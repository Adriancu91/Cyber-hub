# Examenul de cod COD-1 (CD1 + CD2) — cum se folosește

Pregătit de agentul `examene`, 23 dec 2026. Nimic de aici nu e scris de un model și nimic nu e scris de mine:
problemele, soluțiile și testele sunt ale autorilor **HumanEval** (OpenAI, 164 de probleme scrise de mână, 2021) și
**MBPP** (Google, probleme scrise de oameni prin crowdsourcing, 2021; aici partea de test a autorilor, 11–510).
Variantele greșite nu le scrie nimeni: sunt **soluția omului cu un singur semn schimbat** de program (de exemplu
`<` în `<=`, `+` în `-`, `1` în `2`, `and` în `or`), și intră doar dacă **testele autorilor pică** pe ele.

## Ce e în dosar
| fișier | ce e | limba | licența |
|---|---|---|---|
| `cd1_humaneval.jsonl` | 164 de probleme: enunțul (semnătura + docstring-ul), soluția omului, testele, mutanții (poziția și semnul) | engleză + Python | MIT (OpenAI) |
| `cd2_mbpp.jsonl` | 498 de probleme MBPP 11–510 (2 scoase: soluția omului nu trece testele — 123 și 367): cerința, soluția, cele 3 teste, mutanții | engleză + Python | CC BY 4.0 (Google) |
| `PROVENIENTA.json` | pentru fiecare sursă: adresa fixată, SHA-256, licența, autorii, data; problemele respinse | — | — |
| `LICENTE.md` | atribuirile și textul licenței MIT | — | — |
| `MANIFEST.json`, `SHA256SUMS` | sumele fișierelor de aici, ale programelor și ale fișierelor desfăcute | — | — |

Fiecare problemă are `id` (`cd1-NNN` = HumanEval/NNN, `cd2-NNN` = MBPP task NNN), `sursa`, `id_sursa`, iar fiecare
mutant `poz` (caracterul din soluție), `vechi`, `nou`, `fel` (comparație / aritmetică / logică / număr / nume).
`statistici` spune câți mutanți s-au încercat și câți au trecut testele (aceia nu intră: pot fi la fel de buni).
Totul se poate reface din sursă cu `../program/aduna.py` (descarcă la adresele fixate și verifică sumele).

## Pașii, pe workstation (procesor)
1. `python ../program/construieste.py --examen . --iesire itemi/` → `itemi_cod.jsonl` (2.118 rânduri, ~1,6 MB) și
   `generare_cod.jsonl` (662 de sarcini). **Rulează testele autorilor** (soluția omului trece, fiecare mutant pică;
   ~2–4 minute) și spune „ok” doar dacă sumele sunt cele din `MANIFEST.json` → `desfacute`.
2. Scurgerile: `python ../program/scurgeri.py --examen . --antrenare <W2 + conversație + hrana> --iesire scurgeri.json`
   (13-grame de cod; regula în program). Din cloud: `../scurgeri_cloud.json`.
3. Unealta Kronos dă, pentru fiecare rând din `itemi_cod.jsonl`, biții răspunsului (`raspuns`) după prompt (`prompt`):
   `{"id": …, "biti": …, "octeti": …}` într-un JSONL. Toate rândurile au `format: "brut"` (fără șablonul
   Întrebare / Răspuns). Peste context: **se taie din stânga**. Rândurile cu același `grup` au același prompt.
4. `python ../program/noteaza.py --examen . --itemi itemi/ --raspunsuri biti.jsonl --excluse scurgeri.json --iesire nota.json`.
   Refuză dacă o sumă, un id sau o lungime nu se potrivește.
5. (Mai târziu, când modelul scrie cod) unealta Kronos scrie pentru fiecare sarcină din `generare_cod.jsonl` o
   completare (`{"id": …, "completare": …}`, fără eșantionare: mereu simbolul cel mai probabil), apoi
   `python ../program/ruleaza_teste.py --examen . --itemi itemi/ --completari scris.jsonl --excluse scurgeri.json --iesire nota_scris.json`
   → pass@1. **Rulează cod scris de model**: doar într-un cont fără drepturi (`../RISCURI.md`).

## Ce se măsoară
- **Alegerea** (`cdX-NNN-vJ`, 557 de probleme cu măcar un mutant: CD1 151, CD2 406): același prompt, variantele =
  soluția omului (v0) + 1–3 mutanți. Alegerea = cei mai puțini biți pe octet. Ghicitul ≈ 0,29.
- **Biții pe soluție** (rândurile `-v0`, toate cele 662 de probleme): biți pe octet pe soluția omului.
- **Scrisul** (pass@1, `generare_cod.jsonl`): testele autorilor trec pe codul scris de model.

## Promptul
- CD1: exact enunțul HumanEval (importuri, semnătura, docstring-ul cu exemple); răspunsul = corpul funcției.
- CD2: formatul din articolul MBPP: `You are an expert Python programmer, and here is your task: {cerința} Your code
  should pass these tests:\n\n{cele 3 teste}\n[BEGIN]\n`; răspunsul = codul (scrisul se oprește la `[DONE]`).
  Singura schimbare față de sursă: rândurile Windows (CRLF) din MBPP trecute în LF.

## De ce în engleză
Probleme de programare **în română**, publice, scrise de oameni, cu teste și cu licență curată, nu am găsit
(`../SURSE.md`, „Ce lipsește”). Codul e Python oricum; doar cerințele sunt în engleză.
