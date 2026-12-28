# Predicția 50 — trecerea 52 (2026-12-28), scrisă DUPĂ probă

**Spus cinstit:** proba JS (T52-1) a rulat **fără** predicție scrisă înainte — abatere de la REGULI §3. O trec aici ca atare, fără s-o dau drept predicție.
Ce așteptam, nescris: (a) la prima rulare (cazurile A–H), că `o.name = 'x'` pe un obiect cu prototipul o funcție nouă creează o proprietate proprie. **A ieșit invers** (A–H corecte): bucla ajunge la `Function.prototype`, care are `name` / `length`, și trece pe drumul lung. (b) La a doua rulare (I–M, după recitirea codului; ambele între 14:13 și 14:19): greșit doar când prototipul funcției nu mai e `Function.prototype`; corect înainte de P6-653; corect cu reparația. Așa a ieșit (`reparatii-5/T52-1/IESIRE.txt`), dar asta nu contează ca predicție.

Pentru P6-654 (doar citire, nicio probă): pe o noapte în care punctele se scriu nimic nu se schimbă; la un punct nescris, oprirea iese prin același loc ca oprirea K2. Citirea: amândouă DA (`RUNDA-5.md`, trecerea 52).

De acum: predicția se scrie înaintea oricărei rulări, și a celor de câteva secunde.
