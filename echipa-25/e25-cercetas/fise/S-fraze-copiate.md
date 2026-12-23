# S · Frazele copiate: la fiecare pas, Kronos alege fie un simbol, fie o bucată întreagă de text din rezervă
**Ce e:** în loc să scrie doar câte un simbol, modelul poate „lipi” o frază întreagă găsită în textele din rezervă (fiecare frază are
un vector, calculat o dată). La fiecare pas compară gândul de acum cu frazele și cu simbolurile și ia ce se potrivește cel mai
bine. Rezerva se poate schimba (alt domeniu) fără reantrenare.

**Sursa (deschisă):** Lan, Cai, Wang, Huang, Mao — „Copy Is All You Need” (arXiv 2023; https://arxiv.org/abs/2307.06962, PDF
https://arxiv.org/pdf/2307.06962.pdf; licența neafișată → doar ideea). PDF-ul e o versiune revizuită (cifrele pot diferi de v1);
locul publicării nu apare pe paginile citite. Citit întocmai ~75 %; anexele din rezumat, nefolosite.
**Raportat (Tabelul 1, WikiText-103):** MAUVE **26,14** față de 23,43 la GPT-2 (124 M) reglat, la eșantionare; evaluare omenească
48 % mai bun / 24 % la fel / 28 % mai slab (Tabelul 3). Timp ~egal cu GPT-2 (1,29 față de 1,32 s), de ~8 × mai rapid decât kNN-LM.
Rezervă nouă (texte juridice), fără reantrenare: 28,14 față de 26,85 la modelul reglat pe ele. Model: **248 M** (codorul de fraze
cu 12 straturi + un GPT-2 de 124 M); antrenare 400.000 de pași pe 8 plăci V100. Perplexitatea nu se poate compara cu un model
obișnuit (o spun și autorii). La alegere „lacomă”, repetițiile cresc mult (Rep-2 28 %).
**La noi:** ar fi „șabloanele din rezervă” în forma cea mai plină; dar cere un **al doilea model** (codorul de fraze), o pierdere
nouă la antrenare și căutare de vectori — aceeași infrastructură ca vecinii din RAM (`fise/A-vecini.md`), plus mult pe deasupra.
Și ar strica comparația cu EC-1: N1 se dă în biți pe octet, pe care CoG nu-i dă.
**Ce cere de la motor:** încă un codor (antrenare), capete de început/sfârșit de frază, pierdere contrastivă cu negative din lot,
indexul frazelor în RAM cu căutare pe procesor, bucla de răspuns cu pași de lungimi diferite.
**Costul:** săptămâni de cod + nopți de placă pentru codor; cel mai scump din temă.
**Riscuri:** copierea de fraze lungi din surse cere citare (o spun autorii); câștigul e măsurat cu o notă (MAUVE) care judecă printr-un
alt model — la noi nu se poate folosi (legea lui Kronos); tăierea textului în fraze e lentă.
**Proba mică pe procesor (propusă, doar după ce A-vecini trece):** fără codor nou: frazele = șirurile găsite de tabloul de sufixe;
model 4 × 256 (mașina lui e25-sim-a) care la fiecare pas poate alege „copiază urmașul cel mai lung găsit”, învățat doar ca o
alegere da/nu. **Prag (scris acum):** biți pe octet pe proba nevăzută ≥ **2 %** mai buni decât fără copiere, peste 2 × zgomotul.
**Verdict: MAI TÂRZIU.** Ideea e cea mai apropiată de „Kronos completează din rezervă”, dar costă un model în plus și se judecă
printr-o notă pe care n-o putem folosi; are sens doar după ciorne (aceeași căutare) și după vecinii din RAM.
