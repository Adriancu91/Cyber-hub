# Pentru Adrian, pe ~3 ianuarie — înainte de prima noapte adevărată (ciornă a centrului, 28 dec 15:58)

**Ciornă. Nimic de aici nu e hotărât; se completează până pe 3 ianuarie. Pornirea cere „da”-ul lui Adrian.**

## 1. Cele patru alegeri (recomandările sunt ale lui Kronos, §10 din ciorna lui)
1. **Felul în care Kronos taie textul în bucăți** — îl păstrăm pe cel de azi. *Recomandat: da.* Unul nou cere încă o săptămână și o probă.
2. **Mărimea: 16 straturi din prima noapte** (~126 de milioane de greutăți). *Recomandat: da.* Placa a trecut toate cele patru probe la mărimea asta.
3. **Economiile și paza de la primul pas** (pornirea rapidă, lucrul pe bucăți, paza care oprește căderile). *Recomandat: da.*
4. **Exercițiile de socotit făcute de programul nostru** intră în învățare? *Recomandat: nu la prima linie*, ca orice creștere să vină sigur din text scris de oameni.

## 2. Un acord care nu se poate da înapoi
Ca să pornim de la zero pe locul de lucru de pe disc, se scrie peste „punctul” nopții 2 (pasul 117.064).
- **Ce se pierde:** doar „elanul” antrenării vechi (starea din care ar fi putut continua noaptea 2). Nu mai continuăm noaptea 2 oricum.
- **Ce rămâne:** modelul nopții 2 întreg, pe stick, și copia de la pasul 88.000 pe disc.
- **Varianta mai prudentă:** întâi punem și punctul 117.064 deoparte (o copie), apoi scriem. Costă ~1,4 GB pe disc și un pas în plus.
- **Întrebarea pentru Adrian:** scriem direct, sau întâi copia deoparte?

## 3. Gata / nu e gata (se completează pe 3 ianuarie)
| Lucrul | Starea la 28 dec |
|---|---|
| Paza care urcă singură după o cădere | gata, probat pe placă |
| Pornirea rapidă (46 ms în loc de 66 s) | gata, probat pe placă |
| Modelul de 16 straturi încape și învață | gata, probat pe placă (26.000 de pași, cu reluare după tăiere) |
| Trecerea de la faza rapidă la faza fină, la 16 straturi | **nu încă pe placă** — proba e cerută |
| Programul cu toate reparațiile, pe stick | de pus înainte de prima noapte |
| Pachetul de text al lui Kronos pentru linia nouă | **în lucru** (Kronos) |
| Examenele potrivite cu textul | **în lucru** (examene) |
| Lista nopții, repetată în simulare | **în lucru** (OS) |

## 4. Textul
- În bibliotecă, „gata”: ~132 de milioane de cuvinte, din care ~38 de milioane în română (cifrele de la 28 dec; se reiau pe 3 ian).
- Textul lui Adrian: **niciun fișier primit încă**; primirea e pregătită pe TUF. Sub ~200 de pagini nu se simte în caracterul lui Kronos.

## 5. După prima noapte
Măsurătoarea față de un model românesc public de aceeași mărime (doar măsurat, regula e scrisă de Kronos înaintea oricărei cifre). Modelul ales trebuie să aibă licență scrisă; RoGPT2-base nu are una pe fișa lui — biblioteca verifică.

## 6. Adăugat 28 dec 17:11
- **Dezbaterile Parlamentului European în română (2007–2011, ~9,6 milioane de cuvinte):** cea mai mare sursă românească nouă găsită. E text politic (partide, alegeri, Rusia, migrație), tradus oficial de oameni. Stă pe un raft separat. **Întrebarea pentru Adrian: intră în învățarea lui Kronos sau rămâne deoparte?**
- **Modelul românesc de comparație:** RoGPT2-base nu are licență scrisă; propus în loc GPT-Neo Romanian 125M (licență MIT).
- **Studiul „mai mare”:** `studiu/2026-12-28_mai-mare/REZUMAT.md` — loc pe placă este până la 24 de straturi, text nu.

## 7. Adaos din 29 decembrie (de pus în pagină pe 3 ian)
- **Alegere nouă — economia „fără acc” în antrenarea de noapte: da / nu.** Măsurat pe placă pe 29 dec: cu ea și fără ea rularea iese identică la bit (200 de pași), iar pe placă rămân cu 434 MiB mai mult liber (`rezultate/2026-12-29-workstation-fara-acc/REZULTAT-reluare.md`; verdictul Cyber-GPU 547: TRECE la 16 × 768). Lucrează doar în faza „pe simboluri”. Recomandarea centrului: **da, din prima noapte** — nu schimbă niciun număr al învățării; rezerva în plus e plasă de siguranță. Fără ea nu se pierde nimic din ce avem azi.
- **24 de straturi (C-216): în lucru, nu intră în alegerile din 5 ianuarie.** Forma încape pe placă și a făcut primii 10 pași (~237 ms pasul pe bucăți); la pasul 11 placa atinge o adresă nemapată și canalul se resetează (Cyber-GPU 547) — o greșeală de program de găsit, nu un defect al plăcii.
- **Textul (Adrian 29 dec 13:20–13:27):** biblioteca se face din text gata scris, curățat; raftul „scris de Adrian” doar cu vorbele lui din conversații; raftul `prieteni` din WhatsApp, cu acord, curățat de centru (C-218). Româna: 47,63 mil. de cuvinte gata + 16,31 mil. la semnat.
- **„Plin sau flămând” (C-217 A):** NECLAR și cu 10 perechi (media 2,88 %, mediana 5,06 %) — proba nu poate despărți „mai mult text” de „mai multe straturi”; sigur e doar că modelul nu ține minte textul pe de rost.
- **R-4, a doua economie de memorie (29 dec 17:46):** identică la bit, +557 și +270 MiB liberi la 16 straturi, dar cu 3–4 % mai lentă. Nu se propune pentru noaptea de 16 straturi (care încape deja); se păstrează pentru 20 de straturi, împreună cu „fără acc”.
- **R-4 împreună (29 dec 21:55):** cele două economii la un loc dau +827 MiB liberi, identic la bit, cu pasul cu 6,4 % mai lent. Rămâne pentru 20 de straturi, nu pentru noaptea de 16.
- **24 de straturi merg pe placă (30 dec 01:35):** 183 de milioane de greutăți, 4.000 de pași la rând pe ambele faze, fără oprire; 237,7 ms pe pas în prima fază, 566,9 ms în a doua; rezervă de memorie 1.079 MiB. A fost o probă de încăpere și de mers, nu de învățare. Antrenarea adevărată la 24 de straturi cere „da”-ul tău și text mai mult.
