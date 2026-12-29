// Teste pe wikitext și texte INVENTATE de noi (niciun rând din arhivă).
use proiect_wiki::*;
use std::collections::BTreeMap;

#[test]
fn spatiu_si_redirect() {
    assert_eq!(judeca_wikitext("X", "0", false, "{{Îndrumare}}"), Err("SPATIU"));
    assert_eq!(judeca_wikitext("Wikipedia:X", "4", true, "{{Îndrumare}}"), Err("REDIRECT"));
    assert_eq!(judeca_wikitext("Wikipedia:X", "4", false, "#REDIRECTEAZA [[Wikipedia:Y]]"), Err("REDIRECT"));
}

#[test]
fn titluri_afara() {
    assert_eq!(judeca_wikitext("Wikipedia:Pagini de şters/Ceva", "4", false, "{{Eseu}}"), Err("TITLU"));
    assert_eq!(judeca_wikitext("Wikipedia:Cafenea", "4", false, "{{Eseu}}"), Err("TITLU"));
    assert_eq!(judeca_wikitext("Wikipedia:Regula inventată/Arhivă 2", "4", false, "{{Eseu}}"), Err("TITLU"));
}

#[test]
fn semnaturi_scot_pagina() {
    let w = "{{Îndrumare}}\nText. [[Utilizator:Cineva|Cineva]]";
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, w), Err("SEMNATA"));
    let w = "{{Îndrumare}}\nText. — 3 mai 2015 14:22 (EEST)";
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, w), Err("SEMNATA"));
    let w = "{{Îndrumare}}\n{{ping|Cineva}} text";
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, w), Err("SEMNATA"));
    let w = "{{Îndrumare}}\n[[:user talk:Cineva]]";
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, w), Err("SEMNATA"));
    // o oră fără semnul fusului nu e semnătură
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{Îndrumare}}\nla ora 14:22 se închide"), Ok(Fel::Indrumare));
}

#[test]
fn marcaje() {
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{politica Wikipedia|WP:A}}"), Ok(Fel::Politica));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{Format:Guideline}}"), Ok(Fel::Indrumare));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{eseu_ghid}}"), Ok(Fel::Eseu));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "[[Categorie:Îndrumări de stil Wikipedia|A]]"), Ok(Fel::Indrumare));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "[[Categorie:Ajutor Wikipedia]]"), Ok(Fel::Ajutor));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "Doar o listă."), Err("FARA_MARCAJ"));
    assert_eq!(judeca_wikitext("Ajutor:A", "12", false, "Cum se face."), Ok(Fel::Ajutor));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{Îndrumare}}{{Pagină învechită}}"), Err("INVECHIT"));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{Propunere}}"), Err("PROPUNERE"));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{Eseu}}[[Categorie:Umor Wikipedia]]"), Err("UMOR"));
}

#[test]
fn curatare_randuri() {
    let mut n = BTreeMap::new();
    let t = "WP:ABC WP:DEF\nPrimul rând adevărat.\n[…]\nAl doilea rând [… ] rămâne.\n\n\n";
    assert_eq!(curata(t, &mut n), "Primul rând adevărat.\nAl doilea rând [… ] rămâne.");
    assert_eq!(n.get("rand_scurtaturi"), Some(&1));
    assert_eq!(n.get("rand_gaura"), Some(&1));
}

#[test]
fn text_contact_limba_scurt() {
    let lung = "cuvânt și de la ".repeat(30);
    assert_eq!(judeca_text(&lung), Ok(()));
    assert_eq!(judeca_text(&format!("{} scrieți la nume@exemplu.ro", lung)), Err("CONTACT"));
    assert_eq!(judeca_text(&format!("{} sunați la 0722 123 456", lung)), Err("CONTACT"));
    assert_eq!(judeca_text(&"the of and to is ".repeat(30)), Err("ALTA_LIMBA"));
    assert_eq!(judeca_text("puține cuvinte și de la"), Err("SCURT"));
    // v0.2: gaura nu mai scoate textul; îl trimite deoparte
    assert_eq!(judeca_text(&format!("{} […]", lung)), Ok(()));
    assert!(are_gaura(&format!("{} […]", lung)));
    // un an sau un număr de pagini nu e telefon
    assert_eq!(judeca_text(&format!("{} în 2015, la paginile 120–130", lung)), Ok(()));
}

#[test]
fn v02_interwiki_utilizator() {
    let w = "{{Eseu}}\nVezi [[en:User:Cineva/Pagina]].";
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, w), Err("SEMNATA"));
    let w = "{{Eseu}}\nVezi [[:m:User:Cineva]].";
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, w), Err("SEMNATA"));
    // o legătură spre alt proiect, fără utilizator, rămâne
    let w = "{{Eseu}}\nVezi [[en:Wikipedia:Consensus]].";
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, w), Ok(Fel::Eseu));
}

#[test]
fn v02_sectiuni() {
    let w = "Text.\n== Despre ==\nRămâne.\n== Vezi și ==\n* [[X]]\n=== Sub ===\n* [[Y]]\n== Altă parte ==\nRămâne și asta.\n== Legături externe ==\n* [http://a.ro A]\n[[Categorie:Îndrumări Wikipedia]]\n";
    let (o, n) = fara_sectiuni(w);
    assert_eq!(n, 2);
    assert_eq!(o, "Text.\n== Despre ==\nRămâne.\n== Altă parte ==\nRămâne și asta.\n[[Categorie:Îndrumări Wikipedia]]\n");
}

#[test]
fn v02_adrese() {
    let (o, na, nr) = fara_adrese("Citiți aici http://a.ro/x pentru mai multe detalii.\nhttp://b.ro\nAltceva.");
    assert_eq!(o, "Citiți aici  pentru mai multe detalii.\nAltceva.");
    assert_eq!((na, nr), (2, 1));
}

#[test]
fn v02_diacritice_si_marcaj() {
    let fara = "acesta este un text scris fara semne pe litere de la inceput pana la sfarsit ".repeat(10);
    assert_eq!(judeca_text(&fara), Err("FARA_DIACRITICE"));
    let cod = format!("{} {}", "cuvânt și de la ".repeat(30), "{{a|b}} [[c]] <d> = = = = ".repeat(20));
    assert_eq!(judeca_text(&cod), Err("MARCAJ"));
}

#[test]
fn v03_gol_ascuns_si_licenta() {
    assert!(gol_ascuns("Text.\nCaseta arată astfel:\n{{casetă}}\nMai departe."));
    assert!(gol_ascuns("Exemple:\n\n* {{citat|Ceva}}\n"));
    assert!(gol_ascuns("Iată un exemplu:\n[[Fișier:A.png|mic]]\n"));
    assert!(!gol_ascuns("Formate:\n* {{f|cine}}\n"));
    assert!(!gol_ascuns("Pașii sunt:\n* primul\n* al doilea"));
    assert!(scoasa_licenta("839573"));
    assert!(!scoasa_licenta("1"));
}

#[test]
fn v031_spatii_si_semne_invizibile() {
    assert_eq!(forma("Vezi\u{00A0}și"), forma("vezi și"));
    assert_eq!(judeca_wikitext("Wikipedia:A", "4", false, "{{Îndrumare}}[[Categorie:Propuneri pentru îndrumări Wikipedia\u{200E}]]"), Err("PROPUNERE"));
    let (o, n) = fara_sectiuni("A.\n==Vezi\u{00A0}și==\n* [[X]]\n");
    assert_eq!((o.as_str(), n), ("A.\n", 1));
}
