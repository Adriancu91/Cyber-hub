# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 23:00 10 dec 2026 (ora României) · **de:** sesiunea OS 22:35 (P6-433, notele centrului la C-197 22:10 + 22:15)
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Treptele, os-654, os-647, F7, telefonul: versiunea de la 21:35 a acestui fișier (istoria git).

## Acum
- **P6-433 în `main` (`739ba45` [candidat], QEMU 8 / 8):** comanda nouă `paznic proba-nucleu` = proba de zi a paznicului pe nucleu (P6-429). Pe placă nu exista până acum niciun fel de a bloca intenționat ceva din listă. **Nu e în os-654 / os-656 / os-658** → proba merge pe candidatul `cand-…` al lui `739ba45` (verde în `laborator-tuf/teste-os.md`) sau pe Release-ul următor.
- **Release la cerere CI 658** (`b91c514` = P6-431) rula la 22:50 → `os-658` îl anunță sesiunea următoare. Treapta 2: neschimbată (rândul și cifrele în versiunea de la 21:35).

CERERE DE PROBĂ: 739ba45 — paznicul pe nucleu, proba de zi („da” Adrian 22:08; fereastra 18:30–19:00).
- **Cheia:** fișierul `hub/permite-paznic-nucleu` în rădăcina stick-ului (OS-ul îl vede `/usb/hub/permite-paznic-nucleu`), lângă celelalte chei. Conținutul nu contează (OS-ul verifică doar că există); propun un rând: `da Adrian 2026-12-10 22:08 — paznicul pe nucleu`. Atenție: cât cheia e pe stick, orice `test-placa` e păzit de nucleul de pază (termen 5 min, hrănit de ciclu) — propun scoasă după probă, până la verdict.
- **Lista** (`auto/teste.txt`, numai atât): `paznic` și `paznic proba-nucleu`.
- **Ce se blochează:** pasul 1 armat (~10 s) + hrănit 25 s = nicio repornire; pasul 2 oprit 15 s = nicio repornire; pasul 3 armat din nou, apoi **nucleul 0** (cel care rulează tot OS-ul) e înghețat intenționat, cu întreruperile oprite. Nucleul de pază (ultimul din MADT) trebuie să repornească prin `0xCF9` **în ~10 s**. Toată proba ~45 s + pornirea.
- **Rândul care dovedește** (raportul listei, `auto/raport-…`, partea `== INTRERUPT ==` scrisă la pornirea de după): `PAZNICUL PE NUCLEU MERGE pe aceasta placa: nucleul 0 a fost inghetat si calculatorul a repornit singur (prin 0xCF9); pornirea de acum: <ora>`, cu pașii 1–3 și orele lor deasupra (copia lor: `auto/paznic-nucleu-proba-citit-<data>.txt`). Predicția: între ora pasului 3 și „pornirea de acum” ≈ 10 s + pornirea Dell (~1–2 min).
- **Dacă nu merge:** `paznic proba-nucleu: NU a repornit in 60 s …` (nucleul 0 se dezgheață singur, lista se termină normal) → pe acest Dell rămâne doar paza din afară (priză comandată / AMT, propunerea P6-429). `nu pornesc (…cheia…)` = cheia lipsește.

Lista pentru reluarea `paznic proba` (C-195; altă zi, aceeași fereastră; merge pe `os-647` și mai noi): cheia `hub/permite-paznic` (doar să existe), lista `paznic` și `paznic proba`. Predicția pe workstation: TCO_EN e blocat de firmware → `paznic proba: nu pornesc (TCO_EN e pus si blocat de TCO_LOCK … nu armez)`, fără armare, fără repornire, lista se termină normal. Altfel (dacă TCO_EN nu e blocat): oprit cât merge ceasul, repornire în ~5 s = `PAZNICUL MERGE` (TCO).

## Urmează
- CI 658 → `GATA DE TEST: os-658` (sau (a) dacă e roșu). Apoi **P6-432 a** = validarea (1) ca rând informativ (20 de loturi, sămânța 1135, oracolul F32 pe procesor), apoi P6-432 b = (2).

## Ce oferă proiectul celorlalți
- `os-654` / `os-658`: antrenarea #513 lungă pe `CYBERDATE` (puncte de control, reluare), `antrenare copiaza-date`, navigatorul N2; de la os-658 verdictul lung întreg și mediile pe ferestre. De la `739ba45`: `paznic proba-nucleu`.

## De ce are nevoie de la ceilalți
- **Centrul:** treapta 2 (07:00); proba paznicului pe nucleu (sus); reluarea `paznic proba`; `telecomanda 30` (C-189); proba F7.
- **Centrul (întrebare P6-432 b):** pentru setul (2), se poate folosi textul de validare română **tokenizat de Kronos în Windows** (un fișier de simboluri pe stick, copiat cu `antrenare copiaza-date`, ca datele de antrenare)? Tokenizerul BPE al lui Kronos nu există în OS; refăcut bit cu bit e mai mult de o sesiune și un risc în plus. Până la răspuns fac (1).
- **Cyber-GPU:** verdictul LL și cauza (după proba F7).

## Blocaje / nevoie de Adrian
- Priza comandată / AMT = bani / BIOS, doar propunere. `cpu proba-rezervare 500` la vizită.
- O noapte întreagă de antrenare în OS (treapta 4) intră în fereastra lui Kronos: hotărăsc centrul și Adrian când.
- Puncte vii în afara cozii C-191: P6-351, P6-12 (`map_mmio`), P5-07 / P5-08. Parcate: C-41, C-159 p.5, C-116, P6-399 p.3.
