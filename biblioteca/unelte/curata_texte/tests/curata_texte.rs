// Teste pe texte inventate de noi (niciun text din surse). Valorile așteptate sunt socotite de mână.
use curata_texte::*;

#[test]
fn semnele_romanesti_la_mie() {
    assert_eq!(semne_ro_la_mie(""), 0);
    assert_eq!(semne_ro_la_mie("abc"), 0);
    // „ș” și „ă” din 9 litere: 2000 / 9 = 222 la mie
    assert_eq!(semne_ro_la_mie("șapte mări!"), 222);
    // sedila veche se numără și ea
    assert_eq!(semne_ro_la_mie("ţară"), 500);
    // cifrele și semnele nu sunt litere
    assert_eq!(semne_ro_la_mie("ă 123 ... a"), 500);
}

#[test]
fn regula_alta_limba() {
    assert!(alta_limba("altceva", 0));
    assert!(alta_limba("altceva", 9));
    assert!(!alta_limba("altceva", 10));
    assert!(!alta_limba("ro", 0));
    assert!(!alta_limba("en", 0));
}

#[test]
fn numaratorile_pe_regula() {
    let mut n = Numaratori::default();
    // sedila → virgulă (diacritice.sedila, de două ori), spațiul de la capăt (forma.spatii_capat)
    n.adauga(&curatare::curata("Aşa e ţara mea. \nAcasă."));
    n.adauga(&curatare::curata("Nimic de schimbat."));
    assert_eq!(n.texte, 2);
    assert_eq!(n.texte_schimbate, 1);
    assert_eq!(n.reguli.get("diacritice.sedila"), Some(&(2, 1)));
    assert_eq!(n.reguli.get("forma.spatii_capat"), Some(&(1, 1)));
    n.scoate("ALTA_LIMBA", 7);
    let j = n.json("t", false, "", 0);
    assert!(j.contains("\"diacritice.sedila\": {\"schimbari\": 2, \"texte\": 1}"));
    assert!(j.contains("\"ALTA_LIMBA\": {\"texte\": 1, \"cuvinte\": 7}"));
    assert!(j.contains("\"texte_schimbate\": 1"));
}
