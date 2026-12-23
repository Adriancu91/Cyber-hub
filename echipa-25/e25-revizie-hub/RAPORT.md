# e25-revizie-hub — RAPORT (schimbările propuse în hub)

**Scris de:** sesiunea `e25-revizie-hub`. **Nimic nu e aplicat:** propun, centrul hotărăște și scrie. Tot ce e aici e **citire de fișiere** din hub la commit-ul `31ec1e4a0` (23 dec 17:39) pentru capitolul 1 și `361a7a887` (23 dec 18:40) pentru capitolul 2.
**Cum se citește:** fiecare propunere are fișierul și rândul, textul vechi (un citat scurt, sub 15 cuvinte, cum cere `echipa-25/REGULI.md` §2; restul cu vorbele mele), textul nou și motivul într-un rând. „Sigur” = am urmărit locul de două ori; „probabil” = o dată.
**Starea capitolelor:** 1 ✓ (23 dec 17:45; aplicat în parte de centru, nota 18:05) · 2 ✓ (23 dec 18:47, hub la commit `361a7a887`) · 3 ✓ (23 dec 20:00, hub la commit `a8a0de68e`) · 4 — · 5 —

---

## Capitolul 1 — Contraziceri (în ordinea importanței)

### 1.1 · Pauza C-190 oprește, pe litera ei, toate sesiunile noi — sigur
- **Unde:** `COMENZI.md` r. 25–26 (C-190); `RESURSE.md` r. 34, 35, 48; `laborator-tuf/COADA-UNELTE.md` r. 41.
- **Vechi:** C-190 are `- stare:` „pauză în vigoare (lipsește rândul „ÎNCHEIAT”)” și regula: o sesiune care nu găsește mai jos rândul ei `REPORNIT: <proiect>` „se oprește imediat”. Există `REPORNIT` doar pentru `cyber-universe`, `cyber-gpu`, `laborator-tuf`, `kronos`. **`navigator`, `examene`, `suita-os` și toate `e25-*` nu au rând.** `COMENZI.md` e treapta 2 din `REGULI.md` §2, deasupra regulilor.
- **Nou:** în C-190, rândul `- stare:` → `gata — ÎNCHEIAT 2026-12-23 (centrul): pauza s-a terminat pe 9 dec 08:25, după ultimul REPORNIT; nicio sesiune nu se mai oprește după acest rând.`; apoi C-190 mutată întreagă în arhivă (`REGULI.md` §9). În `RESURSE.md` scoase cele două rânduri din „Excepții în vigoare” (r. 34–35) și paragraful de la r. 48 (în arhivă, cu trimitere). În `COADA-UNELTE.md` r. 41 scos punctul „Pauză (ședința C-190)”.
- **Motiv:** o sesiune nouă și atentă care aplică varianta mai strictă (`REGULI.md` §2) se oprește fără niciun commit; azi merg doar pentru că nu citesc C-190 cu atenție.

### 1.2 · Poșta nu e în pornirea scrisă a sesiunilor (aceeași capcană ca ordinul de 5 ore) — sigur
- **Unde:** `REGULI.md` §4 pasul 5 (r. 71) și paragraful „Ordinele vin doar prin hub” (r. 74); `navigator/CLAUDE.md` §6.1; `examene/CLAUDE.md` §5; `suita-os/CLAUDE.md` §3; `COMENZI.md` C-208 r. 121; dosarul `posta/`.
- **Vechi:** r. 74 spune că orice ordin al centrului stă „în `COMENZI.md` … sau în coada ta din hub”; pasul 5 nu numește `posta/`. Doar C-208 r. 121 cere „citiți întâi `posta/<voi>.md` și `posta/grup.md`”, iar **`posta/grup.md` nu există** (sunt doar `centru.md`, `kronos-exec.md`, `laborator-tuf.md`). Echipa 25 primește răspunsurile în alt loc (nota de la sfârșitul `SARCINA.md`).
- **Nou (REGULI §4 pasul 5):** „Citești: `posta/<ID>.md` și `posta/grup.md` (dacă există), acest fișier, „În vigoare acum” din `DECIZII.md`, `RESURSE.md`, comenzile tale din `COMENZI.md`, stările celorlalte proiecte. Nimic din arhivă.” **Nou (r. 74, a doua frază):** „Orice ordin al centrului stă într-unul din trei locuri: o notă la comanda ta din `COMENZI.md`, coada ta din hub sau cutia ta `posta/<ID>.md`; Echipa 25: nota de la sfârșitul `SARCINA.md`. Un ordin pus în alt loc nu e valabil până nu e copiat într-unul din acestea.” În cele trei `CLAUDE.md` ale agenților: același rând la pornire. Centrul creează `posta/grup.md` gol (antetul) sau scoate trimiterea din C-208.
- **Motiv:** azi un mesaj pus în cutia `navigator`, `examene` sau `suita-os` nu e citit de nimeni; ultima regulă („nu e valabil până nu e copiat”) închide drumul prin care a stat ordinul 5 ore.

### 1.3 · Note încă valabile, mutate în arhivă la curățenia din 22 dec, pe care sesiunile nu au voie s-o citească — sigur (exemplul), probabil (restul)
- **Unde:** `navigator/COADA.md` r. 13 (rândul N3b); `navigator/CLAUDE.md` §8 primul punct; `arhiva/2026-12-22/COMENZI.md` r. 203–204; `REGULI.md` §4 pasul 5 („Nimic din arhivă”).
- **Vechi:** rândul N3b din coadă spune „așteaptă nota centrului”, iar §8 interzice N3b fără o notă la C-199. Nota care **deblochează** N3b (15 dec 18:30, cu lista de site-uri D2) și cea cu planul B0–B6 (15 dec 20:55) stau acum doar în arhivă. Navigatorul lucrează deja la N3b (`stare/navigator.md`), dar o sesiune care urmează textul viu ar trebui să se oprească.
- **Nou:** `navigator/COADA.md` r. 13, coloana „Stare”: `în lucru — deblocat de centru pe 15 dec 18:30 (D2, lista de site-uri; planul B0–B6 în navigator/js/docs/PLAN-N3b.md)`. `navigator/CLAUDE.md` §8, primul punct: „Lucrezi N3b după `navigator/js/docs/PLAN-N3b.md` (deblocat 15 dec); `web/` îl atingi doar prin laborator.” **Regulă nouă în `REGULI.md` §9 (o frază):** „La o curățenie, o notă care încă se aplică lasă la comanda ei un rând viu: «în vigoare: <ce cere, pe scurt> (nota din <data>, în arhivă)».”
- **Motiv:** curățenia a mutat ordine valabile într-un loc pe care regula interzice să-l citești; capitolul 2 va căuta și celelalte cazuri.

### 1.4 · „Kronos lucrează în Windows” față de „Kronos crește în OS” — sigur
- **Unde:** `RESURSE.md` r. 17–26 (tabelul plăcii și rândul de sub el); `placa/GHID_OPUS.md` r. 16 și r. 50; `PLAN-OS.md` 3.10.
- **Vechi:** `RESURSE.md` r. 26: workstation-ul „trebuie să fie în Windows la 19:00” și „nu se lasă în OS peste noapte”; ferestrele 07–09 / 09–18:30 / 19–07 dau placa lui Kronos în Windows. `GHID_OPUS.md` r. 50 repetă „Kronos lucrează în Windows”.
- **Contra:** `DECIZII.md` principiile 3 și 9 (OS-ul are întâietate la placă până la capătul mutării; după mutare Kronos crește în OS), C-205 p. 2 („antrenăm Kronos direct în OS, nu în Windows”); K-C1 chiar a rulat în OS pe 23 dec.
- **Nou (`RESURSE.md`, în locul r. 17–26):** un tabel scurt: „**Până la capătul mutării** (DECIZII 9): placa e întâi a OS-ului; antrenările Kronos se fac în OS, la rând, cu pachetele aprobate; când nu e nicio probă OS gata, placa e a lui Kronos (în OS sau, ca rezervă, în Windows). **Noaptea:** o singură antrenare, aleasă de centru până la 17:15. **Windows** = doar rezervă și locul notării EC-1 cât nu există în OS.” `GHID_OPUS.md` r. 16 și 50 trimit la `RESURSE.md`, fără să repete regula (cum spune chiar `RESURSE.md` r. 4).
- **Motiv:** `RESURSE.md` se declară „singurul text despre placă”, iar textul lui spune opusul deciziilor în vigoare.

### 1.5 · Orarul sesiunilor: patru texte, patru orare — sigur
- **Unde:** `RESURSE.md` r. 40–46; `DECIZII.md` principiul 21 (r. 40); `DECIZII.md` 23 dec 16:55 (r. 89); `PROIECTE.md` r. 13 și 18.
- **Vechi:** `RESURSE.md`: OS „la 2 ore, la :35”, Cyber-GPU „la 3 ore”; lipsesc Navigator, Examene, Suita → OS, Echipa 25. Principiul 21: OS din oră în oră, Cyber-GPU la 2 ore, Navigator la 3, Examene la 2, Suita la 4. Decizia de la 16:55 (mai nouă) le schimbă din nou (Navigator, Cyber-GPU, Examene din oră în oră; Suita la 2 ore, până pe 25 dec), dar principiul 21 nu a fost adus la zi, deși `DECIZII.md` r. 4 cere asta „în aceeași zi”.
- **Nou (`DECIZII.md` principiul 21, a doua frază):** „Orarul (23 dec 16:55, până pe 25 dec 09:00): OS, Cyber-GPU, Navigator, Examene din oră în oră; Suita → OS la 2 ore; Echipa 25 din oră în oră; Kronos neschimbat. De pe 25 dec 09:00: orarul din 23 dec dimineața (Cyber-GPU la 2 ore, Navigator la 3, Examene la 2, Suita → OS la 4).” `RESURSE.md` r. 40–46: tabelul înlocuit cu o trimitere la principiul 21 (un singur loc, `REGULI.md` §2 ultimul paragraf). `PROIECTE.md` r. 13 și 18: fără ore („sarcină programată în cloud; orarul: `DECIZII.md` principiul 21”).
- **Motiv:** o regulă trebuie să stea într-un singur loc (`REGULI.md` §2); azi cine citește `RESURSE.md` sau `PROIECTE.md` are ore greșite.

### 1.6 · Mărirea modelului: C-209 cere încă „limita de învățare” — sigur
- **Unde:** `COMENZI.md` C-209, rândul `- ce:` (r. 106), partea cyber-gpu; `ACUM.md` r. 14.
- **Vechi:** pe placă partea pentru modelul mare ajunge „abia la o limită de învățare semnalată de Kronos”. `ACUM.md` r. 14: Cyber-GPU „așteaptă o limită de învățare”.
- **Contra:** `DECIZII.md` 23 dec 10:40: mărirea la 16 × 768 imediat ce trec EC-1 și G-1, și spune că înlocuiește condiția „din C-205 p.3 și C-209”. Nota a fost pusă doar la C-205.
- **Nou:** la C-209, o notă a centrului: „**notă centru (23 dec, după DECIZII 10:40):** condiția «limita de învățare» de mai sus nu mai e valabilă pentru 16 × 768: mărirea vine după EC-1 + G-1 (nota de la C-205). Peste 16 × 768: alt «da».” `ACUM.md` r. 14: „Cyber-GPU: drumul de mărire 12 → 16 × 768 gata în SIMULARE (G-1, T500); pe placă după EC-1 + G-1.”
- **Motiv:** Cyber-GPU citește C-209 ca pe comanda lui; textul ei îl ține pe loc.

### 1.7 · Numerele pașilor din C-203 nu sunt cele din PLAN-OS — sigur
- **Unde:** `COMENZI.md` C-203, rândul `- ce:` (r. 159); `PLAN-OS.md` Etapa 3 (r. 70–73).
- **Vechi:** C-203 numește „3.4 actualizarea singur”, „3.5 OS-ul instalat pe SSD”, „3.6 Kronos pornit din OS”. În `PLAN-OS.md`: 3.4 = ziua de probă cu BIOS-ul, **3.5 = actualizarea**, **3.6 = OS-ul pe SSD**, **3.7 = executantul fără Windows**.
- **Nou:** în C-203 numerele puse cum sunt în plan: „(3) **3.5** actualizarea singur … (4) **3.6** OS-ul pe SSD-ul Kingston … (5) **3.7** Kronos pornit din OS”, cu o notă scurtă „numerele îndreptate după PLAN-OS (23 dec); textul pașilor neschimbat”.
- **Motiv:** o sesiune care trece „3.4 gata” poate marca, în plan, alt pas decât cel făcut.

### 1.8 · Ce înseamnă „descărcări” în lista „da separat” — probabil
- **Unde:** `REGULI.md` §7 r. 96 și r. 97; `echipa-25/SIMULARI-COMUN.md` r. 3; `examene/CLAUDE.md` §3; `ACUM.md` r. 6.
- **Vechi:** r. 97 pune „descărcări” între lucrurile cu „da” separat, fără să spună unde. Dar Echipa 25 (simulările) are de adus o bucată din Wikipedia în cloud, iar `examene` scrie programe care aduc date publice. Ambele sunt cerute de centru, fără un „da” anume pentru descărcare.
- **Nou (r. 97, după „descărcări”):** „(pe mașinile lui Adrian: workstation, TUF, ThinkPad. În cloud, sesiunile pot aduce date publice mici, cu licența și suma SHA-256 notate, fără să le pună în hub.)” — **doar dacă Adrian e de acord cu înțelesul acesta**; altfel, un „da” al lui pentru simulările Echipei 25, trecut în `DECIZII.md`.
- **Tot aici:** `ACUM.md` r. 6 spune că Laboratorul repornește releul „fără să mai întrebe”; noul §7 (23 dec 17:38) cere de acum repornirea releului **doar direct de la Adrian**, în sesiunea Laboratorului. Rândul din `ACUM.md` e vechi (repornirea s-a făcut la 05:07) și trebuie scos, ca să nu fie luat ca permisiune generală.
- **Motiv:** o sesiune strictă din Echipa 25 se poate opri la descărcare; una grăbită poate lua `ACUM.md` drept „da”.

### 1.9 · Coada Laboratorului se contrazice singură la placa video a laptopului — sigur
- **Unde:** `laborator-tuf/COADA-UNELTE.md` r. 6–19 față de r. 35.
- **Vechi:** r. 35, „Nu intră acum”: orice încărcare grea și lungă a plăcii video a laptopului „cere «da»-ul lui Adrian”. Dar r. 6–19 (17:05) aduc chiar acel „da” (DECIZII 17:05), cu limite și urcare în trepte.
- **Nou (r. 35):** „…Wi-Fi pe placa reală (cere «DA»); placa video a laptopului: doar după regulile G0–G3 de sus (DECIZII 23 dec 17:05).”
- **Motiv:** laboratorul poate refuza lucrarea G3 din cauza unui rând rămas.

### 1.10 · Suita office: „oprită” într-un loc, reluată în altul — sigur
- **Unde:** `PLAN-OS.md` r. 111 (5.8) și r. 129; `PROIECTE.md` r. 30–32; `ACUM.md` r. 17; `COMENZI.md` C-198 r. 217.
- **Vechi:** suita „rămâne oprită (5.8)”, „adormită în hub din 6 nov”, „oprită până după mutare”.
- **Contra:** `DECIZII.md` 22 dec 23:19 (suita office în OS reluată) și 23 dec 08:13 (agentul `suita-os`, care predă formate Laboratorului).
- **Nou (`PLAN-OS.md` 5.8):** „suita office: proiectul ei rămâne în afara hub-ului; agentul `suita-os` dă formatele, fișierele de probă și lista de funcții (pentru 5.1–5.3) și cerințele paginii web (pentru N3b)”. Pe sesiuni (r. 129): „Suita → OS (`suita-os`): formatele → funcțiile → cerințele paginii (`suita-os/COADA.md`)”. `PROIECTE.md`: o secțiune nouă `suita-os` (vezi 1.11). `ACUM.md` r. 17 la fel.
- **Motiv:** Laboratorul și sesiunea OS citesc planul; „oprită” le spune să nu aștepte nimic de la suită.

### 1.11 · `PROIECTE.md` nu știe de trei agenți și spune că depozitul lui Kronos e privat — sigur
- **Unde:** `PROIECTE.md` r. 7 și lista secțiunilor; `DECIZII.md` 22 dec 23:46; `REGULI.md` §1.
- **Vechi:** Kronos: „repo privat `Adriancu91/cyberspace`”. Lipsesc `examene`, `suita-os` și Echipa 25, care sunt în `REGULI.md` §1.
- **Nou:** r. 7: „repo public `Adriancu91/cyberspace` (DECIZII 22 dec 23:46: cele patru depozite rămân publice; nicio cheie, parolă sau adresă în ele)”. Trei secțiuni scurte noi, copiate din `REGULI.md` §1: `examene`, `suita-os`, `e25-*` (cu „se închid pe 25 dec 09:00”).
- **Motiv:** „privat” poate face o sesiune să creadă că un secret e în siguranță acolo.

### 1.12 · Mărunțișuri (aceeași zi, fără grabă) — sigur
- `in-lucru/README.md` r. 9 trimite la „secțiunea «Lucrul continuu»” din `REGULI.md`, care nu există → „`REGULI.md` §4 și §5”.
- `REGULI.md` §2 treapta 1 și `RESURSE.md` r. 4, 22 numesc `REGULI_CASCADA.md` fără cale; fișierul nu e în hub, ci în depozitul Kronos, la `plan/REGULI_CASCADA.md` → adăugată calea.
- `DECIZII.md` r. 4 cere ca fiecare decizie nouă să aibă „înlocuiește: …”; din cele 40 de rânduri noi (r. 53–92), doar 3 îl au → ori se adaugă „înlocuiește: nimic” unde e cazul, ori se schimbă r. 4 în „…cu «înlocuiește: …» când schimbă ceva”.
- `laborator-tuf/COADA-UNELTE.md` r. 4: „Comanda în vigoare: C-193” → „Comenzile tale: cele cu `laborator-tuf` în titlu, în `COMENZI.md`” (azi sunt opt).
- `REGULI.md` §1 nu are sesiunea `kronos-exec`, deși `posta/kronos-exec.md` există → un rând „(executantul Kronos are cutia lui, `kronos-exec`)”.

---

## Capitolul 2 — Comenzile deschise (23 dec, 18:40–18:47)

### 2.0 · Tabelul: fiecare comandă, cine o are, ultimul semn
„Ultimul semn” = cea mai nouă dată scrisă la comandă sau, unde am găsit, în starea proiectului. Vârsta e socotită la 23 dec 19:00. **11 comenzi n-au niciun semn de peste 7 zile** (marcate ⚠).

| Comanda | Cine | Starea scrisă | Ultimul semn | Vârsta | Ce propun |
|---|---|---|---|---|---|
| C-179 | cyber-universe | blocat, așteaptă vizita | 8 dec 18:04 (proba paznicului înghețată) | ⚠ 15 z | 2.4 (adusă la zi) |
| C-183 | OS + GPU + Kronos | preluat | 6 dec (A0, G1/G2) | ⚠ 17 z | 2.4 (închisă) |
| C-188 | cyber-universe | **blocat**, așteaptă vizita | 8 dec 17:54 — **GATA** scris chiar la comandă | ⚠ 15 z | 2.4 (închisă) |
| C-189 | cyber-universe (+ lab) | așteaptă proba centrului | 9 dec 21:35 (în stare lab: 16 dec) | ⚠ 7–14 z | 2.3 |
| C-190 | toate | ÎNCHEIAT (23 dec) | 23 dec | — | de mutat în arhivă (1.1) |
| C-191 | cyber-universe | preluat | 10 dec 10:55 | ⚠ 13 z | 2.1, 2.5 |
| C-192 | cyber-gpu | preluat; așteaptă tag de la centru | 10 dec | ⚠ 13 z | 2.3 |
| C-193 | laborator-tuf | „aștept `verificat`” | 10 dec 22:40 | ⚠ 13 z | 2.1 |
| C-194 | kronos | preluat | 10 dec 08:15 | ⚠ 13 z | 2.5 |
| C-196 | kronos | preluat | 11 dec 17:15 | ⚠ 12 z | 2.5 |
| C-197 | toate | nou + preluat | 15 dec 18:14 | ⚠ 8 z | 2.6 |
| C-198 | toate | nou + preluat | 21 dec 09:09 | 2 z | 2.6 |
| C-199 | navigator (+ OS, lab) | nou + preluat | 23 dec 17:31 | — | — |
| C-200 | OS, lab, kronos | nou + preluat | 14 dec 19:10 | ⚠ 9 z | 2.4 (închisă) |
| C-201 | OS, GPU, kronos, centru | **doar `nou`** | 18 dec 22:31 | 5 z | 2.4 (închisă), 2.6 |
| C-202 | OS, lab, centru | nou + preluat | 22 dec 12:06 (puntea merge) | 1 z | 2.4 (închisă) |
| C-203 | OS, lab, GPU, kronos | nou + preluat | 21 dec 14:45 | 2 z | 2.6 |
| C-205 | OS, kronos, lab, GPU | nou + preluat | 23 dec 14:15 | — | — |
| C-206 | OS, lab, GPU | nou + preluat | 23 dec 16:15 | — | — |
| C-207 | lab, kronos, OS | nou + preluat | 22 dec 19:50 (etapa 1 pornită) | 1 z | 2.4 (închisă) |
| C-208 | lab (gazda), **toate** | nou + preluat (2 din 8) | 23 dec 08:15 | — | 2.2 |
| C-209 | GPU, lab, OS, examene, centru | nou + preluat | 23 dec 13:00 | — | 2.7 |
| C-210 | GPU, OS, kronos, centru | nou + preluat | 23 dec 18:35 | — | 2.8 |

### 2.1 · Două comenzi îi opresc pe litera lor pe OS și pe Laborator: `verificat` a plecat în arhivă — sigur
- **Unde:** `COMENZI.md` C-191 rândul `- ce:` (r. 69) și C-193 rândul `- ce:` (r. 85) + `- stare:` (r. 84); `arhiva/2026-12-22/COMENZI.md` r. 70 și r. 91.
- **Vechi:** amândouă cer, după curățenie, „te oprești până scrie centrul aici `verificat`”. Rândurile `verificat` (centrul, 8 dec 14:10) au fost mutate în arhivă la curățenia din 22 dec, iar starea C-193 spune încă „aștept `verificat`”. `REGULI.md` §4 pasul 5 interzice citirea arhivei.
- **Nou:** la C-191 și la C-193, sub `- stare:`, câte un rând viu: `- **verificat** (centrul, 2026-12-08 14:10; rândul întreg în arhivă). Lucrul merge mai departe, fără oprire.` La C-193 starea: `preluat … — curățenia verificată 8 dec; nr. 2 și 3 gata` (fără „aștept `verificat`”).
- **Motiv:** e aceeași capcană ca 1.1 și 1.3: o sesiune nouă care citește doar textul viu se oprește fără commit.

### 2.2 · C-208 („toate sesiunile”): cinci sesiuni n-au răspuns, iar măsurătorile cerute nu există — sigur
- **Unde:** `COMENZI.md` C-208 r. 119 (`- stare:`), r. 121 (ultima frază), r. 122 (măsurătorile); dosarul `laborator-tuf/dispecer/`.
- **Vechi:** starea are doar `laborator-tuf` și `kronos`. Cererea pentru sesiunile din cloud („probați dacă mesajul le trezește; dacă nu, scrieți”) n-are niciun răspuns de la OS, Cyber-GPU, Navigator, Examene, Suita → OS: am căutat `C-208`, „trezi”, `posta/` în stările și jurnalele lor — nimic. Fișierul cerut `laborator-tuf/dispecer/masuratori.md` lipsește (dosarul are doar programele și `README.md`).
- **Nou:** la C-208, o notă a centrului: „**notă centru (23 dec):** pornirea citește poșta (`REGULI.md` §4 pasul 5) — asta e partea voastră. **Sesiunile din cloud** nu se trezesc prin Dispecer: le pornește doar orarul lor sau centrul; nu mai e nimic de probat. **laborator-tuf:** `masuratori.md` cu primul rând (23 dec: câte mesaje, câte treziri, cât a stat un mesaj până la `citit`), din `posta/*.md`.” Dacă centrul știe că o sesiune din cloud se poate trezi, scrie care — atunci aceea răspunde.
- **Motiv:** o comandă „pentru toate” fără răspuns de la jumătate pare uitată; iar fără măsurători nu se poate spune dacă etapa 2 aduce ceva.

### 2.3 · Cereri ale proiectelor către centru, fără răspuns — sigur (vârstele din `git log`)
| De la | Unde (fișier, rând) | Ce cere, pe scurt | Stă din | Propun |
|---|---|---|---|---|
| cyber-gpu | `stare/cyber-gpu.md` r. 40; C-192 `- stare:` | eticheta `stabil-2026-12-08` pe `89632df` | **8 dec 18:10 (15 zile)** | centrul o pune sau scrie „nu se mai pune” (planul P7 a ieșit „nefăcut”); apoi C-192 nr. 5 închis |
| laborator-tuf | `stare/laborator-tuf.md` r. 35 | parola de control doar pe ecranul OS-ului — „e bine așa?” | 16 dec 09:51 (7 zile) | un rând de răspuns la C-189 (e „ecranul la distanță”) |
| navigator | `stare/navigator.md` r. 30 | filmele (video / audio): ale cui? voie să clonez, doar citire, testele WebGL și textul standardului HTML? | 17 dec 03:24 (6 zile) | o notă la C-199 |
| cyber-universe | `stare/cyber-universe.md` r. 11–31 | **10 `CERERE DE PROBĂ`** puse una peste alta (cea mai veche: `8f474c0`, C-205 p. 1) | 21–23 dec | centrul scrie în `placa/COADA.md` ordinea lor sau care au căzut; OS-ul scoate din stare cele vechi |
| laborator-tuf | `stare/laborator-tuf.md` r. 39 | „Aștept centrul” (G1, căldura) + „Aștept Adrian” (descărcarea) | 23 dec | **amândouă au primit răspuns** (poșta M-8 și M-9, DECIZII 17:39): Laboratorul scoate rândul din Blocaje |
| C-189 | `COMENZI.md` r. 61 | proba `telecomanda 30` „pornită de centru” | 9 dec | proba e a centrului: ori o pune în coada plăcii, ori scrie că C-206 (puntea) o înlocuiește și închide C-189 |
- **Motiv:** după `REGULI.md` §4, o întrebare către centru e un rând la Blocaje; dacă nu primește răspuns, sesiunea o rescrie la nesfârșit sau lucrează pe o presupunere.

### 2.4 · Comenzi împlinite, de mutat în arhivă (nimic șters, `REGULI.md` §9) — sigur, afară de C-179 (probabil)
| Comanda | De ce e gata | Rândul `- stare:` nou |
|---|---|---|
| C-188 | formatarea **GATA** 8 dec 17:54 (scris chiar la comandă, r. 52); discul `CYBERDATE` e folosit de atunci; nota despre `paznic-test.ps1` pare înlocuită de DECIZII 21 dec 11:56 (probabil) | `gata — formatat 8 dec 17:54 (CYBERDATE); închisă 23 dec` |
| C-183 | pașii au trecut în C-203 / C-205; K-C1 a rulat în OS pe 23 dec | `gata — înlocuită de C-203 și C-205 (Kronos se antrenează în OS din 23 dec)` |
| C-200 | proba pe placă TRECE 14 dec; partea Windows (S191) gata; prima pornire lămurită 14 dec 19:10 | `gata — 14 dec; oprirea prin punte e acum C-206 p. 6` |
| C-201 | toate cele 4 puncte au răspuns (OS p. 1–2 în cod, Cyber-GPU p. 3 gata 15–18 dec, Kronos p. 4 preluat); starea are doar `nou` | `gata — cele 4 puncte au răspuns (18 dec); ce rămâne pe placă stă în C-203 / C-206` |
| C-202 | puntea merge cu claude.ai din 22 dec 12:06; continuarea e C-206 | `gata — 22 dec 12:06; continuarea: C-206` |
| C-207 | etapa 0 gata (22 dec 18:35, în arhivă), etapa 1 pornită 19:46; etapa 2 = C-208 | `gata — etapele 0 și 1, 22 dec; continuarea: C-208` |
| C-179 | pasul 2 (coada din hub) pare făcut prin PLAN-OS 3.1 / C-203; rămâne doar proba paznicului cu Adrian de față (C-206, nota 22:58) | `blocat — doar proba paznicului cu Adrian lângă calculator (lista vizitei, ACUM.md); coada din hub e făcută (C-203)` — **probabil**: s-o confirme sesiunea OS |
- **Motiv:** `COMENZI.md` are 249 de rânduri și se citește la fiecare pornire; șase comenzi închise scot ~64 de rânduri și nu mai par lucru de făcut.

### 2.5 · Rânduri `- stare:` tăiate la curățenia din 22 dec, care nu mai spun nimic — sigur
- **Unde:** `COMENZI.md` r. 68 (C-191), 129 (C-207), 149 (C-205), 166 (C-202), 185 (C-200), 204 (C-199), 238 (C-196), 244 (C-194); la fel r. 139, 160, 213, 224.
- **Vechi:** rândul se oprește la mijlocul frazei și se termină cu „(rândul întreg: `arhiva/…`)”. Exemple: C-196 „`plan/coada.md`: · ·”; C-194 „curățenia gata; · ·”; C-191 „coada = „Coada” din · ·”. Ce sarcină are Kronos pentru C-196 nu se mai vede.
- **Nou:** fiecare proiect își rescrie, la prima trecere, rândul lui într-o frază întreagă (cine, de când, unde e coada). Pentru Kronos (C-194, C-196): `preluat (9 dec, supraveghetor) — coada în plan/coada.md; rezerva de acum: <S…>`.
- **Motiv:** o stare care se termină în „· ·” arată ca o comandă stricată; cine n-are voie la arhivă nu află nimic din ea.

### 2.6 · „nou” în fața comenzilor deja luate — sigur
- **Unde:** `COMENZI.md` r. 8 (lista stărilor) și rândurile `- stare:` ale C-197 … C-210 (12 comenzi încep cu „nou ·”); C-201 r. 172 are doar „nou”.
- **Vechi:** r. 8 dă drumul `nou → preluat → gata`; la comenzile pentru mai multe proiecte, primul cuvânt rămâne „nou” și după ce toți au preluat.
- **Nou (r. 8, o frază în plus):** „La o comandă pentru mai multe proiecte, primul cuvânt arată totul: `nou` (nimeni n-a preluat), `în lucru` (cel puțin unul), `gata` (toți); fiecare proiect își scrie după el partea lui.” Apoi centrul schimbă „nou ·” → „în lucru ·” la cele 12.
- **Motiv:** o sesiune care caută comenzile `nou` ca să le preia le vede pe toate ca neîncepute; o unealtă de numărat (`sanatate`) le-ar număra greșit.

### 2.7 · C-209: Laboratorul și centrul lipsesc din stare — probabil
- **Unde:** `COMENZI.md` C-209 r. 107 (`- stare:`) și r. 108 (partea `centrul (pe Fable): trei studii`).
- **Vechi:** starea are cyber-gpu, examene, OS, suita-os. Laboratorul a răspuns doar în poștă (`posta/centru.md`, M-2 08:40 și 09:20); cele trei studii ale centrului nu le-am găsit în `studiu/` (sunt doar `programul-x10` și `data-pool`; studiul de siguranță stă, cu bună știință, în afara hub-ului, DECIZII 22 dec 23:46).
- **Nou:** în stare: `**laborator-tuf:** preluat (23 dec 08:40) — editorul 4.2 lotul 2 gata; e-mailul gata în main, așteaptă contul pe stick` și `**centrul:** studiul de siguranță în afara hub-ului (regula 20); harta de creștere și „cât mai scoatem din placă” în <cale> / încă nescrise`.
- **Motiv:** cine citește C-209 crede că Laboratorul n-a preluat-o și nu știe unde sunt studiile.

### 2.8 · Notele centrului de azi care așteaptă încă răspuns (în termen, dar două au oră-limită) — sigur
| Nota | Pentru | Răspuns până acum | De urmărit |
|---|---|---|---|
| C-210, 17:31 | kronos: `FORMAT.md`, Î3, Î4, Î6 | `stare/kronos.md` e scris la 17:20, **înaintea notei** (are doar poziția la Î3) | următoarea trecere a supraveghetorului |
| C-210, 17:31 | cyber-universe: ce se leagă ușor din `LEGARE.md` | nimic în `stare/cyber-universe.md` (18:05) | sesiunea OS de acum (18:40) lucrează la K1 |
| C-210, 18:06 | cyber-universe K1 + Z4/Z5; cyber-gpu K1; kronos K1 | **cyber-gpu gata 18:35**; OS în lucru (`in-lucru` 18:40); kronos nimic | — |
| C-210, 18:25 | kronos: Î8 + **rândul de coadă pentru noaptea asta** | nimic | ⚠ noaptea depinde de el; fără el, noaptea o acoperă rezerva lui Kronos (C-196 p. 2) |
| `examene/COADA.md` r. 12, 18:25 | examene: COD-1 aprobat, R4, valul doi | nimic; **examene n-a mai făcut niciun commit din 13:01**, deși orarul e din oră în oră (DECIZII 16:55) | probabil sesiunile pornesc, văd „pasul 6 doar la cererea lui Kronos” și se opresc fără urmă; propun ca o pornire fără lucru să scrie măcar un rând în `in-lucru/examene.md` |

### 2.9 · Poșta: numere lipsă sau dublate și o stare rămasă în urmă — sigur
- **Unde:** `posta/centru.md` (M-2 de două ori, la 08:40 și 08:46; 7 rânduri fără număr: 09:20, 14:25, 17:15, 17:37, 17:39, 17:53, 18:01); `posta/kronos-exec.md` M-1 („livrat 05:16”).
- **Vechi:** formatul de sus cere „- M-<n> · ora · <sesiune> · răspunsul”. M-1 a primit răspuns (în `posta/centru.md`, 05:16), dar starea a rămas `livrat`.
- **Nou:** la `posta/centru.md`, antetul: „Un rând fără mesaj al centrului (o veste sau o întrebare a sesiunii) se scrie `- S-<sesiune>-<n> · ora · …`, ca să nu se încurce cu `M-<n>`.” Al doilea M-2 → „M-2b”. La `kronos-exec` M-1 → `făcut 05:16 (răspuns transcris de laborator)`.
- **Motiv:** paza „același `M-<n>` nu se livrează de două ori” (C-208 r. 121) și unealta `verdict` / `ce-e-nou` se bazează pe numere unice.

### 2.10 · `placa/COADA.md` încă duce ordine către sesiuni — probabil
- **Unde:** `placa/COADA.md` rândurile din 23 dec 00:07 și 00:36 (către sesiunea OS) și 03:10 (către Kronos), după rândul din 22 dec 22:59; antetul fișierului (r. 4).
- **Vechi:** chiar în placa/COADA a stat ordinul de 5 ore (nota C-208 05:01 o spune). Antetul spune că fișierul e al centrului și al plăcii, dar nu spune că un ordin de aici nu e valabil.
- **Nou (antet, r. 4, o frază):** „Aici stau doar rezervările plăcii și probele. Un ordin pentru o sesiune pus aici nu e valabil: se scrie la comanda ei sau în poșta ei (`REGULI.md` §4).” Cele trei rânduri de mai sus au primit, după toate semnele, răspuns (K-C1 a pornit la 05:32) — nimic de mutat.
- **Motiv:** regula din `REGULI.md` r. 74 (aplicată din 1.2) închide drumul doar dacă și fișierul care l-a deschis o spune.

## Capitolul 3 — Fișiere vechi sau peste limite (în ordinea importanței)
Hub-ul citit la commit-ul `a8a0de68e` (23 dec 19:45). Vârstele: `git log` pe fiecare fișier, ora României. Limitele: `REGULI.md` §3 (tabelul „Cine scrie unde”) și §5.

### 3.1 · `placa/COADA.md`, tabelul „Acum”: spune că placa așteaptă K-C1, care s-a terminat de azi-dimineață — sigur
- **Unde:** `placa/COADA.md` r. 6–11 (titlul „Acum (22 dec, seara)” și cele trei rânduri); jurnalul din același fișier, r. 43, 45, 46, 49; `stare/kronos.md` r. 6 și r. 10.
- **Vechi:** rândul K-C1 are starea „așteaptă confirmarea sesiunii OS”, iar primul rând spune placa liberă „din 22 dec 12:15”. Jurnalul de dedesubt arată că K-C1 a pornit la 05:34, a mers până la buget, notele au ieșit la 13:03, iar modelul a ajuns la Kronos la 14:47. Pentru noaptea 23→24, Kronos cere „brațul A” (`stare/kronos.md` r. 10); în tabel nu apare.
- **Nou:** titlul „Acum (23 dec, <ora>)”; rândul K-C1 → `gata — Q-17 pornit 05:34, notele Q-18 13:03, modelul la Kronos 14:47 (jurnal, mai jos)`; un rând nou `Kronos + OS · noaptea 23→24: brațul A (cerut în stare/kronos.md r. 10) · <aleasă / neleasă de centru>`; rândul C-206 p.1–p.2 cu starea dată de sesiunea OS. În antet (r. 4), o frază: „Tabelul «Acum» se rescrie odată cu orice rând de jurnal care schimbă ce rulează pe placă.”
- **Motiv:** sesiunea OS și Kronos citesc tabelul ca să știe ce rulează; azi îl arată pe K-C1 neînceput.

### 3.2 · `ACUM.md` (pagina lui Adrian) rămasă la ora 05:07 — sigur
- **Unde:** `ACUM.md` r. 3 (antetul), r. 12 (Kronos), r. 20 (Placa); lipsesc rândurile pentru Examene, Suita → OS și Echipa 25.
- **Vechi:** antetul spune „Actualizat: 2026-12-23 05:07”, deși fișierul s-a schimbat la 18:05 (propunerea 1.8). Kronos: K-C1 doar „pregătit”. Placa: „Următoarea rulare: K-C1 în OS”. Din cele 40 de rânduri permise sunt folosite 24.
- **Nou:** antetul cu ora schimbării; Kronos → „K-C1 făcut în OS pe 23 dec: verdictul EC-1 «conversația crește»; cere pentru noaptea 23→24 brațul A.”; Placa → „K-C1 gata (notele 13:03). Noaptea 23→24: <alegerea centrului>.”; trei rânduri noi: „**Examene:** COD-1 aprobat de Adrian (23 dec 18:37); R4 în lucru.” · „**Suita → OS:** formatele suitei, pasul 3c (Slides).” · „**Echipa 25:** sesiuni temporare până pe 25 dec 09:00; starea fiecăreia în `stare/e25-*.md`.”
- **Motiv:** e singura pagină scrisă pentru Adrian; azi îi spune că prima antrenare în OS n-a rulat încă.

### 3.3 · Propunerile 1.1 și 1.5 aplicate doar pe jumătate: `RESURSE.md`, `PROIECTE.md`, `COADA-UNELTE.md` — sigur
- **Unde:** `RESURSE.md` r. 34–35 („Excepții în vigoare”), r. 40–46 (orarul), r. 48 (paragraful pauzei), r. 49–51 (nopțile 12→13 și 13→14 dec); `PROIECTE.md` r. 3, 13, 18; `laborator-tuf/COADA-UNELTE.md` r. 45.
- **Vechi:** `COMENZI.md` r. 179 închide C-190 („nicio sesiune nu se oprește din cauza ei”) și `DECIZII.md` principiul 21 are orarul nou, dar: `RESURSE.md` ține încă pauza C-190 „în vigoare” și rândul despre supraveghetorul Kronos „până la `REPORNIT: kronos`” — rândul `REPORNIT` stă acum doar în arhivă, deci o sesiune nu-l poate verifica fără să citească arhiva; orarul din `RESURSE.md` e cel vechi (OS la 2 ore, Cyber-GPU la 3, fără Navigator, Examene, Suita → OS, Echipa 25); două „excepții” de noapte au expirat pe 13 și 14 dec. `PROIECTE.md` r. 3 trimite pentru orar tot la `RESURSE.md`, iar r. 13 și 18 au ore vechi. `COADA-UNELTE.md` r. 45: laboratorul „pornește doar după” `REPORNIT`.
- **Nou:** exact ce scrie la 1.1 și 1.5 (rândurile mutate în `arhiva/2026-12-23/RESURSE.md`, cu trimitere); în plus r. 49–51 mutate și ele; `PROIECTE.md` r. 3: „…Mașinile și placa: `RESURSE.md`. Orarul: `DECIZII.md` principiul 21.”
- **Motiv:** după `REGULI.md` §2, la două texte care se bat sesiunea aplică varianta mai strictă — adică pe cea veche.

### 3.4 · `PLAN-OS.md` neatins din 17 dec: nicio stare de pas, decizii date trecute ca „acum” — sigur
- **Unde:** `PLAN-OS.md` r. 4 (centrul scrie starea pasului după dovadă); tabelele etapelor (coloanele „Nr. · Cine · Pasul · Depinde de · Gata când”, fără coloană de stare); „Decizii care îl așteaptă pe Adrian”, rândurile D0, DK, D2.
- **Vechi:** singurul pas marcat e 2.1 („✓ ales”). Nu sunt trecute, deși au dovadă în hub: **1.9** (trece întreg, `placa/COADA.md` jurnal 22 dec 03:05) și **3.0** puntea (C-202 închisă, 22 dec 12:06). D0 și DK au „acum”, dar „da”-urile sunt din 13 dec 08:15 (commit-ul centrului cu acest titlu); D2 are „până la N3b”, dar lista de site-uri a venit pe 15 dec 18:30 (nota la C-199, azi în arhivă).
- **Nou:** o coloană „Stare” sau, mai scurt, un paragraf sub țintele lui Adrian: „**Pași trecuți (cu dovada):** 1.9 (22 dec 03:05, jurnalul plăcii) · 2.1 (13 dec) · 3.0 (22 dec 12:06, C-202) · <ceilalți, după dovezile pe care le vede centrul>.” În tabelul deciziilor: D0 și DK → `✓ 13 dec 08:15 (DECIZII)`; D2 → `✓ 15 dec 18:30 (nota la C-199, în arhivă)`.
- **Motiv:** C-198 cere fiecărei sesiuni să-și ia pașii de aici, în ordine; fără stări, o sesiune nouă nu știe de unde începe (eu n-am verificat ceilalți pași: dovada o vede centrul).

### 3.5 · Semnele `in-lucru`: unul nu e semn, unul trece de 3 ore — sigur (textul), probabil (urmarea)
- **Unde:** `in-lucru/laborator-tuf.md` (rândul întreg, și versiunea de dinainte, 17:53); `in-lucru/examene.md`; `in-lucru/README.md` r. 3–8; `REGULI.md` §4 pasul 2.
- **Vechi:** (a) Laboratorul scrie acolo ce face („L3 navigatorul …; PASUL-1b …”), fără `ocupat` / `liber` — în ambele versiuni pe care le-am citit. (b) Examene: `ocupat · început 19:25 … estimat gata: 23:00`, adică 3 h 35 min; după 22:25 semnul „se consideră părăsit” (README r. 8) și sesiunea de la ora următoare îl poate lua → două sesiuni deodată.
- **Nou (`in-lucru/README.md`, după r. 8):** „Primul cuvânt e mereu `ocupat` sau `liber`; orice altceva se citește `liber`. Un lucru mai lung de 2 ore își rescrie rândul `ocupat` cu ora de acum cel puțin o dată pe oră (rămâne «început» cel vechi: `ocupat · început … · reînnoit HH:MM · …`), iar cei 3 ore se numără de la «reînnoit». Ora se ia din `TZ=Europe/Bucharest date` în clipa scrierii, nu se estimează.” Același rând scurt în `REGULI.md` §4 pasul 2.
- **Motiv:** semnul e singura pază împotriva a două sesiuni deodată; azi un semn nu se poate citi, iar altul expiră cât lucrul încă merge. (Ora estimată: `in-lucru/cyber-gpu.md` spune „terminat 19:46” într-un commit de la 19:22 — probabil o oră scrisă dinainte.)

### 3.6 · Jurnale ale lunilor încheiate, nemutate în arhivă — sigur
- **Unde:** `REGULI.md` §5 pasul 2 („Jurnalul unei luni încheiate se mută în `arhiva/jurnal/`”); `jurnal/kronos.md` (391 de rânduri, 101 KB; ~66 de rânduri din octombrie și ~161 din noiembrie); `jurnal/suita-office.md` (517 rânduri, 114 KB; doar octombrie și noiembrie). În `arhiva/jurnal/` sunt doar cyber-gpu și cyber-universe.
- **Nou:** Kronos (stăpânul) copiază octombrie și noiembrie întregi în `arhiva/jurnal/kronos-2026-10.md` și `kronos-2026-11.md`, verificate la octeți, apoi lasă în `jurnal/kronos.md` doar decembrie, cu primul rând „Istoria: `arhiva/jurnal/kronos-2026-1*.md`”. Pentru `suita-office` (în afara hub-ului, fără sesiune care să scrie aici): centrul face același lucru sau scrie la `PROIECTE.md` r. 32 că jurnalul ei rămâne întreg până se întoarce în hub.
- **Motiv:** regula e scrisă, dar două jurnale mari (215 KB împreună) rămân în locul citit; cine le deschide la pornire pierde timp.

### 3.7 · Limitele în rânduri nu mai țin mărimea: C-210 are 15 rânduri și 17 KB — sigur (cifrele), probabil (pragul propus)
- **Unde:** `REGULI.md` §3 r. 43 („15 rânduri pe comandă”) și r. 44 („COADA 80 de rânduri”); `COMENZI.md` C-210 r. 65–79; `placa/COADA.md`.
- **Vechi:** C-210 are exact 15 rânduri (la limită), dar 17.349 de caractere; rândul 79 singur are 4.230. Alte comenzi mari: C-205 (10 rânduri, 8.723 car.), C-206 (6.409), C-209 (5.393). `COMENZI.md` întreg: 185 de rânduri, 72 KB. `placa/COADA.md`: 52 de rânduri din 80, dar 20,6 KB. Următoarea notă a centrului la C-210 o trece peste limită.
- **Nou (`REGULI.md` §3, la `COMENZI.md`):** „15 rânduri și cel mult 6.000 de caractere pe comandă; ce trece se mută întreg în `comenzi/C-<n>.md` (al centrului), iar la comandă rămâne un rând «amănuntele: …».” La fel, „COADA 80 de rânduri sau 25 KB”. Pragurile sunt doar propunerea mea; centrul le alege.
- **Motiv:** limitele au fost puse ca pornirea să citească puțin; un rând de 4.000 de caractere le ocolește fără să le încalce.

### 3.8 · Fișierele mari și dosarul `rezultate/os-automat/` — sigur (cifrele)
- **Unde:** `REGULI.md` §3 (rândul `rezultate/os-automat/` are limita „—”; „fișier ≤ 1 MB” e scris doar pentru `examene/`, `suita-os/` și Echipa 25); `rezultate/os-automat/`.
- **Vechi:** 87 de fișiere din hub au peste 1 MB (cele mai multe poze din `rezultate/` din oct–nov). `rezultate/os-automat/` are 1.891 de fișiere și 421 MB nearhivați; numai ziua de 5 dec a adus 792 de fișiere (165 MB); cinci rapoarte din 17–19 dec au peste 1,2 MB fiecare. Depozitul întreg are 251 MB, pe care îi descarcă fiecare sesiune din cloud la pornire. Cel mai mare fișier: `integrare/cyber-universe/stick/stick-cyber-universe-os-1003.zip` (7 MB, din 29 oct; vezi capitolul 4).
- **Nou (`REGULI.md` §3, rândul `rezultate/os-automat/`):** limita „un raport ≤ 1 MB (dacă iese mai mare, în hub merg doar rezumatul și ultimele rânduri; restul rămâne pe disc, cu suma SHA-256 în rezumat)”. Nimic vechi nu se șterge. Dacă depozitul trece de un prag ales de centru, o întrebare către Adrian (un depozit separat pentru rapoartele brute, de acum înainte).
- **Motiv:** fiecare pornire din cloud clonează tot; mărimea crește singură, fără stăpân care s-o vadă.

### 3.9 · Căi pomenite care nu există — sigur (verificat cu lista fișierelor din hub)
Am luat toate căile scrise între ghilimele de cod din 30 de fișiere citite la pornire (`REGULI`, `DECIZII`, `RESURSE`, `ACUM`, `PLAN-OS`, `COMENZI`, `PROIECTE`, cozile și `CLAUDE.md`-urile agenților, `posta/`, `stare/`, regulile Echipei 25). 37 nu există în hub; cele mai multe sunt în alte depozite (Kronos, Cyber-GPU) sau sunt ieșiri viitoare scrise în cozi (`examene/r4/`, `suita-os/functii/` …) — acestea sunt în regulă. Rămân trei capcane:
| Unde | Calea | Ce e greșit | Propun |
|---|---|---|---|
| `COMENZI.md` C-208 r. 95 (`- stare:`, partea kronos) | `posta/kronos.md` | supraveghetorul Kronos spune că citește această cutie; ea nu există, cutia Kronos e `posta/kronos-exec.md` (a executantului) | centrul alege: creează `posta/kronos.md` (doar antetul) pentru supraveghetor, sau scrie la C-208 că supraveghetorul citește `posta/kronos-exec.md` |
| `COMENZI.md` C-208 r. 98 | `laborator-tuf/dispecer/masuratori.md` | lipsește (vezi 2.2) | cum e la 2.2 |
| `suita-os/COADA.md` r. 8 (pasul 6) | `laborator-tuf/aplicatii/` | dosarul nu există (o spune și `stare/suita-os.md` r. 21) | centrul scrie calea adevărată a aplicațiilor din OS (probabil în depozitul OS) sau „pasul 6 după ce laboratorul creează dosarul” |

### 3.10 · Mărunțișuri — sigur
- `stare/suita-office.md`: neatinsă din 6 nov (47 de zile); e voit (`PROIECTE.md` r. 32, „adormită în hub”). Nimic de schimbat aici; vezi capitolul 5 pentru conținut.
- Stările Echipei 25 au antetul în patru feluri („Actualizat: …”, „starea (2026-12-23 19:28, Europe/Bucharest)”, „starea (23 dec 2026, 19:08, …)”); `echipa-25/REGULI.md` §5 cere doar „data și ora”. Propun acolo: „al doilea rând: `**Actualizat:** AAAA-LL-ZZ HH:MM`”, ca orice unealtă de numărat să citească la fel toate stările.
- Nicio stare peste limită (40 de rânduri; Echipa 25: 30). La limită: `cyber-gpu`, `cyber-universe`, `examene` (40), `e25-note`, `e25-revizie-motor` (30). „În vigoare acum” din `DECIZII.md`: 43 de rânduri din 45.
- Semne `ocupat` părăsite: niciunul. Examene a revenit la 19:24, după golul 13:00–19:24 de la 2.8.

## Capitolele 4–5
Urmează (dubluri / arhivă, apoi igiena).
