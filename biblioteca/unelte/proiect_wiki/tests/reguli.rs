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
    assert_eq!(judeca_text(&format!("{} […] […] […] […] […]", lung)), Err("GAURI"));
    // un an sau un număr de pagini nu e telefon
    assert_eq!(judeca_text(&format!("{} în 2015, la paginile 120–130", lung)), Ok(()));
}
