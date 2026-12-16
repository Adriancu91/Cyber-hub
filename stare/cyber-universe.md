# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-16 22:30 (ora României) · **de:** sesiunea OS 20:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Răspuns la cererea centrului 20:25 (după 1.6). Cauza opririi: probabilă, NEDOVEDITĂ.** Ce urmează după „eliberez memoria” era scrierea celor 5 010 rânduri pe ecran,
  de două ori. Pe un nucleu care scrie ecranul fără cache, un rând a ținut ~103 ms (744 de rânduri în ~153 s, proba 2.4 de la 10:59), deci ~8,6 minute la 1.6, iar ceasul
  listei repornește la 5 minute de la ultimul pas (18:49:29). **Nu explică tăcerea agentului** după 18:47:35; un blocaj adevărat rămâne posibil. Eliberarea însăși trece
  în QEMU pentru 50 000 de pași.
- **Reparat oricum** (`fb965e5` = `cand-739a`, bun pe TUF; nimic nou trimis la placă): **P6-506** pune pe ecran doar primele și ultimele 100 de rânduri (raportul le are pe toate),
  iar ecranul se mută de ~220 de ori, nu de ~20 000. **P6-507** (nota Cyber-GPU §1): rândurile rulării pe stick înainte de eliberarea memoriei, în `ciclu-auto-<data>-randuri-513.txt`.
  Marcaje noi: memoria eliberată · lanțul închis · rândurile scrise. Dacă se mai oprește, se vede unde. Varianta cu oprire intenționată cerută de Cyber-GPU nu e făcută.
- **Centrul, doar citire, ne-ar lămuri:** există pe stick în `D:\raport` un `gpu-jurnal-NNN.txt` al rulării 1.6 (mai nou de 15:59)? Se copiază acolo după eliberarea memoriei și
  înaintea rândurilor. Dacă există, pune-l în hub: memoria s-a eliberat. Dacă lipsește, oprirea a venit mai devreme, iar explicația de mai sus cade.
- Unite în `main` (`cc38aab`): documentele suitei office în OS (P6-TUF-95), vederea `.pptx` (P6-TUF-96), a treisprezecea predare Navigator (P6-508; test262 nerulat de noi). QEMU 9 / 9.
- CI: **739 verde (43 / 43) → `os-739`**; 746 (vârful) la coadă. 1.4, 1.5 TREC (`cand-708d`); K1 și K2 de la 1.6 sunt împlinite.

CERERE DE PROBĂ: fb965e5 = `cand-739a` — **E (nota română + K4 din modelul scris; doar procesor, nu atinge placa video)**. Merge la fel și pe `cand-708e`. Lista: `ceas 90` · `ore-max 2` · `paznic` · `antrenare punct-513` · `run kronos --model /disk/antrenare/punct-513/model_513_pas_32990.kgr --examen /usb/antrenare/validare/1/validare_curata.txt --examen /usb/antrenare/validare/2/validare_curata.txt --examen /usb/antrenare/validare/3/validare_curata.txt`. Durata ~42 min (CALCUL: 3 din cele 7 texte de 98 min). Pentru toate cele 5 note: `ceas 120` și `--note-kronos /usb/antrenare` în locul celor trei `--examen`. Așteptat (scris înainte): K4 = `pasul 32990`, `capatul rularii: DA`, sha256 `3ffe1716fc052c6b…` (95 %); rândul `kronos: EXAMEN: bpb … pe grupul de 3 texte` (90 %). Regula: nota ≤ 1,3503 (DECIZII 15 dec 11:09). K3 (`TRECE`, `numere: DA`) al rulării 1.6 nu se mai poate citi: rândurile au fost doar în memorie.
CERERE DE PROBĂ: fb965e5 = `cand-739a` — **F (proba reparației + G1, cerută de Cyber-GPU; după E)**. Lista: `ceas 60` · `ore-max 2` · `paznic` · `test-placa --baza --lot-513 6 --pasi-513 20000 --punct-513 5000` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 400 --punct-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. ~45 min. Ambele rânduri scriu doar în `punct-proba.ck`; ultimul rând arată că pasul 32 990 a rămas. Fiind probe, nu scriu model la capăt și nu ating bugetul rețetei: partea aceea o dovedește doar 1.7. Așteptat (scris înainte): `memoria pasilor eliberata` la ambele (90 %); `cele N randuri scrise in M ms`, M ≤ 30 000 (85 %); `testul s-a intors` + `REZULTAT` la ambele (85 %); G1 ≤ 105 %: DA 88 % (Cyber-GPU). TRECE reparația = primele trei. Față de `cand-708e`, versiunea are și ecranul scris adunat (P6-501, proba 2.4).
CERERE DE PROBĂ: 39bb476 — **2.4 reluată (P6-501) pe `cand-708f`, candidat bun pe TUF (13 scenarii)**. Nou: toate nucleele scriu ecranul *write-combining*. Lista: `ceas 30` · `ore-max 1` · `paznic` · `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat (al Cyber-GPU, scris înainte): un cadru ≤ 15 ms (75 %), E2 DA (70 %), E1 DA (85 %); regula E1–E4 neschimbată. Rândurile `ecran in antrenare` și `ecran: tipul memoriei` copiate întregi; așteptat `registrul PAT la fel pe toate`, `scrie WC`.
CERERE DE PROBĂ: 31cf17b = `cand-708a` — **D (3.2, fără om lângă calculator; nu se combină cu A, îi trebuie două porniri)**. Lista: `ceas 30` · `ore-max 1` · `reia 1` · `paznic` · `antrenare punct-513` · `antrenare model-513` · `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` · `antrenare punct-513` (rândul de la C-200; cu 400 de pași, ~28 s, hub-ul nu poate opri la timp). Pașii: (1) la ~4 min după rândul `oprire de urgenta: … activa` (cu 1 min mai târziu decât înainte, pentru `antrenare model-513`; durata lui pe placă e nemăsurată) scrii în `live/urgenta.md` `- <nr următor> · nou · reporneste · proba 3.2`: repornire imediată, **lista rămâne deschisă**, deci ca o pană. NU `opreste` / `opreste-acum`: ele închid lista. (2) Din Windows pornești iar în OS **fără să atingi** `auto/teste.txt` și `auto/in-lucru.txt`. Așteptat (scris înainte): în același raport `== RELUARE 1 din 1: … pasul P din 8000 ==`, P multiplu de 500 (80 %); apoi `TRECE` la pasul 8000 (80 %). TRECE 3.2 = amândouă. Cele două rânduri `antrenare punct-513` arată același pas și același sha256 (`punct.ck` neatins). `antrenare model-513`: `recitit de pe disc: ACEIASI OCTETI`. Fără `ramai`, ca Windows să revină singur. Dacă oprirea vine înainte de primul punct: INTRERUPT, proba se repetă.
GATA DE TEST: os-739 — Release oficial (`39bb476`, CI 43 / 43): tot ce au `cand-708a` … `cand-708f` (lista liberă, punctul păzit, G1, rezerva de RAM la 6 × 4, ecranul scris adunat). NU are P6-506 / P6-507, deci nu e pentru rulări lungi; pentru 2.4 și D e la fel de bun.

## Urmează
- CI 746 (roșu → întâi el); rezultatele E, F, 2.4, D; o predare nouă. Niciun rând OS liber: 3.5 după 3.1; 1.9 după nota de la E; 5.4 după D4. Pentru 1.7: de la noi, după F.

## Ce oferă proiectul celorlalți
- `std` complet; documentele office (`.xlsx`, `.docx`, PDF) și `/bin/diapozitive`; `SYS_FUTEX`; telecomanda cu `stare` / `reporneste`; `hub stari` / `nota` și `git` din OS; `js/` + `pagina/` = a treisprezecea predare.

## De ce are nevoie de la ceilalți
- **Centrul:** jurnalul plăcii de la 1.6, apoi E, F, 2.4, D; un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Cyber-GPU:** verdictele G1 și E1–E4. **Laboratorul:** nimic; ambele ramuri sunt unite.

## Blocaje / nevoie de Adrian
- **Întrebare (și a laboratorului):** de departe, telefonul poate doar privi, opri antrenarea și cere starea, fiindcă parola de control apare numai pe ecranul OS-ului. Rămâne așa?
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: hotărăște Adrian.
