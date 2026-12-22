# Fișa centrului (predare) — o pagină, citită PRIMA după orice pierdere de context

**Actualizat:** 2026-12-22 18:15 · de centru. Regulă: maxim o pagină; fiecare rând are data; istoria stă în git și în `placa/COADA.md`, nu aici.

## Cine și cum
- Adrian: nu programează; **scrie doar centrului, doar în română**; rapoarte doar pentru câștiguri / întrebări. Ordinele către sesiuni merg prin hub (`COMENZI.md`, `placa/COADA.md`), aprobările lui în `DECIZII.md`.
- Întreabă-l înainte de orice schimbare nerugată. Disc, ștergeri, BIOS, firmware nou: doar cu „da”. Niciodată peste o rulare Kronos. Secretele și adresele nu intră în hub.
- Treziri ale centrului: din ~2 h ziua, 3 h noaptea, plus una pentru fiecare rezultat așteptat. Niciodată fără o trezire în așteptare.

## Acum (22 dec)
- **Mutarea în OS (C-203): gata p.1–6.** Kingston = OS 1.9 (`cand-795b`, 8f474c0) + firmware + Kronos (26 fișiere). Cheia de semnare făcută (10:16). Puntea merge (12:07), pornită de mână.
- **1.9 TRECE ÎNTREG:** română 1,244087 (cea mai bună); pas mediu 93,6 ms.
- **Placa:** workstation în Windows, la Kronos, și noaptea 22→23.
- **C-205 p.2 (conversația română în OS):** Kronos are EC-1 (examen, 1.500 dialoguri), datele `conv_ec1_be12`, pragurile S218 propuse. Lipsesc: S218 fixat, pachetul pentru stick, rândurile cozii, confirmarea sesiunii OS. Cerute pentru 23 dec 12:00; țintă: noaptea 23→24.
- **C-206 (control întreg prin punte):** cerut sesiunii OS; întâi pornirea automată + repornirea.
- **C-207 (Dispecerul, etapele 0–1):** Laborator TUF; schița în `studiu/2026-12-22_dispecer/SCHITA.md`.

## Așteaptă de la Adrian
- Nimic urgent. Deschise, la alegerea lui: cele 3 sesiuni noi în cloud (lucru în paralel); „Always allow” la uneltele punții.

## Lecție (22 dec): hub-ul a stat neîmpins 07:40–18:25
- 15 commituri ale centrului n-au ajuns în hub (pull-ul eșua în tăcere, ramuri despărțite; erorile erau ascunse cu `2>/dev/null`). Centrul a citit o copie veche toată ziua.
- De acum: **niciodată `2>/dev/null` pe git**; `git pull --rebase` (pus implicit), iar după fiecare push verifică `git status -sb` = fără „ahead”. Butoanele strigă „PULL/PUSH EȘUAT”.

## Butoane și șabloane (folosește-le, nu rescrie)
- `centru/unelte/`: `stare` · `nota coada|decizie|urgenta "text"` · `candidat <tag>` · `verifica-stick <tag>` · `coada <candidat>`. Textele de trezire: `centru/SABLOANE.md`.
- Regula lui Adrian (22 dec 18:16): ce se repetă a treia oară devine buton sau șablon.

## Chei de lucru (ca să nu le caut)
- Hub: `/home/claude/cyber-hub` (remote `Adriancu91/Cyber-hub`). Kronos, doar citire: `/home/claude/cyberspace`.
- Stick = `D:` pe workstation: `D:\BOOT\kernel`, `D:\BOOT\initrd.tar`, `D:\VERSIUNE`, `D:\auto\teste.txt`, rapoarte `D:\auto\raport-*`. Pe stick acum: `cand-795b`.
- Pornirea probei din Windows: `C:\Kronos\cyber-test\porneste-test.txt`; `laborator-ocupat.txt` trebuie LIBER. `paznic-test.ps1` pornește doar intrarea stickului `{f4b9932c-…}` (se schimbă dacă stickul e scos/pus → vezi `intrari-firmware.txt`).
- Versiuni OS: `github.com/Adriancu91/cyber-universe/releases/download/<tag>/{kernel-gpu-scrie,initrd.tar,VERSIUNE,SHA256SUMS}`. Mereu: sume verificate, apoi `cmp` după scriere.
- Fișiere mari spre workstation: SendUserFile → fileUuid → device_commit_files. Cât e în OS, uneltele remote-devices dispar; puntea (`Cyber_Universe_OS_puntea`) merge doar cu OS-ul pornit și `punte porneste`.
- Coada OS: `placa/coada-os.md` (următorul: **Q-17**), starea în `placa/coada-os-stare.md`; `teste.txt` = `ceas 10 / paznic / ramai`. Un rând pe altă versiune decât cea pornită repornește în Windows.
- Repornire de urgență din OS: rând nou în `live/urgenta.md` (următorul: **12**).
- Praguri K1 cu bucăți: 152 min ≤ 1,3288; 304 min ≤ 1,2601.
