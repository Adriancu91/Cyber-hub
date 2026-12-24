# Ghidul centrului: probele pe placă și trezirile

**Pentru Adrian se scrie doar în română** — orice mesaj, inclusiv răspunsurile la verificările programate și rapoartele automate (Adrian, 9 dec 2026).

**„Da” permanent (Adrian, 9 dec 15:09):** probele din pachetele deja aprobate (doar măsurători) le pornește centrul singur, în ferestrele de probe din `RESURSE.md` (07–09, 18:30–19), fără să întrebe. Cu „da” separat în chat rămân: formatări / scrieri pe discuri, `paznic`, firmware, orice lucru nou pe placă în afara pachetelor. O probă nu oprește o rulare Kronos pornită.


Istoria până la 8 dec 2026 (ghidul din 30 nov, cu tabelul de decizie și pașii pe proiecte): `arhiva/2026-12-08/GHID_OPUS.md`.
Adus la zi de centru pe 8 dec 2026, după ședința C-190. Regulile plăcii: `RESURSE.md`, „Placa”. Regulile probelor: `REGULI.md` §6. Aici e doar **cum se face**. Ce nu e aici → §5.

## 1. La fiecare trezire a centrului (în ordinea asta)
1. `git pull` în hub. Ora României: `TZ=Europe/Bucharest date`.
2. Starea plăcii: `C:\Kronos\cyber-test\` (bilete: `porneste-test.txt`, `urmatorul-test.txt`, `laborator-ocupat.txt` = LIBER / OCUPAT), `live/os-agent.md`, ultimul `rezultate/os-automat/<zi>/ciclu-auto-*.txt`.
3. S-a terminat ceva? Scrii `rezultate/<zi>-workstation-<ce>/REZULTAT.md` (cifrele, predicția scrisă dinainte, verdictul) — **singurul loc al rezultatului** — și un rând în jurnalul din `placa/COADA.md`. La comandă scrii doar unde e rezultatul. Record nou: doar în `placa/record.json`, și doar pe un Release oficial `os-NNN`.
4. Vezi cererile: `CERERE DE PROBĂ` / `GATA DE TEST` în `stare/cyber-universe.md`; `PREDARE` în stări; `stare: întrebare` / `blocat` în `COMENZI.md`.
5. Ziua (07:00–19:00), dacă placa e liberă și există o probă pregătită: o pornești (§2). Noaptea placa e a lui Kronos.
6. Aduci `ACUM.md` la zi dacă s-a schimbat ceva. Dacă Adrian a hotărât ceva: `DECIZII.md` + rândul din „În vigoare acum” + textul regulii, în aceeași zi.
7. Programezi trezirea următoare: verificările de la :50 (din 2 în 2 ore, 07–23), una la sfârșitul estimat al unei probe și una la 10 minute după o pornire. **Niciodată fără o trezire în așteptare.**
8. Lui Adrian îi scrii doar la rezultat, problemă sau întrebare: scurt, fără termeni tehnici, între 07:00 și 23:00. Raportul de dimineață e o trezire separată, la 07:05, cu textul scris atunci.

## 2. Procedura unei probe OS pe placă (nu sări pași)
1. **Versiunea:** candidatul `cand-NNNx` al commit-ului cerut, când apare verde în `laborator-tuf/teste-os.md`, sau Release-ul oficial `os-NNN` (publicat + CI verde, verificat pe GitHub, nu din textul Release-ului). Cât banda rapidă nu e gata (OS-ul nu primește încă `cand-`), probele merg pe Release.
2. **Rândurile:** din `CERERE DE PROBĂ` / `GATA DE TEST`. Fiecare rând trece prin `python3 tools/verifica-rand.py "<rând>"` → „PRIMIT”.
3. **Lista:** prima linie `ceas 70` (probe scurte: `ceas 60`). Cât defectul E10 nu e reparat: martorul + cel mult 2 variante, rândul important primul. Se compară doar rânduri din aceeași pornire; primul rând nu e comparația de viteză dacă al doilea e martorul ei. `--date-reale` merge doar cu lot 2 sau 6.
4. **Fișierele:** `kernel-gpu-scrie`, `initrd.tar`, `VERSIUNE`, `SHA256SUMS`, cu sumele verificate; nucleul se pune pe stick sub numele `kernel`.
5. **Pe workstation:** `laborator-ocupat.txt` trebuie să fie LIBER. Pe stick (acum litera `D:`) scrii, în ordine, `VERSIUNE`, `BOOT\kernel`, `BOOT\initrd.tar`, `auto\teste.txt` (cu linie nouă la sfârșit); le citești înapoi și le compari octet cu octet. Fișierele cu chei de pe stick nu se citesc, nu se copiază, nu se mută.
6. **În minutul pornirii:** `git pull` în copia Kronos de pe workstation și te uiți în `plan/coada.md`: o sarcină `in_lucru` = nu pornești (pui doar `urmatorul-test.txt`).
7. **Pornirea:** `C:\Kronos\cyber-test\porneste-test.txt`. Fiecare pornire cere „da”-ul lui Adrian în chat pentru acea probă, până merge coada de probe din hub (P6-351).
8. **După pornire:** un rând în `placa/COADA.md`, trezirea de verificare la 10 minute și una la sfârșitul estimat.
9. **Cifrele:** `us pe pas placa (median)`, `simboluri/s placa`; rândurile `valoare kt …` din `gpu-jurnal-N.txt` sunt în hexa. Un jurnal de ~120 KB cu `i7-citit: ESEC` sau „WPR2” = defectul E10 (rândul nu a rulat).

## 3. Ordinea când sunt mai multe probe gata
1. Ce deschide o poartă (acum: pachetul F7, apoi P1 din antrenarea în OS). 2. Rândurile unui Release nou. 3. Măsurătorile în pachet. Un rând picat cu E10 se repune primul în pornirea următoare; a treia oară la rând pe aceeași versiune → notă prioritară către OS.

## 4. Ce nu hotărăște centrul singur (merge la Adrian, cu o întrebare scurtă)
Lista „da separat” din `REGULI.md` §7: pragurile de siguranță, `kronos/` și examenul, începutul unei antrenări lungi, discurile, ștergerile, cheile, banii.

## 5. Când ceri modelul Fable
Când: pică o poartă și trebuie ales alt drum; două predicții la rând ratate pe același subiect, fără explicație; trebuie proiectat ceva mare care nu e în plan; două proiecte cer lucruri care se bat cap în cap. Cum: îi scrii lui Adrian „am nevoie de Fable pentru <un rând>”, te oprești doar pe subiectul acela și continui restul; după ce Adrian schimbă modelul și scrie „continuă”, faci partea aceea și aduci ghidul la zi.

## 6. De reamintit lui Adrian
`ACUM.md`, „De nu uitat” (cu stăpân și dată) și `AMINTIRI.md` (condiționate). Se verifică la raportul de dimineață.

## 7. Lecții care nu se repetă
- O comandă fără rândul `- stare:` nu e văzută de sesiuni.
- Un push al cărui ultim commit are `[skip ci]` nu pornește CI-ul; un push nou pe `main` anulează CI-ul aflat în lucru.
- GitHub păstrează doar ultimele 5 Release-uri, iar `candidat.sh` doar ultimii 3 candidați: versiunea unei probe în așteptare se trece în `docs/RELEASES_PASTRATE.md` (os-616 și os-620 s-au pierdut așa).
- Un bilet rămas după o repornire ține placa blocată ore întregi: se verifică la fiecare predare; nu se șterge pe ghicite.
- Înaintea unei probe cu `--start-pachet` / `--ferestre-pachet`: ce pachet e pe discul OS-ului și dacă rândul i se potrivește (rețetă cu faze pe bucăți → rândul cere `--faza-bucati`, iar cu ea mărirea se refuză); altfel rândul e refuzat curat și proba nu măsoară nimic (24 dec, probele DP: 4 rânduri, 11 minute pierdute; `rezultate/2026-12-24-workstation-dp/REZULTAT.md`).
- `urmatorul-test.txt` se pune doar cu `auto\teste.txt` proaspăt scris și verificat: o probă pornită fără rânduri ține calculatorul în OS, fără raport.
- Noaptea: o singură antrenare Kronos, aleasă până la 17:15 (`RESURSE.md`, „Placa”); fără ea, workstation-ul stă în Windows pentru rezerva C-196 — pe 6→7 dec, lăsat în OS fără sarcină, s-a pierdut o noapte întreagă.
- Diferențele sub 0,5 ms se judecă doar față de martorul din aceeași pornire. Aceeași formă cu timpi diferiți = starea plăcii, nu programul.
- Recordul e doar pasul întreg, cu aceleași numere ca oracolul; o înmulțire rapidă nu înseamnă pas rapid.
- O probă scurtă nu alege rețeta pentru un timp lung: se compară doar rulări întregi, la același buget.
- Predicția se scrie înainte de cifră; o regulă scrisă după ce s-au văzut cifrele nu judecă nimic.
- Lui Adrian: cifra, ce înseamnă, ce urmează; estimările se numesc estimări.
- Procesele de fundal de pe TUF nu se opresc odată cu sesiunile; `ci-tuf.sh` scrie singur `laborator-tuf/teste-os.md`.
