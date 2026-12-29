//! Teste pe fragmente inventate (niciun text din documentele Curții; doar forma marcajului).
use curia_text::*;

const F1: &str = "<html><!-- fmx2xhtml --><body><p class=\"sum-title-1\">HOTĂRÂREA</p>\
<p class=\"normal\">Agentul domnul A. Popescu,</p>\
<table><tr><td><p class=\"count\" id=\"point1\">1</p></td><td><p class=\"normal\">Primul punct are o notă \u{a0}(<span class=\"note\">\n<a href=\"#n1\">1</a>\n</span>), apoi o virgulă și ş.</p></td></tr></table>\
<table><tr><td><p class=\"count\">—</p></td><td><p class=\"normal\">o liniuță &amp; un &#259;<br/>rând</p></td></tr></table>\
<div class=\"signaturecase\"><p class=\"normal\">Semnături</p></div><hr class=\"note\"/><p class=\"note\">(1) Limba.</p></body></html>";

#[test]
fn forma_si_f1() {
    assert_eq!(forma(F1), Forma::F1);
    let p = paragrafe_f1(F1);
    assert_eq!(p, vec![String::from("1 Primul punct are o notă, apoi o virgulă și ş."), String::from("— o liniuță & un ă rând")]);
    assert_eq!(forma("<div class=\"listNotice\"><a name=\"I2\"/></div>"), Forma::Sumar);
    assert_eq!(forma("<P class=\"C01Introduction\">x</P>"), Forma::Sumar);
    assert_eq!(forma("<html></html>"), Forma::Necunoscut);
}

#[test]
fn f4_cuprins_si_note() {
    let t = "<div class=\"listNotice\"><p><a href=\"#OP\">x</a></p><a name=\"OP\"/><h2 class=\"rech\">Opinion</h2>\
<p>Cuprins</p><p>I – Intro</p><p>II – Fond</p><p>I – Intro</p><p>1. Un text(1) . Alt text (2) și art. 3(2) și (7).</p>\
<p>(1) .</p><p>(2) – O notă.</p></div>";
    assert_eq!(forma(t), Forma::F4);
    let p = paragrafe_f24(t, ANCORA_OP);
    assert_eq!(p, vec![String::from("I – Intro"), String::from("1. Un text. Alt text (2) și art. 3 și (7).")]);
    assert_eq!(nota("(12) – x"), Some(12));
    assert_eq!(nota("(3)"), Some(3));
    assert_eq!(nota("(1234) – x"), None);
    assert_eq!(nota("(4) Rata uniformă"), None);
}

#[test]
fn oameni_si_cuvinte() {
    assert_eq!(nume_om("intervenientul, domnul Ion Popescu, a cerut"), (1, 0));
    assert_eq!(nume_om("domnul M., președintele, și dl. C. au"), (0, 2));
    assert_eq!(nume_om("de doamna C. M. Ionescu, agent"), (1, 0));
    assert_eq!(nume_om("domnul avocat general"), (0, 0));
    assert_eq!(cuvinte("a  b\nc\td"), 4);
    assert_eq!(entitati("&#x219; &#99999999; &amp;lt; &nbsp;"), "ș &#99999999; &lt; \u{a0}");
    assert_eq!(curat_par("  a <b>b</b>\n\u{2009} c  "), "a b c");
}

#[test]
fn document_si_iesire() {
    assert_eq!(document(F1), Err("SCURT"));
    let mut lung = String::new();
    for _ in 0..210 {
        lung.push_str("cuvânt ");
    }
    let t = F1.replace("o liniuță", &lung);
    let (f, text, n, ini) = document(&t).unwrap();
    assert_eq!((f, ini), (Forma::F1, false));
    assert!(n >= 200 && text.contains("ș."));
    let t2 = t.replace("o virgulă", "domnul Ion Pop");
    assert_eq!(document(&t2), Err("NUME_OM"));
    assert_eq!(rand_iesire("6X", "hotarare", "2009", Forma::F2, 3, "a\"b\nc"),
        "{\"id\": \"6X\", \"fel\": \"hotarare\", \"an\": 2009, \"forma\": \"F2\", \"cuvinte\": 3, \"text\": \"a\\\"b\\nc\"}");
    assert_eq!(linii_unix("a\r\nb\rc"), "a\nb\nc");
}
