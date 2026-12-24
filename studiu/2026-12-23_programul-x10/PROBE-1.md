# Programul ×10 — primele trei probe (pre-înregistrare)

**Scris de centru la 2026-12-23 09:10, înaintea oricărui cod și a oricărei cifre.** Aprobat de Adrian: 23 dec 09:06 („Da”). Comanda: **C-210**. După ce o probă a început, pragurile ei nu se mai schimbă; la sfârșit se adaugă doar „Ce a ieșit” și „Verdictul”. Kronos își copiază pragurile neschimbate în pre-înregistrarea lui.
**Placa:** întâi antrenările de conversație (C-205). Probele intră **între ele**, când nu așteaptă nimic al lui Kronos. Nimic nu oprește o antrenare în mers.

## M-1 · Încape un Kronos de două ori mai mare în aceeași placă? (cyber-gpu + cyber-universe)
**Întrebarea:** dacă starea de antrenare (memoria optimizatorului) stă în RAM, nu pe placă, se antrenează pe cei 8 GB un model cu **cel puțin 196 de milioane de parametri** (de 2 ori cei 98 de azi)?
**Pașii:** (1) Cyber-GPU, în simulare, oprit implicit: varianta „starea în RAM” în `model_mare`; alege mecanismul și scrie de ce (de încercat, în ordinea asta: actualizare la fiecare N pași adunați, cu starea în RAM; starea pe 8 sau 16 biți pe placă; actualizare pe rând, pe straturi). (2) Sesiunea OS: proba scurtă în `test-placa`, candidat nou. (3) Centrul: rândul în coadă, **cel mult 30 de minute de placă**.
**Ce se măsoară, în aceeași probă:** la 12 × 768, cu starea pe placă (referința) și cu starea în RAM: simboluri pe secundă și pierderea după 200 de pași; apoi forma cea mai mare de ≥ 196 de milioane: memoria liberă pe placă, milisecunde pe pas, pierderea pe 200 de pași.
**Pragurile:**
- **M-1a (corect):** la 12 × 768, pierderea după 200 de pași cu starea în RAM diferă de referință cu cel mult 0,002. Dacă Cyber-GPU are o toleranță mai strictă a lui, o scrie înainte de probă și aceea e pragul.
- **M-1b (ieftin):** viteza cu starea în RAM ≥ 75 % din viteza de referință.
- **M-1c (încape):** forma de ≥ 196 de milioane face 200 de pași cu ≥ 300 MiB liberi pe placă și cu pierderea în scădere.
**Verdictul:** toate trei → „încape ×2”. M-1a pică → greșeală, se oprește. M-1c trece și M-1b pică → „încape, dar scump”: cifra în tabel, următorul mecanism.
**Ce NU spune proba:** că un Kronos mai mare învață mai bine. De aceea **nu schimbă K**. Antrenarea adevărată a unui model mai mare rămâne cum e în C-205 p.3: la propunerea lui Kronos, cu „da”-ul lui Adrian.
**Ce cred eu dinainte:** M-1a trece; M-1b trece doar cu actualizarea la N pași adunați (în jur de 85–90 %), cu mutare la fiecare pas ar pica (55–65 %); M-1c trece la 24 de straturi × 768.

## E-1 · Aceeași notă în mai puțin timp, dacă sărim peste textul deja învățat? (kronos; motorul rămâne neschimbat)
**Ideea** (fișa din 24 nov, `idei/2026-11-24-centru-idei-din-chatul-simulatorului.md`, rândul 1): o „hartă a greutății” spune cât de greu e fiecare bucată de text pentru modelul de azi; ferestrele de antrenare se aleg mai des din ce e greu și mai rar din ce e deja știut. Se schimbă doar alegerea ferestrelor din pachet (`ferestre.bin`), nu motorul și nu modelul.
**Reguli:** harta o face doar modelul Kronos (niciun alt AI); din textul „știut” rămâne cel puțin 20 %, ca să nu-l uite; **timpul hărții se numără** în timpul variantei B și nu trece de 10 % din el; notele se dau pe textul ținut deoparte, **nealese de hartă**.
**Proba:** două antrenări de **152 de minute**, de la același model de start, cu aceeași sămânță: A = rețeta de azi, B = cu harta. Dacă există deja o antrenare A făcută în exact aceleași condiții, se folosește aceea.
**Pragurile:**
- **E-1a:** româna la B ≤ româna la A − 0,010. Dacă Kronos are măsurat zgomotul dintre două antrenări la fel, pragul e de două ori zgomotul, scris de el înaintea probei.
- **E-1b (paza):** nicio notă din cele cinci 1.9 și nicio notă de conversație nu e mai slabă la B decât la A peste zgomot.
**Verdictul:** ambele → E trece; câștigul intră în tabelul K ca timp (la ce pas ajunge B la nota finală a lui A, împărțit la pașii lui A) și se confirmă o dată la 304 minute. Altfel: cifra rămâne în tabel ca „încercat”, fără câștig.
**Unde mă aștept să muște întâi:** la conversație. K-C1 trece de vreo 16 ori pe noapte prin aceleași ~33.000 de conversații; harta arată care sunt deja știute. Pe textul mare, modelul e încă departe de „știut”, deci câștigul poate ieși sub prag (cred 5–15 % din timp).
**Întrebare pentru sesiunea OS, fără grabă:** poate motorul să scrie pierderea pe fiecare fereastră în timpul antrenării? Atunci harta iese gratis din noaptea dinainte.

## A-1 · Același Kronos, cu lista scurtă din rezerva de date și fără ea (centrul dă materialul, kronos notează; **fără placă**, pe procesor)
**Regulile lui Adrian (23 dec 07:56):** rezerva e un ajutor, nu înlocuiește nimic; Kronos merge și fără ea; primește doar ce e mai relevant, cu contextul amestecat.
**Materialul:** `studiu/2026-12-23_data-pool/proba3/intrebari.jsonl` (247 de întrebări ținute deoparte; SHA-256 `a8fa3add…b915780`). Plafon: pasajul bun e în listă la 81,8 %, pe locul 1 la 66,4 %.
**Trei variante, pe aceleași întrebări:** (0) fără listă, exact întrebarea de azi; (1) lista în față (câte pasaje încap în fereastră, primul obligatoriu); (2) control: pasaje la întâmplare în față. Forma textului cu listă o alege Kronos și o scrie **înainte** să vadă vreo cifră.
**Modelele:** K-C1 (după notarea de azi) și modelul 1.9 de noapte.
**Ce se măsoară:** (a) cât de „așteptat” e răspunsul bun (bpb pe răspuns, ca la N1); (b) cheia în răspunsul scris de model (regula de la N2).
**Pragurile:**
- **A-1a („citește lista”):** bpb pe răspuns scade cu ≥ 10 % la varianta 1 față de varianta 0 **și** față de control.
- **A-1b („răspunde mai bine”):** cheia apare în răspuns la cu ≥ 10 puncte procentuale mai multe întrebări la varianta 1 decât la 0 **și** decât la control.
- **Paza:** varianta 0 nu se schimbă cu nimic (modelul e același).
**Verdictul:** A-1b → ajutorul e dovedit pe Kronos de azi; intră în tabelul K ca notă, nu ca timp. Doar A-1a → „Kronos vede lista, dar nu știe încă să răspundă din ea”. Niciuna → „nu știe încă să citească lista”; asta nu judecă ideea, ci arată că trebuie învățat s-o folosească.
**Pasul următor dacă nu trece A-1b (cere „da”-ul lui Adrian, fiindcă adaugă date):** exemple de conversație în care răspunsul se află într-un pasaj dat, din text public scris de oameni, în cel mult 10 % din ferestre, cu notele fără listă drept pază.
**Ce cred eu dinainte:** A-1a trece (scade 10–25 %; controlul se mișcă sub 3 %); A-1b nu trece încă (sub 10 puncte), pentru că modelul de azi mai mult repetă întrebarea.

## G-1 · Mărirea păstrează ce a învățat Kronos? (cyber-gpu + cyber-universe; nota o dă kronos) — adăugată 2026-12-23 09:13, înaintea oricărui cod
**Întrebarea:** dacă adăugăm straturi la modelul antrenat (12 → 16 × 768), fără niciun pas de antrenare, rămân notele la fel? (straturile noi pornesc „transparente”: nu schimbă nimic până nu învață)
**Pragul G-1a:** imediat după mărire, româna și N1 diferă de notele modelului nemărit cu cel mult 0,002, iar N2 și N4 sunt aceleași numere.
**Verdictul:** trece → Kronos se poate mări din mers, fără reluare de la zero. Nu trece → greșeală în mărire; nu se antrenează nimic mărit până nu trece.
**Ce NU spune:** că modelul mărit învață mai bine. Comparația aceea (mărit față de nemărit, același timp de placă) o pre-înregistrează Kronos când propune mărimea, cu „da”-ul lui Adrian (C-205 p.3).
**Ce cred eu dinainte:** trece la bit sau aproape (diferență sub 0,0005).

**Ordinea (Adrian, 23 dec 09:11):** E-1 se face după ce Kronos e mai mare și antrenat (`PROGRAM.md` §1b, pasul 6); pragurile ei rămân neschimbate. A-1 se face acum ca fotografie dinainte și se repetă, pe același fișier, la fiecare model nou.

## Ce a ieșit
(se completează după fiecare probă: data, cifrele din raport, dovada)

**M-1 — SIMULARE (Cyber-GPU, 23 dec, `integrare/cyber-gpu/C-210/`; nu e placă):** 26 × 768 (197 M) la 3 × 8 încape cu v în RAM (+523 MiB) și cu m, v în RAM (+1.226 MiB); starea în RAM = starea pe placă la bit; viteza DEDUSĂ ~82 % (v) / ~69 % (m, v).

**M-1 — PE PLACĂ, 23 dec 18:35 (`cand-801j`, `rezultate/os-automat/2026-12-23/ciclu-auto-20261223-1835.txt`): NU A RULAT — niciun prag notat.**
- Proba RAM ↔ VRAM (motorul de copiere): **TRECE** — sus 11.780 MB/s (prezis 11.000–13.000), jos 13.529 MB/s (prezis 11.000–13.500).
- Poarta, cu VRAM-ul liber adevărat (7.372 MiB; DEDUS): 12 × 768 la 6 × 4 încape în toate trei felurile (5.430 / 5.106 / 4.781 MiB pe placă); 26 × 768 la 3 × 8: cu v în RAM **la limită** (6.695 MiB pe placă, +421 MiB peste rezervă), cu m, v în RAM **încape** (5.992 MiB pe placă, 1.504 MiB în RAM, +1.124 MiB).
- **Piedica:** „nu am 752 MiB RAM **sub 4 GiB** pentru stare (bucăți de 16 MiB); nimic trimis”. Starea în RAM e cerută azi doar din memoria de sub 4 GiB și acolo nu e loc; nici modelul mic, nici 12 × 768 n-au mai rulat. M-1a / M-1b / M-1c: **nemăsurate**. Pragurile rămân neschimbate; proba se reia după reparație.
- Mărunt: forma 26 × 768 cu starea pe placă apare „REFUZATĂ (argument invalid: 1 … 24 de straturi)” în loc de „nu încape”.

**G-1 — SIMULARE (Cyber-GPU, 23 dec):** mărirea 12 → 16 × 768 („Spread”) dă aceleași ieșiri la bit. G-1 pe placă: încă nerulat.

**G-1a — Kronos, S221, pe procesor, 23 dec 20:30 (`docs/rapoarte/2026-12-23_2030_S221_G1a_marire.md` în depozitul Kronos): TRECE.** Modelul 1.9 de noapte mărit de la 12 la 16 × 768 („Spread”: straturi noi după 2, 5, 8, 11, copii cu ieșirile la zero; unealta scrisă de Kronos, nu copiată), fără niciun pas de antrenare: **română 1,2440858759 = vechi (Δ 0), N1 1,2057056 (Δ 0), N2 6 = 6, N4 7 = 7**; la fel `examen_bpb`, cod, fabule, europarl, numere, N3, N5; |Δ| maxim pe ieșiri 0,0 (prag 1e-5). Parametri 98.032.128 → 126.383.616. Pragul centrului (≤ 0,002 la română și N1, aceleași numere la N2 și N4): îndeplinit cu diferență zero. Notarea pe procesor a modelului mărit e cu ~30 % mai lentă.

**SIMULĂRI MICI ale Echipei 25 (23 dec, model 4 × 256, Wikipedia 8 MB, procesor; nu sunt probele de mai sus și nu le schimbă pragurile):**
- **Harta greutății (pârghia E), `echipa-25/e25-sim-a/sim1/REZULTAT.md`: nu trece** — pas cu pas e la egalitate cu rețeta simplă, dar pierde costul hărții (+0,0147 / +0,0085 față de bază la același buget). E-1 rămâne amânat după Kronos-ul mărit.
- **Mărit din mers, `sim2/REZULTAT.md`:** mărirea păstrează ieșirile (diferență 0), dar **la timp egal modelul mărit iese mai slab decât cel lăsat mic (0,035)** și mai bun decât unul mare pornit de la zero (0,043). Limită: modelul mic era departe de saturat. Urmează SIM-2b în regim saturat, la T și 2T, cu două feluri de pornire a optimizatorului.
- **Paritatea rețetei, `echipa-25/e25-revizie-motor/PARITATE.md`:** din 23 de parametri, singura diferență care contează între motorul din OS și rețeta lui Kronos e K1 (tăierea normei la 0,5 în loc de 1,0), în reparație.
- **Cititul unui pasaj dat (pârghia A), `echipa-25/e25-sim-b/sim3/` și `sim3b/`:** cu puține exemple modelul mic nu folosea pasajul (−0,7 %, sub zgomot); cu 30 % exemple cu pasaj și 3.000 de pași **îl folosește: −66 % biți față de fără pasaj**, și merge și fără el. Dar **un pasaj greșit strică mult** (2,52 față de 1,13 fără pasaj): copiază din orice i se dă. Pentru rezerva de date a lui Adrian: contează cât de bine e ales pasajul, nu doar că există.
- **Ieșirea ieftină (pârghia E), `sim4/`: nu trece** (+15,7 % mai slab cu 7,8 % din rânduri).
- **Felurile de mărire (SIM-5):** oprit la paza liniei de bază — 8 × 256 îl întrece pe 4 × 256 abia după ~3.000 de pași; se reia cu buget lung. De ținut minte la SIM-2: „mărit din mers mai bun decât mare de la zero” poate măsura doar pornirea lentă a modelului mare.
- **Mărit din mers în regim saturat (SIM-2b, `echipa-25/e25-sim-a/sim2b/REZULTAT.md`, 24 dec 00:04):** modelul mic aplatizat la 12.500 de pași; la 2T modelul mărit îl bate pe cel lăsat mic cu 0,010–0,011 — peste pragul de 0,01, dar sub 2 × zgomotul (0,0135) → **„mărirea ajută”: nedovedit**. Cele două porniri ale optimizatorului (contor păstrat / gol cu încălzire nouă) diferă cu 0,0010, fără salt → **nu contează**. În afara pragurilor: o încălzire nouă cu rată mică a coborât singură nota cu 0,048 în 50 de pași (palierul era mai ales zgomotul ratei constante). Așteptarea cinstită pentru brațul B (16 × 768): câștig mic sau deloc într-o singură noapte.
- **Vecinii din RAM la 4 × 256 (SIM-6, `echipa-25/e25-sim-b/sim6/REZULTAT.md`, 24 dec 00:45; verificat de centru cu `raport6.py`) — TRECE:** cu magazia A + B (B = text pe care modelul nu l-a învățat) nota scade cu **14,2 %** (2,0305 → 1,7421 biți pe octet; zgomot 0,22 %; fără magazie = identic la bit); doar A: −7,8 %. Pe contextele **nevăzute** la antrenare (95 % din poziții): −12,6 %; pe cele văzute (5 %): −55…−62 %. Cu grijă: modelul e mic și puțin antrenat (2,03 biți pe octet; Kronos ~1,24), parametrii au ieșit la marginea grilei, căutarea exactă costă ~54 ms pe poziție, magazia are 5,4 GB. Urmează SIM-6b: rămâne câștigul la un model de 4 ori mai antrenat?
- **„Memoria numărată”, pasul 1 (proiectul de studii al lui Adrian; `idei/2026-12-23-adrian-memoria-numarata/RAPORT-PASUL-1.md`, 24 dec 02:30):** tabelul de numărări dat modelului ca intrare: −14,4 % la 6 × 384 (−11,9 % pe text nevăzut) — dar fără tabel modelul e cu +12,5 % mai slab decât unul antrenat simplu (+5,6 % cu tabelul scos la 50 %) → **în forma aceasta se oprește** („ajutor, nu înlocuitor”). Împreună cu SIM-6 (aceeași mărime de câștig cu memoria la ieșire, unde „fără” = identic): **pârghia A se leagă la ieșire, nu la intrare.** Pasul 2: `PASUL-2.md`.
- **Vecinii din RAM pe un model de 4 ori mai antrenat (SIM-6b, `echipa-25/e25-sim-b/sim6b/REZULTAT.md`, 24 dec ~04:30; verificat de centru cu `raport6b.py`) — RĂMÂNE:** modelul 4 × 256 la 12.000 de pași (1,8489 biți pe octet, față de 2,0305 la 3.000): cu magazia A + B **−14,69 %** (1,5773; zgomot 0,66 %; fără magazie identic), doar A −6,8 %. Pe contextele nevăzute la antrenare −13,7 %; pe pozițiile nevăzute nici în A, nici în B (91,7 %): −11,9 %. Câștigul **nu s-a micșorat** când modelul s-a îmbunătățit cu 9 % (−14,2 % → −14,7 %). Costul neschimbat: 5,4 GB, 43–60 ms pe poziție (căutare exactă, k = 256 — iar la marginea grilei). Urmează SIM-6c (costul căutării).
- **Cât costă textul repetat (SIM-R, `echipa-25/e25-sim-a/simR/REZULTAT.md`, 24 dec ~05:00; verificat de centru cu `analizaR.py`):** model 4 × 256, 3.800 de pași în toate brațele; nota pe probă: o trecere (text proaspăt) 1,8812; **2 treceri +0,007** (cât 2 × zgomotul); **4 treceri +0,038**; 8 treceri +0,159; **16 treceri +0,817** (pe textul propriu coboară la 0,73 — îl știe pe de rost). Formula simplă propusă dinainte nu s-a potrivit. Pentru Kronos (de citit cu grijă, model mic): româna adevărată trece azi de ~2,8 ori pe noapte — cost mic; felia de conversație trece de ~16 ori — acolo e pericolul. Text nou > nopți în plus pe același text. Urmează SIM-R2 (felia de 10 % repetată, restul proaspăt).
- **BRAȚUL A pe datele V1, pe placă (M-A, Q-20 / Q-21, 24 dec 05:13):** română din OS **1,144051** față de 1,239636 la K-C1 (−7,7 %), după scoaterea textelor scrise de alte modele și cu K1 reparat; cod 0,884885; numere 0,482244; fabule 0,844168 și examen_bpb 1,509128 urcă (texte scoase din învățare). EC-1 urmează la Kronos (S228).
- **Același fapt în mai multe formulări (proba D, `echipa-25/e25-cercetas/proba-d/REZULTAT.md`, 24 dec 05:50; verificat de centru cu `analiza.py`) — NU TRECE la pragul scris, „nedovedit”:** lume inventată (2.000 de oameni × 6 atribute), model 4 × 256; întrebări despre oameni nevăzuți la întrebări: o formulare **8,5 %** (10,4 / 6,7), cinci formulări + ordine amestecată **46,7 %** (32,2 / 61,2) — de 5,5 ori, dar zgomotul dintre cele două semințe e 29 de puncte, deci pragul „peste 3 × zgomotul” nu e atins. La runda scurtă (2.400 de pași) nicio diferență (4,3 % / 4,1 %). Se repetă cu 4 semințe noi pe braț (proba D2, prag scris dinainte de centru).

