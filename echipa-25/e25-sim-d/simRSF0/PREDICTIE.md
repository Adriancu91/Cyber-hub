# SIM-RSF-0 — „Rădăcina și forma”, Pasul 0 (doar numărat) · PREDICȚIA, scrisă înaintea oricărei cifre

Scrisă: 2026-12-25 13:55 (ora României), de e25-sim-d. Nicio numărătoare nu rulase când am scris-o (am descărcat doar fișierele
și am citit capetele lor ca să văd formatul și licența). Totul e numărat pe procesor; fără antrenare, fără model.

## Pragurile, copiate neschimbat din fișă (`idei/2026-12-25-adrian-tokenizare-cuantizare-fuziune.md` §4, Pasul 0)
- P0-a: BPE-ul lui Kronos dă ≥ 1,3 simboluri pe cuvânt românesc. Sub 1,3, câștigul de viteză cade (rămâne doar cel de date).
  → **Nu o număr eu** (nota centrului 09:55: o numără Kronos; tokenizerul lui nu e public). Dau doar, separat și cu alt nume,
  cifra BPE-ului nostru de pe mașina comună (16.384, făcut din Wikipedia ro) — **nu e P0-a**.
- P0-b: ≥ 90 % din cuvintele Wikipediei ro au analiză în dicționar, iar media e ≤ 1,15 poziții pe cuvânt cu tot cu rezervă.
- P0-c: aceleași două cifre pe felia de conversație, raportate separat (fără prag, dar sub 75 % e semn rău).
- P0-d: textul refăcut literă cu literă, 100 %. Altfel ideea e respinsă.

## Dicționarele (licența citită ÎNAINTE de folosire)
- **D1 — dicționarul ortografic ro_RO al rospell, versiunea listei 3.3.10** (fișierele `ro_RO.dic` + `ro_RO.aff` din depozitul
  public de dicționare LibreOffice). Licența, citită în capul lui `ro_RO.aff`: „GPL 2.0/LGPL 2.1/MPL 1.1 tri-license”. Îl folosim
  sub LGPL 2.1 / MPL 1.1 (permise). Formele le desfac cu un program scris de noi (regulile SFX / PFX din `.aff`).
  Aici „rădăcina” = intrarea din dicționar, „forma” = regula care o schimbă. Nu are etichete gramaticale.
- **D2 — UniMorph ron** (`unimorph/ron`): leme + forme + trăsături, din Wiktionary; licența din README: CC BY-SA 3.0.
- **D3 — lexiconul din UD_Romanian-RRT, doar partea de antrenare** (formă, lemă, UPOS + trăsături), CC BY-SA 4.0.
- **Nefolosit: RoLEX** (`adrianastan/rolex`): README-ul și depozitul nu scriu nicio licență → nu-l folosesc (fără licență nu am
  voie). **Nefolosit: dexonline**: pagina de descărcare nu se poate deschide din nor (403).
- **Verdictul P0-b / P0-c se dă pe unirea D1 ∪ D2 ∪ D3** (hotărât acum, înaintea cifrelor). Fiecare dicționar singur: doar informativ.

## Textele
- **Wikipedia ro** (CC BY-SA 4.0), același fișier public ca la SIM-A (`20231101.ro/train/0000.parquet`, SHA-256 `3caae45c…ce653a`),
  același amestec (`random.Random(25)`, articole ≥ 400 octeți). **Felia de probă: primele ~5 MB de articole din amestec**;
  BPE-ul de rezervă se face din **următorii ~6 MB** (alte articole).
- **Conversația — nu există o felie de conversație românească scrisă de oameni și cu licență** în ce pot citi (cercetașul a
  găsit 0 rânduri românești în Aya / oasst1 / oasst2; setul Bluesky găsit azi n-are licență). Folosesc două **înlocuiri**,
  raportate separat, și spun limpede că nu sunt conversație adevărată:
  - **C1 — Tatoeba, toate propozițiile `ron`** (CC BY 2.0 FR, prin oglinda publică `loretoparisi/tatoeba-sentences`): propoziții
    scurte de zi cu zi, multe replici de dialog, îngrijite.
  - **C2 — Reddit în română** (`roship-profiling/reddit_authorship_profiling_romanian`, licența din fișă: CC BY-NC 4.0; doar
    numărat, nimic redistribuit): scris informal, des fără diacritice, cu greșeli și engleză. E cel mai aproape de „chat”.

## Cum număr (hotărât înaintea cifrelor)
- **Cuvânt** = un șir de litere (Unicode), cu cratimă sau apostrof doar între litere („într-o”, „ADN-ul” = un cuvânt). Cifrele,
  semnele și spațiile nu sunt cuvinte; le scriu ca „alte segmente” și le număr separat.
- **Are analiză** dacă: (1) forma exactă e în dicționar; sau (2) forma cu litera mică (semnul „Mare la început” sau „TOT MARE”)
  e acolo și semnul reface exact cuvântul; sau (3) cu ş/ţ cu sedilă trecute în ș/ț (semn); sau (4) fără diacritice: forma fără
  diacritice se potrivește cu o formă din dicționar (semnul „fără diacritice”); sau (5) un cuvânt cu cratimă la care toate
  bucățile au analiză (atunci costă câte o poziție pe bucată). Altfel: **rezervă BPE**.
- **Poziții pe cuvânt:** 1 pentru un cuvânt cu analiză (rădăcina + forma + varianta + semnele mici = o poziție, ca în §4),
  numărul de bucăți BPE pentru rezervă. Spațiul simplu dinaintea unui cuvânt e un semn (0 poziții în plus); celelalte segmente
  (cifre, semne, rânduri noi) se scriu pe BPE și le dau separat, plus totalul „poziții pe octet” față de BPE-ul nostru singur.
- **Rezerva BPE:** `cod/bpe.py` de pe mașina comună (neschimbat), vocabular 16.384, făcut doar din cei ~6 MB de antrenare.
- **P0-d:** codez și decodez **tot** textul fiecărei felii (cu spații, semne, rânduri noi) și compar octet cu octet.
- **Refacerea §2 pe UD** (aceleași fișiere, SHA-256 verificate: train `15c7a90a…4ea19`, test `32a2f7b9…801989`): codul studiului
  nu e în hub, deci definițiile sunt ale mele; dau cifrele cu două citiri (forma ca în text / cu literă mică) și spun unde ies
  altfel decât în studiu.

## Ce cred că iese (înaintea cifrelor)
- **P0-b, acoperirea pe Wikipedia:** ~89 % (între 85 și 93). Wikipedia are multe nume proprii, cuvinte străine, sigle.
  Șansa să treacă ≥ 90 %: **45 %**.
- **P0-b, media pozițiilor:** ~1,20 (rezerva ~11 % din cuvinte × ~2,5 bucăți). Șansa ≤ 1,15: **30 %**. Deci **P0-b întreg
  trece: ~25 %** (studiul dădea 60 %).
- **P0-c:** Tatoeba ~96 % acoperire, ~1,06 poziții; Reddit ~82 % (fără diacritice ajută semnul, dar greșelile și engleza cad
  pe rezervă), ~1,35 poziții. Reddit sub 75 %: 25 % șanse.
- **P0-d:** 100 % pe toate feliile (din construcție: semnele se dau doar dacă refac exact). Șansa să iasă altceva: 5 %
  (normalizarea Unicode, litere cu mare/mic neobișnuit).
- **BPE-ul nostru 16.384 (nu P0-a):** ~1,45 simboluri pe cuvânt pe Wikipedia, ~1,6 pe Reddit.
- **Refacerea §2:** cifrele ies în ±2 puncte de ale studiului dacă definițiile sunt aceleași; altfel le explic.
