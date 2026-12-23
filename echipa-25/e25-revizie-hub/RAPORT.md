# e25-revizie-hub — RAPORT (schimbările propuse în hub)

**Scris de:** sesiunea `e25-revizie-hub`. **Nimic nu e aplicat:** propun, centrul hotărăște și scrie. Tot ce e aici e **citire de fișiere** din hub la commit-ul `31ec1e4a0` (23 dec 17:39).
**Cum se citește:** fiecare propunere are fișierul și rândul, textul vechi (un citat scurt, sub 15 cuvinte, cum cere `echipa-25/REGULI.md` §2; restul cu vorbele mele), textul nou și motivul într-un rând. „Sigur” = am urmărit locul de două ori; „probabil” = o dată.
**Starea capitolelor:** 1 ✓ (23 dec 17:45) · 2 — · 3 — · 4 — · 5 —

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

## Capitolele 2–5
Urmează în sesiunile următoare (câte un capitol pe sesiune, cum cere `SARCINA.md`).
