# SIM-R4 · „O felie sau două” — PREDICȚIA și regulile, scrise înainte de orice cifră a brațelor noi (24 dec 2026, 22:49, ora din commit)

**SIMULARE pe procesor**, model mic 4 × 256, ca la SIM-R2/R3. Sarcina: nota centrului din 24 dec 17:18 și citirea confirmată de
centru la 21:29 (aceiași 3.800 de pași, aceleași 6.080 de ferestre de conversație; (u) text 4× în 4 treceri față de (r) text 1× în
16 treceri; plus brațul care desparte „text nou” de „prezența feliei”). Codul: `cod/simR2.py` neschimbat, `cod/lantR4.sh`.
Datele: refăcute azi în cloud cu `cod/aduceR.py` și `cod/aduceT.py`; sumele SHA-256 ale surselor sunt cele din `date/MANIFEST.json`
și `date/MANIFEST-T.json` (verificat la 22:48). Paza (§4) verifică și fișierele făcute din ele.

## 1. Întrebarea
Din câștigul lui SIM-R3 pe conversația nevăzută, cât vine din **text nou de conversație** și cât din **simpla prezență a feliei**
(din faptul că modelul vede conversație deloc)? Și repetarea în plus a aceluiași text mic (ce face Kronos azi) mai aduce ceva?

## 2. Brațele (3.800 de pași × 16 ferestre; lr: încălzire 100, cosinus până la 10 %; 2 fire)
| braț | felia | text felie | treceri | ferestre de conversație văzute | semințe | de unde |
|---|---|---|---|---|---|---|
| **a** | — | — | — | 0 | 1, 2 | SIM-R2, deja rulat |
| **p** (prezența, NOU) | **2,5 %** | 380 (1×, același text ca f16) | **4** | 1.520 | **1, 2** | nou |
| **r** = f16 (ce are Kronos azi) | 10 % | 380 (1×) | 16 | 6.080 | 1, 2 | SIM-R2, deja rulat |
| **u** = f4 (o felie de 4×) | 10 % | 1.520 (4×) | 4 | 6.080 | 1 + **2 (nou)** | SIM-R2 (s1); s2 nou |
p are restul de 97,5 % Wikipedia (r și u au 90 %). r și u au exact aceeași cantitate de Wikipedia, deci comparația r–u e curată;
p față de r și față de u diferă la fel (7,5 % din poziții: conversație în loc de Wikipedia).

## 3. Notele (la pasul 3.800) și despărțirea
C = biți pe octet pe conversația nevăzută (640 de ferestre din proba Tatoeba). „Pe de rost” = C − nota pe textul feliei (primele 380
de ferestre, comune tuturor brațelor). Raportez și proba Wikipedia. Pe medii de semințe:
- **prezența** = C(a) − C(p): ce aduce felia de 1×, văzută doar de 4 ori;
- **repetarea în plus** = C(p) − C(r): ce aduc încă 12 treceri prin **același** text (cei 7,5 % de poziții în plus);
- **textul nou** = C(p) − C(u): ce aduc aceiași 7,5 % de poziții, dar cu text **nou** (de 4 ori mai mult);
- câștigul lui SIM-R3 (1× → 4×) = C(r) − C(u) = textul nou − repetarea în plus;
- părțile din câștigul total al lui u (C(a) − C(u)): **prezența / textul nou**, în procente.

## 4. Paza liniei de bază
- **Mașina și datele refăcute dau aceleași cifre:** f16-s1 pornit din nou trebuie să dea la pașii 0 și 250 exact notele din
  `rezultate/simR2/f16-s1.json`; dacă nu la ultima cifră, accept ±0,002 și scriu abaterea; peste, mă opresc și caut.
- Toate brațele noi: proba Wikipedia scade la fiecare notă (fără urcări peste 0,005).
- O singură mărime de model: regula „cel mare îl ajunge pe cel mic” nu se aplică.

## 5. Pragurile (scrise acum, nu se schimbă)
**Zgomotul** z = cel mai mare dintre |s1 − s2| pe C la r (0,0041, cunoscut), la p și la u (noi). Prag = **2z**.
- **(V1) Repetarea în plus:** C(p) − C(r) > 2z → „repetarea în plus ajută”; C(r) − C(p) > 2z → „repetarea în plus strică”;
  altfel „repetarea în plus nu schimbă nimic”.
- **(V2) Textul nou:** C(p) − C(u) > 2z → „textul nou ajută peste prezență”; altfel „nedovedit”.
- **(V3) Cine duce câștigul:** dacă V2 trece, scriu procentele de la §3 fără prag peste ele (e o despărțire, nu o probă).
- Wikipedia: p față de r/u, citit cu zgomotul Wikipedia din SIM-R2 (0,0034; prag 0,0067), doar ca preț, fără verdict.

## 6. Ce cred că iese (predicția)
Cunoscut: C(a) = 2,348, C(r) = 1,833, C(u) = 1,722 (s1).
- **p:** C = **1,88 … 1,96**; pe de rost **+0,08 … +0,18**; proba Wikipedia **1,883 … 1,892** (aproape de a, mai bună decât r și u).
- **V1:** C(p) − C(r) = **+0,05 … +0,12** → „repetarea în plus ajută” (puțin, față de ce aduce prezența).
- **V2:** C(p) − C(u) = **+0,16 … +0,24** → „textul nou ajută peste prezență”.
- **V3:** prezența duce **65 … 80 %** din câștigul lui u, textul nou **20 … 35 %**.
- **u-s2:** C în 1,722 ± 0,008; zgomotul total z **0,004 … 0,010**.
Pe scurt, ce cred: cea mai mare parte vine din faptul că modelul vede conversație deloc; repetarea în plus a aceluiași text mic
mai aduce puțin; text nou în locul repetării aduce de 2–3 ori mai mult decât repetarea.

## 7. Ce nu va spune proba
Nimic despre Kronos mare sau despre placă: model de 4 mil. parametri, o rulare scurtă, felia e Tatoeba (propoziții scurte).
Prezența e măsurată la o singură doză (2,5 %, 4 treceri); nu spune cum arată curba între 2,5 % și 10 %. Brațul p are și 7,5 % mai
multă Wikipedia, deci pe proba Wikipedia nu e comparabil curat cu r și u (doar ca preț).
