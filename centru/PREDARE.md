# Fișa centrului (predare) — o pagină, citită PRIMA după orice pierdere de context

**Actualizat:** 2026-12-23 17:12 · de centru. Regulă: maxim o pagină; fiecare rând are data; istoria stă în git și în `placa/COADA.md`, nu aici.

**După pierderea contextului sau pe Opus: citește `centru/JUDECATA.md` (cum hotărăști) și rulează `centru/unelte/stare` (face și `control`). Lucrurile grele se strâng în `centru/PENTRU_FABLE.md`.**

## Cine și cum
- Adrian: nu programează; **scrie doar centrului, doar în română**; rapoarte doar pentru câștiguri / întrebări. Ordinele către sesiuni merg prin hub (`COMENZI.md`, `placa/COADA.md`), aprobările lui în `DECIZII.md`.
- Întreabă-l înainte de orice schimbare nerugată. Disc, ștergeri, BIOS, firmware nou: doar cu „da”. Niciodată peste o rulare Kronos. Secretele și adresele nu intră în hub.
- Treziri ale centrului: din ~2 h ziua, 3 h noaptea, plus una pentru fiecare rezultat așteptat. Niciodată fără o trezire în așteptare.

## Acum (22–23 dec)
- **Mutarea în OS (C-203): gata p.1–6.** Kingston = OS 1.9 (`cand-795b`, 8f474c0) + firmware + Kronos (26 fișiere). Cheia de semnare făcută (10:16). Puntea merge (12:07), pornită de mână.
- **C-206 (control întreg prin punte):** p.1 (puntea automată) gata în cod, `cand-801a` (b664d63), cerere de probă: o pornire de pe stick fără listă nouă. p.2 în lucru la sesiunea OS.
- **C-209 (lucru în paralel, DA 22 dec 23:18):** Cyber-GPU trece din 2 în 2 ore (sarcina programată schimbată 23:21) și pregătește modelul mai mare în simulare; e-mailul în OS reluat (laborator + OS, după C-208 / C-206); agentul nou **`examene`** are regulile și coada în `examene/`, sarcina programată creată 22 dec 23:23 cu „da”-ul lui Adrian (`trig_017EZSgnh9EQkZWS7CcqwqCY`, din 4 în 4 ore la :23, pe Opus (Adrian 23:25), aprobare automată; prima pornire 23 dec 00:23); suita office: de propus lui Adrian cum o reluăm (e în afara hub-ului, pe ThinkPad).
- **Fără upgrade de hardware** deocamdată (Adrian, 22 dec 23:17; principiul 4).
- **Analiza întregului proiect (22 dec, pe Fable): `studiu/2026-12-22_analiza-intreaga/ANALIZA.md`** — lipsurile pe grupe, ordinea propusă, hotărârile lui Adrian (§5) și ce face centrul pe Opus (§7). Dimineața: lista din §5 + cele 7 cereri `??`. **Depozitele rămân publice** (Adrian, 22 dec 23:46: „stăm pe gratuit”) → amănuntele studiului de siguranță NU se scriu în hub; i se spun lui Adrian în chat, iar în hub intră doar ce e de reparat, fără „cum se sparge”.
- **K-C1 (23 dec): antrenarea GATA 11:15 (117.204 pași), notele din OS 13:03: română 1,239636 (prag ≤ 1,2601; cea mai bună).** „NU TRECE” = doar regula pornirii de la zero (reparat de OS, P6-588). **Modelul e la Kronos din 14:47** (`C:\Kronos\cyber-test\kgr-din-os\model_513_pas_117204.kgr`, suma în `placa/COADA.md`; M-5 către kronos-exec). **Executantul a așteptat suma centrului în `plan/coada.md` (el nu poate citi hub-ul) — de la 15:05 până la 16:33, când centrul a pornit supraveghetorul Kronos cu suma în text. Regula: după ce duci un model în `kgr-din-os`, pornești imediat supraveghetorul (`fire_trigger`, ID în SABLOANE) cu suma.** Notarea ține ~2 h pe procesor, în Windows: **nu porni OS-ul până nu e gata** (~19:15). **Aștept verdictul EC-1** (N1 ≤ 1,10 · N2 ≥ 26 · N4 ≥ 44) în `stare/kronos.md` → îl duc lui Adrian cu cifre. Workstation în Windows, placa LIBER; `D:\auto\teste.txt` nu există (normal). **Incident 13:32–13:59:** `copiaza` prin punte (392 MB) ține TOATĂ puntea ocupată ~26 min, fără semn → NU folosi `copiaza` pentru fișiere mari; repornirea de urgență 12 (DA Adrian) a tăiat-o; a rămas `D:\punte\…kgr.punte-nou` parțial (nefolosit, nu se șterge). **`cand-801d` nu mai e pe GitHub** (pe stick e, cmp OK): rândurile de coadă pe el pică cu 404 → proba următoare cere candidat nou pe stick (`cand-801h` e cel mai nou, 14:17) sau lista directă în `teste.txt`.
- **Ideea lui Adrian „Data Pool” (23 dec):** prima simulare în `studiu/2026-12-23_data-pool/` (învățarea în graf trece, fluxul singur nu); l-am întrebat dacă o trec ca experiment la Kronos — fără răspuns încă.
- **C-210 (23 dec, „Da” 09:06): trei probe de pârghie** cu praguri în `studiu/2026-12-23_programul-x10/PROBE-1.md` — M-1 (cyber-gpu → OS → rând în coadă pus de centru, ≤ 30 min), E-1 (kronos, 2 × 152 min), A-1 (kronos pe procesor; materialul e în `studiu/2026-12-23_data-pool/proba3/`). Centrul: urmărește preluările, pune rândul M-1 când există candidat, ține tabelul K din PROGRAM.md §6 doar din rapoarte.
- **DIRECȚIA lui Adrian (23 dec 09:02): `studiu/2026-12-23_programul-x10/PROGRAM.md`** — întâi uneltele (să nu depindem de nimeni), apoi șase pârghii (viteză, model mai mare în aceeași placă, RAM + procesor în ajutor, rețete, calcule evitate, șabloane de răspuns) cu măsura „factorul K” (azi 1,18; trepte 2 / 5 / 10). Înlocuiește „harta de creștere” și „maximul din placa de azi” din restanțele centrului. A respins ținta „mai bun doar pe sarcinile lui”: vrea drumul spre AI general prin eficiență. Prezentările de azi: `/home/claude/prez/gen.py` (PDF-uri de telefon; pagina „În direct” se schimbă după notele K-C1).
- **Idee nouă (Adrian, 14:17): „Memoria numărată”** — `idei/2026-12-23-adrian-memoria-numarata/` (pachet + părerea centrului; pârghia A). **În plan (DA 14:22)**; pasul 1 îl face proiectul lui de studii după `PASUL-1.md`; rezultatul îl aduce Adrian aici → centrul îl trece la „Ce a ieșit”.
- **Probe scurte care așteaptă placa (după notarea K-C1, înaintea antrenării de noapte), pe `cand-801i` sau mai nou (candidat nou pe stick: descarcă, sume, scrie, cmp):** (1) M-1 p.2a `test-placa --ram-vram --stare-ram` (câteva minute); (2) `copiaza` prin punte reparat (P6-TUF-120 / C-206): răspunde „în lucru”, `stare` merge cât copiază — de probat pe un fișier mare în `/usb/punte/<nume nou>`; (3) jurnalul pierderii pe fereastră. Cererile exacte: `stare/cyber-universe.md` rândurile „CERERE DE PROBĂ”.
- **ECHIPA 25 (cererea lui Adrian, 23 dec 16:44): 8 sesiuni temporare în cloud, din oră în oră, doar 23–25 dec, pe Opus** — planul, ID-urile și orarul vechi de pus la loc: `echipa-25/PLAN.md`; regulile: `echipa-25/REGULI.md`. Centrul: la fiecare tură `control` (blocaje „Aștept centrul:” → răspuns ca notă la sfârșitul `echipa-25/<id>/SARCINA.md`); verificări mari 24 dec dimineața și seara; **25 dec 09:00 ÎNCHIDEREA** (trezire pusă): `update_trigger enabled=false` la cele 8, orarul vechi la Navigator / Cyber-GPU / Examene / Suita, predările citite și trecute la cine le preia, raport scurt lui Adrian. Memento pe telefonul lui: 24 dec 22:00, resetarea gratuită. **Restanțele centrului pe Fable:** planul „notarea lui Kronos în OS” (se sprijină pe `e25-note` și `e25-pachete`), studiul de siguranță (detalii NU în hub), răspunsurile la cele 9 fișe de idei.
- **Laboratorul TUF (23 dec 17:05–17:15):** coada nouă L1–L6 în `laborator-tuf/COADA-UNELTE.md` + regula „nu mai aștepți centrul între sarcini” (M-6); **placa video a laptopului pentru simulări, cu limite** (DA Adrian 17:04): G0–G3 în același fișier, prima lucrare `idei/2026-12-23-adrian-memoria-numarata/PASUL-1b.md`. De urmărit: a preluat L1? G0 cere instalare / repornire (atunci întrebi pe Adrian)? jurnalul termic; „ALARMĂ: laptopul e pe baterie”.

## Așteaptă de la Adrian
- Suita office: cum o reluăm. „Always allow” la uneltele punții (la alegerea lui).

## Datoriile centrului (`REGULI.md` §3 — recitește tabelul după orice pierdere de context)
- Fișierele centrului și limitele lor: `ACUM.md` (40 de rânduri, un rând pe proiect + ce așteaptă Adrian) · `DECIZII.md` (sus „În vigoare acum”, 45 de rânduri; decizia nouă jos, cu „înlocuiește”) · `COMENZI.md` (doar comenzi deschise, 15 rânduri fiecare; notele vechi → arhivă) · `placa/COADA.md` (80 de rânduri) · `PLAN-OS.md`, `RESURSE.md`, `REGULI.md`, `PROIECTE.md`.
- **Arhivarea (§9):** copie întreagă în `arhiva/<data>/`, verificată la octeți, commit separat, apoi versiunea scurtă. Făcută ultima oară: 22 dec. O dată pe săptămână, sau când `sanatate` arată o limită depășită.
- **Mesaje către Adrian doar 07:00–23:00** (decizia 22), afară de răspunsul la un mesaj al lui.
- O decizie care schimbă o regulă se trece în „În vigoare acum” în aceeași zi.

## Lecție (22 dec): hub-ul a stat neîmpins 07:40–18:25
- 15 commituri ale centrului n-au ajuns în hub (pull-ul eșua în tăcere, ramuri despărțite; erorile erau ascunse cu `2>/dev/null`). Centrul a citit o copie veche toată ziua.
- De acum: **niciodată `2>/dev/null` pe git**; `git pull --rebase` (pus implicit), iar după fiecare push verifică `git status -sb` = fără „ahead”. Butoanele strigă „PULL/PUSH EȘUAT”.

## Butoane și șabloane (folosește-le, nu rescrie)
- `centru/unelte/`: `stare` · `nota coada|decizie|urgenta "text"` · `candidat <tag>` · `verifica-stick <tag>` · `coada <candidat>`. Textele de trezire: `centru/SABLOANE.md`.
- Regula lui Adrian (22 dec 18:16): ce se repetă a treia oară devine buton sau șablon.

## Chei de lucru (ca să nu le caut)
- Hub: `/home/claude/cyber-hub` (remote `Adriancu91/Cyber-hub`). Kronos, doar citire: `/home/claude/cyberspace`.
- Stick = `D:` pe workstation: `D:\BOOT\kernel`, `D:\BOOT\initrd.tar`, `D:\VERSIUNE`, `D:\auto\teste.txt`, rapoarte `D:\auto\raport-*`. Pe stick acum: `cand-801d`.
- Pornirea probei din Windows: `C:\Kronos\cyber-test\porneste-test.txt`; `laborator-ocupat.txt` trebuie LIBER. `paznic-test.ps1` pornește doar intrarea stickului `{f4b9932c-…}` (se schimbă dacă stickul e scos/pus → vezi `intrari-firmware.txt`).
- Versiuni OS: `github.com/Adriancu91/cyber-universe/releases/download/<tag>/{kernel-gpu-scrie,initrd.tar,VERSIUNE,SHA256SUMS}`. Mereu: sume verificate, apoi `cmp` după scriere.
- Fișiere mari spre workstation: SendUserFile → fileUuid → device_commit_files. Cât e în OS, uneltele remote-devices dispar; puntea (`Cyber_Universe_OS_puntea`) merge doar cu OS-ul pornit și `punte porneste`.
- Coada OS: `placa/coada-os.md` (următorul: **Q-19**), starea în `placa/coada-os-stare.md`; `teste.txt` = `ceas 10 / paznic / ramai`. Un rând pe altă versiune decât cea pornită repornește în Windows.
- Repornire de urgență din OS: rând nou în `live/urgenta.md` (următorul: **12**).
- Praguri K1 cu bucăți: 152 min ≤ 1,3288; 304 min ≤ 1,2601.
