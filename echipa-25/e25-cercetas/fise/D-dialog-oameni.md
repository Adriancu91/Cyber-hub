# D · Dialoguri adevărate scrise de oameni (fire de discuții, conversații adnotate)

**Ce e:** în loc de perechi făcute din șabloane, modelul învață din dialoguri reale: fire de discuții de pe forumuri sau conversații
scrise de voluntari. Așa s-a făcut un model de conversație de 117–762 M doar din text omenesc. Întrebarea pentru noi: există
asemenea text liber în română?

**Surse (deschise):** (1) Zhang și alții — *DialoGPT* (arXiv 1911.00536, 2019/2020),
https://ar5iv.labs.arxiv.org/html/1911.00536 — citit întreg în afara figurilor. (2) Singh și alții — *Aya Dataset* (arXiv 2402.06619,
2024, setul Apache 2.0), https://arxiv.org/pdf/2402.06619 — §1–§3.2; tabelul limbilor necitit (am numărat direct, mai jos).
(3) OpenAssistant oasst1 / oasst2: doar fișele și statisticile setului pe Hugging Face (lucrarea lor nu am deschis-o).

**Câștigul raportat și la ce mărime:** DialoGPT: 147 mil. de dialoguri Reddit (2005–2017, 1,8 mld. cuvinte), filtrate cu reguli
(fără adrese, fără repetiții, fără răspunsuri banale). 117 M (12 × 768) de la zero e slab (Tabelul 3: NIST 1,23 / 1,37, Dist-2
15,9 % față de 63,0 % la oameni); 345 M pornit din GPT-2 ajunge aproape de oameni la evaluarea omenească (Tabelul 7: relevanță 45 %
față de 47 %). Reordonarea „MMI” (un al doilea model, tot al lor, ghicește întrebarea din răspuns; 16 candidați) mai urcă.
Aya: 204.114 perechi scrise de 2.997 de oameni, 65 de limbi.

**La noi (MĂSURARE, `probe/conversatie.py`, `PREDICTIE.md` P-C1):** **zero rânduri în română** în Aya (202.362 + 1.750, 70 de limbi),
oasst1 (84.437 + 4.401 mesaje, 24 de limbi) și oasst2 (128.575 + 6.599, 28 de limbi). Italiana, spaniola, franceza, portugheza
și catalana sunt; româna nu. Deci sursa „liberă, scrisă de oameni, gata de folosit” nu există pentru noi în aceste seturi.
**Ce cere de la motor:** nimic pentru date; MMI ar cere un al doilea model (invers), antrenat tot de noi.
**Costul:** căutarea surselor românești cu licență (forumuri, subtitrări, transcrieri) e treaba agentului `examene` + „da”-ul lui
Adrian la descărcare; curățarea după regulile DialoGPT e cod de date.
**Riscuri:** licențele forumurilor; date personale în fire de discuții; text cu greșeli (nota de ortografie N5); un model de 98 M de la
zero pe dialog brut iese „banal” (cifrele DialoGPT 117 M).

**Proba mică pe procesor:** deja făcută cât se putea (numărarea de mai sus). Următoarea, doar când `examene` găsește o sursă: N1 pe
felul `chat_dialog` la un braț cu 1–2 mil. simboluri de dialog omenesc în felia de 10 %, față de linia de bază; **prag (scris acum):**
N1 `chat_dialog` −0,02 biți pe octet sau mai bine, fără ca N5 (ortografia) să scadă.

**Verdict: MAI TÂRZIU.** Ideea e cea mai „curată” pentru legea lui Kronos, dar azi nu are date: cele trei seturi mari nu au română.
Rămâne pentru `conversatie-2` (Oracolul, Cafeneaua, Tatoeba, propuse de Kronos) și pentru ce mai găsește `examene`.
