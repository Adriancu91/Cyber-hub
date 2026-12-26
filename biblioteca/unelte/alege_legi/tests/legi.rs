// Teste pe titluri și texte inventate de noi (nu din surse).
use alege_legi::*;

fn s(v: &[&str]) -> Vec<String> { v.iter().map(|x| x.to_string()).collect() }

#[test]
fn candidatul_dupa_categorie_sau_titlu() {
    assert!(candidat("Ceva", &s(&["Legi"])));
    assert!(candidat("Legea nr. 9/1900", &[]));
    assert!(candidat("Înalt decret nr. 1 din 1870", &[]));
    assert!(!candidat("Legea lui Murphy", &s(&["Poezii"])));
    assert!(!candidat("Codex", &s(&["Legi ale Franței"])));
}

#[test]
fn anul_din_titlu_in_ordinea_regulii() {
    assert_eq!(an_din_titlu("Înalt decret nr. 1999 din 2 mai 1901"), Some(1901));
    assert_eq!(an_din_titlu("Legea nr. 5/1970, republicată în 1985"), Some(1970));
    assert_eq!(an_din_titlu("Lege pentru steag (1888) din 1890"), Some(1888));
    assert_eq!(an_din_titlu("Hotărâre nr. 12 din 03.04.2001"), Some(2001));
    assert_eq!(an_din_titlu("Steagurile, 1 mai 1866"), Some(1866));
    assert_eq!(an_din_titlu("Raport nr. 2433 din martie"), None);
    assert_eq!(an_din_titlu("Codul nr. 12345"), None);
}

#[test]
fn motivele_in_ordine() {
    let lung = "lege și țară ".repeat(60);
    assert_eq!(motiv_afara("Legea nr. 1/1990/Anexa 2", &lung, "neclar", false), Some("LISTA"));
    assert_eq!(motiv_afara("Constituția Republicii X Nistrene", &lung, "neclar", false), Some("NERECUNOSCUT"));
    assert_eq!(motiv_afara("Statutul Partidului Y (1950)", &lung, "neclar", false), Some("PARTID_NECLAR"));
    assert_eq!(motiv_afara("Statutul Partidului Y (1930)", &lung, "intra", false), None);
    assert_eq!(motiv_afara("Decretul Z", "doar câteva cuvinte", "neclar", false), Some("SCURT"));
    let fara = "lege si tara ".repeat(60);
    assert_eq!(motiv_afara("Decretul Z", &fara, "neclar", false), Some("FARA_DIACRITICE"));
    assert_eq!(motiv_afara("Decretul Z", &fara, "neclar", true), None);
    assert!(delicat("Statutul Partidului Y (1930)"));
    assert!(!delicat("Lege pentru stemă (1900)"));
}

#[test]
fn raftul_md_dupa_categorie_titlu_sau_cap() {
    assert_eq!(raft("Legea nr. 7-XV/2002", &[], "text"), "md");
    assert_eq!(raft("Declarația", &s(&["Basarabia"]), "text"), "md");
    assert_eq!(raft("Hotărârea A", &[], "Monitorul Oficial al R. Moldova nr. 1"), "md");
    let departe = format!("{}Republica Moldova", "x".repeat(300));
    assert_eq!(raft("Hotărârea A", &[], &departe), "ro");
    assert_eq!(raft("Constituția României (1900)", &s(&["Legi"]), "Art. 1"), "ro");
}
