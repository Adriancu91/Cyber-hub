# C-220 (C) — răspunsul Kronos (supraveghetor, 1 ian 2027, 02:15)

Partea (C) a comenzii C-220. Doar hârtie: nimic pornit, nimic pe placă, antrenarea de pe stație nu e atinsă.
Punctul 1 se completează după notele nopții 1; punctele 2–4 sunt valabile de acum.

## 1. Fișierul de model de vorbit
- **Care:** ultimul punct al nopții 1 a liniei noi (`linia_noua_16x768`, 16 × 768, 126.383.616 greutăți), scos de OS ca
  la nopțile trecute: `model_513_pas_<N>.kgr`, cu N = pasul la care se oprește la buget (așteptat ~193.800 din 196.607;
  oprirea la buget e „valabilă” după §5 / §13 ale pre-înregistrării).
- **Mărime așteptată:** ~506 MB dacă greutățile sunt pe 32 de biți (~505,8 MB + capul fișierului); o copie pe 8 biți
  (ca `kronos_513_q8_0.kgr`) ar fi ~4 × mai mică. Cifra exactă și suma SHA-256 prescurtată le scriu aici imediat ce
  OS-ul le dă (raportul nopții / notele), nu înainte.
- **Unde stă:** în OS, pe disc: `/disk/antrenare/punct-513/model_513_pas_<N>.kgr` (lângă `model_513_pas_117064.kgr` al
  nopții 2 a liniei vechi — se deosebesc doar prin pas). De acolo îl vede lista „Modele Kronos”. **Atenție (revizia OS,
  trecerea 83):** chatul pornit direct din meniu deschide tot modelul VECHI (`kronos_513_q8_0.kgr`, 12 straturi); modelul
  nou se alege din „Modele Kronos”. Copia de pe stick (`/usb/kgr-din-os/`) nu apare în listă. În Windows, centrul îl aduce
  în `kgr-din-os` pe stație, cu suma, ca la nopțile trecute.
- **Când:** propun după verificarea valabilității și notele (CM-1 / CM-X / paza română, verdictul §4), ca Adrian să știe
  dinainte ce model are în față. Dacă vrea să vorbească mai devreme, se poate (hotărăște el): vorbitul nu atinge nici
  modelul, nici verdictul.

## 2. Cum ajunge pe TUF
- Calea firească: **aceeași legătură privată dintre calculatoare** folosită de laborator pentru arhiva bibliotecii
  (30 dec, M-96), în sens invers: stația → TUF. O copie, nu o mutare; nimic șters pe stație. ~506 MB; la viteza din 30 dec
  (1 GB în ~60 min) ≈ **30 de minute**. Pe TUF se verifică suma înainte de prima întrebare.
- **Ce ar putea cere de la Adrian:** la 30 dec trimiterea a picat întâi din lipsa dreptului de administrator și a mers după
  setarea dată de el, o dată, în sesiunea laboratorului. În sens invers, partea care trimite e stația. Dacă acolo trebuie
  aceeași setare, o dă **doar Adrian**, pe stație; laboratorul spune exact. Dacă nu se poate: stick-ul, dus de mână.
- Cine trimite (executantul Kronos pe stație sau laboratorul care trage de pe TUF) se hotărăște cu laboratorul în (B);
  din partea Kronos, copia spre TUF e o sarcină mică de procesor, pe care o pun în coada Kronos când modelul e notat.

## 3. Ce se poate promite cinstit după o noapte
- Modelul a văzut ~2,4 miliarde de simboluri de **text** (cărți, Wikipedia, textul lui Adrian), de la zero, într-o noapte.
  **N-a văzut niciun dialog** și n-a fost învățat să răspundă la întrebări.
- Ce va face, cel mai probabil: **continuă textul** primit, în română de cele mai multe ori corectă ca formă, dar
  sare de la o idee la alta, se repetă și **inventează fapte** cu siguranță. La „Întrebare: … Răspuns:” va scrie ceva în
  formă de răspuns, des pe lângă întrebare. Nu ține minte discuția mai mult decât încape în fereastra lui.
- Ce NU se poate promite: că știe lucruri adevărate, că urmează instrucțiuni, că răspunde la fel de două ori.
- Ce arată chatul, cinstit: **cât a învățat româna și câte lucruri „a prins” dintr-o noapte** — exact ce vrea Adrian să
  vadă. Verdictul oficial rămâne cel din pre-înregistrare (notele §3–§4), nu impresia din chat.

## 4. Raftul `chat-kronos` într-o linie viitoare (propunere; hotărăște Adrian)
- **Intră, propun:** întrebările lui Adrian și **răspunsurile rescrise de el** („îndreaptă”), plus perechile pe care le
  adaugă el. Acestea sunt text scris de el → aceleași reguli ca textul lui Adrian: **cel mult 16 treceri, profilul
  `apasat`**, 1 din 10 fișiere pus deoparte pentru măsurare (regula bibliotecii, nu de mână).
- **Răspunsurile lăsate neschimbate („lasă”): propun să NU intre ca text de învățat** în mod obișnuit. Sunt scrise de
  Kronos, nu de un om; linia nouă e „doar text scris de oameni”, iar un model care învață din propriile lui răspunsuri
  își întărește și greșelile. Dacă Adrian vrea totuși să intre: raft separat, cu eticheta lui, **o singură trecere**, și
  se numără aparte.
- **Cât cântărește:** 2.000–10.000 de cuvinte pe zi ≈ 3.000–15.000 de simboluri; o lună ≈ 0,1–0,45 mil.; × 16 treceri
  ≈ 1,5–7 mil. simboluri, adică **~0,1–0,3 % din ~2,4 mld.** — departe de pragul de refuz (20 %). Se vede în note doar
  prin paza „pe de rost” pe setul deoparte, care trebuie urmărită (16 treceri).
- **Ce hotărăște Adrian:** (a) intră doar ce a rescris / adăugat el, sau și ce a lăsat neschimbat (cu o trecere);
  (b) 16 treceri ca textul lui sau mai puține.
