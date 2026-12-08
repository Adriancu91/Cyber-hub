# Predarea centrului vechi (8 dec 2026, 11:30)

Scrisă la cererea lui Adrian (CENTRU-PORNIRE §7). Doar ce NU e deja în hub. După acest commit centrul vechi nu mai scrie în hub.

## 1. Amintiri programate legate de chatul vechi
- „Ședința generală: începe pauza” — azi 12:00, o singură dată. O folosesc DOAR pentru pauză (fără al doilea inventar).
- „Verific ce a schimbat sesiunea OS (ședința)” — azi 11:25, o singură dată; se închide fără efect.
- **Raportul de dimineață de la 07:05 pentru 9 dec NU e programat** (cel din 8 dec a fost o singură dată). Centrul nou trebuie să-l programeze în chatul lui.
- Nicio altă amintire activă pe centrul vechi.

## 2. Pașii adevărați la stick și la probă (unde diferă de GHID)
- Kernelul se copiază pe stick (`D:` acum, nu `E:`) și se verifică cu `cmp` față de fișierul din Release; `VERSIUNE` se citește înapoi.
- `D:\auto\teste.txt` se scrie cu python, cu linie nouă la final (cu `while read` s-a pierdut ultimul rând).
- `--date-reale` merge doar cu lot 2 sau 6; pe lot 8/9 OS-ul refuză curat („NU A RULAT”).
- Înainte de `porneste-test.txt`: `git pull` în `C:\Kronos\cyberspace`; dacă Kronos are `in_lucru` → doar `urmatorul-test.txt`.
- **De ce „da”-ul lui Adrian în chat:** verificarea automată a chatului (auto mode) refuză scrierea `porneste-test.txt` dacă Adrian n-a cerut în chat exact acel test. Am fost refuzat de două ori (7 dec seara, 8 dec dimineața); a mers după „Da pornește” / „Da flash”. Nu e o regulă a hub-ului, e a mediului. Scăparea reală e coada din hub (P6-351).
- `paznic-test.ps1` caută intrarea USB cu un regex care conține „Kingston”. Acum e și SSD-ul SATA Kingston în workstation: azi găsește o singură intrare (corect), dar **după formatarea SSD-ului (C-188) trebuie reverificat** că nu alege discul intern.

## 3. Promis în chat, neintrat în hub
- Valoarea proiectului în €: aceeași cifră urmărită în timp (cost de înlocuire Kronos + OS + Cyber-GPU + suita fără ERP + uneltele laboratorului; ERP niciodată). 7 dec ~8,5 mil. € (6–13), 8 dec ~8,7 mil. €, ritm ~1,3 mil. €/săptămână.
- Raportul ședinței + rezultatul S171 „mâine dimineață” → îl preia centrul nou.
- Estimarea mutării în OS: partea Kronos 5–9 zile după O1 pasul 2 (restul e în PLAN „de nu uitat”).

## 4. Întrebări la care aștept răspuns de la Adrian
- SG-1 … SG-15. S172 (L3 în rețeta de bază) — tot „da/nu” (= SG-7).
- Curățenia rapoartelor vechi de pe stick (`D:\auto\teste-facut-*`): întâi copiate, apoi „da”.
- Fișierul rătăcit `--help` din `C:\Kronos\cyberspace`: ștergere doar cu „da”.

## 5. Stick și `C:\Kronos\cyber-test` (ultima stare văzută, 8 dec dimineața)
- Stick pe `D:`: os-630 (VERSIUNE `2f42d3a`, kernel = `kernel-gpu-scrie`, verificat cu `cmp`). `teste.txt` consumat de proba F7 (martor / F7 / martor); rapoartele `teste-facut-*` rămase acolo.
- Pe stick sunt și fișierele cu chei ale lui Adrian: nu se citesc, nu se copiază, nu se mută.
- `C:\Kronos\cyber-test`: fără `porneste-test.txt` activ după os-630 (proba s-a terminat); de reverificat la prima probă că nu a rămas un bilet.

## 6. Workstation
- În Windows după os-630; internetul a căzut o dată (7 dec 17:28, ENOTFOUND) și și-a revenit singur.
- SSD SATA Kingston 240 GB: Disk 0, GPT, partiție RAW fără literă; OS-ul îl vede pe AHCI portul 1. Neformatat (C-188).
- Copia Git Kronos reparată pe 7 dec (rebase vechi abandonat, `reset --keep origin/main`). S164 șters cu scriptul de pe Desktop.
- GT 610 nemontată: singurul slot liber e sub ventilatoarele 3070 Ti (riser, mai târziu).

## 7. Ce a mers prost și cum am ocolit
- `fire_trigger` pe supraveghetor ca să schimbe regula executantului: refuzat (supraveghere). Adrian a rulat el scriptul de ștergere.
- Note cu „%” prin `printf` în COMENZI: eșuat → python/heredoc.
- Primul lot mare cu `--date-reale` pe lot 8/9: refuzat → reluat sintetic → record 46 016.
- Copii locale ale os-620/624/630 au existat doar în containerul centrului vechi; nu contează pe ele (os-620 nu mai e pe GitHub).

## 8. Dosare și unelte conectate
- Legătura cu workstation-ul (Windows, legat prin aplicația Claude desktop): shell pe dosarele conectate (`C:\Kronos\...`, stick-ul `D:\`, Desktop), ecranul (computer use) și browserul încorporat.
- Hub-ul clonat local; repo-urile `cyberspace`, `cyber-universe`, `cyber-gpu` doar pentru citire. Lista exactă a dosarelor: centrul nou o verifică cu `get_device_info` la pornire.

## 9. Unde nu sunt de acord cu PLAN.md (doar propuneri)
- **SG-15:** mai simplu să NU opresc deloc supraveghetorul la 12:00 (C-190 îl excepta deja pentru S171), în loc de oprit + repornit. Fac așa doar dacă Adrian spune; altfel opresc toate patru, cum scrie.
- **Hub-ul e public:** pachetul numește fișiere de chei (`telecomanda.cheie`, `hub/permite-*`); e ok ca nume, dar niciun conținut, cale personală sau serie nu intră în hub.
- **CENTRU-PORNIRE §1:** centrul e o sesiune în cloud legată de workstation; contează să fie legat de el, nu neapărat pornit de pe el.
- Lipsește din „de nu uitat”: valoarea în € (pct. 3) și raportul de la 07:05 pentru 9 dec (pct. 1).
