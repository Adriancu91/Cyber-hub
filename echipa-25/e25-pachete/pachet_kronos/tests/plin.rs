//! Desfacerea plină (runda a șaptesprezecea, `../TABELE-SABLOANE.md`): tabelele în rânduri de text, șabloanele de
//! valori desfăcute, golurile marcate, `SCHELET`. Articolele sunt inventate de noi; așteptările scrise înaintea rulării.

use pachet_kronos::plin::{self, desface_plin, GOL};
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
    let w = "{{Infocaseta Om\n| nume = X\n}}\n'''Ion''' {{Date biografice}} a fost un scriitor cu {{Necunoscut|3}} cărți.\n{{Navigare}}";
    let d = desface_plin(w);
    assert_eq!(d.text, alloc_fmt(&["Ion ", GOL, " a fost un scriitor cu ", GOL, " cărți."]));
    assert_eq!(d.goluri, 2);
    assert_eq!(d.nume_goluri, vec!["Date biografice".to_string(), "Necunoscut".to_string()]);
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
    assert_eq!(desface_plin(w).text, "Țara | Date\nȚara | Suprafață | Populație\nAlbania | 28.748 | 2.876.591\nAndorra | 468 | 77.281");
}

#[test]
fn v3_tabel_de_iesiri_cu_titluri_colspan() {
    // tabelele de ieșiri: două rânduri de titlu `colspan` deasupra; coloana de semne (imagini) și cea de coduri
    // (imagini) goale în toate rândurile de date → ies; rândurile nu mai încep cu o celulă goală
    let w = "{| border=\"1\"\n|-\n|colspan=\"4\"|'''Ieșiri (Nord)'''\n|-\n|colspan=\"4\"|'''București – Pitești'''\n|-\n|[[File:Semn.png|15px|Exit]]\n|km 11\n|[[Centura București]]\n|deschis 1972\n|-\n|[[File:Semn2.png|15px|Bridge]]\n|km 35\n|[[Râul Argeș]]\n|\n|}";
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
