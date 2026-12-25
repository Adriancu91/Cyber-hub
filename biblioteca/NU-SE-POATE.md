# Ce nu se poate lua (și de ce)

Scris de sesiunea `biblioteca`, 24 dec 2026. Ca Adrian să vadă ce lipsește din bibliotecă și din ce motiv. Un rând pe
sursă; „citit” = motivul l-am citit eu în pagina sursei azi; „după `examene`” = l-a citit agentul `examene` (23 dec), cu
pagina scrisă în `examene/*/SURSE.md`.

## Text scris de un model sau tradus automat
| sursa | de ce nu | unde e scris |
|---|---|---|
| TinyStories (engleză) — **45 % din W2 de azi** | scris de GPT-4 (numele fișierului: `TinyStoriesV2-GPT4-train.txt`) | `LANT-DATE.md` Î13; `CE-AVEM.md` |
| fabule_ro (`klusai/ds-tf3-ro-3m`) — în W2 | „generate de alt model” | `DATE_surse.md` al lui Kronos |
| cod_instruct (`self-oss-instruct-sc2`) — în W2 | perechi făcute de StarCoder2 | după `examene` (`cod/SURSE.md`) |
| OpenLLM-Ro `ro_sft_*`, `ro_gsm8k`, `gsm8k-ro` ș.a. | traduceri automate (adesea din texte scrise de GPT); unele și NC | după `examene` |
| Subiectele de Bac „transcrise cu un model” (`asandeistefan/…`) | PDF-urile trecute printr-un AI | după `examene` |
| Seturile „instruct”, „sintetice”, „Magpie”, CoScript, TravelPlanner | generate de modele | după `examene` |

## Licență care nu lasă folosirea, sau nelimpede
| sursa | de ce nu | unde e scris |
|---|---|---|
| **Definițiile de pe dexonline** | definițiile sunt copiate „ad litteram” din dicționare cu autori; proiectul spune că a ales dicționare făcute cu bani publici și că pentru unele a primit voie de la autori — **nu e o licență liberă scrisă pentru fiecare definiție**; datele „în cea mai mare parte” sub GNU GPL (licență de program, nu pe lista noastră pentru text) | citit: `blog.dexonline.ro/?p=838` (articolul din 2020 despre istoria proiectului); pagina de licență de azi n-am găsit-o — dacă centrul vrea, se recitește |
| **Wikționarul în română** (`rowiktionary`), toată sursa | 81 % din intrări scriu la referințe „DEX '98 via dexonline” (definiții dintr-un dicționar cu drepturi; hotărârea centrului 24 dec 18:01); pe celelalte, **proba Î4: 14 din 30 de intrări fără DEX au definiții identice, cuvânt cu cuvânt, cu dicționarul mare** (pragul: 3) | proba mea, 24 dec 18:43 (`rafturi/wikimedia-ro-mic.md` §4); înlocuitor de căutat: dicționare vechi cu autori morți de peste 70 de ani |
| **Biblia, ediția 1982** (Wikisource) | ediție recentă, traducători din secolul XX (regula: autorul **și** traducătorul morți de peste 70 de ani) | hotărârea centrului 24 dec 18:01; de căutat o ediție veche care trece regula |
| **Citatele din Wikicitat** (autori moderni) | puse acolo prin „fair use”; folosite în alt context pot încălca dreptul de autor | citit: `dumps.wikimedia.org/legal.html` (secțiunea „Fair use”) |
| **Stack Exchange** (întrebări și răspunsuri în engleză: gătit, casă, matematică, fizică, inginerie) | conținutul e CC BY-SA 4.0, dar din iulie 2024 descărcarea oficială cere să accepți că fișierul **nu e pentru antrenarea unui model de limbă**; copia de pe Internet Archive din 2025-12-31 e urcată de altcineva („unofficial replacement”) | citit: `heise.de/-9823083` (citatul condiției, în traducerea lor), `archive.org/details/stackexchange_20251231`; pagina cu condițiile de la Stack Exchange n-am citit-o direct → regula: site care interzice adunarea = nu se ia (`INTREBARI.md` Î6) |
| **ProofWiki** (demonstrații de matematică, CC BY-SA 3.0) | licența ar merge, dar `robots.txt` al site-ului scrie `ai-train=no` (nu se adună pentru antrenarea modelelor) și oprește roboții de AI; arhivă publică n-are | citit: `proofwiki.org/robots.txt`, `proofwiki.org/wiki/ProofWiki:General_disclaimer` |
| **Portalul legislativ** (`legislatie.just.ro`, Ministerul Justiției; peste 150.000 de acte, SCRIS DE SURSĂ pe N-Lex) | textele de lege sunt libere (art. 9 lit. b, Legea 8/1996), dar `robots.txt` scrie `ai-train=no` „ca rezervare expresă de drepturi după art. 4 al Directivei 2019/790” și oprește 30 de roboți de antrenare; colecția poate fi ocrotită și ca bază de date (art. 140–143). Ce pierdem: aproape tot dreptul românesc în vigoare. Corpusurile adunate de pe portal (de ex. MARCELL) — întrebarea Î22 | citit 24 dec 19:3x: `legislatie.just.ro/robots.txt` (SHA-256 `3073d1e3…`); legea într-o copie neoficială (`rafturi/legi.md` §1); centrul confirmă la Î20 |
| **Manualele OpenStax, versiunile de după 12 mar 2026** | CC BY-NC-SA 4.0 (fără folosire comercială); versiunile mai vechi, CC BY 4.0, sunt întrebarea Î7 | citit: `help.openstax.org/…/Licensing-information-of-OpenStax-textbooks`; istoricul depozitului `openstax/osbooks-prealgebra-bundle` |
| **Manualele școlare din România** (`manuale.edu.ro`) | site-ul ministerului îngăduie reproducerea „cu menționarea sursei”, dar „în limitele prevăzute de legislația drepturilor de autor”; manualele sunt ale editurilor și autorilor (ministerul primește doar dreptul de acces liber pentru elevi) — nu e o licență liberă | citit: `edu.ro/termeni-si-conditii`, Anexa 3 la OM 3.103/2019 (metodologia de achiziție) |
| **Propunerile Rust (RFC)**, depozitul `rust-lang/rfcs` | README-ul scrie că depozitul „e în curs de a fi licențiat” Apache-2.0 / MIT și că doar „unele părți” sunt deja — licență nelimpede pentru restul | citit 24 dec: `README.md` din depozit |
| **MedlinePlus, părțile cu drepturi**: enciclopedia A.D.A.M., fișele de medicamente ASHP, fișele de plante și suplimente, imaginile | NLM le are cu licență doar pentru site-ul lui; refolosirea cere voia scrisă a deținătorilor (părțile în domeniul public sunt în `CATALOG.md` 10.1) | citit 24 dec: `medlineplus.gov/about/using/usingcontent/` |
| **arXiv și PubMed Central, lucrările care nu sunt CC BY / CC BY-SA / CC0** (licența proprie arXiv, NC, ND, „toate drepturile”) | licența e a fiecărei lucrări; acestea nu lasă refolosirea sau doar necomercial | citit 24 dec: `info.arxiv.org/help/license/index.html`, `pmc.ncbi.nlm.nih.gov/tools/openftlist/` |
| wikiHow în română | CC BY-NC-SA (fără folosire comercială) | după `examene` |
| RoMath | CC BY-NC 4.0, acces cu cont | după `examene` |
| OpenSubtitles, TED2020 | drepturile filmelor / CC BY-NC-ND | după `examene` |
| pbinfo.ro, infoarena.ro | drepturi proprii, licență deschisă negăsită | după `examene` |
| CulturaX `ro` | nicio licență pe fișă, cere acceptarea condițiilor | `DATE_surse.md` al lui Kronos |
| OpenLLM-Ro fineweb2-ro, Romanian-BabyLM | fără licență clară pe fișă | după `examene` |
| proScript, DeScript / InScript | licență nescrisă / pagină necitibilă | după `examene` |
| **Cărțile de pe BCcampus** (`opentextbc.ca`): „Physical Geology”, „Concepts of Biology – 1st Canadian Edition”, „Project Management – 2nd Edition” ș.a. | cărțile sunt CC BY 4.0, dar `robots.txt` scrie pentru toți roboții `Content-Signal: … ai-train=no` (rezervare după art. 4 al Directivei 2019/790) și oprește ~40 de roboți de AI; nu ocolim prin copii de pe alte site-uri (regula de la Î6). Ce pierdem: geologie, biologie și managementul proiectelor, în engleză | citit 24 dec prin cititor: `opentextbc.ca/robots.txt`, paginile cărților (`rafturi/manuale.md` §3) |
| **Manualele NC găsite la B6**: „Introductory Chemistry – 1st Canadian Edition” (NC-SA; doar adăugirile lui J. Key sunt CC BY), „Engineering Statics: Open and Interactive” (NC-SA), „Fundamentals of Business” ed. 4 (NC-SA) | „fără folosire comercială” — Kronos poate deveni produs | citit 24 dec prin cititor (`rafturi/manuale.md` §3) |
| **Presa Universitară Clujeană** (cărți universitare gratuite, în română) | pagina cărții trimite la „In Copyright” (`rightsstatements.org/vocab/InC/1.0/`): gratuit nu înseamnă liber | citit de mine 24 dec: `editura.ubbcluj.ro/index.php/puc/catalog/book/2800` |
| **Cărțile vechi în engleză cu un om mort după 1955** (Project Gutenberg, la B8): Russell și Whitehead, *Principia mathematica* (vol. 1–2); Gilbreth, *The Psychology of Management*; Hazlitt, *Thinking as a Science*; *Categoriile* lui Aristotel în traducerea Edghill; Rockefeller Jr.; culegerile de cuvinte încrucișate din 1924; plus 12 cărți fără anul morții scris (de ex. Lozo, *Sequential Problem Solving*, n. 1941) | libere în SUA, dar în România drepturile țin 70 de ani de la moartea autorului **și** a traducătorului (regula centrului, 24 dec 18:01); fără anul morții nu putem verifica | catalogul site-ului (anii, SCRIS DE SURSĂ), lista mea din 25 dec (`rafturi/rationament-fapte.md` §4) |

## Nu se pot aduna (deocamdată)
| sursa | de ce | unde e scris |
|---|---|---|
| ***forall x: Calgary*** (Open Logic Project, CC BY 4.0) | `robots.txt` (citit 25 dec) oprește pe nume un robot de antrenare AI; regula R-AI: citit ca „nu pentru antrenare” (Î34 a, mers pe recomandare 25 dec 16:58) | `rafturi/rationament-fapte.md`; `HOTARARI.md` |
| 3 cărți Gutenberg puse pe site după 2022 (Jevons, *The Principles of Science*; Markun; Swinburne) | textul e vechi, dar transcrierea e după tăietura din 31 dec 2022 (poate trecută printr-un program de citit literele) (Î36 c) | `retete/gutenberg-en/RETETA-RATIUNE.md` |
| 3 culegeri de ghicitori (Pearson 63884 și 67886; Stearns 53847), 152.681 de cuvinte | unele ghicitori au alți autori, fără anii lor: regula celor 70 de ani nu se poate verifica pe fiecare (Î36 d) | idem |
| legislatie.just.ro (legile României) | textele oficiale nu au drept de autor (art. 9 din Legea 8/1996, după `examene`), dar serverul a refuzat cererile automate (403) | după `examene`; se reia la pasul B4 |
| **ParlaMint-RO** (dezbaterile Parlamentului României, CC BY 4.0) | nu există în ParlaMint 5.0 (29 de corpusuri, fără RO); în 3.0 doar taxonomii, lipsă în 4.0–4.1 (după `examene`) | citit 24 dec: lista fișierelor din `hdl.handle.net/11356/2004` |
| **PEP-urile fără paragraf de licență** (de ex. 211, 217) | nu scriu nicio licență | proba B5, 24 dec (`rafturi/discutii.md` D3) |
| Paginile de discuție ale articolelor Wikipediei, **după ianuarie 2027** | forma de arhivă care le are (`pages-meta-current`) se oprește; vine alta (de verificat atunci) | citit: `wikitech.wikimedia.org/wiki/Legacy_content_dumps_sunset` |
| **cppreference** (referința C și C++, wiki) | licența conținutului n-am putut-o citi (pagina de drepturi cere verificarea „nu ești robot”); oricum `robots.txt` cere: `Content-Signal: search=yes,ai-train=no` și oprește roboții de antrenare — o rezervare scrisă limpede, ca la Î6 / Î20; pierdem cea mai bună referință C++ | citit 24 dec: `en.cppreference.com/robots.txt` |
| **Notele de curs ale lui Jeff Erickson** (în afară de cartea „Algorithms”) | CC BY-NC-SA 4.0 („more restrictive”) — fără folosire comercială | citit 24 dec: `jeffe.cs.illinois.edu/teaching/algorithms/` |
| **Taskmaster-1, dialogurile vorbite** (5.507) și **Taskmaster-2** (17.289, tot vorbite) | transcrierea pare făcută de un program de recunoaștere a vorbirii, apoi îndreptată: în proba de 30 apar greșeli de auz tipice unei mașini („I need a tuna” pentru *tune-up*, „lotte” pentru *latte*), semne `(deleted)`, replici amestecate; doar 15 / 30 curate; plus nume întregi și telefoane spuse de oameni (Î26: transcriere de program → afară) | proba din 25 dec, `rafturi/discutii.md` §8 |
| **„ro_sft_oasst”** (OpenAssistant în română, OpenLLM-Ro) | **tradus automat** („translated with Systran”, scrie fișa lor) și CC BY-NC 4.0 — legea lui Kronos îl oprește de două ori | citit 25 dec: `huggingface.co/datasets/OpenLLM-Ro/ro_sft_oasst` (README) |
| **ROBINTASC** (ROBIN, vorbire tehnică în română, ICIA) | CC BY-NC-ND 4.0 (fără folosire comercială, fără lucrări derivate); e vorbire citită, nu conversație | citit 25 dec: `zenodo.org/records/4626540` |
| **OIIC** (interacțiuni online între limbi romanice) | CC BY-NC-SA 4.0; limbile scrise sunt italiana, spaniola, portugheza — **româna nu apare**; vorbitorii identificați în transcrieri | citit 25 dec: `dspace-clarin-it.ilc.cnr.it/items/35b566ce-6199-4f20-aa8e-a2b86133adbc` |
| **OpenAssistant oasst1**, partea în română | Apache-2.0 și scris de voluntari, dar: doar **200 de mesaje în română** (SCRIS DE SURSĂ); adunat pe site **până la 12 aprilie 2023**, adică tot după tăietura noastră de 31 dec 2022 (Î10, Î12: după ea un răspuns poate fi lipit dintr-un model); lucrarea lor spune că au șters ce au prins scris de ChatGPT, dar că nu au putut prinde tot; are și câmpurile `synthetic` / `model_name` | citit 25 dec: `huggingface.co/datasets/OpenAssistant/oasst1` (README), `arxiv.org/abs/2304.07327` (§4) |

## Sunt examene (doar pentru notare, niciodată pe rafturi)
Belebele, FLORES-200, Global PIQA, GSM8K **test**, ARC **test**, HumanEval(+), MBPP **test** și copiile lui, subiectele
oficiale EN și Bac, EC-1, R1, COD-1, PL1/PL2, fișierul de test FineWeb-2 — ale agentului `examene` și ale lui Kronos.
