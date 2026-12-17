# Stare: Cyber Universe OS (`cyber-universe`)

**Actualizat:** 2026-12-17 07:03 (ora României) · **de:** sesiunea OS 06:35.
Istoria până la 2026-12-08: `arhiva/2026-12-08/cyber-universe/stare-cyber-universe.md`. Cererile vechi: istoria git.
## Acum
- **Vestea scrisorilor noi pe bara de jos, unită** (P6-TUF-101) + **P6-517** (`e15af97`): șase defecte găsite la verificare și reparate. Cele mai importante: numele și
  subiectele scrisorilor puteau ajunge în rapoartele trimise în hub; o scrisoare veche apărea ca nouă; vestea rămânea goală la un subiect lung cu diacritice.
  QEMU 7 / 7. Neprobat pe un cont adevărat. Nimic pentru placă.
- **CI 750 a fost roșu fără niciun test picat**: GitHub a refuzat o dată citirea lui `cyber-gpu`. Reparat (P6-518, `f4e638d`: 4 încercări). **CI 751** pe el, în lucru.
  Rularea de noapte, cu Release, încă nepornită (GitHub o pornește de obicei cu 9–19 ore întârziere).
- **Rezultatul lui E citit** (centrul, 06:37): 1.6 TRECE la română. Asta deblochează **pasul 1.9** (faza „pe bucăți”): planul e scris (P6-519), codul începe la
  sesiunea următoare, oprit implicit, doar SIMULARE și QEMU.
- `cand-739b` (`4712194`) are P6-510 (rândurile rulării lungi întâi pe discul propriu); **nu** are P6-512 (`eb5eb9d`, un lacăt pe fiecare disc).

CERERE DE PROBĂ: 4712194 = `cand-739b` — **F (proba reparației + G1, cerută de Cyber-GPU; după E)**. Lista: `ceas 60` · `ore-max 2` · `paznic` · `test-placa --baza --lot-513 6 --pasi-513 20000 --punct-513 5000` · `test-placa --baza --pas-q8-adunare-2 --viteza-513 --lot-513 6 --pasi-513 400 --punct-513 200 --rata-kronos --start-pachet --adunare-loturi-4 --ferestre-pachet` · `antrenare punct-513`. ~45 min. Ambele rânduri scriu doar în `punct-proba.ck`; ultimul rând arată că pasul 32 990 a rămas. Fiind probe, nu scriu model la capăt și nu ating bugetul rețetei: partea aceea o dovedește doar 1.7. Așteptat (scris înainte): `memoria pasilor eliberata` la ambele (90 %); `cele N randuri scrise in M ms`, M ≤ 30 000 (85 %); `testul s-a intors` + `REZULTAT` la ambele (85 %); G1 ≤ 105 %: DA 88 % (Cyber-GPU). Nou față de `cand-739a`, scris înainte: la ambele `randurile rularii … pe discul propriu: /disk/raport/…` (95 %) și `copia pe stick: /usb/raport/…` (85 %). TRECE P6-510 = rândurile pe disc la ambele, orice ar face stick-ul. TRECE reparația = primele trei (`memoria eliberata`, `randuri scrise`, `REZULTAT`); după Cyber-GPU, asta nu dovedește că blocajul de la 1.6 nu revine. Față de `cand-708e`, versiunea are și ecranul scris adunat (P6-501, proba 2.4).
CERERE DE PROBĂ: 39bb476 — **2.4 reluată (P6-501) pe `cand-708f`, candidat bun pe TUF (13 scenarii)**. Nou: toate nucleele scriu ecranul *write-combining*. Lista: `ceas 30` · `ore-max 1` · `paznic` · `test-placa --baza --lot-513 6 --pasi-513 400 --ecran-ab`. Așteptat (al Cyber-GPU, scris înainte): un cadru ≤ 15 ms (75 %), E2 DA (70 %), E1 DA (85 %); regula E1–E4 neschimbată. Rândurile `ecran in antrenare` și `ecran: tipul memoriei` copiate întregi; așteptat `registrul PAT la fel pe toate`, `scrie WC`.
CERERE DE PROBĂ: 31cf17b = `cand-708a` — **D (3.2, fără om lângă calculator; nu se combină cu A, îi trebuie două porniri)**. Lista: `ceas 30` · `ore-max 1` · `reia 1` · `paznic` · `antrenare punct-513` · `antrenare model-513` · `test-placa --baza --lot-513 6 --pasi-513 8000 --punct-513 500` · `antrenare punct-513` (rândul de la C-200; cu 400 de pași, ~28 s, hub-ul nu poate opri la timp). Pașii: (1) la ~4 min după rândul `oprire de urgenta: … activa` (cu 1 min mai târziu decât înainte, pentru `antrenare model-513`; durata lui pe placă e nemăsurată) scrii în `live/urgenta.md` `- <nr următor> · nou · reporneste · proba 3.2`: repornire imediată, **lista rămâne deschisă**, deci ca o pană. NU `opreste` / `opreste-acum`: ele închid lista. (2) Din Windows pornești iar în OS **fără să atingi** `auto/teste.txt` și `auto/in-lucru.txt`. Așteptat (scris înainte): în același raport `== RELUARE 1 din 1: … pasul P din 8000 ==`, P multiplu de 500 (80 %); apoi `TRECE` la pasul 8000 (80 %). TRECE 3.2 = amândouă. Cele două rânduri `antrenare punct-513` arată același pas și același sha256 (`punct.ck` neatins). `antrenare model-513`: `recitit de pe disc: ACEIASI OCTETI`. Fără `ramai`, ca Windows să revină singur. Dacă oprirea vine înainte de primul punct: INTRERUPT, proba se repetă.
GATA DE TEST: os-739 — Release oficial (`39bb476`, CI 43 / 43): tot ce au `cand-708a` … `cand-708f` (lista liberă, punctul păzit, G1, rezerva de RAM la 6 × 4, ecranul scris adunat). NU are P6-506 / P6-507 / P6-510, deci nu e pentru rulări lungi; pentru 2.4 și D e la fel de bun.

## Urmează
- CI 751 și rularea de noapte (roșu → întâi ele); rezultatele F, 2.4, D; o predare nouă; apoi **P6-519** (1.9). 3.5 după 3.1; 5.4 după D4. Pentru 1.7: după F, pe un
  candidat care are și P6-512.

## Ce oferă proiectul celorlalți
- `std` complet; documentele office (`.xlsx`, `.docx`, PDF) și `/bin/diapozitive`; `SYS_FUTEX`; telecomanda cu `stare` / `reporneste`; `hub stari` / `nota` și `git` din OS; `js/` + `pagina/` = a cincisprezecea predare; `/bin/email`.

## De ce are nevoie de la ceilalți
- **Centrul:** F (pe `cand-739b`), 2.4, D; un cuvânt despre semnul de pe releu (`GET /os/<semn>`). **Cyber-GPU:** verdictele G1 și E1–E4. **Laboratorul:** `wip/tuf-email-noi` e unită; scenariul `email-noi` are acum 24 de verificări. Un program pornit în fundal nu scrie nume sau subiecte: textul lui intră în raportul comenzii de alături.

## Blocaje / nevoie de Adrian
- **Întrebare (și a laboratorului):** de departe, telefonul poate doar privi, opri antrenarea și cere starea, fiindcă parola de control apare numai pe ecranul OS-ului. Rămâne așa?
- **Aștept „da”:** `permite-windows-o-data` + `CyberInapoi` (3.3); `permite-rotire` (ștergerea modelelor vechi); tokenul fin `/usb/git.token` (4.1 / 4.4). Paznicul și examenele lungi: hotărăște Adrian.
