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

// 0.4.0: coada de navigare (texte inventate de noi).
#[test]
fn coada_wiki_taie_doar_navigarea() {
    use curata_texte::{cap_wiki, coada_wiki};
    let t = "Art. 1. Steagul are trei culori.\n\nArt. 2. Se publică.\n\nNote de subsol\n";
    assert_eq!(&t[..coada_wiki(t).unwrap()], "Art. 1. Steagul are trei culori.\n\nArt. 2. Se publică.");
    let t = "Art. 9. Intră în vigoare.\n\nAnexe\n\nLegături externe\nCodul pe situl x.md\n";
    assert_eq!(&t[..coada_wiki(t).unwrap()], "Art. 9. Intră în vigoare.");
    let t = "Art. 3. Se abrogă.\n\n Legea nr. 1/1990/Anexa 1\n Legea nr. 1/1990/Anexa 2\n";
    assert_eq!(&t[..coada_wiki(t).unwrap()], "Art. 3. Se abrogă.");
    let t = "Text.\n\nVezi și\nLegea A\n\nReferințe\n";
    assert_eq!(&t[..coada_wiki(t).unwrap()], "Text.");
    // o notă adevărată (cu punct) rămâne; un titlu urmat de text lung rămâne
    assert_eq!(coada_wiki("Text.\n\nNote\n1. O notă scrisă de autor, cu punct.\n"), None);
    let lung = alloc_repeat("Rând scurt fără punct\n", 40);
    assert_eq!(coada_wiki(&format!("Text.\n\nAnexe\n{}", lung)), None);
    assert_eq!(coada_wiki("Doar text, fără coadă."), None);
    let c = "Secțiunile documentului: I | II\n\nAvând în vedere";
    assert_eq!(&c[cap_wiki(c).unwrap()..], "Având în vedere");
    assert_eq!(cap_wiki("Având în vedere"), None);
}

fn alloc_repeat(s: &str, n: usize) -> String {
    s.repeat(n)
}

#[test]
fn coada_wiki_anexa_si_cuprins() {
    use curata_texte::coada_wiki;
    let t = "Art. 9. Sunt cele din anexă.\n\nANEXA 1\nORGANIZAREA PE JUDEȚE\n";
    assert_eq!(&t[..coada_wiki(t).unwrap()], "Art. 9. Sunt cele din anexă.");
    let mut c = String::from("Art. 50. Intră în vigoare.\n\nCapitolul I: Despre lucrări\n");
    for k in 0..10 { c.push_str(&format!("Secțiunea {} — Ceva\n", k)); }
    assert_eq!(&c[..coada_wiki(&c).unwrap()], "Art. 50. Intră în vigoare.");
    let scurt = "Art. 50. Intră în vigoare.\n\nCapitolul I: Despre lucrări\nSecțiunea 1\n";
    assert_eq!(coada_wiki(scurt), None);
}

#[test]
fn def_wiki_doar_art_numar_doua_puncte() {
    use curata_texte::def_wiki;
    assert_eq!(def_wiki("Art. 1. :Statul.\n Art. II. : Altul.\nArt. 3: ceva"), ("Art. 1. Statul.\n Art. II. Altul.\nArt. 3: ceva".to_string(), 2));
    assert_eq!(def_wiki("Art. unu: nu\nArticolul 1: nu\nText: nu"), ("Art. unu: nu\nArticolul 1: nu\nText: nu".to_string(), 0));
}

#[test]
fn corecturile_de_mana() {
    let f = "# comentariu\n7\tStatutu\\nPartidu\tStatutul\\nPartidul\n7\tab\\tc\ta\\\\b\n\n8\tx\ty\n";
    let v = citeste_corecturi(f).unwrap();
    assert_eq!(v.len(), 3);
    assert_eq!(v[0].era, "Statutu\nPartidu");
    assert_eq!(v[1], Corectura { id: "7".into(), era: "ab\tc".into(), acum: "a\\b".into() });
    let c7: Vec<&Corectura> = v.iter().filter(|x| x.id == "7").collect();
    let (t, unde) = aplica_corecturi("Statutu\nPartidu Muncitor; ab\tc.", &c7).unwrap();
    assert_eq!(t, "Statutul\nPartidul Muncitor; a\\b.");
    assert_eq!(unde, vec![0, 28]);
    // de două ori sau deloc: eroare
    assert!(aplica_corecturi("x x", &[&v[2]]).is_err());
    assert!(aplica_corecturi("nimic", &[&v[2]]).is_err());
    // rânduri stricate
    assert!(citeste_corecturi("7\tdoar doua").is_err());
    assert!(citeste_corecturi("7\tab\\q\tc").is_err());
}
