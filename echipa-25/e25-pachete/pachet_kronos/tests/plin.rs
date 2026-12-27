//! Desfacerea plină (runda a șaptesprezecea, `../TABELE-SABLOANE.md`): tabelele în rânduri de text, șabloanele de
//! valori desfăcute, golurile marcate, `SCHELET`. Articolele sunt inventate de noi; așteptările scrise înaintea rulării.

use pachet_kronos::plin::{self, desface_plin, GOL};
use pachet_kronos::plin_repetari;
use pachet_kronos::wikitext;

#[test]
fn tabel_simplu_in_randuri() {
    let w = "Introducere.\n{| class=\"wikitable\"\n|+ Orașe mari\n! Oraș !! Populație\n|-\n| [[București]] || {{formatnum:1716961}}\n|-\n| Cluj-Napoca || 286598\n|}\nSfârșit.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Introducere.\n\nOrașe mari\nOraș | Populație\nBucurești | 1.716.961\nCluj-Napoca | 286598\n\nSfârșit.");
    assert_eq!((d.tabele, d.tabele_complexe, d.randuri_tabel, d.goluri, d.schelet), (1, 0, 4, 0, false));
}

#[test]
fn celule_pe_randuri_separate_si_atribute() {
    let w = "{|\n! style=\"width:10%\" | Nr.\n! Nume\n|-\n| align=\"right\" | 1\n| '''Ana'''<br />(1901)\n|-\n| 2\n| Ion\n* a doua linie\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Nr. | Nume\n1 | Ana (1901)\n2 | Ion a doua linie");
}

#[test]
fn rowspan_umplut_in_jos() {
    let w = "{| class=\"wikitable\"\n! Județ !! Oraș\n|-\n| rowspan=\"2\" | Cluj || Turda\n|-\n| Dej\n|-\n| Alba || Blaj\n|}";
    assert_eq!(desface_plin(w).text, "Județ | Oraș\nCluj | Turda\nCluj | Dej\nAlba | Blaj");
}

#[test]
fn semn_de_lista_la_inceputul_randului_ramane() {
    // prima celulă „#” nu e semn de listă
    let w = "{|\n! # !! Titlu\n|-\n| 1 || Primul\n|}";
    assert_eq!(desface_plin(w).text, "# | Titlu\n1 | Primul");
}

#[test]
fn tabel_in_tabel_nu_se_desface_si_schelet() {
    let w = "'''Lista X''' e o listă.\n{|\n| a\n{|\n| b\n|}\n|}\n[[Categorie:Liste]]";
    let d = desface_plin(w);
    assert_eq!((d.tabele, d.tabele_complexe, d.schelet), (0, 1, true));
    assert_eq!(d.text, "Lista X e o listă.\n\nListe");
}

#[test]
fn sabloane_de_valori() {
    let cazuri = [
        ("Are {{formatnum:12345.6}} locuitori.", "Are 12.345,6 locuitori."),
        ("Are {{formatnum:1234}} locuitori.", "Are 1234 locuitori."),
        ("Lungimea e de {{dim|10|km}}.", "Lungimea e de 10 km."),
        ("Între {{dim|5|10|km}}.", "Între 5–10 km."),
        ("Scade sub {{convert|-20|C}} iarna.", "Scade sub −20 °C iarna."),
        ("Are {{Conversie|1500|m|ft}} înălțime.", "Are 1500 m înălțime."),
        ("Între {{convert|3|to|5|km2}} pe an.", "Între 3 la 5 km² pe an."),
        ("Născut la {{dată|1901|3|12}} la Iași.", "Născut la 12 martie 1901 la Iași."),
        ("Născut la {{Dată|2008-03-02}} la Iași.", "Născut la 2 martie 2008 la Iași."),
        ("Pe {{dts-ro|5|11|1999}} a plecat.", "Pe 5 noiembrie 1999 a plecat."),
        ("Orașul (în {{hu|Kolozsvár}}) e mare.", "Orașul (în maghiară Kolozsvár) e mare."),
        ("Numele ({{lang-en|Big Town}}) vine din engleză.", "Numele (engleză Big Town) vine din engleză."),
        ("Cuvântul {{lang|la|ab urbe}} e latinesc.", "Cuvântul ab urbe e latinesc."),
        ("Numit în {{langx|de|Hermannstadt}} pe vremuri.", "Numit în germană Hermannstadt pe vremuri."),
        ("Partidul {{Ill-wd|Q123|3=RPR}} a câștigat.", "Partidul RPR a câștigat."),
        // (așteptarea mea dintâi, `{{ill|en|The Book|Cartea}}` → „Cartea”, era greșită: al 4-lea parametru e textul afișat)
        ("Romanul {{ill|en|Cartea|The Book}} a apărut.", "Romanul Cartea a apărut."),
        ("Romanul {{ill|en|Cartea|The Book|cartea lui}} a apărut.", "Romanul cartea lui a apărut."),
        ("Cartea are {{ISBN|973-0-00000-0}} pe copertă.", "Cartea are ISBN 973-0-00000-0 pe copertă."),
        ("Satul avea {{plural|1|locuitor|locuitori|de locuitori}}.", "Satul avea 1 locuitor."),
        ("Satul avea {{plural|15|locuitor|locuitori|de locuitori}}.", "Satul avea 15 locuitori."),
        ("Satul avea {{plural|120|locuitor|locuitori|de locuitori}}.", "Satul avea 120 de locuitori."),
        ("Se află la {{coord|45|N|25|E}} pe hartă.", "Se află la 45°N 25°E pe hartă."),
        ("Varful e la {{alt|2544}} sus.", "Varful e la altitudinea de 2544 m deasupra nivelul mării sus."),
        ("Anii 1990{{snd}}2000 au fost grei.", "Anii 1990 – 2000 au fost grei."),
        // (așteptarea mea dintâi, `{{math|E = mc}}`, era greșită: cu `=` înăuntru e parametru cu nume, ca la MediaWiki)
        ("Formula {{math|1=E = mc}} e celebră.", "Formula E = mc e celebră."),
        ("Asteroidul {{mp|1999 AB|12}} trece.", "Asteroidul 1999 AB12 trece."),
        ("Pronunțat {{AFI|ˈbukureʃtʲ}} de localnici.", "Pronunțat [ˈbukureʃtʲ] de localnici."),
    ];
    for (w, t) in cazuri {
        let d = desface_plin(w);
        assert_eq!(d.text, t, "{}", w);
        assert_eq!(d.goluri, 0, "{}", w);
    }
}

#[test]
fn sabloane_fara_text_dispar_fara_gol() {
    let w = "Orașul are o istorie lungă{{sfn|Pop|2001|p=3}}{{necesită citare}}. Echipa {{flagicon|ROU}} a câștigat{{#tag:ref|o notă}}.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Orașul are o istorie lungă. Echipa  a câștigat.");
    assert_eq!(d.goluri, 0);
}

#[test]
fn sablon_necunoscut_in_fraza_lasa_gol_marcat() {
    let w = "{{Infocaseta Om\n| nume = X\n}}\n'''Ion''' {{Poreclă necunoscută}} a fost un scriitor cu {{Necunoscut|3}} cărți.\n{{Navigare}}";
    let d = desface_plin(w);
    assert_eq!(d.text, alloc_fmt(&["Ion ", GOL, " a fost un scriitor cu ", GOL, " cărți."]));
    assert_eq!(d.goluri, 2);
    assert_eq!(d.nume_goluri, vec!["Poreclă necunoscută".to_string(), "Necunoscut".to_string()]);
    // desfacerea de azi lasă fraza ciuntită, fără semn
    assert_eq!(wikitext::desface(w), "Ion  a fost un scriitor cu  cărți.");
}

fn alloc_fmt(p: &[&str]) -> String {
    p.concat()
}

#[test]
fn nume_si_bucati() {
    assert_eq!(plin::nume(" Format:date_biografice "), "Date biografice");
    assert_eq!(plin::nume("formatnum:123"), "formatnum:");
    assert_eq!(plin::nume("#if: x | y"), "#if:");
    assert_eq!(plin::numar_ro("1716961"), Some("1.716.961".to_string()));
    assert_eq!(plin::numar_ro("12,5"), None);
    let b = plin::bucati("a {{x|{{y}}}} b\n{|\n| c\n|}\n");
    assert_eq!(b.len(), 2);
    assert_eq!((b[0].fel, b[1].fel), (plin::Fel::Sablon, plin::Fel::Tabel));
}

#[test]
fn fara_tabele_si_sabloane_iese_ca_azi() {
    // pe un text fără șabloane și tabele, desfacerea plină e identică cu cea de azi
    let w = "== Istorie ==\n'''Orașul''' [[Cluj-Napoca|Cluj]] e vechi.<ref>nota</ref>\n* [[Turda]]\n[[Categorie:Orașe]]";
    assert_eq!(desface_plin(w).text, wikitext::desface(w));
}

#[test]
fn randul_jsonl_plin() {
    let d = desface_plin("A {{Necunoscut}} b.");
    assert_eq!(plin::rand_jsonl_plin("7", "T", &d), "{\"id\": \"7\", \"title\": \"T\", \"text\": \"A […] b.\", \"goluri\": 1, \"semne\": []}\n");
}

#[test]
fn gol_singur_pe_rand_dispare() {
    let w = "Text întâi.\n<center>{{Grafic necunoscut}}</center>\nText doi.";
    let d = desface_plin(w);
    assert_eq!((d.text.as_str(), d.goluri), ("Text întâi.\nText doi.", 0));
}

#[test]
fn sabloane_din_celule() {
    let w = "{|\n! Nume !! Țară !! Scor\n|-\n| {{sortname|Ion|Pop}} || {{sort|Romania|România}} || 5{{br}}(final) {{creștere}}\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Nume | Țară | Scor\nIon Pop | România | 5 (final)");
    assert_eq!((d.goluri, d.goluri_tabel), (0, 0));
    let d = desface_plin("{|\n| {{Necunoscut|x}} || b\n|}\nText cu {{Altul}} aici.");
    assert_eq!((d.goluri, d.goluri_tabel), (2, 1));
}

// ---- v3 (nota centrului 25 dec 10:06, Laboratorul M-57): stricăciunile aduse de v2. Articole inventate de noi. ----

#[test]
fn v3_fara_in_in_la_langx() {
    // „în” e al autorului; șablonul scrie doar limba (ca `{{hu|…}}`, același modul)
    let d = desface_plin("Orașul (în {{langx|hu|Szörényvár}}, în {{langx|de|Turm Severin}}) e vechi.");
    assert_eq!(d.text, "Orașul (în maghiară Szörényvár, în germană Turm Severin) e vechi.");
    let d = desface_plin("Numele, în {{langx|ru|Москва|Moskva}}, e vechi.");
    assert_eq!(d.text, "Numele, în rusă Москва, transliterat: Moskva, e vechi.");
}

#[test]
fn v3_sort_cu_text_gol_si_drapel_cu_nume() {
    // `{{sort|cheie|}}` nu afișează nimic; `{{Flag|X|name=Y}}` afișează Y — fără „Palestina Palestina”
    let w = "{|\n! Țara !! Imn\n|-\n! {{sort|Palestina|}} {{Flag|Palestina|name=Statul Palestina}}\n| Fida'i\n|-\n| {{sort|Zambia}} || Lumbanyeni\n|}";
    assert_eq!(desface_plin(w).text, "Țara | Imn\nStatul Palestina | Fida'i\nZambia | Lumbanyeni");
    let w = "{|\n! Regiune !! 2016\n|-\n| {{sort|GLOBAL|}}[[Organizația Națiunilor Unite|GLOBAL]] || 12\n|}";
    assert_eq!(desface_plin(w).text, "Regiune | 2016\nGLOBAL | 12");
}

#[test]
fn v3_coloana_de_steag_goala_iese_si_sub_doua_randuri_de_cap() {
    // capul pe două rânduri (rowspan în cap): coloanele steag / stemă, goale în toate rândurile de date, ies
    let w = "{| class=\"wikitable\"\n! rowspan=\"2\" | Drapel !! rowspan=\"2\" | Stemă !! rowspan=\"2\" | Țara !! colspan=\"2\" | Date\n|-\n! Suprafață !! Populație\n|-\n| {{flagicon|ALB}} || [[Fișier:Stema.svg|20px]] || [[Albania]] || 28.748 || 2.876.591\n|-\n| {{flagicon|AND}} || [[Fișier:Stema2.svg|20px]] || [[Andorra]] || 468 || 77.281\n|}";
    // v4: capul pe două rânduri iese pe unul singur (v3 îl scria de două ori: „Țara | Date” și „Țara | Suprafață | …”)
    assert_eq!(desface_plin(w).text, "Țara | Date Suprafață | Date Populație\nAlbania | 28.748 | 2.876.591\nAndorra | 468 | 77.281");
}

#[test]
fn v3_tabel_de_iesiri_cu_titluri_colspan() {
    // tabelele de ieșiri: două rânduri de titlu `colspan` deasupra; coloana de semne (imagini) și cea de coduri
    // (imagini) goale în toate rândurile de date → ies; rândurile nu mai încep cu o celulă goală
    let w = "{| border=\"1\"\n|-\n|colspan=\"4\"|'''Ieșiri (Nord)'''\n|-\n|colspan=\"4\"|'''București – Pitești'''\n|-\n|[[File:Semn.png|15px|Exit]]\n|km 11\n|[[Centura București]]\n|deschis 1972\n|-\n|[[File:Semn2.png|15px|Bridge]]\n|km 35\n|[[Râul Argeș]]\n|\n|}";
    // v11: pictogramele mici cu text alternativ își scriu textul, dar nu cel englezesc („Exit”, „Bridge”)
    assert_eq!(desface_plin(w).text, "Ieșiri (Nord)\nBucurești – Pitești\nkm 11 | Centura București | deschis 1972\nkm 35 | Râul Argeș");
}

#[test]
fn v3_infocaseta_ca_tabel_fara_coloana_din_mijloc_goala() {
    // titlu întins pe 3 coloane, apoi „eticheta | steag | valoare”: coloana steagului iese
    let w = "{| style=\"float:right\"\n|-\n| colspan=\"3\" | '''Satul X'''\n|-\n| Țară || {{flagicon|ROU}} || [[România]]\n|-\n| Județ || [[Fișier:Stema.svg|15px]] || [[Județul Cluj|Cluj]]\n|}";
    assert_eq!(desface_plin(w).text, "Satul X\nȚară | România\nJudeț | Cluj");
}

#[test]
fn v3_coloana_plina_doar_in_primul_rand_de_date_ramane() {
    // v2 sărea mereu primul rând; un tabel fără cap pierdea valoarea singură din primul rând
    let w = "{|\n| A || 1\n|-\n| B ||\n|-\n| C ||\n|}";
    assert_eq!(desface_plin(w).text, "A | 1\nB\nC");
    // coloana de cap pe rânduri (`!` la început de rând de date) rămâne
    let w = "{|\n! Scor\n| 16 / 100\n|-\n! Loc\n| 169\n|}";
    assert_eq!(desface_plin(w).text, "Scor | 16 / 100\nLoc | 169");
}

#[test]
fn v3_semne_mecanice() {
    use pachet_kronos::semne::semne;
    let s = semne("Orașul (în în maghiară X) și și-a.\n | km 10 | A\nB |  | C\nPalestina Palestina | 1996 [ … ] […]\n12 12 a a");
    assert_eq!((s.dublari, s.in_in, s.rand_incepe_gol, s.celula_goala, s.goluri), (3, 1, 1, 1, 1));
    // „și și-a” e o dublare de cuvânt (așa e numărată și greșeala din sursă); cifrele și literele singure nu
    let s = semne("Palestina Palestina\nși și-a");
    assert_eq!(s.dublari, 2);
}

// v4 (nota centrului 25 dec 11:55, lista cititorilor M-61): câte un test pentru fiecare pricină găsită

#[test]
fn v4_celula_doar_cu_nbsp_e_goala() {
    // caseta de început a unui turneu: coloana `&nbsp;` de despărțire iese; valoarea `colspan` rămâne
    let w = "{|\n!Campioană:\n|&nbsp;\n|colspan=\"9\"|'''{{flagicon|USA}} [[Ana Pop]]'''\n|-\n!Finalistă:\n|&nbsp;\n|colspan=\"9\"|{{flagicon|CHN}} [[Ioana Ion]]\n|}";
    assert_eq!(desface_plin(w).text, "Campioană: | Ana Pop\nFinalistă: | Ioana Ion");
    // consiliul comunal: coloana de culoare a partidului și cele patru de „componență” (doar `&nbsp;` colorat) ies
    let w = "{|\n! &nbsp;\n! Partid\n! Consilieri\n! colspan=\"4\" | Componență\n|-\n| bgcolor=\"#F5FF27\" | &nbsp;\n| [[Partidul Unu]]\n| '''4'''\n| bgcolor=\"#F5FF27\" | &nbsp;\n| bgcolor=\"#F5FF27\" | &nbsp;\n| &nbsp;\n| &nbsp;\n|-\n| bgcolor=\"#000\" | &#160;\n| [[Partidul Doi]]\n| '''1'''\n| &nbsp;\n| &nbsp;\n| &nbsp;\n| &nbsp;\n|}";
    assert_eq!(desface_plin(w).text, "Partid | Consilieri\nPartidul Unu | 4\nPartidul Doi | 1");
}

#[test]
fn v4_randul_doar_cu_rowspan_nu_mai_iese_singur() {
    // „celula dublată pe rând separat”: rândul cu `rowspan=2` singur, apoi rândul cu restul celulelor
    let w = "{|\n! Sezon\n! Echipă\n! Goluri\n|-\n|rowspan=2|[[Liga 2016-2017|2016-17]]\n|-\n|[[Fișier:Steag.svg|17px]] [[Echipa A]]\n|19\n|-\n|rowspan=2|2017-18\n|-\n|[[Echipa B]]\n|18\n|}";
    assert_eq!(desface_plin(w).text, "Sezon | Echipă | Goluri\n2016-17 | Echipa A | 19\n2017-18 | Echipa B | 18");
    // un rând `rowspan` cu alte celule rămâne cum era
    let w = "{|\n|rowspan=2|A || 1\n|-\n| 2\n|}";
    assert_eq!(desface_plin(w).text, "A | 1\nA | 2");
}

#[test]
fn v4_capul_pe_doua_randuri_iese_o_data() {
    let w = "{|\n! rowspan=\"2\" | Film\n! colspan=\"2\" | Încasări\n! rowspan=\"2\" | Buget\n|-\n! SUA\n! Extern\n|-\n| ''[[Filmul unu]]''\n| $111\n| $99\n| $40\n|}";
    assert_eq!(desface_plin(w).text, "Film | Încasări SUA | Încasări Extern | Buget\nFilmul unu | $111 | $99 | $40");
    // un singur rând de cap: neschimbat
    let w = "{|\n! A !! B\n|-\n| 1 || 2\n|}";
    assert_eq!(desface_plin(w).text, "A | B\n1 | 2");
}

#[test]
fn v4_tabelul_de_asezare_cu_o_coloana_iese_ca_text() {
    // rândul de stemă: imaginea (coloană goală) + numele și descrierea pe paragrafe
    let w = "Început.\n{|class=\"wikitable\"\n|-valign=\"top\"\n|align=\"right\"|[[Imagine:Blazon X.svg|left|130px]]\n|width=\"100%\"|'''Orașul X'''\n\n* Stema orașului X se descrie astfel: argint.\n|}\nSfârșit.";
    assert_eq!(desface_plin(w).text, "Început.\n\nOrașul X\n\n Stema orașului X se descrie astfel: argint.\n\nSfârșit.");
}

#[test]
fn v4_br_si_listele_din_celula_cu_virgula() {
    // perechile de jucători: `<br>` între nume → „, ”; steagurile scoase nu mai lasă spații duble
    let w = "{|\n! Echipa 1 !! Scor\n|-\n| '''[[Ana Pop]] {{flagicon|ROU}}<br />[[Ion Ion]]''' {{flagicon|ROU}} || 2–0\n|}";
    assert_eq!(desface_plin(w).text, "Echipa 1 | Scor\nAna Pop, Ion Ion | 2–0");
    // după punctuație sau înaintea unei continuări: spațiu, ca în v3
    let w = "{|\n! A !! B !! C\n|-\n| Text.<br>Altul || Ana<br>(1901) || Ion<br>a doua linie\n|}";
    assert_eq!(desface_plin(w).text, "A | B | C\nText. Altul | Ana (1901) | Ion a doua linie");
}

#[test]
fn v4_imaginea_cu_apostrofuri_ramase_e_celula_goala() {
    // găsit la măsura pe arhivă (prima rulare v4): `[[File:…]]'''` lăsa coloana de imagini „plină”, iar rândurile
    // începeau cu o celulă goală; cu v3 ieșea bine, cu v4 trebuie la fel
    let w = "{|\n! Imagine !! Nume\n|-\n|[[File:A.jpg|150px]]\n| Pilonul\n|-\n| style=\"text-align:center;\" |[[File:B.jpg|150px]]'''\n| Coșul\n|}";
    assert_eq!(desface_plin(w).text, "Nume\nPilonul\nCoșul");
}

#[test]
fn v4_lista_pusa_pe_doua_coloane_iese_ca_lista() {
    // un singur rând, fără cap: două coloane de listă → o singură listă, fără ` | ` la mijloc
    let w = ";Subdistricte\n{|\n| valign=\"top\" |\n* [[Dongshan, Anhui|Dongshan]]\n* [[Huaibin]]\n| valign=\"top\" |\n* [[Chaoyang]]\n* [[Quanshan]]\n|}\nDupă.";
    assert_eq!(desface_plin(w).text, "Subdistricte\n\n Dongshan\n Huaibin\n Chaoyang\n Quanshan\n\nDupă.");
}

#[test]
fn v4_ill_cu_bara_scrisa_ca_sablon() {
    // `{{ill|en|Țintă{{!}}Text|…}}`: se vede doar textul (v3 scria „Țintă|Text”)
    let d = desface_plin("A fost subordonat {{ill|en|Corpul 78 Armată (Wehrmacht){{!}}Corpului 78 Armată|LXXVIII Army Corps}} german.");
    assert_eq!(d.text, "A fost subordonat Corpului 78 Armată german.");
}

#[test]
fn v4_sabloanele_de_culoare_afiseaza_textul() {
    // titlul casetei de turneu: `[[Turneul|{{white|Turneul}}]]` (v3: rândul de titlu ieșea gol și dispărea)
    let w = "{|\n!colspan=\"12\"|<big>[[Turneul 2024|{{white|Turneul 2024}}]]</big>\n|-\n!Campion:\n|&nbsp;\n|colspan=\"9\"|[[Ana Pop]]\n|}";
    assert_eq!(desface_plin(w).text, "Turneul 2024\nCampion: | Ana Pop");
    assert_eq!(desface_plin("Text {{color|red|roșu}} aici.").text, "Text roșu aici.");
}

#[test]
fn v4_totalul_colspan_nu_umple_coloana_steagului() {
    // găsit la măsura pe arhivă: „colspan=2 | Total” peste coloanele steag + stemă nu le face pline în celelalte rânduri
    let w = "{|\n! Steag !! Stemă !! Nume !! Suprafață\n|-\n| {{flagicon|ALB}} || [[File:A.svg|20px]] || [[Albania]] || 28.748\n|-\n| colspan=\"2\" | Total\n| 50\n| 10.180.000\n|}";
    assert_eq!(desface_plin(w).text, "Nume | Suprafață\nAlbania | 28.748\nTotal | 50 | 10.180.000");
}

#[test]
fn v4_sablonul_de_culoare_inainte_de_bara_e_atribut() {
    // `| {{Culori/PSD}} | &nbsp;`: șablonul dă culoarea celulei; celula e goală, coloana iese
    let w = "{|\n! &nbsp;&nbsp;\n! Partid\n! Președinți\n|-\n| {{Politica/culori/PSD}}  | &nbsp;\n| [[Partidul Unu]] (PU)\n| '''17'''\n|}";
    assert_eq!(desface_plin(w).text, "Partid | Președinți\nPartidul Unu (PU) | 17");
}

// ---- v5 (nota centrului 25 dec 17:17): tabelele deschise de șabloane, țara din steag ----

#[test]
fn v5_caseta_de_succesiune_iese_ca_tabel() {
    // `{{s-start}}` … `{{s-end}}`: v4 pierdea caseta și lăsa „|-” singur pe rând
    let w = "Text.\n\n{{s-start}}\n{{s-off}}\n{{s-bef|before=[[Ana Pop]]}}\n{{s-ttl|title=Primar al [[Clujului]]|years=1990–1992}}\n{{s-aft|after=[[Ion Ionescu]]}}\n|-\n{{s-end}}\n\n[[Categorie:Primari]]";
    let d = desface_plin(w);
    assert_eq!(d.text, "Text.\n\nFuncții politice\nPredecesor: Ana Pop | Primar al Clujului, 1990–1992 | Succesor: Ion Ionescu\n\nPrimari");
    assert_eq!((d.tabele, d.piese_tabel, d.piese_refuzate), (1, 6, false));
}

#[test]
fn v5_caseta_cu_un_singur_rand_nu_e_tabel_de_asezare() {
    // un singur rând, fără cap, celule pe două rânduri (`<br/>`): rămâne rând de tabel, nu listă
    let w = "{{S-start}}\n{{S-bef|înainte=[[Ana]]}}\n{{S-ttl|titlu=Mitropolit|ani=1632–1653}}\n{{S-aft|după=[[Ion]]}}\n{{S-end}}";
    assert_eq!(desface_plin(w).text, "Predecesor: Ana | Mitropolit, 1632–1653 | Succesor: Ion");
}

#[test]
fn v5_switch_si_parametru_numerotat() {
    // `{{s-vac|re}}` → „Recreat” (#switch), `{{s-new|partid}}` → „Partid politic nou”
    let w = "{{s-start}}\n{{s-new|partid}}\n{{s-ttl|title=Lider|years=2001}}\n{{s-vac|re}}\n|-\n{{s-bef|before=[[Ana]]}}\n{{s-ttl|title=Lider|years=2002}}\n{{s-aft|after=[[Ion]]}}\n{{s-end}}";
    assert_eq!(desface_plin(w).text, "Partid politic nou | Lider, 2001 | Recreat\nPredecesor: Ana | Lider, 2002 | Succesor: Ion");
    // un singur rând fără „etichetă:” (galerie, listă pe coloane): ca la v4, celulele ies ca text
    let w = "{{s-start}}\n{{s-new|partid}}\n{{s-ttl|title=Lider|years=2001}}\n{{s-vac|re}}\n{{s-end}}";
    assert_eq!(desface_plin(w).text, "Partid politic nou\nLider\n2001\nRecreat");
}

#[test]
fn v5_tabel_deschis_de_sablon_si_inchis_de_mana() {
    // tabelul comunelor dintr-un canton: capul e în șablon, rândurile și `|}` în articol (v4: „| align=… |” ca text)
    let w = "== Comune ==\n\n{{Début tableau des communes d'un canton français}}\n|-\n| [[Albert]] || align=\"right\" | 1&nbsp;200 || align=\"right\" | 80300 || align=\"right\" | 80016\n|}\nSfârșit.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Comune \n\nComune | Populație (1999) | Cod poștal | Cod, INSEE\nAlbert | 1\u{a0}200 | 80300 | 80016\n\nSfârșit.");
}

#[test]
fn v5_tabel_neinchis_dupa_punere_ramane_ca_la_v4() {
    // `{{S-start}}` fără `{{S-end}}` și fără `|}`: punerea ar lăsa un tabel deschis → articolul rămâne ca înainte
    let w = "Text.\n{{S-start}}\n{{S-bef|before=[[Ana]]}}\nAlt text.";
    let d = desface_plin(w);
    assert!(d.piese_refuzate && d.piese_tabel == 0);
    assert_eq!(d.text, "Text.\n\nAlt text.");
}

#[test]
fn v5_randurile_de_marcaj_ramase_singure_ies() {
    // `|-` și `|}` rămase în afara oricărui tabel (o casetă ruptă în sursă) nu ajung în text
    let d = desface_plin("Text.\n|-\n|}\nAlt text.");
    assert_eq!((d.text.as_str(), d.resturi_tabel), ("Text.\nAlt text.", 2));
}

#[test]
fn v5_steagul_singur_in_celula_scrie_tara() {
    // coloana „Țara” doar cu steaguri: v4 o scotea (goală) și se pierdea țara; acum textul alternativ al steagului
    let w = "{|\n! Jucătoare !! Țara !! Scor\n|-\n| [[Ana Pop]] || {{flagicon|ROU}} || 6–3\n|-\n| [[Eva Kun]] || {{flagicon|HUN}} || 4–6\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Jucătoare | Țara | Scor\nAna Pop | România | 6–3\nEva Kun | Ungaria | 4–6");
    assert_eq!(d.steaguri, 2);
    assert_eq!(plin::tara("ROU"), Some("România"));
}

#[test]
fn v5_steagul_langa_numele_tarii_nu_dubleaza() {
    // numele țării e deja în rând (`{{flagicon|ALB}} || [[Albania]]`): celula steagului rămâne goală, coloana iese
    let w = "{|\n! Steag !! Țara\n|-\n| {{flagicon|ALB}} || [[Albania]]\n|-\n| {{flagicon|AND}} || [[Andorra]]\n|}";
    assert_eq!(desface_plin(w).text, "Țara\nAlbania\nAndorra");
    // steagul lângă alt text în aceeași celulă: dispare ca la v4
    assert_eq!(desface_plin("{|\n! Oraș\n|-\n| {{flagicon|FRA}} [[Paris]]\n|}").text, "Oraș\nParis");
}

#[test]
fn v5_drapel_afiseaza_numele() {
    // `{{Drapel|X}}` (ținta lui `{{Flag}}`) afișează `[[alias|X]]`: v4 îl punea printre cele fără text
    assert_eq!(desface_plin("Echipa {{Drapel|România}} a câștigat.").text, "Echipa România a câștigat.");
}

#[test]
fn v5_tabel_din_piese_cu_randuri_din_alt_sablon_ramane_ca_la_v4() {
    // capul din piesă, rândurile din `{{Echipă de fotbal jucător|…}}` (șablon de rânduri pe care nu-l punem): v5 ar scrie
    // doar capul cu golurile lipite de el → articolul rămâne ca la v4
    let w = "{{S-start}}\n{{Echipă de fotbal jucător|nr=1|nat=ROU|nume=[[Ana]]}}\n{{S-end}}\nText.";
    let d = desface_plin(w);
    assert!(d.piese_refuzate);
    assert_eq!(d.text, "Text.");
}

// --- v6 (nota centrului 25 dec 22:01, eșantionul v4: „valoare / bucată dublată”) ---

#[test]
fn v6_elementul_repetat_din_enumerare_ramane_din_v8() {
    // v6 scotea a doua copie; v8 (regresia habitatelor, nota centrului 26 dec 08:40): rămâne, sursa n-are de prisos
    let w = "Situl conține 4 habitate naturale: ''Păduri de fag din Apenini cu Taxus'', ''Pajiști uscate pe substraturi calcaroase (Festuco-Brometalia)'', ''Peșteri inaccesibile publicului larg'', ''Pajiști uscate pe substraturi calcaroase (Festuco-Brometalia)''.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Situl conține 4 habitate naturale: Păduri de fag din Apenini cu Taxus, Pajiști uscate pe substraturi calcaroase (Festuco-Brometalia), Peșteri inaccesibile publicului larg, Pajiști uscate pe substraturi calcaroase (Festuco-Brometalia).");
    assert_eq!(d.repetari.enumerari, 0);
    assert_eq!(desface_plin("Culorile: roșu, alb, roșu, albastru.").text, "Culorile: roșu, alb, roșu, albastru.");
}

#[test]
fn v6_bucata_lipita_de_ea_insasi_iese() {
    // `{{ISBN|x}}` urmat de același ISBN scris de mână, cu spațiu de nedespărțire
    let w = "* Carte. 2007. {{ISBN|978-80-86078-67-0}}[[International Standard Book Number|ISBN]]&nbsp;[[Special:BookSources/978-80-86078-67-0|978-80-86078-67-0]]";
    let d = desface_plin(w);
    assert_eq!(d.text, "Carte. 2007. ISBN 978-80-86078-67-0");
    assert_eq!(d.repetari.lipite, 1);
    // „S S” cu spațiu, S cu cel puțin patru cuvinte diferite
    assert_eq!(desface_plin("A fost numit Consiliul Național de Gestiune Consiliul Național de Gestiune al Apelor.").text, "A fost numit Consiliul Național de Gestiune al Apelor.");
    // două cuvinte fără cifră: rămâne (poate fi un nume adevărat)
    assert_eq!(desface_plin("A fost numit Consiliul Național Consiliul Național.").repetari.lipite, 0);
    // repetările scurte (sub 12 litere) rămân: nume adevărate
    assert_eq!(desface_plin("Filmul ''La La Land'' și piesa ''Bang Bang''.").text, "Filmul La La Land și piesa Bang Bang.");
    // celulele de tabel nu se ating
    assert_eq!(desface_plin("{|\n! A !! B\n|-\n| Universitatea Babeș || Universitatea Babeș\n|}").text, "A | B\nUniversitatea Babeș | Universitatea Babeș");
}

#[test]
fn v6_categoria_scrisa_de_doua_ori_se_afiseaza_o_data() {
    // aceeași categorie (o dată cu numele englez al spațiului, o dată cu cheie de ordonare) scrisă de două ori în sursă
    // (v7: exemplul era `Articles with hCards`, care acum iese ca categorie de urmărire; aceeași regulă, alt nume)
    let w = "[[Category:Cântărețe române]]\n[[Categorie:Cântărețe_române|Ana]]\n'''Ana''' este cântăreață.\n[[Categorie:Cântăreți]]";
    let d = desface_plin(w);
    assert_eq!(d.text, "Cântărețe române\nAna este cântăreață.\nCântăreți");
    assert_eq!(d.repetari.categorii, 1);
    // `[[:Categorie:X]]` e o legătură, nu o categorie: rămâne
    assert_eq!(desface_plin("Vezi [[:Categorie:Râuri]] și [[:Categorie:Râuri]].").text, "Vezi Categorie:Râuri și Categorie:Râuri.");
}

#[test]
fn v6_randurile_repetate_raman() {
    // refrenul unei poezii / al unui imn și piesele cu același nume pe un disc sunt adevărate: rămân
    let w = "<poem>\nCântă-n zori o ciocârlie lină.\nCântă-n zori o ciocârlie lină.\n</poem>";
    let d = desface_plin(w);
    assert_eq!(d.text.matches("Cântă-n zori o ciocârlie lină.").count(), 2);
    assert_eq!(d.repetari, Default::default());
}

#[test]
fn v6_randurile_cu_goluri_nu_se_ating() {
    // un rând cu `[…]` nu iese și nu se scurtează (ordinea și numărul golurilor rămân)
    let w = "Rând cu {{Șablon necunoscut}} gol, foarte lung aici.\nRând cu {{Șablon necunoscut}} gol, foarte lung aici.";
    let d = desface_plin(w);
    assert_eq!(d.text.matches(GOL).count(), 2);
    assert_eq!(d.repetari, Default::default());
}

#[test]
fn v6_capul_intins_peste_coloane_se_scrie_o_data() {
    // „Clasament” peste 6 coloane, cu alt rând de cap sub el: o dată, cu „:”, nu în fața fiecărei coloane
    let w = "{|\n! rowspan=2 | Ani\n! colspan=4 | Clasament\n|-\n! Câștigător !! Puncte !! Locul 2 !! Puncte\n|-\n| 1930 || Italia || 11 || Austria || 10\n|}";
    assert_eq!(desface_plin(w).text, "Ani | Clasament: Câștigător | Puncte | Locul 2 | Puncte\n1930 | Italia | 11 | Austria | 10");
    // peste 2 coloane rămâne ca la v4 („Încasări Statele Unite | Încasări Extern”)
    let w2 = "{|\n! rowspan=2 | Film\n! colspan=2 | Încasări\n|-\n! Statele Unite !! Extern\n|-\n| X || 1 || 2\n|}";
    assert_eq!(desface_plin(w2).text, "Film | Încasări Statele Unite | Încasări Extern\nX | 1 | 2");
}

#[test]
fn v6_echipa_nationala_cu_steag() {
    // `{{fb|X}}` afișează steagul și numele echipei (țara); cheia de țară trece prin „Country data …”
    let w = "{|\n! Ani !! Câștigător\n|-\n| 1930 || '''{{fb|Italia|1861}}'''\n|-\n| 1932 || {{fb|AUT}}\n|}";
    assert_eq!(desface_plin(w).text, "Ani | Câștigător\n1930 | Italia\n1932 | Austria");
    assert_eq!(desface_plin("Locul doi: {{fb|ROU|name=România U21}}.").text, "Locul doi: România U21.");
    // cheie necunoscută: gol, ca până acum
    assert_eq!(desface_plin("Locul doi: {{fb|QQQX}}.").text, alloc_gol("Locul doi: ", "."));
    assert_eq!(desface_plin("{{FlagIOCteam|ROU|2016}} a câștigat.").text, "România (ROU) a câștigat.");
}

fn alloc_gol(a: &str, b: &str) -> String {
    format!("{}{}{}", a, GOL, b)
}

#[test]
fn v6_atributul_nowrap_nu_ajunge_in_text() {
    let w = "{|\n! An !! Pilot\n|-\n| 1951\n|nowrap|{{flagicon|ARG}} [[Juan Manuel Fangio]]\n|-\n| 1982\n| NOWRAP | [[Keke Rosberg]]\n|}";
    assert_eq!(desface_plin(w).text, "An | Pilot\n1951 | Juan Manuel Fangio\n1982 | Keke Rosberg");
}

#[test]
fn v6_exponentul_si_nobreak() {
    assert_eq!(desface_plin("O sală de 5&nbsp;000&nbsp;m{{s|2}}.").text, "O sală de 5\u{a0}000\u{a0}m2.");
    assert_eq!(desface_plin("Câștigătoarea {{nobreak|[[Liga I|Ligii]]}}.").text, "Câștigătoarea Ligii.");
}

#[test]
fn v6_capul_intins_cu_coloane_fara_nume_ramane_ca_la_v4() {
    // sub „Clasament” sunt doar steaguri (imagini): coloanele n-au alt nume, deci fiecare rămâne „Clasament”, ca la v4
    let w = "{|\n! rowspan=2 | An\n! colspan=3 | Clasament\n|-\n! [[Fișier:A.svg|20px]] !! [[Fișier:B.svg|20px]] !! [[Fișier:C.svg|20px]]\n|-\n| 1994 || 1 || 2 || 3\n|}";
    assert_eq!(desface_plin(w).text, "An | Clasament | Clasament | Clasament\n1994 | 1 | 2 | 3");
}

#[test]
fn v6_repetarile_adevarate_raman() {
    // subspeciile, numele și înșiruirile de rudenie se repetă cu adevărat
    for t in [
        "România clocește subspecia Nucifraga caryocatactes caryocatactes.",
        "Consul în 539: Flavius Strategius Apio Strategius Apio.",
        "John Wark = tatăl tatălui mamei tatălui mamei mamei prințului.",
        "De la gradul de locotenent la gradul de locotenent-major după doi ani.",
    ] {
        assert_eq!(desface_plin(t).text, t);
    }
    // înșiruire de perechi (premiu, om): repetarea premiului e adevărată
    let p = "Nominalizări: cel mai bun actor tânăr într-un film dramatic, Andrew Knott, cel mai bun actor tânăr într-un film dramatic, Heydon Prowse.";
    assert_eq!(desface_plin(p).text, p);
    // a doua copie a unei bucăți lungi cu patru cuvinte diferite iese
    assert_eq!(desface_plin("Totul e la latitudinea ministerului de interne. la latitudinea ministerului de interne.").text, "Totul e la latitudinea ministerului de interne.");
    assert_eq!(desface_plin("Piesa Acrylic Impasto Techniques Now Acrylic Impasto Techniques Now apare.").text, "Piesa Acrylic Impasto Techniques Now apare.");
}

// ---- plin v7 (lista „altele” din eșantionul v4, M-68; `../SEMNE.md` §8). Articole inventate de noi.

#[test]
fn v7_categoriile_de_urmarire_in_engleza_ies() {
    // în fruntea articolului (cum le pun traducerile) și printre celelalte; cele românești (și una „Pages” în română) rămân
    let w = "[[Category:Articles with hCards]]\n\n'''Ana''' este cântăreață.\n[[Categorie:Cântăreți]]\n[[Categorie:Webarchive template wayback links]]\n[[Category:CS1 German-language sources (de)]]\n[[Categorie:Pagini cu traduceri nerevizuite]]\n[[Categorie:Living people]]";
    let d = desface_plin(w);
    // (din v9 iese și „Pagini cu traduceri nerevizuite”, categorie ascunsă: `v9_categoriile_ascunse_ies`)
    assert_eq!(d.text, "Ana este cântăreață.\nCântăreți");
    assert_eq!((d.repetari.urmarire, d.repetari.categorii, d.repetari.ascunse), (4, 0, 1));
    // un nume care doar seamănă („Articolele …”, „Pages” la mijloc) nu iese; legătura `[[:Category:…]]` nu e categorie
    let d = desface_plin("Text.\n[[Categorie:Articolele lui Ion]]\n[[Categorie:Romane Pages ale lui X]]");
    assert_eq!(d.text, "Text.\nArticolele lui Ion\nRomane Pages ale lui X");
    assert_eq!(desface_plin("Vezi [[:Category:Articles with hCards]].").text, "Vezi Category:Articles with hCards.");
}

#[test]
fn v7_capul_tabelului_de_rezultate() {
    // `{| {{AchievementTable|…}}`: capul vine din șablon (pagina „Format:AchievementTable”), cu `Event=yes` și fără
    let w = "==Realizări==\n{| {{AchievementTable|width=auto|Event=yes}}\n|-\n|2012\n|Campionatul Mondial de Juniori\n|[[Barcelona]], [[Spania]]\n|26\n|100 m garduri\n|14,03\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Realizări\n\nAn | Competiție | Locație | Loc | Eveniment | Note\n2012 | Campionatul Mondial de Juniori | Barcelona, Spania | 26 | 100 m garduri | 14,03");
    let w = "{| {{AchievementTable}}\n|-\n|1968\n|Jocurile Olimpice\n|Ciudad de México\n|17\n|6,14\n|}";
    assert_eq!(desface_plin(w).text, "An | Competiție | Locație | Loc | Note\n1968 | Jocurile Olimpice | Ciudad de México | 17 | 6,14");
    // alt șablon după `{|` (doar atribute) rămâne ca înainte
    let w = "{| {{Altceva|x}}\n|-\n| a || b\n|}";
    assert_eq!(desface_plin(w).text, wikitext_plin_fara_piese(w));
}

fn wikitext_plin_fara_piese(w: &str) -> String {
    // aceeași desfacere, cu șablonul scos de mână: ce făcea și v6
    desface_plin(&w.replace("{{Altceva|x}}", "")).text
}

#[test]
fn v7_entitatile_html_cu_nume() {
    let d = desface_plin("Frecvența Δ&nu;<sub>Cs</sub> și densitatea &rho;; x &isin; A, &Sigma; &phi; &sup2; &Icirc;n.");
    assert_eq!(d.text, "Frecvența ΔνCs și densitatea ρ; x ∈ A, Σ φ ² În.");
    // scrisă de două ori în sursă (`&amp;phi;`): pagina arată `&phi;`, deci și textul; un nume necunoscut rămâne
    assert_eq!(desface_plin("A &amp;phi; B &mbsp; C").text, "A &phi; B &mbsp; C");
    // desfacerea de azi (forma W2) rămâne neschimbată
    assert_eq!(wikitext::desface("densitatea &rho;"), "densitatea &rho;");
}

#[test]
fn v7_afi_cu_codul_limbii() {
    let d = desface_plin("'''Giorgio''' {{AFI|it|ˈdʒordʒo|lang}}, {{AFI|de|mɔˈʁoːdɐ|lang}}; legiunea {{IPA|nl|ˈvlaːms|pron}}.");
    assert_eq!(d.text, "Giorgio [ˈdʒordʒo], [mɔˈʁoːdɐ]; legiunea [ˈvlaːms].");
    // ca înainte: un parametru, cod + transcriere, transcriere + gol, fișierul audio al patrulea
    assert_eq!(desface_plin("{{AFI|ˈbukureʃtʲ}}").text, "[ˈbukureʃtʲ]");
    assert_eq!(desface_plin("{{AFI|fr|fʁɑ̃s}}").text, "[fʁɑ̃s]");
    assert_eq!(desface_plin("{{AFI|ja|nʲi|}}").text, "[nʲi]");
    assert_eq!(desface_plin("{{AFI|pt|aˈiʁtõ|br|a.ogg}}").text, "[aˈiʁtõ]");
}

#[test]
fn v7_tba_in_celula() {
    let w = "{|\n! An !! Film\n|-\n| {{TBA}} || Cal\n|-\n| {{TBA|2027}} || Râu\n|}";
    assert_eq!(desface_plin(w).text, "An | Film\nVa fi anunțat | Cal\n2027 | Râu");
}

#[test]
fn v7_golul_nu_inchide_legatura() {
    // un șablon necunoscut chiar înainte de `]]` într-o imagine: imaginea dispare toată, fără `]` rămas
    let w = "A.\n[[Fișier:X.png|thumb|Harta\n{{necunoscut|#7e5791|Țări (2)}}]]\nB.";
    let d = desface_plin(w);
    assert_eq!(d.text, "A.\n\nB.");
    // în text, golul rămâne; o legătură externă cu un șablon necunoscut în titlu: doar titlul, cu golul
    let d = desface_plin("Vezi [[Ion|Ion {{necunoscut}}]] și [https://exemplu.ro Pagina {{necunoscut}}].");
    assert_eq!(d.text, "Vezi Ion […] și Pagina […].");
    // `{{legendă|culoare|text}}` (numele românesc) → textul
    assert_eq!(desface_plin("Harta: {{legendă|#003399|Țări cu euro}}.").text, "Harta: Țări cu euro.");
}

// ---- plin v8 (nota centrului 26 dec 08:40, M-69: regresia habitatelor din v6). Articole inventate de noi, după forma
// listelor Natura 2000 din arhivă (același nume românesc la două habitate diferite, unul fiind varianta prioritară „(* …)”).

#[test]
fn v8_habitatele_cu_acelasi_nume_raman_toate() {
    let h = "Pajiști uscate seminaturale pe substraturi calcaroase (Festuco-Brometalia) (* situri importante pentru orhidee)";
    // alăturate (le scotea regula 2, „S S”)
    let w = format!("Aria conține 4 habitate naturale: ''Turbării active'', ''{h}'', ''{h}'', ''Peșteri inaccesibile publicului''.");
    let d = desface_plin(&w);
    assert_eq!(d.text, format!("Aria conține 4 habitate naturale: Turbării active, {h}, {h}, Peșteri inaccesibile publicului."));
    assert_eq!((d.repetari.lipite, d.repetari.enumerari), (0, 0));
    // despărțite (le scotea regula 3)
    let w = format!("Aria conține 5 habitate naturale: ''Liziere de ierburi înalte hidrofile'', ''{h}'', ''Păduri de Castanea sativa'', ''Peșteri inaccesibile publicului'', ''{h}''.");
    let d = desface_plin(&w);
    assert_eq!(d.text.matches(h).count(), 2);
    assert_eq!(d.text.matches(", ").count(), 4);
    // unul cu „(* …)”, altul fără: amândouă rămân, cum erau
    let fara = "Pajiști uscate seminaturale pe substraturi calcaroase (Festuco-Brometalia)";
    let w = format!("Aria conține 4 habitate naturale: ''Turbării active'', ''{fara}'', ''{h}'', ''Peșteri inaccesibile publicului''.");
    assert_eq!(desface_plin(&w).text, format!("Aria conține 4 habitate naturale: Turbării active, {fara}, {h}, Peșteri inaccesibile publicului."));
}

#[test]
fn v8_bucata_lipita_nu_trece_peste_virgula() {
    // „S S” cu S peste granița dintre elemente: regula 2 scotea un habitat diferit
    let w = "Aria conține 3 habitate naturale: ''Pășuni din zone de pădure fino-scandinave'', ''Pajiști din zone de pădure fino-scandinave'', ''Pajiști uscate''.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Aria conține 3 habitate naturale: Pășuni din zone de pădure fino-scandinave, Pajiști din zone de pădure fino-scandinave, Pajiști uscate.");
    assert_eq!(d.repetari.lipite, 0);
    // ce repara v6 rămâne reparat (fără virgulă în bucată)
    assert_eq!(desface_plin("A fost numit Consiliul Național de Gestiune Consiliul Național de Gestiune al Apelor.").text, "A fost numit Consiliul Național de Gestiune al Apelor.");
}

// ---- plin v9 (nota centrului 26 dec 07:07, punctele 1–2): `{{dbio}}` / `{{este}}` din categoriile paginii, categoriile
// ascunse scoase. Articole inventate de noi.

fn prima(d: &plin::Desfacut) -> &str {
    d.text.split('\n').next().unwrap()
}

#[test]
fn v9_dbio_si_este_din_categorii() {
    let cat = "\n[[Categorie:Nașteri în 1998]]\n[[Categorie:Nașteri pe 10 iulie]]\n[[Categorie:Actrițe române]]";
    let d = desface_plin(&format!("'''Ana Pop''' ({{{{dbio}}}}) {{{{este}}}} o actriță.{cat}"));
    assert_eq!(prima(&d), "Ana Pop (n. 10 iulie 1998) este o actriță.");
    assert!(d.text.ends_with("Actrițe române"));
    assert_eq!((d.goluri, d.biografii.dbio_puse, d.biografii.este, d.biografii.a_fost), (0, 1, 1, 0));
    // cu moartea: „a fost” și a doua dată
    let mort = format!("{cat}\n[[Categorie:Decese în 2023]]\n[[Categorie:Decese pe 31 iulie]]");
    let d = desface_plin(&format!("'''Ana Pop''' ({{{{Date biografice}}}}) {{{{Este}}}} o actriță.{mort}"));
    assert_eq!(prima(&d), "Ana Pop (n. 10 iulie 1998\u{a0}– d. 31 iulie 2023) a fost o actriță.");
    assert_eq!(d.biografii.a_fost, 1);
}

#[test]
fn v9_dbio_fara_toate_datele_scoate_paranteza() {
    // doar anul nașterii: paranteza iese cu totul
    let d = desface_plin("'''Ion Pop''' ({{dbio}}) {{este}} un poet.\n[[Categorie:Nașteri în 1950]]");
    assert_eq!(prima(&d), "Ion Pop este un poet.");
    assert_eq!((d.goluri, d.biografii.dbio_scoase, d.biografii.paranteze_scoase), (0, 1, 1));
    // mort, fără ziua morții: tot iese; „a fost” rămâne (are „Decese …”)
    let d = desface_plin("'''Ion Pop''' ({{dbio}}), poet, {{este}} cunoscut.\n[[Categorie:Nașteri în 1950]]\n[[Categorie:Nașteri pe 2 mai]]\n[[Categorie:Decese în 2001]]");
    assert_eq!(prima(&d), "Ion Pop, poet, a fost cunoscut.");
    // nu stă singur între paranteze: iese șablonul cu despărțitorul lui, paranteza rămâne
    let d = desface_plin("'''Ion Pop''' ({{dbio}}; pseudonim Ionel) e poet.");
    assert_eq!(prima(&d), "Ion Pop (pseudonim Ionel) e poet.");
    assert_eq!(d.biografii.paranteze_scoase, 0);
    let d = desface_plin("'''Ana''' (născută Roitman, {{dbio}}) e poetă.");
    assert_eq!(prima(&d), "Ana (născută Roitman) e poetă.");
    // cu trimiteri după șablon și cu îngroșarea înaintea lui
    let d = desface_plin("'''Ana''' (născută '''Roitman;''' {{dbio}}<ref>Sursa.</ref><ref name=\"b\"/>) e poetă.");
    assert_eq!(prima(&d), "Ana (născută Roitman) e poetă.");
    // în afara parantezelor: doar șablonul
    let d = desface_plin("'''Ana''', cu numele Roitman, {{dbio}} e poetă.");
    assert_eq!(prima(&d), "Ana, cu numele Roitman, e poetă.");
}

#[test]
fn v9_dbio_cu_parametrii_paginii_si_cu_q() {
    let w = "'''Ion''' ({{Date biografice|[[1 iunie]] [[1918]]|[[București]], [[România]]|[[10 septembrie]] [[2007]]|[[Paris]], [[Franța]]}}) a fost pictor.";
    assert_eq!(prima(&desface_plin(w)), "Ion (n. 1 iunie 1918, București, România\u{a0}– d. 10 septembrie 2007, Paris, Franța) a fost pictor.");
    // `q=`: alt element Wikidata, rămâne gol ca înainte
    let d = desface_plin("'''Ion''' ({{dbio|q=Q42}}) {{este|q=Q42}} pictor.");
    assert_eq!(d.goluri, 2);
}

#[test]
fn v9_categoriile_ascunse_ies() {
    let d = desface_plin("Text.\n[[Categorie:Actori americani]]\n[[Categorie:Articole despre actori și regizori create automat]]\n[[Categorie:Pagini cu traduceri nerevizuite]]");
    assert_eq!(d.text, "Text.\nActori americani");
    assert_eq!(d.repetari.ascunse, 2);
    assert!(plin_repetari::e_categorie_ascunsa("Articole despre sportivi create automat"));
    assert!(!plin_repetari::e_categorie_ascunsa("Actori americani"));
}

// ---- plin v10 (Î50 i de la bibliotecă, nota centrului 26 dec 07:07, punctul 4): doar desfacerea plină. Inventate de noi.

#[test]
fn v10_legatura_externa_fara_eticheta_devine_adresa() {
    let w = "Conform [http://exemplu.ro/raport], cifrele cresc. Vezi pe situl lor: [https://exemplu.org/a?b=1 ].";
    let d = desface_plin(w);
    assert_eq!(d.text, "Conform http://exemplu.ro/raport, cifrele cresc. Vezi pe situl lor: https://exemplu.org/a?b=1.");
    assert_eq!(d.adrese, 2);
    // cu etichetă: doar eticheta, ca înainte
    assert_eq!(desface_plin("Vezi [http://exemplu.ro situl oficial].").text, "Vezi situl oficial.");
    // e-mailul nu se scrie în text
    let d = desface_plin("Scrieți la [mailto:cineva@exemplu.ro].");
    assert_eq!((d.text.as_str(), d.adrese), ("Scrieți la .", 0));
    // desfacerea veche rămâne la octet: legătura fără etichetă dispare
    assert_eq!(wikitext::desface(w), "Conform , cifrele cresc. Vezi pe situl lor: .");
}

#[test]
fn v10_adresa_spre_un_utilizator_devine_nume() {
    // pagina, discuția sau contribuțiile unui om (și scrise cu %XX): nu se scrie adresa, ci semnul pentru cititor
    let w = "Vezi [http://ro.wikipedia.org/wiki/Utilizator:Exemplu], [http://ro.wikipedia.org/w/index.php?title=Discu%C5%A3ie_Utilizator%3AExemplu&diff=1] și [http://ro.wikipedia.org/wiki/Special:Contributions/192.0.2.15].";
    let d = desface_plin(w);
    assert_eq!(d.text, "Vezi [NUME], [NUME] și [NUME].");
    assert_eq!((d.adrese, d.adrese_oameni), (0, 3));
    // jurnalul cu `user=` gol nu duce la un om; o adresă cu un IP de server rămâne
    let d = desface_plin("Jurnal: [http://exemplu.org/index.php?title=Special%3ALog&type=block&user=&page=]; copie [http://192.0.2.1/search?q=x].");
    assert_eq!(d.text, "Jurnal: http://exemplu.org/index.php?title=Special%3ALog&type=block&user=&page=; copie http://192.0.2.1/search?q=x.");
    assert!(wikitext::adresa_de_utilizator("https://exemplu.org/x?action=log&user=Cineva"));
    assert!(!wikitext::adresa_de_utilizator("https://ro.wikipedia.org/wiki/Utilizare_casnic%C4%83"));
}

#[test]
fn v10_mw_wmf_voy_nu_sunt_limbi() {
    let w = "Citiți [[mw:Help:Formatting|ajutorul despre formatare]], [[wmf:Privacy policy|politica]] și [[voy:Brașov]]. [[en:Brașov]]";
    let d = desface_plin(w);
    assert_eq!(d.text, "Citiți ajutorul despre formatare, politica și voy:Brașov.");
    assert_eq!(d.alte_proiecte, 3);
    // desfacerea veche: dispar ca legăturile spre alte limbi
    assert_eq!(wikitext::desface(w), "Citiți ,  și .");
}

#[test]
fn v10_f_tl_si_ill2() {
    let d = desface_plin("Puneți {{f|Ciot}} sau {{tl|Citat web|url}} în articol; {{Format:T1|subst=da|Bun venit}}.");
    assert_eq!(d.text, "Puneți {{Ciot}} sau {{Citat web|url}} în articol; {{subst:Bun venit}}.");
    assert_eq!((d.sabloane_f, d.goluri), (3, 0));
    let d = desface_plin("Ea a jucat cu {{ill2|Ion Pop|en|John Pop|fr}} și {{ill2|Ana{{!}}Ana Ionescu|de}}.");
    assert_eq!(d.text, "Ea a jucat cu Ion Pop și Ana Ionescu.");
    assert_eq!((d.ill2, d.goluri), (2, 0));
}

// ---- plin v11 (cele 47 de texte neatinse de v7, M-70: tabelele de traseu fără cap). Inventate de noi.

#[test]
fn v11_pictograma_cu_text_alternativ_in_celula() {
    let w = "{| border=\"1\"\n|-\n|[[Fișier:Iesire.svg|30px|Ieșire]] 4 - Satu Nou\n|Localități: Satu Nou, Valea Mare.\n|DJ101\n|-\n|[[File:Nod.svg|30px|Intersecție]]\n|Nod între A9 și A10.\n|A9\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Ieșire 4 - Satu Nou | Localități: Satu Nou, Valea Mare. | DJ101\nIntersecție | Nod între A9 și A10. | A9");
    assert_eq!(d.pictograme, 2);
    // o imagine mare (fotografie, 200px) sau fără text alternativ nu aduce text; textul deja scris în celulă nu se repetă
    let w = "{|\n|-\n|[[Fișier:Pod.jpg|200px|Podul vechi]] Podul\n|[[Fișier:Steag.svg|20px|Moldova]] [[Moldova]]\n|[[Fișier:Popas.png|30px]] Popas\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Podul | Moldova | Popas");
    assert_eq!(d.pictograme, 0);
    // `alt=` are întâietate; în afara tabelelor nimic nu se schimbă
    assert_eq!(desface_plin("{|\n|-\n|[[File:X.svg|x24px|alt=Gară|Stația]] Ploiești\n|}").text, "Gară Ploiești");
    // un simbol singur spune ceva (codul rășinii), punctuația nu
    assert_eq!(desface_plin("{|\n! Cod !! Folosire\n|-\n|[[Fișier:Cod1.svg|50x50px|♳]]\n|Sticle.\n|-\n|[[Fișier:Cod2.svg|50x50px|-]]\n|Pungi.\n|}").text, "Cod | Folosire\n♳ | Sticle.\n | Pungi.");
    assert_eq!(desface_plin("Text [[Fișier:Iesire.svg|30px|Ieșire]] aici.").text, desface_plin("Text  aici.").text);
    // sigla / stema lângă nume, textul englezesc, eticheta de cap întinsă peste rânduri: nimic
    let w = "{|\n! rowspan=2 | [[Fișier:C.svg|19px|Concurenți]]\n| Ion\n|-\n| Ana\n|-\n|[[Fișier:Stema.svg|30px|Coat of arms of Canillo]] Canillo\n|-\n|[[Fișier:Sus.svg|10px|alt=Unchanged]] 4\n|-\n|[[Fișier:M.svg|20px|Medalie de aur]] Ion Pop\n|}";
    let d = desface_plin(w);
    // (tabelul are o celulă `!`, deci celula goală din față își ține locul, ca în v10)
    assert_eq!(d.text, "| Ion\n | Ana\nCanillo\n4\nMedalie de aur Ion Pop");
    assert_eq!(d.pictograme, 1);
    // două desene ale aceleiași cifre lipite: cifra o dată; textul scris deja ca un cuvânt în celulă: nimic
    let d = desface_plin("{|\n|-\n|[[File:S6a.svg|30px|border|6]][[File:S6b.svg|30px|border|6]]\n|[[File:S7.svg|30px|7]] 7\n|}");
    assert_eq!((d.text.as_str(), d.pictograme), ("6 | 7", 1));
}

#[test]
fn v11_tabel_fara_cap_fara_celule_goale_si_randuri_repetate() {
    // fără cap: celula goală din față nu mai lasă „ | ”; rândul scris la fel ca cel de dinainte iese o dată (v11, după
    // prima rulare pe arhivă: doar cele din față; cele din mijloc rămân, ca în tabelele de puncte și de medalii)
    let w = "{|\n|-\n|[[Fișier:Popas.png|30px]]\n|Zonă de odihnă: Lunca.\n|\n|-\n|[[Fișier:Inceput.svg|30px]] A9\n|\n|\n|-\n|[[Fișier:Sfarsit.svg|30px]] A9\n|\n|\n|-\n|5 - Lunca\n|\n|DN1\n|}";
    let d = desface_plin(w);
    // cea goală din mijloc își ține locul (locul 2 liber la egalitate: „Ion | | Dan” nu e „Ion | Dan”)
    assert_eq!(d.text, "Zonă de odihnă: Lunca.\nA9\n5 - Lunca |  | DN1");
    assert_eq!((d.celule_goale, d.randuri_repetate), (1, 1));
    // cu cap: coloanele au nume, deci celula goală își ține locul și rândurile la fel rămân (ca în v10)
    let w = "{|\n! An !! Echipă !! Loc\n|-\n| 2001 || || 3\n|-\n| 2001 || || 3\n|-\n| 2002 || Dinamo || 1\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "An | Echipă | Loc\n2001 |  | 3\n2001 |  | 3\n2002 | Dinamo | 1");
    assert_eq!((d.celule_goale, d.randuri_repetate), (0, 0));
}

#[test]
fn v11_punctul_de_dupa_note() {
    let d = desface_plin("Ion Pop, ''Drumuri'', Iași, 1976, 196 p.<ref name=\"a\"/>. Altă carte, 1980, 12 p.<ref>Catalog.</ref><ref name=b />.");
    assert_eq!(d.text, "Ion Pop, Drumuri, Iași, 1976, 196 p. Altă carte, 1980, 12 p.");
    assert_eq!(d.puncte_dublate, 2);
    // fără punct înainte, sau cu trei puncte, rămâne ca în v10
    assert_eq!(desface_plin("A plecat<ref/>. Și...<ref/>.").text, "A plecat. Și....");
    assert_eq!(desface_plin("A plecat<ref/>. Și...<ref/>.").puncte_dublate, 0);
}

#[test]
fn v11_capul_scris_cu_bara_si_coloana_imaginilor() {
    // capul scris cu `|`, coloana imaginilor goală în toate rândurile de date: iese și din cap (v10: „ | Ion Pop | 2 …”)
    let w = "{| class=\"wikitable\"\n| bgcolor=\"#CDC\" | Imagine\n| bgcolor=\"#CDC\" | Antrenor\n| bgcolor=\"#CDC\" | Trofee\n| bgcolor=\"#CDC\" | Note\n|-\n|[[Fișier:Ion.jpg|60px]]\n|Ion Pop\n|2\n|Primul.\n|-\n|[[Fișier:Dan.jpg|60px]]\n|Dan Ilie\n|1\n|\n|-\n|\n|Ana Radu\n|1\n|Prima femeie.\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Antrenor | Trofee | Note\nIon Pop | 2 | Primul.\nDan Ilie | 1\nAna Radu | 1 | Prima femeie.");
    assert_eq!((d.coloane_cap_simplu, d.celule_goale), (1, 0));
    // celula goală din mijlocul unui tabel cu cap scris cu `|` își ține locul (coloanele au nume)
    let w = "{|\n| '''An''' || '''Loc''' || '''Puncte'''\n|-\n| 2001 || || 30\n|-\n| 2002 || 4 || 28\n|}";
    assert_eq!(desface_plin(w).text, "An | Loc | Puncte\n2001 |  | 30\n2002 | 4 | 28");
}

#[test]
fn v11_nbsp_e_spatiu() {
    let d = desface_plin("Ordin: [[Anseriformes]]{{nbsp|3}}Familie: [[Anatidae]]; 5{{nbsp}}km.");
    assert_eq!(d.text, "Ordin: Anseriformes Familie: Anatidae; 5 km.");
    assert_eq!(d.goluri, 0);
}

#[test]
fn v12_semnul_de_nota_sus_nu_se_lipeste_de_nume() {
    // M-70 (Nemzeti Bajnokság II, Roderick Strong): `<sup>1</sup>` după un nume e semnul unei note de sub tabel
    let w = "{| class=\"wikitable\"\n! Loc !! Echipă\n|-\n| 6 || [[Clubul Sportiv Lunca|CS Lunca]]<sup>1</sup>\n|}\n<sup>1</sup> S-a retras.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Loc | Echipă\n6 | CS Lunca\n\n1 S-a retras.");
    assert_eq!(d.note_sus, 1);
    // după o paranteză rămâne (prima rulare pe arhivă: `(3.n)<sup>2</sup>` e exponent); și după o legătură spre o unitate
    let d = desface_plin("Configurația (3.n)<sup>2</sup>, are 3 [[kilometru pătrat|km]]<sup>2</sup> și [[Lunca]]<sup>2</sup>.");
    assert_eq!(d.text, "Configurația (3.n)2, are 3 km2 și Lunca.");
    assert_eq!(desface_plin("Ecuația E = mc<sup>2</sup> și ab<sup>2</sup>.").text, "Ecuația E = mc2 și ab2.");
    assert_eq!(desface_plin("1 milă<sup>2</sup> = 2,59 km<sup>2</sup>.").text, "1 milă2 = 2,59 km2.");
    // o siglă cu ediția ei rămâne (DOOM2 e a doua ediție)
    assert_eq!(desface_plin("Regulile din DOOM<sup>2</sup> și din [[Dicționar|DEX]]<sup>1</sup>.").text, "Regulile din DOOM2 și din DEX1.");
    assert_eq!(d.note_sus, 1);
    // exponenții rămân: după cifre, după o literă singură, după unități, după o funcție, după două litere
    let d = desface_plin("Are 120 km<sup>2</sup>, adică 1,2·10<sup>8</sup> m<sup>2</sup>; x<sup>2</sup> + sin<sup>2</sup>a; H<sub>2</sub>O.");
    assert_eq!(d.text, "Are 120 km2, adică 1,2·108 m2; x2 + sin2a; H2O.");
    assert_eq!(d.note_sus, 0);
    // literele scrise sus (ordinalele) nu se ating
    assert_eq!(desface_plin("secolul XIX<sup>e</sup> și Lunca<sup>a</sup>.").text, "secolul XIXe și Luncaa.");
}

#[test]
fn v12_br_din_text_e_spatiu() {
    // M-70 (Faraoani): inscripția „despărțită în silabe” se lipea într-un singur cuvânt
    let d = desface_plin("Pe ușă scrie:\n\nLun<br>ca<br/>Ma<br />re.\n\nSfârșit<br>\nrând.");
    assert_eq!(d.text, "Pe ușă scrie:\n\nLun ca Ma re.\n\nSfârșit\nrând.");
    assert_eq!(d.br_spatii, 3);
    // în tabele, `<br>` se desface ca înainte (v4: „, ” între bucăți)
    assert_eq!(desface_plin("{|\n! A !! B\n|-\n| Ion<br>Dan || 3\n|}").br_spatii, 0);
}

#[test]
fn v12_randul_cu_imagine_nu_rupe_paragraful() {
    // M-70 (Royal Rumble): imaginea pusă între două rânduri ale aceleiași fraze
    let w = "Au început meciul doi luptători. Mai \n[[Fișier:Lupta.jpg|miniatura|[[Ion Pop]], care revine]]\nmulți au intrat apoi.\n\nAlt paragraf.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Au început meciul doi luptători. Mai \nmulți au intrat apoi.\n\nAlt paragraf.");
    assert_eq!(d.randuri_fisier, 1);
    // după un sfârșit de frază, după un titlu, lângă o listă, în tabel sau în șablon: ca înainte
    for w in [
        "Fraza se termină aici.\n[[Fișier:A.jpg|miniatura|A]]\nAlt paragraf.",
        // și cu notele / șabloanele de după punct
        "Fraza se termină aici.<ref name=\"a\">Carte, p. 3.</ref><ref name=\"b\" />{{sfn|Pop|1990}}\n[[Fișier:A.jpg|miniatura|A]]\nAlt paragraf.",
        "== Istoric ==\n[[Fișier:A.jpg|miniatura|A]]\nText.",
        "* unu\n[[Fișier:A.jpg|miniatura|A]]\n* doi",
        "{{Casetă|\ntext\n[[Fișier:A.jpg|miniatura|A]]\nalt text}}\nRând.",
    ] {
        assert_eq!(desface_plin(w).randuri_fisier, 0, "{w}");
    }
}

#[test]
fn v13_sabloanele_tara_cu_cod_scriu_numele() {
    // M-70 (Campionatul Mondial de Handbal Feminin 2023): coloana „Țară” scrisă cu `{{FRA}}`, `{{SWE}}` ieșea `[…]`;
    // paginile „Format:FRA” / „Format:SWE” afișează steagul și `[[Franța]]` / `[[Suedia]]`; „Format:ROU” trece prin
    // `{{drapelțară|România}}`, „Format:ROM” e redirecționare spre „ROU”; „Format:MKD” are `{{{name|Macedonia de Nord}}}`
    let w = "{| class=\"wikitable\"\n! Țară !! Antrenor\n|-\n| {{FRA}} || [[Olivier Krumbholz]]\n|-\n| {{SWE}} || Tomas Axnér\n|-\n| {{ROU}} || Ion Pop\n|}\nPe locul doi ({{ROM}}), înaintea {{ MKD }}.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Țară | Antrenor\nFranța | Olivier Krumbholz\nSuedia | Tomas Axnér\nRomânia | Ion Pop\n\nPe locul doi (România), înaintea Macedonia de Nord.");
    assert_eq!(d.tari_cod, 5);
    assert_eq!(d.goluri, 0);
    // cu parametri, sau o pagină cu 3 majuscule care nu e de țară (`{{TOC}}`, `{{AFI|…}}` are regula ei): ca înainte
    let d = desface_plin("Echipa {{FRA|2}} și {{TOC}} aici.");
    assert_eq!(d.text, "Echipa […] și […] aici.");
    assert_eq!(d.tari_cod, 0);
    assert_eq!(pachet_kronos::plin_tari_cod::cauta("FRA"), Some("Franța"));
    assert_eq!(pachet_kronos::plin_tari_cod::cauta("TOC"), None);
    assert_eq!(pachet_kronos::plin_tari_cod::cauta("WRC"), None); // `[[… {{{1}}}|{{{1}}}]]`: are nevoie de parametru
}

#[test]
fn v13_steagul_langa_numele_scris_nu_dubleaza() {
    // prima rulare pe arhivă (AK-47, Premiul Oscar, Lista jucătorilor …): `{{RUS}} [[Rusia]]`, `{{SWE}} Suedia` — pagina
    // arată numele de două ori (steagul cu numele, apoi numele scris); se scrie o dată, ca la `{{flagicon}}`
    let d = desface_plin("* {{RUS}} [[Rusia]]: înlocuit. Și [[Suedia]] {{SWE}}, apoi {{SWE}}&nbsp;Suedia; dar {{SWE}} Suedezii.");
    assert_eq!(d.text, "Rusia: înlocuit. Și Suedia, apoi Suedia; dar Suedia Suedezii.");
    assert_eq!((d.tari_cod, d.tari_cod_alaturi), (1, 3));
}

#[test]
fn v14_cheile_de_sortare_ascunse_nu_intra_in_text() {
    // SEMNE.md §14.4 (Alexandru cel Mare, Lista jucătorilor …): cheia de sortare `display:none` ieșea lângă textul văzut
    // („335 335 î.Hr.”, „Mount Haemus Bătălia de la Munții Haemus”); pe pagină nu se vede
    let w = "{| class=\"wikitable sortable\"\n! Data !! Bătălia !! Aliați\n|-\n| <span style=\"display:none\">335</span> 335 î.Hr.\n| <span style=\"display:none\">Mount Haemus</span> [[Bătălia de la Munții Haemus]]\n| <span style = \"DISPLAY: none;\">.</span>[[Tebani]], [[Atenieni]]\n|}\nMasa e de <span class=\"sortkey\" style=\"display:none\">7003120000000000000♠</span>1200 kg, anul 1990 <span style=\"display:none\">x</span>.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Data | Bătălia | Aliați\n335 î.Hr. | Bătălia de la Munții Haemus | Tebani, Atenieni\n\nMasa e de 1200 kg, anul 1990.");
    assert_eq!((d.ascunse.scoase, d.ascunse.invizibile, d.ascunse.refuzate), (5, 0, 0));
    // desfacerea veche rămâne cum era (cheia scrisă)
    assert!(wikitext::desface(w).contains("anul 1990 x."), "{}", wikitext::desface(w)); // vechea: tabelele lipsesc, cheia scrisă
}

#[test]
fn v14_div_de_traducere_semn_invizibil_imbricare_si_refuz() {
    // resturile uneltei de traducere: `div` ascuns pe mai multe rânduri, cu sursa unui șablon înăuntru
    let w = "Text.\n<div style=\"display: none;\" class=\"cx-template-editor-source-container\"><div class=\"cx-template-editor-source\">{{Infobox|nume=X}}\n<div>alt</div>\n</div></div>\nRest.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Text.\n\nRest.");
    assert_eq!(d.ascunse.scoase, 1);
    // `visibility:hidden` (semnul pus doar ca să alinieze coloana) și imbricarea pe același nume
    let d = desface_plin("{|\n| <span style=\"visibility:hidden;color: transparent\">&nbsp;†</span>[[Finala Cupei Angliei 1875|1–1]] *\n| <span style=\"display:none\"><span class=\"a\">a</span>b</span>vizibil\n|}");
    assert_eq!(d.text, "1–1 * | vizibil");
    assert_eq!((d.ascunse.scoase, d.ascunse.invizibile), (2, 1));
    // `span` ascuns neînchis pe rândul lui: nu ating nimic (conținutul rămâne, ca înainte de v14)
    let d = desface_plin("Nume <span style=\"display:none\">cheie\nRest.</span>");
    assert_eq!(d.text, "Nume cheie\nRest.");
    assert_eq!((d.ascunse.scoase, d.ascunse.refuzate), (0, 1));
}

#[test]
fn v15_listele_planetelor_minore_sunt_tabele() {
    // SEMNE.md §16: 115.074 de rânduri „| 2001 Einstein || 1973 EB || …” în 1.150 de pagini; tabelul e deschis de
    // `{{List of minor planets/header1}}` (între `<noinclude>`) și închis de `{{…/Helper|N}}`
    let w = "<noinclude>{{List of minor planets/header1}}</noinclude>\n|-\n| [[1901 Moravia]] || 1972 AD || 14 ianuarie 1972 || [[Observatorul din Hamburg|Hamburg-Bergedorf]] || [[Luboš Kohoutek|L. Kohoutek]]\n|-\n| [[1902 Exemplu]] || {{mp|1972 HU|1}} || 18 aprilie 1972 || Nauchnij || T. Smirnova\n|-\n<noinclude>{{List of minor planets/Helper|19}}\n\n</noinclude>";
    let d = desface_plin(w);
    assert_eq!(d.text, "Nume | Denumire provizorie | Data descoperirii | Locul descoperirii | Descoperitor(i)\n1901 Moravia | 1972 AD | 14 ianuarie 1972 | Hamburg-Bergedorf | L. Kohoutek\n1902 Exemplu | 1972 HU1 | 18 aprilie 1972 | Nauchnij | T. Smirnova");
    assert_eq!((d.tabele, d.goluri, d.etichete_includere), (1, 0, 4));
    assert!(!d.text.contains("||"));
    // pagina-index (`main=yes`): doar subpagini transcluse → nu se pune piesa, rămâne ca înainte de v15
    let idx = "{{Lista planetelor minore/header1|main=yes}}\n! colspan=\"5\" | 5001–5100\n{{:Lista planetelor minore/5001–5100}}\n{{Lista planetelor minore/footer}}";
    assert_eq!(desface_plin(idx).piese_tabel, 0);
    // etichetele de includere scoase și în text obișnuit; conținutul rămâne
    let d = desface_plin("Început.<noinclude> Văzut.</noinclude> <ONLYINCLUDE >Și acesta.</onlyinclude>");
    assert_eq!(d.text, "Început. Văzut. Și acesta.");
}

#[test]
fn v16_tabelele_de_episoade_au_randuri() {
    // SEMNE.md §17: 11.733 de apeluri `{{Episode list}}` în 376 de articole; până la v15 tabelul ieșea doar cu capul
    let w = "{| class=\"wikitable\"\n|-\n! Nr. în<br />serial\n! Nr. în<br />sezon\n! Titlu\n! Regia\n! Premiera\n|-\n{{Episode list/sublist|Lista episoadelor din X\n|EpisodeNumber = 23\n|EpisodeNumber2 = 1\n|Title = In My Time of Dying\n|DirectedBy = [[Kim Manners]]\n|OriginalAirDate = {{Start date|2006|9|28}}\n|ShortSummary=<!-- ascuns -->\n|LineColor = 003888\n}}\n{{Episode list\n|EpisodeNumber = 24\n|EpisodeNumber2 = 2\n|Title = Everybody Loves a Clown\n|DirectedBy = Phil Sgriccia\n|OriginalAirDate = {{Start date|2006|10|5}}\n|ShortSummary = Frații pleacă la un circ.\n}}\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Nr. în serial | Nr. în sezon | Titlu | Regia | Premiera\n23 | 1 | „In My Time of Dying” | Kim Manners | 28 septembrie 2006\n24 | 2 | „Everybody Loves a Clown” | Phil Sgriccia | 5 octombrie 2006\nFrații pleacă la un circ.");
    assert_eq!((d.episoade.randuri, d.episoade.rezumate, d.goluri), (2, 1, 0));
    // `{{Episode table}}` (un modul): capul din parametri, cu numele din modulul arhivei, apoi rândurile din `episodes=`
    let w = "{{Episode table |background=#544D2C |overall= |title= |director= |aux2= |airdate= |viewers= |country=US |aux2T=Personaj |episodes=\n{{Episode list\n |EpisodeNumber = 1\n |Title = Currahee\n |DirectedBy = [[Phil Alden Robinson]]\n |Aux2 = Richard Winters\n |OriginalAirDate = {{Start date|2001|9|9}}\n |Viewers=9.90<ref>sursa</ref>\n}}\n}}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Nr. | Titlu | Regizat de | Personaj | Data difuzării | US telespectatori (milioane)\n1 | „Currahee” | Phil Alden Robinson | Richard Winters | 9 septembrie 2001 | 9.90");
    assert_eq!((d.episoade.tabele, d.episoade.randuri, d.tabele), (1, 1, 1));
    // `<includeonly>` scos cu tot conținutul; neînchis = neatins; `Episode list` în afara unui tabel = lăsat
    let d = desface_plin("A<includeonly>ascuns</includeonly> B. <INCLUDEONLY >și ăsta</includeonly >\n\nC");
    assert_eq!(d.text, "A B. \n\nC");
    assert_eq!(d.episoade.includeonly, 2);
    let d = desface_plin("Text.\n{{Episode list|EpisodeNumber=1|Title=X}}\nAlt text.");
    assert_eq!((d.episoade.lasate, d.episoade.randuri), (1, 0));
}

#[test]
fn v16_tabelul_de_episoade_in_mijlocul_randului() {
    // `Dosarele X (sezonul 2)`: `….<onlyinclude>{{Episode table|…|episodes={{Episode list/sublist|…}}}}</onlyinclude>`
    let w = "Episoadele marcate.<onlyinclude>{{Episode table|overall=5|title=23|airdate=13|episodes={{Episode list/sublist|The X-Files (season 2)\n|EpisodeNumber=25\n|Title=Little Green Men\n|OriginalAirDate={{Start date|1994|9|16}}\n}}}}</onlyinclude> După.";
    let d = desface_plin(w);
    assert_eq!(d.text, "Episoadele marcate.\n\nNr. | Titlu | Data difuzării\n25 | „Little Green Men” | 16 septembrie 1994\n\n După.");
    assert_eq!((d.episoade.tabele, d.episoade.randuri, d.episoade.lasate), (1, 1, 0));
}

#[test]
fn v16_randuri_lipite_pe_acelasi_rand() {
    // `Intrusul (serial)`: `}}{{Episode list|…}}` — șablonul scrie `<tr>`, deci rândurile sunt separate și așa
    let w = "{| class=\"wikitable\"\n! Nr. !! Titlu !! Regia\n|-\n{{Episode list\n| EpisodeNumber = 1\n| DirectedBy = A\n}}{{Episode list\n| EpisodeNumber = 2\n| DirectedBy = B\n}}\n|}";
    let d = desface_plin(w);
    // titlul (celulă mereu scrisă) e gol în toate rândurile: coloana goală iese cu tot cu cap (regula v3)
    assert_eq!(d.text, "Nr. | Regia\n1 | A\n2 | B");
    assert_eq!((d.episoade.randuri, d.episoade.lasate), (2, 0));
}

#[test]
fn v16_semnele_din_titluri_si_distributia() {
    let d = desface_plin("„La cazinou”{{double dagger}} și {{Dagger}}. Rezumat. {{Episode cast}} A ca B.");
    assert_eq!(d.text, "„La cazinou”‡ și †. Rezumat. Distribuție: A ca B.");
    assert_eq!(d.goluri, 0);
}

#[test]
fn v17_sablon_neinchis_in_celula() {
    // `Lista țărilor după emisiile de dioxid de carbon`: `{{nts|11.675 ||` fără `}}` ținea tot tabelul nedesfăcut
    let w = "Început.\n{| class=\"wikitable\"\n! Țară !! 1990 !! 2005\n|-\n| [[Oceania]] || {{nts|11.675 || {{nts|10.187}}\n|-\n| [[Europa]] || 8 || 7\n|}\nSfârșit.";
    let d = desface_plin(w);
    // celula ruptă arată ce arată pagina (`11.675`, fără `{{nts`); `{{nts|10.187}}` e desfăcut ca număr românesc
    assert_eq!(d.text, "Început.\n\nȚară | 1990 | 2005\nOceania | 11.675 | 10,187\nEuropa | 8 | 7\n\nSfârșit.");
    assert_eq!(d.acolade.litere, 2);
}

#[test]
fn v17_acolada_ramasa_din_trei() {
    // `{{{Abbr|c}}` (trei deschise, două închise): o acoladă e literă, `{{Abbr|c}}` e șablon
    let w = "{| class=\"wikitable\"\n! Loc !! Nume\n|-\n| 1 || A\n|}\nText {{{Abbr|c}} după.";
    let d = desface_plin(w);
    assert!(d.text.starts_with("Loc | Nume\n1 | A\n\nText {"), "{}", d.text);
    assert_eq!(d.acolade.litere, 1);
}

#[test]
fn v17_tabel_neinchis_inainte_de_titlu() {
    // `Top Model of the World`: tabelul nu are `|}`; analizorul îl închide la sfârșit, aici înaintea titlului
    let w = "{| class=\"wikitable\"\n! An !! Câștigătoare\n|-\n| 2018 || Ana\n|-\n| 2019 || Maria\n|-\n\n==Note==\nText după.";
    let d = desface_plin(w);
    assert_eq!(d.text, "An | Câștigătoare\n2018 | Ana\n2019 | Maria\n\nNote\nText după.");
    assert_eq!(d.acolade.tabele_inchise, 1);
}

#[test]
fn v17_tabel_cast_ca_piesa() {
    // `{{Tabel cast}}` scrie `{|` și capul (Actor, Personaj); rândurile sunt scrise de mână, `|}` la sfârșit
    let w = "Distribuția:\n{{Tabel cast}}\n|-\n| [[Henry Fonda]] || Juratul 8\n|-\n| [[Lee J. Cobb]] || Juratul 3\n|}";
    let d = desface_plin(w);
    assert_eq!(d.text, "Distribuția:\n\nActor | Personaj\nHenry Fonda | Juratul 8\nLee J. Cobb | Juratul 3");
}

#[test]
fn v17_text_fara_tabel_neschimbat() {
    // în afara tabelelor, acolada fără pereche rămâne literă, ca la v16
    let d = desface_plin("Un text cu {{nts|5 rămas deschis.");
    assert!(d.text.contains("{{nts|5"), "{}", d.text);
    assert_eq!(d.acolade.tabele_inchise, 0);
}

#[test]
fn v17_tabel_vazut_dar_refuzat_ramane_ca_v16() {
    // tabelul din jur se vede abia după (a), dar are un tabel înăuntru (refuzat, ar ieși cu totul): articolul rămâne
    // ca la v16 — marcajul exterior în text, tabelul dinăuntru desfăcut
    let w = "{| class=\"wikitable\"\n! A !! B\n|-\n| {{nts|5 || x\n|-\n|\n{|\n! C\n|-\n| y\n|}\n|}\nDupă.";
    let d = desface_plin(w);
    assert!(d.acolade.inapoi);
    assert!(d.text.contains("{{nts|5") && d.text.contains("y") && d.text.contains("După."), "{}", d.text);
}

#[test]
fn v17_inchiderea_nu_taie_un_sablon_pe_mai_multe_randuri() {
    // `Se vuol ballare`: celula are un șablon pe mai multe rânduri; `|}` pus după capătul lui, nu în mijloc
    let w = "{|\n| style=\"padding-right: 3em;\" |<poem>{{Lang|it|Se vuol ballare,\nil chitarrino}}</poem>\n\n== Legături ==\nText.";
    let d = desface_plin(w);
    // (titlul de secțiune păstrează spațiul de dinainte de `==`, ca în toate versiunile)
    assert_eq!(d.text, "Se vuol ballare,\nil chitarrino\n\nLegături \nText.");
    assert_eq!(d.acolade.tabele_inchise, 1);
}

#[test]
fn v17_text_inaintea_celulelor_tine_tabelul_neinchis() {
    // `Simfonia nr. 9`: rânduri de text după `{|` / `|-`, înaintea oricărei celule; desfacerea tabelului le-ar scoate,
    // deci tabelul rămâne neînchis, ca la v16
    let w = "{|\n|-\n:O Freunde, nicht diese Töne!\n|\n|-\n:Freude, schöner Götterfunken\n\n== Note ==\nText.";
    let d = desface_plin(w);
    assert!(d.text.contains("O Freunde") && d.text.contains("Freude, schöner"), "{}", d.text);
    assert_eq!(d.acolade.tabele_inchise, 0);
}
