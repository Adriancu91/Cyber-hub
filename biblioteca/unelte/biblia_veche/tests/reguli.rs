use biblia_veche::{fara_sageti, e_propozitie, e_titlu_cap, e_verset, fara_rezumate, Scoase};

#[test]
fn titluri_si_versete() {
    assert!(e_titlu_cap("CAP 12"));
    assert!(e_titlu_cap(" CAP 1 "));
    assert!(!e_titlu_cap("CAP"));
    assert!(!e_titlu_cap("CAP 1a"));
    assert!(!e_titlu_cap("PSALMUL 3"));
    assert!(e_verset("3. Și zise."));
    assert!(e_verset("1.„Vai"));
    assert!(e_verset("[1. O, gând]"));
    assert!(!e_verset("Și 3. zise"));
}

#[test]
fn scoate_doar_rezumatul_de_dupa_cap() {
    let t = "Început.\n\nCAP 1\n\nUn rezumat scurt.\n\n1. Versetul unu.\n\n2. Doi.\n\nCAP 2\n\n1. Fără rezumat.\n\nPSALMUL 4\n\nInscripția rămâne.\n\n1. Vers.";
    let (o, s) = fara_rezumate(t);
    assert_eq!(o, "Început.\n\nCAP 1\n\n1. Versetul unu.\n\n2. Doi.\n\nCAP 2\n\n1. Fără rezumat.\n\nPSALMUL 4\n\nInscripția rămâne.\n\n1. Vers.");
    assert_eq!(s, Scoase { paragrafe: 1, cuvinte: 3, titluri_cap: 2 });
}

#[test]
fn neatins_fara_cap_si_stabil() {
    let t = "Text fără capitole.\n\nAl doilea paragraf.";
    assert_eq!(fara_rezumate(t).0, t);
    let (o, _) = fara_rezumate("CAP 3\n\nRezumat.\n\n1. Vers.");
    assert_eq!(fara_rezumate(&o).0, o); // a doua trecere nu mai schimbă nimic
}

#[test]
fn literele_ebraice_si_versetele_in_paranteze_raman() {
    assert!(!e_propozitie("Alef"));
    assert!(e_propozitie("Ruth și Noemin."));
    assert!(e_propozitie("Moisi."));
    let lung = format!("{}.", "a".repeat(300));
    assert!(!e_propozitie(&lung));
    let t = "CAP 2\n\nPlângerea a doua.\n\nAlef\n\n1. Cum.\n\nCAP 15\n\n[1. O, gând!]\n\n2. Vers.";
    let (o, s) = fara_rezumate(t);
    assert_eq!(o, "CAP 2\n\nAlef\n\n1. Cum.\n\nCAP 15\n\n[1. O, gând!]\n\n2. Vers.");
    assert_eq!(s.paragrafe, 1);
    assert_eq!(fara_rezumate(&o).0, o);
}

#[test]
fn sagetile_ies_fara_spatii_duble() {
    assert_eq!(fara_sageti("1. [4.↟] Și zise."), ("1. Și zise.".into(), 1));
    assert_eq!(fara_sageti("10.[5.↟] Și"), ("10. Și".into(), 1));
    assert_eq!(fara_sageti("[1.↟] În anul\n\n[2.↟] Iar"), ("În anul\n\nIar".into(), 2));
    assert_eq!(fara_sageti("[la] Efrath [5] și [1.] gol"), ("[la] Efrath [5] și [1.] gol".into(), 0));
    let (o, _) = fara_sageti("a. [4.↟] b");
    assert_eq!(fara_sageti(&o), (o.clone(), 0));
}
