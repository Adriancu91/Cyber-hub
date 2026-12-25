# COD.md — `desface --plin --cod pastrat`: codul rămâne în text (nota centrului 25 dec 13:03, cererea bibliotecii, Î45 c)

**De ce:** desfacerea de azi scoate `<source>` / `<syntaxhighlight>` cu tot conținutul și lasă `[…]` în locul șabloanelor de
cod (`{{LaTeX/LaTeX|code=…}}`), așa că paginile de LaTeX și de programare din Wikimanuale ies fără cod. SIMULARE pe procesor.

## Regulile (scrise de noi, după documentația publică MediaWiki a etichetelor; `src/plin.rs`, `cod_pre`, `emite_cod`)
1. **Implicit nimic nu se schimbă:** fără `--cod pastrat`, `desface --plin` iese la octet ca v4 (verificat pe Wikimanuale).
2. `<syntaxhighlight>` / `<source>`: conținutul **literă cu literă** (fără nicio desfacere: `{{`, `[[`, `''`, `|`, `<!-- -->`,
   `&amp;` rămân), ca bloc: rând nou, `` ```limba `` (din `lang=`), rândurile neschimbate (fără rândurile goale de la capete și
   fără spațiile de la sfârșitul rândurilor), `` ``` ``, rând nou. Cu `enclose="none"` sau `inline`: în rând, `` `cod` ``
   (spațiile unite); dacă are `` ` `` înăuntru: ``` `` cod `` ```. Unul `enclose="none"` pe mai multe rânduri care stă singur pe
   rândurile lui se scrie ca bloc (așa se citește pe pagină).
3. `<pre>`: bloc fără limbă; etichetele `<nowiki>` din el dispar (conținutul rămâne).
4. `<code>`: conținutul e wikitext (ca la MediaWiki) și trece prin pașii obișnuiți; în jur primește `` ` `` (spațiile de la
   capete ies în afară, fără spații dublate).
5. Un șablon necunoscut cu parametrul `code=` (sau `cod=`): valoarea lui e cod (bloc dacă are rânduri, în rând altfel; într-o
   celulă de tabel mereu în rând); `{{!}}` → `|`, `{{=}}` → `=`; dacă are alt șablon înăuntru nu ghicim (rămâne felul de azi).
   `render=` (ce iese după tipărire) nu se ia. Acoladele lăsate afară de închiderea șablonului (`{{LaTeX/LaTeX|code=\~{}}}`:
   șablonul se închide la primele `}}`, iar `}` rămâne pe pagină imediat după cod) se pun în cod cât timp codul are `{` fără pereche.
6. Comentariile și `<nowiki>` se sar la căutare: un `<source>` dintr-un comentariu dispare cu el, unul din `<nowiki>` rămâne text.
7. Numărătorile: `Desfacut::cod_bloc`, `cod_rand`, `cod_sabloane`; la `desfacere` în manifest: `… ; cod: pastrat`.

## MĂSURAT pe `rowikibooks-20261201-pages-articles-multistream.xml.bz2` (SHA-1 `f9fa53b6…`, 841 de articole)
- Fără opțiune: `articole.jsonl` `f7f6e74a…` înainte și după (la octet). Cu opțiune: `e8ae79c3…`.
- Articole schimbate **47** (toate cele care au cod în sursă); bucăți de cod în text **2.251** (767 de blocuri, 1.484 în rând,
  din care ~840 din `<code>`); `[…]` **3.984 → 3.574**; litere 2.865.492 → 2.935.383 (+2,4 %).
- Cartea de LaTeX: 40 de pagini, 32 au cod în sursă, **32 / 32** îl au acum în ieșire. LAMP: blocurile din `<pre>` au acum ```.
- Citite cu ochii: „Noțiuni elementare”, „Structura unui document”, „Importarea de imagini”, „Hyperlinkuri” (LaTeX),
  „Cascading Style Sheets (CSS)”, „Procesare paralelă de imagini”, „Instalare CentOS”; ce am găsit greșit la prima trecere
  (acolada rămasă după `\~{`, spațiile din `<code> … </code>`, `enclose="none"` pe mai multe rânduri lipit pe un rând) e reparat cu test.

## Ce rămâne (întrebări)
- **C1 (Kronos / biblioteca):** `--cod pastrat` e doar la cerere. Pentru pachetele Wikipedia rămâne felul de azi până hotărăsc
  (pe Wikipedia ar schimba articolele de programare: `<syntaxhighlight>` și `<code>`); câte articole ar atinge se numără pe TUF.
- **C2:** `render=` (rezultatul tipărit, la `LaTeX/Exemplu`) — îl lăsăm afară; dacă `biblioteca` îl vrea, se poate pune după cod.
- **C3:** rândurile care încep cu spațiu (felul vechi de cod, fără etichetă; 3.217 în Wikimanuale) rămân ca azi, fără ```.
