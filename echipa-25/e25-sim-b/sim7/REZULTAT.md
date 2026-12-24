# SIM-7 · Memoria ca rezervă de fapte — REZULTAT (2026-12-24 15:25, ora României)

**Pe scurt:** **(b) TRECE** („rezerva ajută la fapte”): cu memoria de vecini, răspunsurile exacte despre oamenii la care modelul
n-a învățat întrebări urcă de la **6,2 %** la **24,0 %** în medie (de 3,9 ori; cea mai slabă sămânță (b), 20,0 %, e peste cea mai
bună sămânță (a), 8,9 %). **(c) NU TRECE** la prag, dar e aproape: despre oameni pe care modelul **nu i-a văzut niciodată**
(faptele lor stau doar în memorie) răspunde exact în **25,9 %** din cazuri în medie (prag 30 %; semințele 24,5 / 30,3 / 30,1 / 18,8 %),
față de **1,8 %** fără memorie și 2,1 % ghicitul orb. Predicția mea a fost greșită în ambele sensuri (am crezut că nici (b) nu trece).

Totul e **SIMULARE pe procesor** (2 fire), model mic 4 × 256 (~3,6 mil. de parametri, vocabular 1.776), lumea inventată a
cercetașului (2.000 de oameni × 6 atribute) + 200 de oameni de reglaj. Nu spune nimic despre Kronos sau despre placă.
Predicția și pragul, scrise înaintea cifrelor: `PREDICTIE.md` (commit f18d7e031, înainte de prima rulare).

## Tabelul (nota = potrivire exactă, alegere lacomă, pe cele 6.000 de întrebări ale celor 1.000 de oameni de probă)
| sămânța | (a) fără memorie | **(b)** cu memoria | (b): k, τ, λ alese pe reglaj | (b) memorie doar din biografii* | (c) fără memorie | **(c)** cu memoria | (c): k, τ, λ |
|---|---|---|---|---|---|---|---|
| 1 | 5,08 % | **27,63 %** | 4; 0,5 ×; 0,8 | 21,10 % | 1,62 % | **24,47 %** | 4; 0,25 ×; 0,8 |
| 2 | 6,17 % | **19,97 %** | 16; 0,25 ×; 0,6 | 17,13 % | 1,57 % | **30,27 %** | 16; 0,25 ×; 0,8 |
| 3 | 4,75 % | **24,48 %** | 8; 0,25 ×; 0,8 | 19,37 % | 1,87 % | **30,08 %** | 4; 0,25 ×; 0,8 |
| 4 | 8,92 % | **23,95 %** | 4; 2 ×; 0,8 | 19,35 % | 1,98 % | **18,80 %** | 1; 0,25 ×; 0,5 |
| **media** | **6,23 %** | **24,01 %** | | 19,24 % | 1,76 % | **25,91 %** | |

*informativ, fără prag. τ e dat ca multiplu al medianei distanței celui mai apropiat vecin pe reglaj. Ghicitul orb (mereu răspunsul
cel mai des din jumătatea de învățare): 2,13 %. Zgomotul între semințe (max − min): (a) 4,2 puncte, (b) 7,7 puncte, (c) 11,5 puncte.

## Verdictul la prag (pragul centrului, neschimbat)
- **(b):** cea mai slabă (b) 19,97 % > cea mai bună (a) 8,92 % — **da**; media (b) 24,01 % ≥ 2 × media (a) = 12,46 % — **da** → **TRECE**.
- **(c):** media 25,91 % ≥ 30 % — **nu** → **NU TRECE** (două semințe din patru sunt peste 30 %; media e trasă în jos de sămânța 4).

## Paza (toate trec)
- Pierderea scade lin la toate cele 8 antrenări (4,0 → 0,22 la (a), 4,0 → 0,18 la (c); nicio urcare > 5 % între note).
- Memoria biografiilor la capătul textului: **99,85–100 %** ((a) pe oamenii de probă, (c) pe cei de învățare). Întrebările văzute: **99,0–99,5 %**.
- **λ = 0 identic:** la fiecare sămânță și fiecare memorie, drumul cu memoria și λ = 0 dă exact aceleași răspunsuri, întrebare cu
  întrebare, ca modelul singur; iar modelul singur dă exact nota de la antrenare. Verificarea „cu prefixul bun” dă aceleași procente
  ca alegerea lacomă la toate cele 12 rulări cu memorie.
- (a) iese ca la cercetaș (8,5 % la el, 6,2 % la noi, cu 200 de biografii în plus), deci linia de bază e aceeași probă.
- Parametrii: aleși doar pe cei 200 de reglaj; nicio alegere la marginea de sus a lui k (64) sau τ (4 ×), deci grila n-a fost lărgită.
  λ ales 0,5–0,8 (nu 1); notele pe reglaj și pe probă ies apropiate (de ex. (b1) 27,3 / 27,6 %), deci reglajul n-a „potrivit” proba.

## Ce mai arată (informativ)
- **De ce merge:** la primul simbol al răspunsului, cel mai apropiat vecin vine din **biografia aceluiași om** în 57–83 % din cazuri
  (în 80–98 % dintre primii 64). Starea de la „Răspuns:” poartă deci numele omului destul de bine ca să-i găsească biografia, deși
  modelul singur nu scoate faptul. Am prezis „sub 20 %”: greșit.
- **De ce contează și întrebările din memorie:** doar cu biografiile, (b) iese 19,2 % (nu 24,0 %), iar λ mare strică totul (la λ ≥ 0,6
  nota pe reglaj cade la ~0): în biografii după valoare vine „.”, nu sfârșitul răspunsului, deci memoria nu știe să încheie răspunsul.
  Cheile întrebărilor învățate aduc tocmai forma răspunsului. **Probabil** (nu am urmărit drumul de două ori).
- **Pe atribute** (media celor 4 semințe, (a) → (b) / (c)): universitatea 11 → 48 / 41 %, firma 8 → 44 / 36 %, specializarea 9 → 30 / 36 %,
  orașul nașterii 5 → 18 / 23 %, orașul firmei 4 → 3 / 18 %, **data nașterii 0,6 → 0,9 / 0,3 %**. Data nu iese: e din trei bucăți și,
  la o formulare din cinci („Pe … s-a născut X”), valoarea stă înaintea numelui, deci cheia ei nu are numele. Orașul firmei: **probabil**
  memoria îl încurcă cu firma („lucrează în” / „lucrează la”); de ce la (c) e mai bun nu știu.
- **Un cost nemăsurat dinainte, dar văzut:** după cei 1.200 de pași de întrebări, modelul nu mai continuă biografiile: memoria
  biografiilor cade de la ~100 % la **4–7 %** la (a) și la 30–43 % la (c) (după textul unei biografii scrie un răspuns scurt și „\n”).
  Cheile din memorie au fost făcute cu modelul de la capăt, deci rezerva merge **deși** modelul și-a „uitat” felul de a scrie biografii.
- **Costul memoriei:** 202.581 de chei (0,21 GB în 32 de biți), căutare exactă; o evaluare întreagă (reglajul cu toată grila + trei treceri
  lacome pe probă) 4–6 min pe 2 fire; milisecundele pe poziție nu le-am măsurat separat. Viteza pe placă nu e măsurată aici.

## Ce n-a mers / abateri
- Predicția: (b) „NU TRECE, 8–14 %” — **greșit** (24 %); (c) „2–8 %, sub 30 % cu 90 %” — direcția bună la prag, mărimea greșită (26 %);
  (a) 5–12 % — da; zgomotul (a) 2–6 p. — da (4,2).
- Ceasul: unele bucăți au trecut de 20 de minute pe ceas (cel mai mult 21,9 min, c2): antrenarea a stat pe loc cât rula memoria
  brațului dinainte, iar o dată (c2) au rulat deodată din greșeala mea de ordine în `lant7m.sh` (îndreptată). Bugetul e în pași, deci
  cifrele nu se schimbă, doar ora. Cele 8 antrenări au durat 48–61 min fiecare.
- Vocabularul (ca la cercetaș) e făcut din toată lumea veche, deci contopirile au văzut și textul oamenilor de probă; numele și valorile
  vin din aceleași liste la toți, așa că nu cred că schimbă ceva, dar la (c) e o mică abatere de la „nevăzut deloc”.

## Ce nu spune proba
- Nimic despre Kronos, despre placă sau despre faptele din Wikipedia: lumea e inventată, cu 6 atribute fixe și numele întreg în fiecare
  propoziție (asta ajută mult căutarea după nume); un model de ~3,6 mil. de parametri; un singur fel de cheie (cel din SIM-6).
- Nu spune dacă merge cu fapte formulate altfel decât în memorie, cu oameni cu nume asemănătoare sau cu memorii mult mai mari
  (aici ~200.000 de chei; la mai multe chei, vecinii greșiți se înmulțesc).
- (c) la 26 % înseamnă „află o parte din lucrurile noi doar din rezervă”, nu „ca și cum le-ar fi învățat”: același model răspunde 99 %
  la oamenii la care a învățat întrebările.

## Cum se reface
Din `echipa-25/e25-sim-b/cod/`, cu Python 3 și PyTorch pe procesor: `python3 genereaza7.py` (lumea, local, ~5 MB), apoi
`bash lant7.sh` (antrenările, ~50 min fiecare) și, alături, `bash lant7m.sh` (memoria, ~5–10 min după fiecare antrenare).
Tabelul și pragul: `python3 raport7.py` (doar din `rezultate/sim7/*.json`). Modelele nu stau în hub.
