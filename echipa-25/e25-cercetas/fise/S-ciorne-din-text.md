# S · Ciornele din text: rezerva propune următoarele simboluri, Kronos le verifică pe toate dintr-o trecere
**Ce e:** la răspuns, căutăm în text (rezerva de date și conversația de până acum) cel mai lung șir care se termină ca ce s-a
scris deja și luăm ce a urmat acolo cel mai des, ca **ciornă** de până la 10 simboluri. Kronos face o singură trecere peste
toată ciorna și păstrează partea de la început care coincide cu ce ar fi ales el oricum. **Răspunsul iese identic**; doar mai repede.

**Sursa (deschisă):** He, Zhong, Cai, Lee, He — „REST: Retrieval-Based Speculative Decoding” (arXiv 2023, v2 apr. 2024;
https://arxiv.org/html/2311.08252v2; licența arXiv obișnuită → doar ideea, cu vorbele noastre). Locul publicării nu apare pe
pagina citită. Citit întocmai doar începutul (~27 %); restul din rezumatul paginii, marcat „nesigur” mai jos.
**Raportat (modele de 7 și 13 mld., câte un răspuns o dată):** **1,62–2,36 ×** la cod și conversație (rezumat, întocmai). Rezerva:
fișiere de cod (~2,7 mil. bucăți, ~27 GB) și conversații (~774 mii, ~12 GB); tablou de sufixe; potrivirea pornește de la 16
simboluri în jos; ciornele, puse într-un arbore după cât de des apar (nesigur). Fără model ajutător, fără antrenare. Simboluri pe pas
(M): **1,96 la 0,9 GB → 2,65 la 27 GB**; căutarea 0,2–0,7 ms pe simbol (nesigur, din rezumat). Limita spusă: merge cât e de bună
rezerva; nu „vede” cuvintele noi din conversație (nesigur).

**La noi (`probe/sabloane-rezultat.txt`, MĂSURARE mică pe procesor, cuvinte, textul adevărat ține locul modelului):** rezervă de
193 mii de cuvinte românești, text nevăzut: **M = 1,117** din rezervă, **1,035** din conversația proprie, **1,128** din amândouă.
Ciorna se oferă la 43 % din pași, dar se primește în medie doar 0,27 dintr-un cuvânt. Adică: **cu text puțin și scris de oameni, câștig
de ~12 %, care dispare dacă verificarea costă > 1,1 pași.** Două lucruri pot schimba mult cifra: (1) răspunsurile lui Kronos (alese
cu argmax, `REGULI-NOTARE.md` §2) sunt mult mai previzibile decât textul omenesc — N1 = 0,25 biți pe octet arată că răspunsurile
seamănă tare cu conversațiile din antrenare, care ar fi chiar rezerva; (2) pe bucăți de cuvânt continuarea e mai ușoară.
**Ce cere de la motor:** căutarea pe procesor (tabloul de sufixe e scris deja de noi, `probe/memorie_ext.py`); o trecere peste
1 + 10 simboluri cu masca obișnuită (fără arbore, varianta simplă). Dacă răspunsul se face azi prin trecerea întreagă a ferestrei
la fiecare simbol (așa citesc §2; probabil, codul nu l-am văzut), ciorna se verifică aproape gratis.
**Costul:** 1–2 zile (căutarea + bucla de verificare); arborele de ciorne, încă 2–3 zile, doar dacă varianta simplă trece.
**Riscuri:** pe placă, verificarea a 11 simboluri poate costa mai mult decât un pas (de măsurat); rezerva nu are voie să conțină
examenele (aceeași verificare ca la date); câștigul vine doar la răspuns, nu la antrenare.

**Proba mică pe procesor (propusă; fără model, doar fișiere):** răspunsurile K-C1 deja scrise la EC-1 (`raspunsuri`, N2 + N3 + N4,
argmax) ca „text al modelului”; rezerva = conversațiile de antrenare V1, pe simbolurile lui Kronos. Socotim M ca în
`probe/sabloane.py`. **Prag (scris acum):** M ≥ **1,5** pe toate răspunsurile la un loc (cu rezervă + conversația proprie). Dacă
trece: un singur test pe placă, M și timpul pe răspuns, cu răspunsuri identice la octet. Pică → „la noi ciornele nu ajută”, se reia
după rezerva mare a temei A.
**Verdict: ÎNCERCĂM — primul la tema S.** Răspunsul nu se schimbă deloc (nimic de reprobat la examene), proba costă minute pe
procesor și folosește ce avem deja; cifra noastră cinstită pe text omenesc e mică (1,12), dar textul lui Kronos e altul.
