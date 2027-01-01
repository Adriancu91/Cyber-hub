# Fișa „discursuri în română, Parlamentul European 2009–2020” — VoxPopuli, partea română — sesiunea `biblioteca`, 1 ian 2027

**Starea: DE VERIFICAT — proba de 30 dă 23 / 30 curate (sub 9 / 10), deci NU e „gata”; întrebarea Î99 la centru.**
Niciun text din sursă în hub. Nimic adus pe TUF. Catalog 9.30.

## 1. Ce e
Setul VoxPopuli (Meta, ACL 2021) are, pe lângă sunet, textul discursurilor ținute în plenul Parlamentului European,
2009–2020, tăiat în bucăți de cel mult 20 de secunde. Partea română: discursurile ținute **în română** de eurodeputați
români (nu traduceri). Textul vine din stenogramele plenului (scrise de oameni); un program de recunoaștere a vorbirii
a fost folosit doar ca să potrivească textul pe sunet și ca să arunce bucățile nepotrivite (fișa setului, „Initial Data
Collection and Normalization”). Deci textul nu e scris de un model, dar bucățile au fost tăiate și alese de un program.
De ce contează: e română **vorbită** (discurs), din anii **2012–2020**, pe care Europarl v7 (catalog 9.11, până în nov. 2011)
nu îi are.

## 2. Licența și regulile (citite 1 ian 2027, 20:4x)
- Fișa setului, `huggingface.co/datasets/facebook/voxpopuli` (README, secțiunea „Licensing Information”): setul e dat
  sub **CC0**, cu trimitere la avizul juridic al Parlamentului European pentru datele brute. Eticheta fișei: `cc0-1.0`, `other`.
- Avizul Parlamentului: citit de centru la Î68 (1) (refolosire îngăduită, și comercial, cu sursa numită); nu l-am
  deschis azi (la 28 dec răspundea 403) → mențiunea sursei „Parlamentul European” rămâne lângă date.
- Fișierele sunt pe Hugging Face, un depozit public, fără poartă (`gated: false`). Nu se adună nimic de pe site-ul
  Parlamentului.

## 3. Mărimea
- SCRIS DE SURSĂ: 89 de ore transcrise, 164 de vorbitori, **739 mii de jetoane** în română.
- MĂSURAT (pe HF): 7 fișiere Parquet, 16,33 GB în total (aproape tot sunetul). Coloanele de text se pot citi singure, prin
  cereri de interval: pentru fișierul de validare (859 MB, 1.418 bucăți) am adus doar **408 KB**. Toată partea de text ar fi
  sub 10 MB de adus (SOCOTIT, după proporție).
- MĂSURAT pe validare: 1.371 de bucăți cu text, 38.638 de cuvinte, 237 de discursuri, 169 de ședințe, 29 de vorbitori.

## 4. Proba citită de mine (30 de bucăți la întâmplare din validare, sămânța 20270101)
| curate | cu resturi | goale | altă limbă | bănuială de text generat / tradus automat | dubluri | greșite sau învechite |
|---|---|---|---|---|---|---|
| 23 | 6 | 1 | 0 | 0 | 0 | 0 |
- **cu resturi (6):** 4 cu **cratima scoasă** de pregătirea setului („m am” în loc de „m-am”, „într adevăr”, „Bruxelles ul”,
  „a făcut o” în loc de „a făcut-o”); 1 bucată care începe în mijlocul frazei (tăietura la 20 s); 1 bucată care se termină
  înainte de an (anul a trecut în bucata următoare).
- **1 bucată goală** (textul lipsește).
- **De semnalat (punctele 2 și 3):** o bucată acuză pe nume un politician român în viață; toate sunt discursuri politice.

## 5. Ce am măsurat pe toată validarea (program de probă, în afara hub-ului)
- **Nicio cratimă în tot textul** (0 din 1.371 de bucăți): pregătirea setului le-a scos pe toate. Semn de cratimă
  pierdută în **10,2 %** din bucăți (140).
- Bucăți goale: 47 (3,3 %). Dubluri exacte: 46 (3,4 %) — același discurs pus în două fișiere de ședință.
- Diacritice: 350 de bucăți cu sedilă (ş, ţ; mai ales 2009–2013), 943 cu virgulă (ș, ț).
- Bucăți care încep cu literă mică: 59; fără semn la capăt: 98 (tăietura la 20 s).
- Anii (după numele fișierelor): 2009 = 224 de bucăți (16 %), restul 2012–2018.

## 6. Regulile de curățare propuse (prin program, aceleași la fiecare rulare)
1. Se păstrează doar `audio_id` și `raw_text`; **`speaker_id` și `gender` nu se aduc** (date despre oameni).
2. Bucățile goale se scot.
3. Bucățile se **lipesc la loc pe discurs** (același `audio_id` fără ultimul `_n`, în ordinea lui `n`) → un text pe discurs;
   dublurile (același discurs în două fișiere de ședință) se scot după textul lipit.
4. Sedila → virgula (ş → ș, ţ → ț), ca la celelalte rafturi.
5. **Cratima: nu o pun la loc fără centru** (punctul 5: schimbă mai mult decât marcajul). Vezi Î99.
6. Ședințele dinainte de decembrie 2011 se scot (pot fi deja în Europarl v7), sau se compară cu Europarl pe TUF.

## 7. Ce urmează
După Î99: rețeta `retete/voxpopuli-ro/` (doar coloanele de text, prin cereri de interval, cu sumele fișierelor), proba de 30
pe discursurile lipite, apoi „Aștept centrul (aprobare)” pentru „gata”. Raft separat, în niciun set fără Adrian.
