# M · Memoria numărată când modelul crește: rămâne câștigul la 16 × 768 și peste?
**Întrebarea (nota centrului, 24 dec 13:32):** pe Kronos (98 M) amestecul cu tabelul de numărări dă −3,05 % la română. Ce spun
lucrările publice despre același fel de amestec (numărări / vecini din memorie / „cache”) la modele mici față de mari?
Procentele de mai jos sunt **din pierdere** (ca biții pe octet ai noștri), socotite de mine din perplexitățile lucrărilor (ln).

## Ce cifre dau lucrările (mic → mare)
| Lucrarea (an) | Ce amestecă, unde | Mic | Mare | Sigur? |
|---|---|---|---|---|
| Infini-gram (2024), tabel 1,8 mld.→ text „Pile” | numărări cu sufix nelimitat, la ieșire | GPT-Neo 125 M **−10,1 %** | 1,3 B −7,3 · 2,7 B −6,8 · GPT-J 6,7 B **−5,7 %** | probabil¹ |
| același, model **necitit** pe acel text | idem | GPT-2 117 M **−16,6 %** | GPT-2 1,6 B **−14,4 %** | probabil¹ |
| același, Llama-2 | idem | 7 B −8,0 % (cu tabel mai mare −12,7) | 70 B −6,6 % (cu tabel mai mare −10,6) | probabil¹ |
| kNN-LM aplicat pe GPT-2 (Xu și alții 2023) | vecinii din magazie, la ieșire | 82 M **−7,1 %** · 117 M −6,2 % | 345 M −4,4 % · 774 M **−3,3 %** | probabil¹ |
| RETRO (2021), C4 | pasaje regăsite, în model (antrenat cu ele) | 172 M −16 % | 7,5 B −15 % („câștig constant” scrie în text) | sigur (textul), cifrele probabil¹ |
| la noi, pașii 1–2 (simulare) | tabel T2′, la ieșire | 2 × 128 −21,0 % | 4 × 256 −16,0 % · 6 × 384 −14,6 % | sigur (rulat) |
| la noi, Kronos S229 | tabel T1 (doar textul citit), la ieșire | — | 98 M **−3,05 %** (nevăzut −2,74 %) | sigur (raportul lui) |
¹ două citiri separate ale paginilor au dat aceleași cifre, dar tabelele au venit printr-un extras, nu text citit rând cu rând.

## Ce reiese
- **Câștigul scade când modelul crește, dar încet și nu dispare** (sigur pentru amestecul la ieșire): la o mărire de ~20 de ori
  (125 M → 2,7 B) scade cu o treime (−10 → −7 %); la kNN-LM, de la 82 M la 774 M, cam la jumătate. Nicio lucrare nu arată zero.
- **Cel mai mult contează dacă modelul a citit deja textul din tabel** (probabil, din trei surse care se potrivesc): GPT-2 (care
  n-a citit „Pile”) câștigă −14…−17 %, GPT-Neo (care l-a citit) −6…−10 %. La noi la fel: T1 −4,8 % față de T2′ −10,4 % după 2
  treceri (pasul 2). Kronos e acum în cazul T1 (tabel din textul lui) → **un model mai mare, care ține minte mai mult din același
  text, îi lasă tabelului mai puțin.** Estimarea mea pentru 16 × 768 cu T1: **−2 … −3 %** (probabil); cu text în plus (T2), mai mult.
- **Tabelul mai mare ajută și la modelul mare** (Infini-gram: la 70 B de la −6,6 la −10,6 % cu de 5 ori mai mult text; câștigul
  crește cam cu logaritmul mărimii). Deci la modele mari pârghia e **textul în plus din tabel**, nu tabelul din textul deja citit.
- **Text nou față de text văzut:** RETRO spune că doar o parte mică din câștig vine din suprapunerea cu proba; la noi pe nevăzut
  rămâne −2,74 %. **Cuvinte rare și nume:** „cache”-ul ajută cel mai mult la cuvintele care s-au mai văzut în același document
  (Grave 2016); la noi continuarea de cuvânt duce ~70 % din câștig, numele −8 %, cifrele nimic. Nicio sursă citită nu măsoară
  separat numele la mai multe mărimi → **nu știu** dacă partea de nume se ține la model mare.
- **Generarea:** kNN-LM scade perplexitatea, dar **nu face textul generat mai bun** (Wang și alții 2023, GPT-2 117 M: oamenii
  51 % / 49 %, adică la egalitate); motivul dat: magazia „se încurcă” mai repede decât modelul pe textul generat de el însuși.
  Infini-gram nu măsoară generarea. Costul la noi e mic (pasul 2: ~0,001 ms pe poziție față de ~0,33 ms modelul) — sigur, măsurat.
- **Regula de amestec:** Infini-gram folosește **două ponderi fixe** (una când tabelul vede un singur urmaș posibil, alta altfel),
  alese pe text de reglaj. λ după încrederea regăsirii (Drozdov și alții 2022): −3,8 % față de λ fix la kNN-LM, dar aproape
  nimic pe magazia fără repetări lungi. La noi „λ după context” a adus 0,3–0,4 % (pasul 2). Deci λ fix e corect; cele două
  ponderi „sigur / nesigur” sunt singura variantă ieftină neîncercată.

## Ce aș măsura la noi, ca să nu ghicim (toate pe procesor, fără antrenare nouă)
1. **Câștigul pe punctele salvate mai vechi ale lui Kronos** (dacă există câteva, de-a lungul antrenării): același tabel T1, același reglaj.
   Dacă câștigul scade în linie cu pierderea modelului, linia dă estimarea pentru un model mai bun (16 × 768) fără să-l avem.
2. **T1 față de T2 la aceeași mărime** (dacă există text scris de oameni necitit de Kronos, în afara examenelor): cât din câștig
   ține de text nou — asta e partea care rămâne la model mare.
3. **Două ponderi (tabel „sigur” / „nesigur”) față de una**, alese pe reglaj; pragul: ≥ 0,3 % în plus, altfel rămâne una.
4. **Generarea fără alt AI:** N1 cu și fără tabel (există), plus repetările și cuvintele inventate pe 200 de continuări citite
   de un om, cu λ = 0 ca martor. Dacă tabelul nu strică N1 și nici repetările, cifra la generare e ce lipsește lucrărilor.
**Verdict:** câștigul probabil **rămâne, mai mic** (−2…−3 % la 16 × 768 cu T1); legarea nu e o greșeală de mărime, iar
textul în plus din tabel e ce ține câștigul la modele mari. Proba 1 e cea mai ieftină și răspunde direct la întrebare.
