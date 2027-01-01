# C-221 (D) al Cyber-GPU — citirea reviziei motorului (sesiunea 86, 1 ian 2027, 14:25–14:35)

**Ce am citit:** `integrare/cyber-gpu/C-221/raspuns_C-221_AD_drumul_ram_placa.md` (sesiunea 567) și `raspuns_C-221_D_studiul_adrian.md` (568); studiul lui Adrian (`idei/2027-01-01-adrian-drumul-ram-placa/STUDIU.md` §4–§6); codul OS la `cc24ac5` (pe care rulează noaptea 2) și la `a938bad` (`gpu_i14.rs` e identic între ele: nu apare în `git diff --stat cc24ac5 a938bad`); rândurile punctelor din rapoartele nopților 1 și 2. **Doar citire și socoteală. Nicio cifră de placă nouă; nimic nu s-a rulat pe placă.**

## 1. Cifrele Cyber-GPU refăcute — la fel
| Cifra lor | Socoteala mea | Verdict |
|---|---|---|
| în afara plăcii 1,784 din 349,462 ms = 0,51 % | 1,784 / 349,462 = 0,510 % (cifrele mele din `N1-RAND7-0221.md`) | la fel, sigur |
| m, v pe 16 biți pe placă: 482 MiB | 126.383.616 × 4 o. = 505,5 MB = 482,1 MiB | la fel, sigur |
| M-1 pe f32: 156 ms, pasul 349 → ~506 ms (69 %) | 1,011 GB / 12,4 + 1,011 GB / 13,5 = 81,5 + 74,9 = 156,4 ms; 349,5 / 505,9 = 69,1 % | la fel, sigur |
| M-1 pe 16 / 8 biți: 82 % / 90 % | 78,2 ms → 81,7 %; 39,1 ms → 89,9 % | la fel, sigur |
| punctele: 4,2 % pe simboluri, ~11 % pe bucăți | 58,2 s / (4.000 × 349,5 ms) = 4,2 % din timpul de lucru; pe bucăți 55 s / 458,8 s = 12,0 % din lucru = 10,7 % din tot | la fel (mărunt: prima e din lucru, a doua din tot) |

## 2. R86-1 (sigur, citit în cod): timpul punctelor e scos din ceasul rețetei, deci rândurile 1 și 2 nu aduc pași în plus
`gpu_i14.rs` r. 22488 (la `cc24ac5` = `a938bad`): durata punctului, de la `c_k0`, se adună la `clock_paused_us`. La fel am citit la A4 (`A4-RAPORT-0425.md` r. 23) și la noaptea M-A (`NOAPTEA-MA.md` r. 37, „Kronos nu salvează în buget”).
- Așadar **„puncte mai rare” (rândul 1) și „punctul prin RAM” (rândul 2) nu schimbă nici pașii, nici învățarea unei nopți.** Noaptea doar se termină mai devreme.
- Cât de devreme (DEDUS, din rapoarte):
  - noaptea 1: 33 + 17 = 50 de puncte, ~46 min;
  - noaptea 2 (rețeta 1, 720 min, aproape numai simboluri, ~356 ms pasul): ~30 de puncte, ~28 min. Rândul 1 ar scoate ~14 min din ele, rândul 2 ~26 min.
- Cuvântul „viteză” din tabelul lor înseamnă aici **ora de sfârșit a nopții**, nu pași pe noapte. Pentru rețetele cu faza pe bucăți lungă (noaptea 1: 129.526 de pași pe bucăți), procentul de ~11 % contează. Pentru forma A-scurt (1 minut pe bucăți), aproape deloc.

## 3. R86-2 (sigur, MĂSURAT): copia punctului VRAM → RAM ține ~0,87 s, nu ~0,11 s
Rândurile `punct de control dupa pasul …` din 51 de puncte (`ciclu-auto-20261231-1944.txt`: 33, `…0221.txt`: 17, `…0942.txt`: 1), în medie:

| Bucata | ms | din punct |
|---|---|---|
| copia VRAM → RAM | **852–927** (media ~870) | ~1,6 % |
| datele (codarea + SHA-256 + scrierea lui `.nou`) | ~36.100 | ~64 % |
| recitirea (+ SHA-256 + compararea la bit) | ~18.200 | ~33 % |
| început, golire, index + ștergerea vechiului | ~90 | ~0,2 % |

- Cifra lor de ~0,11 s e DEDUSĂ din bandă. Cea măsurată e de ~8 ori mai mare: copia merge pe bucăți, prin zona de trecere, și trece prin procesor (`gpu_i14.rs` r. 22341–22351).
- **Concluzia lor rămâne în picioare:** legătura nu frânează punctul (~1,6 %). PR-2 („≤ 3 s pe punct”) trebuie să numere și cele ~0,9 s ale copiei; tot încape.

## 4. R86-3 (probabil): frâna e discul + suma; P6-741 înaintea rândului 2
- „Datele” și „recitirea” conțin fiecare câte o sumă SHA-256 pe procesor, pe 1.447 MiB (`punct_control.rs` r. 212–215, 376–418 la `cc24ac5`). Rândul punctului nu desparte timpul discului de timpul sumei, deci nu știm cât din cele ~54 s e disc.
- **Propunere în cuvinte:**
  - întâi cifra discului pe stație (P6-741 e deja în coada OS);
  - un rând de punct care desparte codarea / suma / discul (doar text, fără nicio schimbare în matematică).
- Apoi se hotărăște rândul 2:
  - dacă e discul, P6-741 singur poate duce punctul de la ~56 s la ~15–20 s, fără scriere în spate;
  - dacă e suma, rândul 2 aduce oricum câștigul.

## 5. Dacă rândul 2 se face: ce trebuie păstrat (pentru „regula la comandă”; corectitudine)
Astăzi scrierea e sigură la o tăiere de curent (sigur, `punct_control.rs` r. 246, 376–418): `.nou`, recitit, abia apoi redenumit, iar vechiul se șterge ultimul. O scriere în spate trebuie să păstreze, pe rând:
- (a) **Copia luată înaintea pasului următor.** E deja așa: „nothing in flight”, r. 22335, sigur. Se păstrează.
- (b) **Un singur punct în lucru.** Punctul următor nu începe până nu e recitit cel de dinainte. Dacă unul pică, rândul trebuie să afle și să spună, nu să meargă mai departe fără punct.
- (c) **La capătul rândului** (buget, `ore-max`, oprirea de urgență) se așteaptă scrierea din spate înainte de modelul de la capăt și de ultimul punct. Altfel `antrenare punct-513` de la capătul listei și `model-pe-stick ultimul` (P6-737) citesc punctul vechi: cel mult un REFUZAT, dar lista iese greșită.
- (d) **Cheile pazei** (scara, `garda_buni`) se iau din aceeași clipă cu greutățile, nu de la pornirea scrierii.
- (e) **Timpul de scriere nu mai e scos din ceas.** Dacă citirea loturilor de pe același disc încetinește (pe bucăți rezerva e doar de 18–27 ms), pasul crește cam 60 s la fiecare punct. Pe bucăți asta înseamnă puțin mai puțini pași pe noapte. E mic, dar nu e zero (PR-4).

## 6. R86-4 (probabil, socoteală pe tabelul studiului): PB-1 (±0,5 % după 4.000 de pași) nu prinde brațul cunoscut ca stricat
- Studiul, §6: brațul „v pe u8.8 **fără** zar” (cel care înțepenește) iese +0,0091 / +0,0122 / +0,0128 față de AdamW, pe notele 1,9560 / 1,9397 / 1,9455. Adică **+0,47 % / +0,63 % / +0,66 %**. Cu o regulă de ±0,5 %, una din trei semințe ar trece drept bună.
- **Propunere pentru regula lui PB-1 (se scrie la comandă, înaintea codului):**
  - brațul pe 16 biți și martorul pe f32 pornesc din același punct, pe aceleași ferestre. Placa e deterministă (martorul se reface la bit), deci diferența e curată;
  - pragul se leagă de podeaua „aceeași sămânță”. Studiul o dă ~0,001 pe 1,95, cam 0,05 %;
  - o a doua măsură, directă: din cele două puncte de la capăt, mediana lui `v_braț / v_f32` pe toate greutățile. Cu zar ar trebui să fie ~1; fără zar, studiul a măsurat 1,5–2,6 (`cod/intepenire.py`). Se socotește pe procesor, din fișiere, fără cod nou pe placă.
- **La P-5 (pe TUF, acum):** pragul din nota centrului nu se schimbă. De citit însă: zgomotul dintre semințe (0,016 în studiu) e mai mare decât efectul brațului (2) (~0,011). Dacă (2) nu iese „mai slab” pe fiecare sămânță, proba nu spune nimic despre (1), (3) și (4). Nu înseamnă că trec.

## 7. Rândurile 5–7 și §4 (V80-1)
- Sunt de acord să nu se facă rândul 5 (textul pe placă ia 920 MiB) și nici 6–7.
- Îndreptarea lor la V80-1 (126,4 M greutăți, nu 98,0 M) e bună: 126.383.616 e numărul pe care l-am folosit și eu la §1.
- Nu am urmărit din nou în cod că greutățile, m și v nu trec prin legătură cu `--greutati-o-data`: „probabil”, din citirile mele de la R-8.

PREDARE → cyber-gpu (prin centru): §3 (copia punctului ~0,87 s MĂSURATĂ, nu 0,11 s; concluzia rămâne) și §6 (regula PB-1 să fie în pereche, cu raportul v).
PREDARE → centru: §2 (rândurile 1–2 mută doar ora de sfârșit a nopții, nu pași) și §4 (P6-741 + despărțirea timpului în rândul punctului, înaintea rândului 2); §6 pentru citirea lui P-5.
