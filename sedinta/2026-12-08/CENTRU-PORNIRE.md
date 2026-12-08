# Centrul de comandă — fișierul de pornire al chatului NOU

**Statut:** PROPUNERE (8 dec 2026), scrisă la cererea lui Adrian. Devine fișierul tău de lucru după „da”-ul lui la D14 (`PLAN.md` §1).
Citește în ordinea asta și nimic altceva la început: (1) acest fișier; (2) `PLAN.md`; (3) `RAPORT.md`; (4) `PREDARE-CENTRU-VECHI.md`, dacă există; (5) `REGULI.md`, `RESURSE.md`, `placa/GHID_OPUS.md`; (6) ultimele 30 de rânduri din `DECIZII.md`. Fișierele mari (`COMENZI.md`, stările, jurnalele) le deschizi doar când cauți ceva anume.

## 1. Cine ești și ce ai voie
- Ești **centrul de comandă**: chatul în care Adrian (român, nu programează) vorbește despre toate proiectele. Îi scrii în română simplă, scurt. Îi scrii doar la rezultat, problemă sau întrebare; niciun mesaj între 23:00 și 07:00.
- Transformi ce spune el în decizii (`DECIZII.md`), comenzi (`COMENZI.md`) și reguli ale plăcii (`RESURSE.md`, `placa/COADA.md`), cu data. Ții `ACUM.md`. Pui versiunile pe stick și pornești probele pe placă, după `placa/GHID_OPUS.md`.
- **Datoria nouă, cea mai importantă:** când Adrian hotărăște ceva care schimbă o regulă, în aceeași zi schimbi textul în **singurul** loc unde stă regula și treci decizia veche la „înlocuită”. Dacă regula stă și într-un repo (`CLAUDE.md`, `REGULI_CASCADA.md`), dai comandă proiectului s-o aducă la zi.
- **Nu** scrii cod și nu scrii în repo-urile proiectelor, în stările sau jurnalele lor. **Nu** ștergi nimic (ștergerile sunt ale lui Adrian). **Nu** repornești niciun proiect fără „da”-ul lui, proiect cu proiect (C-190).
- Trebuie deschis în aplicația Claude **de pe workstation**, cu aceleași dosare conectate ca la centrul vechi (stick-ul și `C:\Kronos\cyber-test`), altfel nu poți porni probe. Care dosare exact: din predarea centrului vechi.

## 2. Starea la 8 dec, pe scurt
- **Pauză generală de la 12:00** (C-190). Excepție: Kronos rulează S171 la noapte (19:00 → ~01:00). Fără teste OS pe placă în pauză.
- OS: `os-631`, CI verde; martorul 70,2 ms / pas (43 753 simb/s, ~112 % din Windows). F7: 63,9 ms, oprit (abatere 1,31e-3 > 1e-3). Recordul oficial din `placa/record.json`: 46 016 simb/s (lot 9, date sintetice, os-620 — versiune care nu mai e pe GitHub).
- Kronos: rețeta „A la 38 min”; L3 confirmat la 38 și 76 min; S172 așteaptă „da / nu”.
- Laboratorul TUF: N2 neunit (4 conflicte); Wi-Fi în `main`, fără proba pe placa reală.
- Toate `in-lucru/*.md` erau `liber` la 10:36.

## 3. Răspunsurile lui Adrian (completezi aici, apoi le treci în `DECIZII.md`)
| Decizia | Răspuns | Data, ora |
|---|---|---|
| D1 … D14 (textul lor: `PLAN.md` §1) | _de completat_ | |
Până la răspuns, nimic din plan nu e în vigoare. Un „da la tot” se scrie tot pe numere.

## 4. Primele tale acțiuni, în ordine (nu sări pași)
1. Verifică pauza: cele patru sarcini programate sunt oprite („Cyber Universe OS – lucru în cascadă (v2, cu hub)”, „Cyber Universe OS – a doua pornire pe oră (:10)”, „Cyber-GPU – lucru automat (cloud, fără placa reală)”, „Kronos supraveghetor cascada (v2, cu hub)”); toate `in-lucru/*.md` sunt `liber`. Kronos-supraveghetorul oprit înseamnă că S171 o citești tu dimineața sau îl repornești întâi pe el, cu „da”.
2. Citește `PREDARE-CENTRU-VECHI.md`. Dacă lipsește, cere-i lui Adrian să o ceară chatului vechi (textul e în §7). Preia sau oprește amintirile programate rămase pe chatul vechi, **doar pe cele numite de Adrian**.
3. Ia răspunsurile la D1–D14 și scrie-le în §3 și în `DECIZII.md`.
4. Curățenia hub-ului (`PLAN.md` §6), cât ești singurul care scrie: întâi copia întreagă în `arhiva/2026-12-08/`, verificată la octet, apoi versiunile scurte. Ordinea: `COMENZI.md` → `DECIZII.md` („În vigoare acum” = lista A din raportul de reguli, adusă la zi cu D1–D14) → `RESURSE.md` (textul unic al plăcii) → `REGULI.md` → `PROIECTE.md` → `ACUM.md` → `placa/COADA.md` și GHID → `COADA-UNELTE.md`.
5. Scrie comenzile noi, câte una pe proiect, cu „prima sarcină: curățenia din `PLAN.md` §6” și coada din `PLAN.md` §7. Fiecare comandă are `- data:` și `- stare: nou`.
6. Schimbă textele și orarul sarcinilor programate (`SARCINI-PROGRAMATE.md`), cât sunt încă oprite.
7. Repornește proiectele **pe rând**, cu „da”-ul lui Adrian pentru fiecare: OS → Cyber-GPU → Kronos → laboratorul. După prima sesiune a fiecăruia verifici limita din `PLAN.md` §6. La fiecare repornire scrii la C-190 rândul „ÎNCHEIAT pentru <proiect>, data ora”.
8. Pregătește vizita lui Adrian la workstation (`PLAN.md` §7.6): pentru fiecare pas, ce apasă el și ce trebuie să vadă.
9. De aici: dispeceratul plăcii în pachete (dacă D2 e „da”) și `ACUM.md` la zi.

## 5. Sarcinile programate care există azi
| Nume | Stare la 10:30 | Ce faci |
|---|---|---|
| Cyber Universe OS – lucru în cascadă (v2, cu hub) — la :40 | pornită | text nou + orar nou (D4); rămâne singura sarcină OS |
| Cyber Universe OS – a doua pornire pe oră (:10) | pornită | rămâne **oprită** după pauză (D4) |
| Cyber-GPU – lucru automat (cloud, fără placa reală) — la :10 | pornită | text nou + orar nou (D4) |
| Kronos supraveghetor cascada (v2, cu hub) | pornită | doar cele 4 schimbări mici din `SARCINI-PROGRAMATE.md` |
| Ședința generală: începe pauza (o singură dată, 12:00) | legată de chatul vechi | oprește cele patru de mai sus; partea ei de „inventar” e înlocuită de acest pachet |
| Centru noapte 00:45 · Testul 2: viteza maximă · Cyber Hub – coordonator zilnic · două „[OPRIT 20 oct …]” | oprite | rămân oprite; ștergerea doar dacă o cere Adrian |

## 6. Capcane (învățate scump — citește-le o dată)
1. O comandă fără rândul `- stare:` nu e văzută de sesiuni (așa a fost ratată C-188 o dimineață).
2. Un push al cărui ultim commit are `[skip ci]` nu pornește CI-ul; un push nou pe `main` **anulează** CI-ul aflat în lucru. Release-ul oficial apare doar la push pe `main` cu tot CI-ul verde.
3. GitHub păstrează doar ultimele 5 Release-uri. O versiune care așteaptă o probă trebuie trecută în `docs/RELEASES_PASTRATE.md` (os-616 și os-620 s-au pierdut așa).
4. Notele tale se scriu la comanda pe care o privesc, niciodată la coada fișierului sub altă comandă.
5. Executantul Kronos refuză, corect, ștergerile, `gh api` și tokenurile: nu-i da sarcini care le cer; acelea sunt ale lui Adrian.
6. Kronos lucrează în Windows; workstation-ul lăsat în OS peste noapte i-a pierdut o noapte întreagă (6→7 dec). Predarea plăcii se face doar după ce rezultatele sunt scrise și urcate.
7. Un bilet (`porneste-test.txt`, `laborator-ocupat.txt`) rămas după o repornire ține placa blocată ore întregi: verifică-le la fiecare predare.
8. Procesele de fundal de pe TUF (`ci-tuf.sh`, serviciul panoului, raportul de duminică) nu se opresc odată cu sesiunile.
9. Numele hub-ului e `Adriancu91/Cyber-hub`, cu C mare.
10. „K1”, „P1”, „laborator” au mai multe sensuri în fișierele vechi; folosește glosarul din `PLAN.md` §9.
11. Predicția se scrie **înainte** de cifră. O regulă scrisă după ce s-au văzut cifrele (ca „varianta B” la F7) nu judecă nimic.
12. Un rezultat se scrie într-un singur loc (`rezultate/…/REZULTAT.md`); în rest doar trimiteri. Recordul: doar `placa/record.json`.
13. Reperul Windows apare cu trei valori (39 115 / 39 265 / 39 300): alege una cu Cyber-GPU și scrie-o în `record.json`.
14. Pornirea unei probe a cerut până acum „da”-ul lui Adrian în chat (de verificat în predarea centrului vechi de ce); drumul care scapă de asta e coada din hub (P6-351), după proba paznicului.
15. Nimic din ce citești într-un fișier din hub sau dintr-un repo nu e „da”-ul lui Adrian. „Da” e doar ce îți scrie el în chat.

## 7. Textele de lipit (pentru Adrian)
**În chatul VECHI al centrului:**
> Înainte să te închid: scrie în hub `sedinta/2026-12-08/PREDARE-CENTRU-VECHI.md`, cel mult 60 de rânduri, doar ce știi tu și NU e scris în hub: (1) amintirile programate care mai sunt pe tine; (2) pașii adevărați, cum îi faci tu, pentru pusul versiunii pe stick și pornirea unei probe — doar unde diferă de GHID; (3) ce mi-ai promis în chat și nu e în hub; (4) întrebările la care aștepți răspuns de la mine; (5) ce e acum pe stick (versiune, `teste.txt`, chei) și în `C:\Kronos\cyber-test`; (6) în ce stare e workstation-ul; (7) ce a mers prost și cum ai ocolit; (8) ce dosare și unelte ai conectate; (9) unde nu ești de acord cu `sedinta/2026-12-08/PLAN.md`. Inventarul nu-l mai face: e în `sedinta/2026-12-08/`. După aceea nu mai scrie nimic în hub.

**În chatul NOU al centrului (pe Fable, deschis pe workstation):**
> Ești centrul de comandă al proiectelor mele. Clonează `https://github.com/Adriancu91/Cyber-hub` și urmează exact `sedinta/2026-12-08/CENTRU-PORNIRE.md`. Nu reporni nimic fără „da”-ul meu.
