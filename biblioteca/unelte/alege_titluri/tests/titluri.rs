// Teste pe fragmente inventate de noi (nu din surse).
use alege_titluri::{alege, decodeaza_xml, legaturi, pagina_din_xml};

#[test]
fn legaturi_doar_spatiul_principal_o_data_prima_mare() {
    let t = "Vezi [[Apă]], [[apă|apa]], [[Pământ#Istorie|planeta]], [[Fișier:x.png]], [[:en:Water]], [[Categorie:X]], [[foc_viu]] și [[ Aer ]].";
    assert_eq!(legaturi(t), vec!["Apă", "Pământ", "Foc viu", "Aer"]);
}

#[test]
fn pagina_dupa_id_si_entitati() {
    let x = "<mediawiki><page><title>A</title><ns>4</ns><id>7</id><revision><id>99</id><text bytes=\"5\">alt</text></revision></page>\
<page><title>B</title><ns>4</ns><id>10</id><revision><id>7</id><text bytes=\"9\" xml:space=\"preserve\">[[Unu]] &amp; [[Doi|2]] &lt;br&gt;</text></revision></page></mediawiki>";
    assert_eq!(pagina_din_xml(x, 10).as_deref(), Some("[[Unu]] & [[Doi|2]] <br>"));
    assert_eq!(pagina_din_xml(x, 7).as_deref(), Some("alt"));
    assert_eq!(pagina_din_xml(x, 3), None);
    assert_eq!(decodeaza_xml("a &amp;lt; b &x;"), "a &lt; b &x;");
}

#[test]
fn alege_dupa_titlu_si_lipsa() {
    let lista = vec!["Apă".to_string(), "Foc".to_string()];
    let r = "1\tApă\tt6-chimie\t\n2\tAer\tt6-fizica\t\n3\tApărare\t\t\n";
    let (g, lipsa) = alege(&lista, r);
    assert_eq!(g, vec!["1\tApă\tt6-chimie\t"]);
    assert_eq!(lipsa, vec!["Foc"]);
}
