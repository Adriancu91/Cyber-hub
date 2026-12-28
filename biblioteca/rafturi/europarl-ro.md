# Fișa „dezbateri UE (traducere oficială)” — Europarl v7, partea română — sesiunea `biblioteca`, 28 dec 2026

**Starea: GATA (28 dec 2026, tura a patruzecea, §8): sumele Laboratorului = rețeta, la octet.** Î68 închisă (a, a, a) — nota
centrului 28 dec 17:11; Adrian 28 dec 17:45: „Adu dezbaterile din parlament” (C-216). Rețeta: `retete/europarl-ro/RETETA.md` v1. Niciun text din sursă în hub.
De ce acum: nota centrului din 28 dec 14:58 cere text **în română** scris de oameni, cu licență curată. Europarl e cea
mai mare sursă românească nouă găsită azi care se poate aduce sub 1 GB: **~9,57 mil. de cuvinte** (MĂSURAT: 9.569.243), adică
+~25 % față de cele ~38,15 mil. de cuvinte românești „gata”.

## 1. Ce e
Dezbaterile din plenul Parlamentului European, ianuarie 2007 – noiembrie 2011, în română, aliniate pe propoziții cu
engleza (Philipp Koehn, „Europarl: A Parallel Corpus for Statistical Machine Translation”, MT Summit 2005). Textul
românesc e **traducerea oficială** a Parlamentului (făcută de traducătorii lui, oameni) pentru discursurile ținute în alte
limbi, plus discursurile ținute în română. În 2007–2011 Parlamentul nu folosea traducere automată pentru dezbateri; în
proba mea nu e nicio urmă de traducere automată (§4). E același fișier din care Kronos are deja „Europarl” în W2
(`CE-AVEM.md` §1), dar Kronos-ul nou pornește de la zero, iar pe niciun raft nu stă încă.

## 2. Licența și regulile site-urilor (citite azi, 28 dec)
- **Pagina corpusului** `https://www.statmt.org/europarl/` (citită 16:40): la „Terms of Use” scrie doar „We are not aware
  of any copyright restrictions of the material” și roagă să fie citată lucrarea. **Nu e o licență**, e o părere a celui
  care a adunat textul. `robots.txt` al site-ului: **404** (nu există; RFC 9309: se poate aduna).
- **Parlamentul European, avizul juridic**: pagina de azi (`europarl.europa.eu/legal-notice/en/`, `/ro/`) răspunde **403**
  (și unealta mea de citire, și terminalul) → **necitibilă azi**. Pagina veche a Parlamentului
  `https://www.europarl.europa.eu/guide/disclaimer/default_en.htm` (din 2005, copie din 23 oct 2026, citită de unealta
  de citire): „Reproduction is authorised, provided the source is acknowledged, save where otherwise stated.” — fără
  „necomercial”, fără nimic despre extragere sau antrenare. E pagina din anii în care s-au publicat dezbaterile.
- **Dar:** pentru alt corpus al Parlamentului, DCEP (pagina JRC, citită azi), Parlamentul cedează drepturile „for research
  purposes” — doar pentru cercetare. Asta arată că Parlamentul poate pune condiții mai strânse decât avizul general.
- **`robots.txt` al Parlamentului** (citit azi): oprește `/debats/`, `/searchdeb/`, `/pv1/`, `/pv2/` pentru toți roboții —
  adică paginile dezbaterilor nu se adună de pe site. Noi **nu** am lua nimic de pe site: doar arhiva gata făcută de pe
  `statmt.org`.
- **Legea română** (art. 9 lit. b, Legea 8/1996, citit 24 dec în `rafturi/legi.md` §1): „textele oficiale de natură
  politică … şi traducerile oficiale ale acestora” nu sunt ocrotite. Dezbaterile din plen și traducerea lor oficială par să
  intre aici, dar e citirea mea (nu sunt avocat) și e legea română, nu a Parlamentului European.
- **Ce s-ar scrie lângă date și în atribuiri:** „Europarl v7 (statmt.org/europarl), după dezbaterile Parlamentului European
  2007–2011, © Uniunea Europeană; sursa: Parlamentul European” + citarea lucrării lui Koehn (2005).
→ Licență **neclară** (punctul 1): **Î68 (1)**.

## 3. Ce am adus și ce am măsurat (proba în afara hub-ului, ștearsă la sfârșit)
| fișier | octeți | SHA-256 | cum |
|---|---|---|---|
| `ro-en.tgz` (`https://www.statmt.org/europarl/v7/ro-en.tgz`, din 16 mai 2012) | 38.180.223 | `c7006977734fd6411ddc9275941eab38faa35d62657ad05448334cb5ddaace5f` | MĂSURAT |
| înăuntru: `europarl-v7.ro-en.ro` | 66.351.705 | `a1e93417cfa092b185ae6637f9c7cfe3d96248b1a4f16fc7c813d7fc5a11850d` | MĂSURAT |
| înăuntru: `europarl-v7.ro-en.en` (nu se folosește) | 58.685.385 | — | MĂSURAT |

- 399.375 de rânduri (= SCRIS DE SURSĂ), **9.628.010 cuvinte** după `wc` (= SCRIS DE SURSĂ: 9.628.010), 78 de rânduri goale,
  niciun rest XML (MĂSURAT).
- **Diacriticele sunt amestecate:** 709.637 de litere cu sedilă (ş ţ, mai ales 2007–2010) lângă 440.346 cu virgulă (MĂSURAT).
- **Resturi de marcaj:** sursa a scos numele vorbitorului, dar a lăsat începutul rolului lui („în scris. - ”, „membră a
  Comisiei - ”, „raportor. - ”, „în numele Grupului ALDE. - ”…) la 8.759 de rânduri, și eticheta limbii originale
  („(DE) ”, „(PL) ”) la 10.650 de rânduri (MĂSURAT).
- **Granițele dezbaterilor lipsesc:** fișierul aliniat e un singur șir de propoziții; zilele și punctele de pe ordinea de
  zi nu sunt marcate. Le refac după anunțurile scrise de Parlament („Următorul punct pe ordinea de zi…”, titlurile cu
  „(dezbatere)”, „Dezbaterea a fost închisă.”) — regula EP4.
- Repetiții: 2.665 de rânduri scurte de procedură apar de mai multe ori („(Aplauze)” 896, „Dezbaterea a fost închisă.” 479)
  — rămân la locul lor (sunt partea firească a stenogramei); dubluri de text întreg: 0 (MĂSURAT după EP4).

## 4. Proba citită de mine
- **Proba 1** (fișierul brut, 30 de ferestre a câte 4 rânduri, sămânța 20261228): **25 / 30 curate, 5 cu resturi** (toate 5
  = începutul de rol rămas de la numele scos). Altă limbă 0, bănuială de traducere automată 0, dubluri 0. → sub 27:
  regula EP3 (scoate resturile de rol), apoi altă probă.
- **Proba 2** (după EP0–EP3 și granițele EP4 fără titluri; 30 de texte luate la întâmplare, din fiecare 5 rânduri de la un
  loc întâmplător, sămânța 2026122802): **28 / 30 curate**, 2 cu resturi (un titlu de punct nou lipit la capătul textului
  dinainte; o listă de titluri trunchiate, text de 189 de cuvinte), altă limbă 0, bănuială de traducere automată 0,
  dubluri 0, greșite sau învechite 0. După probă am pus și titlurile „(dezbatere)” / „(prezentare succintă)” ca graniță
  (EP4) — schimbă doar unde se taie textele, nu literele; textele sub 100 de cuvinte ies (EP5: 430 de bucăți, 5.627 de
  cuvinte, mai ales titluri și liste de procedură).
- **Greșeli mărunte ale traducătorilor** văzute în probă (litere, acorduri: „unu raport”, „ar spus”, „sănătăți”, „ca” în loc
  de „că”): puține, ale omului; **nu le îndrept acum** (îndreptarea de mână e doar pe TUF, cu jurnal; aici rămân cum sunt).
- **Subiecte delicate (punctul 3):** totul e **politică** (dezbateri de partide, alegeri, Rusia, Kosovo, Zimbabwe, Libia);
  în probă și violență relatată (o crimă de onoare citată dintr-un raport, pedeapsa cu moartea). Nimic pentru adulți, de ură
  sau extremist în probă, dar într-un parlament apar și discursuri ale partidelor extreme. → **Î68 (2)**.
- **Nume (punctul 2):** deputați, comisari, miniștri — oameni publici în funcția lor (ca la Î57 (2): rămân); dar și **nume
  de oameni obișnuiți** pomeniți în cazuri de drepturile omului (în probă: 2 nume, o victimă și un condamnat). → **Î68 (3)**.

## 5. Ce iese (MĂSURAT 28 dec 16:56: unealta Rust `unelte/europarl_ro` 0.2.0 = martorul Python, la octet; 9 teste verzi)
| ce | cât |
|---|---|
| **texte pe raft** | **1.238** (mediana ~5.700 de cuvinte; cel mai lung ~230.000 — o zi întreagă fără anunțuri) |
| **cuvinte pe raft** | **9.569.243** (din 9.628.356 numărate la fel la intrare; 99,4 %) |
| EP1 litere cu sedilă aduse la virgulă | 709.637 |
| EP2 etichete de limbă scoase | 14.089 |
| EP3 resturi de rol scoase | 10.200 |
| EP7 numere de listă scoase / „(” de la capăt scoase | 2.484 / 1.618 |
| EP5 texte scurte scoase | 430 (5.590 de cuvinte) |
| EP6 dubluri întregi | 0 |
| `texte.jsonl` | 66.522.876 o., `b5546d9744988122c07ab2e8ec4155597f159e6d3ed31f58d34a05b81949a782` |
| `numaratori.json` | 424 o., `d963fba4b1274e79ad1bac0d9fdc01191ded382eaa912b1db0ee2f768768bf05` |

Rulează în ~1,4 s (Rust) și ~18 s (martorul). Regulile sunt pe litere, fără expresii regulate, ca să fie aceleași în
amândouă. Rămân câteva sute de rânduri cu un rest de rol pe care EP3 nu-l prinde (de ex. „membră a Comisiei-”, cu liniuța
lipită) — mai puțin de 0,1 % din rânduri: sub prag, le las. EP3 nu taie o liniuță lipită de un cuvânt („Popescu-Ionescu”,
„PPE-DE”) și nu ia drept rol o frază cu majusculă („Raportul anual … - ”, „Comisia propune - ”): verificat pe toate
începuturile scoase (246 de feluri) și în teste.

## 6. Proba a treia (pe ieșirea unealtei Rust 0.1.0, 30 de texte, câte 4 rânduri, sămânța 2026122803)
**27 / 30 curate**, 3 cu resturi — toate trei din „votare”: numerele de listă („3.”) și titlurile tăiate la „(”, iar într-una
un rând lăsat în germană de sursă („Damit ist die Abstimmungsstunde beendet.”, singurul rând în altă limbă). Bănuieli de
traducere automată 0, dubluri 0, greșite sau învechite 0. Am pus atunci regula EP7 (0.2.0) și am recitit cele trei locuri
în ieșirea nouă: două sunt curate, rămâne doar rândul în germană → **29 / 30 pe aceleași ferestre** (pragul: 27).
Subiecte delicate în probă (punctul 3, doar numărate): religie 1 (o moțiune despre creștinii atacați), Israel și Holocaustul
1, mutilarea genitală (o dezbatere despre combaterea ei) 1 — dezbateri, fără ură. „Gata” cere și Î68.

## 7. Hotărârea și ce mai trebuie (tura a treizeci și opta, 28 dec 18:15)
- **Licența (Î68 (1) = (a)):** se ia cu mențiunea sursei din manifest. Avizul juridic de azi a fost citit **de centru**, pe
  copia unui sub-site oficial al Parlamentului (creche.europarl.europa.eu, „Legal notice”), nu pe pagina principală. Eu
  n-am putut deschide azi nici pagina principală (eroare), nici sub-site-ul (`robots.txt` necitibil pentru unealta mea);
  am recitit doar avizul din 2005 (aceeași propoziție ca la §2). **De recitit** pagina principală când se deschide.
- **Politica (Î68 (2) = (a)):** raft separat „dezbateri UE (traducere oficială)”, anii 2007–2011. Adrian a cerut aducerea
  (17:45); intrarea în amestec o socotește Kronos (C-216), centrul semnează lista.
- **Numele (Î68 (3) = (a), rămân), cu (b) MĂSURAT** pe ieșirea martorului (aceleași sume ca rețeta §3), tiparul NB scris în
  `retete/europarl-ro/martor/nume_masura.py` înainte de rulare: NB1 („cazul lui / dlui / dnei / domnului / doamnei”) 152 de
  rânduri, NB2 („dl / dna / domnul / doamna …” + „a fost arestat / condamnat / ucis / închis / executat / răpit / torturat /
  reținut / deținut / asasinat” în 80 de semne) 19 rânduri; **împreună 170 de rânduri, 4.448 de cuvinte (0,05 % din raft),
  în 97 de texte**. Dacă s-ar scoate textele întregi: 97 din 1.238, **1.108.160 de cuvinte (11,6 %)** — de aceea (a) e
  mai bună; dacă Adrian vrea totuși să iasă, se scot doar cele 170 de rânduri. Tiparul prinde și cazuri de oameni publici
  (deputați arestați, disidenți cunoscuți): e o margine de sus, nu o numărătoare de oameni obișnuiți.
- **„Gata”:** când sumele Laboratorului (rețeta §5) se potrivesc cu §1 și §3, la octet. Fără altă probă: proba 3 e pe
  aceeași unealtă (0.2.0), 29 / 30.

## 8. „Gata” (tura a patruzecea, 28 dec 2026, ~20:45)
Laboratorul a adus și a rulat rețeta v1 pe TUF (M-80, 28 dec 19:23–19:25; `laborator-tuf/biblioteca/europarl-ro-v7/SUME.md`):
**toate patru sumele = rețeta** (§1: `ro-en.tgz` `c7006977…ace5f`, `europarl-v7.ro-en.ro` `a1e93417…850d`; §3:
`texte.jsonl` 66.522.876 o. `b5546d97…a782`, `numaratori.json` 424 o. `d963fba4…bf05`), martorul `cmp` la fel, 9 teste
verzi; numărătorile de pe TUF = cele de aici (1.238 de texte, 9.569.243 de cuvinte, EP1–EP7 la fel). Mențiunea de sursă stă
în `SURSA.txt` lângă date. Proba 3 (29 / 30) e pe aceeași unealtă 0.2.0, deci nu se repetă. Raftul trece în
`GATA-PENTRU-KRONOS.md` §1, rândul 16, de semnat de centru. Rămân: avizul juridic principal de recitit când se deschide
(§7); intrarea în set o hotărăște Adrian (politică, Î68 (2)).
