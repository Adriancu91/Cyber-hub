# Proveniența programelor și a fișierelor de reguli din `biblioteca/`

| fișier | ce e | scris de | după ce |
|---|---|---|---|
| `potrivire/wikipedia_ro.tsv` | potrivirea „categorie → raft” pentru Wikipedia RO (B2) | sesiunea `biblioteca`, 24 dec 2026 | formatul din `echipa-25/e25-pachete/CATEGORII.md` §3; numele de categorii din tabelul public `category` al copiei `rowiki-20261201` |
| `potrivire/test/ruleaza.sh`, `categorii.jsonl`, `arbore.tsv`, `asteptat.tsv` | proba potrivirii pe 12 articole inventate | sesiunea `biblioteca`, 24 dec 2026 | rulează programul `raft` al lui `e25-pachete` (neschimbat) |
| `retete/discutii-en/martor/*` | martori Python ai probei B5 (indicii Reference desk, bucățile bz2, curățarea de probă, PEP-urile) | sesiunea `biblioteca`, 24 dec 2026 | formatul public al arhivelor Wikimedia (multistream + index) și `peps.python.org/api/peps.json`; doar pentru probă |
| `unelte/sita_intern/` | sita firelor `INTERN` (Î23): reguli 1–5, JSON citit de noi (RFC 8259), teste pe fire inventate | sesiunea `biblioteca`, 24 dec 2026 | formatul `fire.jsonl` din `echipa-25/e25-pachete/DISCUTII.md` §3 și rândul `verdicte` din `CITITOR.md`; fără cod luat de altundeva |
| `unelte/latex_text/` | cititorul LaTeX → text al manualelor (B6): regulile R0–R7 și R4b din `rafturi/manuale.md` §4 și §4b; comentarii, grupuri și medii după regulile publice ale limbajului TeX; JSON după RFC 8259; teste pe fragmente inventate | sesiunea `biblioteca`, 24 dec 2026 | fără cod luat de altundeva; martorul Python al probei: `retete/manuale-en/martor/proba_model.py` |
| `unelte/doc_text/` | cititorul HTML / Markdown → text (B7): regulile D0–D9 din `rafturi/programare.md` §2; etichetele, comentariile și entitățile după regulile publice ale HTML, Markdown-ul de bază, șabloanele `{{…}}` după felul în care le scrie site-ul Go; JSON după RFC 8259; 18 teste pe fragmente inventate; **25 dec:** D2c, D2d, D5c, D6b, D6c, D8b și `--fara-sabloane`, după felul în care arată paginile Sphinx (Python) și DocBook (PostgreSQL) văzute de mine; 26 de teste | sesiunea `biblioteca`, 24–25 dec 2026 | fără cod luat de altundeva |
| `unelte/alege_titluri/` | raftul ales după o listă de titluri (B8, `t3-vitale`): pagina după `id` din XML-ul arhivei, legăturile `[[…]]` din spațiul principal, potrivirea cu `rafturi.tsv`; după felul public în care arată arhivele MediaWiki și legăturile wiki; 3 teste pe fragmente inventate | sesiunea `biblioteca`, 25 dec 2026 | fără cod luat de altundeva |
| `retete/wikipedia-ro-automat/martor/natura_creatori.py` | martorul răspunsului despre cioturile Natura 2000 (`rafturi/wikipedia-ro.md` §9): bucăți bz2 după index, jurnalul de creare al arhivei | sesiunea `biblioteca`, 25 dec 2026 | doar Python standard; nu e rețetă |
| `retete/programare-en/glife-sicp.tsv` | tabelul celor 14 glife SICP (imagine → caracter) | sesiunea `biblioteca`, 24 dec 2026 | văzute de mine, cu contextul lor din carte |

Programele folosite, neschimbate: `echipa-25/e25-pachete/pachet_kronos` (`categorii`, `raft`). Fără cod luat din alte proiecte.
Martorii în Python (citirea tabelului `category`, tăierea probei la granița unui flux bz2) au rămas în afara hub-ului.
