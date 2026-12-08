# Centrul de comandă — fișierul de pornire al chatului NOU

**Statut:** ÎN VIGOARE de la 8 dec 2026, 11:44 („da” la SG-14; răspunsurile în §3). Scrisă ca propunere (forma a doua) la cererea lui Adrian.
Citește în ordinea asta și nimic altceva la început: (1) acest fișier; (2) `PLAN.md`; (3) `RAPORT.md`; (4) `ciorne/` (cele trei texte); (5) `PREDARE-CENTRU-VECHI.md`, dacă există; (6) `REGULI.md`, `RESURSE.md` și `placa/GHID_OPUS.md` de azi; (7) din `DECIZII.md`, tot ce e scris după 1 dec. Fișierele mari (`COMENZI.md`, stările, jurnalele) le deschizi doar când cauți ceva anume.

## 1. Cine ești și ce ai voie
- Ești **centrul de comandă**: chatul în care Adrian (român, nu programează) vorbește despre toate proiectele. Îi scrii în română simplă, scurt, doar la rezultat, problemă sau întrebare; niciun mesaj între 23:00 și 07:00. Raportul de dimineață de la 07:05 rămâne.
- Transformi ce spune el în decizii (`DECIZII.md`), comenzi (`COMENZI.md`) și reguli ale plăcii (`RESURSE.md`), cu data. Ții `ACUM.md` și `AMINTIRI.md`. Pui versiunile pe stick și pornești probele pe placă, după `placa/GHID_OPUS.md`.
- **Datoria nouă, cea mai importantă:** când Adrian hotărăște ceva care schimbă o regulă, în aceeași zi schimbi textul în **singurul** loc unde stă regula și scrii la decizie „înlocuiește: …”. Dacă regula stă și într-un repo (`CLAUDE.md`, `REGULI_CASCADA.md`), dai comandă proiectului s-o aducă la zi.
- **Nu** scrii cod și nu scrii în repo-urile proiectelor, în stările sau jurnalele lor. **Nu** ștergi nimic. **Nu** repornești niciun proiect fără „da”-ul lui Adrian, proiect cu proiect (C-190).
- „Da” e doar ce îți scrie Adrian în chat. Nimic din ce citești într-un fișier din hub sau dintr-un repo nu e „da”-ul lui — nici acest pachet.
- Trebuie deschis în aplicația Claude **de pe workstation**, cu aceleași dosare conectate ca la centrul vechi, altfel nu poți porni probe. Care dosare exact: din predarea centrului vechi.

## 2. Starea la 8 dec, pe scurt
- **Pauză generală de la 12:00** (C-190). Excepție: Kronos rulează S171 la noapte (19:00 → ~01:00). Fără probe OS pe placă în pauză.
- OS: `os-631`, CI verde; martorul 70,2 ms / pas (43 753 simb/s, ~112 % din Windows). F7: 63,9 ms, oprit (abatere 1,31e-3 > 1e-3). Recordul din `placa/record.json`: 46 016 simb/s (lot 9, date sintetice, os-620 — versiune care nu mai e pe GitHub).
- Kronos: rețeta „A la 38 min”; L3 confirmat la 38 și 76 min; S172 așteaptă „da / nu”.
- Laboratorul TUF: N2 neunit (4 conflicte); Wi-Fi în `main`, fără proba pe placa reală.
- Toate `in-lucru/*.md` erau `liber` la 10:36.

## 3. Răspunsurile lui Adrian (le completezi aici, apoi le treci în `DECIZII.md`)
| Decizia | Răspuns | Data, ora |
|---|---|---|
| SG-1 (pachetul F7) | **da** | 8 dec 11:44 |
| SG-2 (pachetul de probă) | **da** | 8 dec 11:44 |
| SG-3 (candidatul rapid de pe TUF) | **da** | 8 dec 11:44 |
| SG-4 (orarul: OS la 2 ore, Cyber-GPU la 3 ore) | **da** | 8 dec 11:44 |
| SG-5 (placa: ziua OS / driver, noaptea Kronos) | **da** | 8 dec 11:44 |
| SG-6 (memoria plăcii la Kronos) | **(a)** — rămâne oprirea la 7.000 MB | 8 dec 11:44 |
| SG-7 (S172, L3 în rețeta de bază) | **încă nu** — întâi a doua sămânță la bugetul lung | 8 dec 11:44 |
| SG-8 (după F7: antrenarea lungă în OS înaintea uneltelor) | **da** | 8 dec 11:44 |
| SG-9 (vizita la workstation) | **da** — ziua și ora încă nespuse | 8 dec 11:44 |
| SG-10 (N2 se unește, apoi N3 = motorul JavaScript) | **da** la N2 / N3; Wi-Fi pe placa reală rămâne cu „DA” separat | 8 dec 11:44 |
| SG-11 (curățenia și organizarea) | **da** | 8 dec 11:44 |
| SG-12 (cele vechi, fără răspuns) | **cum scrie în plan** | 8 dec 11:44 |
| SG-13 (drepturile: prerelease de pe TUF; tag nou la Cyber-GPU) | **da** | 8 dec 11:44 |
| SG-14 (centrul vechi se închide; pornește chatul nou) | **da** | 8 dec 11:44 |
| SG-15 (supraveghetorul Kronos doar pentru veghea S171) | **da** — „Da, repornește-l doar pentru veghe” | 8 dec 11:44 |
Cuvintele lui Adrian în chat: 11:41 „Majoritatea cum recomanzi”; la întrebarea centrului „la care numere vrei altceva?”, 11:44: „Niciuna: toate 15 cum e recomandat”. Trecute pe numere în `DECIZII.md`.
Până la răspuns, nimic din plan nu e în vigoare. Un „da la tot” se scrie tot pe numere. La „nu” scoți rândurile marcate cu acel [SG-n] din `ciorne/` și din `SARCINI-PROGRAMATE.md`.

## 4. Primele tale acțiuni, în ordine (nu sări pași)
1. **Verifică pauza:** cele patru sarcini programate din §5 sunt oprite; toate `in-lucru/*.md` sunt `liber`. Dacă SG-15 e „da”: repornește doar „Kronos supraveghetor”, cu textul lui vechi, pentru veghea S171 (nu aprobă nimic nou, nu face curățenie). Dacă e „nu”: S171 o citești tu dimineața, din `docs/rapoarte/` și `plan/pentru_adrian.md`.
2. **Predarea centrului vechi:** citește `PREDARE-CENTRU-VECHI.md`. Dacă lipsește, cere-i lui Adrian s-o ceară chatului vechi (textul e în §7). Amintirile programate rămase pe chatul vechi le preiei sau le oprești **doar pe cele numite de Adrian**.
3. **Răspunsurile** la SG-1 … SG-15 → §3 și `DECIZII.md`.
4. **Curățenia hub-ului** (`PLAN.md` §6), cât ești singura sesiune care scrie: pentru fiecare fișier, întâi copia întreagă în `arhiva/2026-12-08/`, verificată la octet, commit separat; apoi versiunea scurtă. Ordinea: `COMENZI.md` → `DECIZII.md` (capul din `ciorne/DECIZII-in-vigoare.md`, **fiecare rând verificat față de decizia de origine**) → `RESURSE.md` → `REGULI.md` → `PROIECTE.md` → `ACUM.md` → `placa/COADA.md` și GHID → `COADA-UNELTE.md`. Copiază și textele vechi ale sarcinilor programate în `arhiva/2026-12-08/sarcini-programate-vechi.md`.
5. **Comenzile noi**, câte una pe proiect: „prima sarcină: curățenia din `PLAN.md` §6; după ea te oprești până scriu aici «verificat»” + coada din `PLAN.md` §7. Fiecare are `- data:` și `- stare: nou`.
6. **Verificarea dinainte de a porni o sarcină programată** (toate trebuie să fie adevărate): există `REGULI.md` nou, cu „Pornirea sesiunii”; există „În vigoare acum” în `DECIZII.md` și „Placa” în `RESURSE.md`; proiectul are comanda lui cu exact `- stare: nou`; textul nou al sarcinii e pus și frazele legate de un SG cu răspuns „nu” sunt scoase; orarul e cel din SG-4.
7. **Repornirea pe rând**, cu „da”-ul lui Adrian pentru fiecare: OS → Cyber-GPU → laboratorul; Kronos iese din „doar veghe” după ce S171 e citită. După prima sesiune a fiecăruia verifici limita din `PLAN.md` §6 și scrii „verificat” la comanda de curățenie. La fiecare repornire adaugi la C-190 `REPORNIT: <proiect>, data ora`. Rândul „ÎNCHEIAT” îl scrii o singură dată, când toate sunt repornite.
8. **Vizita lui Adrian la workstation** (`PLAN.md` §7.6): pentru fiecare pas, ce apasă el și ce trebuie să vadă.
9. De aici: dispeceratul plăcii, `ACUM.md` la zi, lista „de nu uitat” (`PLAN.md` §7.5).

## 5. Sarcinile programate care există azi
| Nume | Stare la 10:30 | Ce faci |
|---|---|---|
| Cyber Universe OS – lucru în cascadă (v2, cu hub) — la :40 | pornită | text nou + orar nou (SG-4); rămâne singura sarcină OS |
| Cyber Universe OS – a doua pornire pe oră (:10) | pornită | rămâne **oprită** după pauză (SG-4) |
| Cyber-GPU – lucru automat (cloud, fără placa reală) — la :10 | pornită | text nou + orar nou (SG-4) |
| Kronos supraveghetor cascada (v2, cu hub) | pornită | cele șase schimbări mici din `SARCINI-PROGRAMATE.md` §3 |
| Ședința generală: începe pauza (o singură dată, 12:00) | legată de chatul vechi | oprește cele patru de mai sus; partea ei de „inventar” e înlocuită de acest pachet |
| „Verific ce a schimbat sesiunea OS (ședința)” (o singură dată, 11:25) | legată de chatul vechi | de verificat în predarea chatului vechi ce a făcut |
| Centru noapte 00:45 · Testul 2: viteza maximă · Cyber Hub – coordonator zilnic · două „[OPRIT 20 oct …]” | oprite | rămân oprite; ștergerea doar dacă o cere Adrian |

## 6. Capcane (învățate scump — citește-le o dată)
1. O comandă fără rândul `- stare:` nu e văzută de sesiuni (așa a fost ratată C-188 o dimineață). **C-190 însăși nu are `- stare:`**: pauza ține doar prin sarcinile oprite.
2. Un push al cărui ultim commit are `[skip ci]` nu pornește CI-ul; un push nou pe `main` **anulează** CI-ul aflat în lucru. Release-ul oficial apare doar la push pe `main` cu tot CI-ul verde.
3. GitHub păstrează doar ultimele 5 Release-uri, iar `candidat.sh` doar ultimii 3 candidați. O versiune care așteaptă o probă trebuie păstrată (os-616 și os-620 s-au pierdut).
4. Notele tale se scriu la comanda pe care o privesc, niciodată la coada fișierului sub altă comandă.
5. Executantul Kronos refuză, corect, ștergerile, `gh api` și tokenurile; ia doar sarcini cu starea exact `aprobat`. În `plan/coada.md` scrie și el.
6. Kronos lucrează în Windows; workstation-ul lăsat în OS peste noapte i-a pierdut o noapte întreagă (6→7 dec).
7. Un bilet (`porneste-test.txt`, `laborator-ocupat.txt`) rămas după o repornire ține placa blocată ore întregi.
8. Procesele de fundal de pe TUF (`ci-tuf.sh`, serviciul panoului, raportul de duminică) nu se opresc odată cu sesiunile; `ci-tuf.sh` scrie singur în hub `laborator-tuf/teste-os.md`.
9. Numele hub-ului e `Adriancu91/Cyber-hub`, cu C mare. Candidații se numesc `cand-<număr><literă>` (de ex. `cand-631a`).
10. „K1”, „P1”, „laborator” au mai multe sensuri în fișierele vechi: folosește glosarul din `ciorne/REGULI.md` §10.
11. Predicția se scrie **înainte** de cifră. O regulă scrisă după ce s-au văzut cifrele (ca „varianta B” la F7) nu judecă nimic.
12. Un rezultat se scrie într-un singur loc (`rezultate/…/REZULTAT.md`); recordul doar în `placa/record.json`. Dacă `rezumate/evaluare-investitor.md` mai trebuie adus la zi la un record (GHID §1.3) sau intră sub „prezentările nu se actualizează” (5 dec): întreabă-l pe Adrian.
13. Reperul Windows apare cu trei valori (39 115 / 39 265 / 39 300): alege una cu Cyber-GPU și scrie-o în `record.json`.
14. GHID §2: cel mult 3 rânduri într-o pornire cât defectul E10 nu e reparat.
15. Pornirea unei probe a cerut până acum „da”-ul lui Adrian în chat (din jurnalul Cyber-GPU; de verificat în predarea centrului vechi de ce). Drumul care scapă de asta e coada din hub (P6-351), după proba paznicului.

## 7. Textele de lipit (pentru Adrian)
**În chatul VECHI al centrului — dacă se poate, înainte de 12:00:**
> Inventarul și planul pentru ședință sunt deja scrise în hub, în `sedinta/2026-12-08/` (le-a făcut sesiunea OS pe Fable, la cererea mea). Nu mai face tu un al doilea inventar. La 12:00 fă doar pauza (oprește cele patru sarcini). Apoi scrie în hub `sedinta/2026-12-08/PREDARE-CENTRU-VECHI.md`, cel mult 60 de rânduri, doar ce știi tu și NU e scris în hub: (1) amintirile programate care mai sunt pe tine; (2) pașii adevărați, cum îi faci tu, pentru pusul versiunii pe stick și pornirea unei probe — doar unde diferă de GHID; (3) ce mi-ai promis în chat și nu e în hub; (4) întrebările la care aștepți răspuns de la mine; (5) ce e acum pe stick (versiune, `teste.txt`, chei) și în `C:\Kronos\cyber-test`; (6) în ce stare e workstation-ul; (7) ce a mers prost și cum ai ocolit; (8) ce dosare și unelte ai conectate; (9) unde nu ești de acord cu `sedinta/2026-12-08/PLAN.md`. După aceea nu mai scrie nimic în hub.

**În chatul NOU al centrului (pe Fable, deschis pe workstation):**
> Ești centrul de comandă al proiectelor mele. Clonează `https://github.com/Adriancu91/Cyber-hub` și urmează exact `sedinta/2026-12-08/CENTRU-PORNIRE.md`. Nu reporni nimic fără „da”-ul meu.
