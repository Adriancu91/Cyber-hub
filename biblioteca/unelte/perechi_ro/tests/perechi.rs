//! Testele lui `perechi_ro` (0.1.0 + 0.2.0): cazuri scrise de mână (texte inventate de noi, nu din surse).
use perechi_ro::*;

#[test]
fn d1_prima_fraza_sare_peste_initiale_si_prescurtari() {
    assert_eq!(prima_fraza("\nFizica este o știință. Ea studiază materia."), Some("Fizica este o știință."));
    assert_eq!(prima_fraza("I. L. Pop este un autor. Altceva."), Some("I. L. Pop este un autor."));
    assert_eq!(prima_fraza("Biserica Sf. Ilie este o clădire. Alta."), Some("Biserica Sf. Ilie este o clădire."));
    assert_eq!(prima_fraza("Un rând fără punct la sfârșit"), None);
    assert_eq!(prima_fraza("Tot rândul e fraza."), Some("Tot rândul e fraza."));
}

#[test]
fn d2_titlul_fara_paranteza_si_la_fel_scris() {
    assert_eq!(titlu_scurt("Fizica (știință)"), "Fizica");
    assert_eq!(titlu_scurt("Fizica"), "Fizica");
    assert_eq!(dupa_titlu("Fizicale sunt multe lucruri bune.", "Fizica"), Err(Motiv::NuIncepeCuTitlul));
    assert_eq!(dupa_titlu("Fizicianul este un om.", "Fizica"), Err(Motiv::NuIncepeCuTitlul));
    assert_eq!(dupa_titlu("Fizica este o știință a naturii.", "Fizica"), Ok("este"));
}

#[test]
fn d3_paranteza_sau_apozitia_apoi_este_sunt() {
    assert_eq!(dupa_titlu("Apa (H2O, lichid) este un compus chimic.", "Apa"), Ok("este"));
    assert_eq!(dupa_titlu("Algele, numite și plante de apă, sunt organisme simple.", "Algele"), Ok("sunt"));
    // virgula dintr-o paranteză nu închide apoziția
    assert_eq!(dupa_titlu("Capul X, cunoscut și ca Y (greacă, latină), este un promontoriu.", "Capul X"), Ok("este"));
    // „a fost” nu e primit (biografiile ies)
    assert_eq!(dupa_titlu("Ion Pop (1900–1970) a fost un scriitor.", "Ion Pop"), Err(Motiv::FaraEsteSunt));
    // paranteza și apoi apoziția: doar la D3b, numărat
    let f = "Casa X (în germană Haus X), numită și Casa Mare, este o clădire veche.";
    assert_eq!(dupa_titlu(f, "Casa X"), Err(Motiv::FaraEsteSunt));
    assert_eq!(dupa_titlu_cu(f, "Casa X", true), Ok("este"));
    // peste 12 cuvinte în paranteză
    assert_eq!(dupa_titlu("Z (a b c d e f g h i j k l m) este un lucru oarecare.", "Z"), Err(Motiv::FaraEsteSunt));
}

#[test]
fn d4_d5_d6_definitia_intreaga() {
    let p = definitie("Fizica (știință)", "Fizica este știința care studiază materia și energia.\n\nIstorie\nAltceva.").unwrap();
    assert_eq!(p.intrebare, "Ce este Fizica?");
    assert_eq!(p.raspuns, "Fizica este știința care studiază materia și energia.");
    assert_eq!(p.cuvinte_tipar, 2);
    assert_eq!(definitie("Algele", "Algele sunt organisme simple care trăiesc în apă.").unwrap().intrebare, "Ce sunt Algele?");
    assert_eq!(definitie("Listă de râuri", "Lista de râuri este o listă lungă de râuri.").unwrap_err(), Motiv::Lista);
    assert_eq!(definitie("Mercur", "Mercur se poate referi la: planetă, metal.").unwrap_err(), Motiv::Dezambig);
    assert_eq!(definitie("Aeroportul Y", "Aeroportul Y […] este un aeroport din Japonia.").unwrap_err(), Motiv::Gol);
    assert_eq!(definitie("Ax", "Ax este scurt.").unwrap_err(), Motiv::Lungime);
    assert_eq!(definitie("Ax", "").unwrap_err(), Motiv::FaraFraza);
}

#[test]
fn d2b_d3b_doar_numarate() {
    assert_eq!(largiri("Mlăceni, Vâlcea", "Mlăceni este un sat din comuna Perișani, județul Vâlcea."), (true, false));
    assert_eq!(largiri("Casa X", "Casa X (în germană Haus X), numită și Casa Mare, este o clădire veche."), (false, true));
    assert_eq!(largiri("Fizica", "Fizica este știința care studiază materia și energia."), (false, false));
}

#[test]
fn p1_p4_proverbele() {
    let p = proverb("Proverbe românești", "Cine se scoală de dimineață departe ajunge.", "Harnicul reușește").unwrap();
    assert_eq!(p.intrebare, "Ce înseamnă proverbul «Cine se scoală de dimineață departe ajunge»?");
    assert_eq!(p.raspuns, "Harnicul reușește");
    assert_eq!(p.cuvinte_tipar, 3);
    assert_eq!(proverb("Proverbe românești", "Ce-i val ca valul trece...", "Nimic nu ține").unwrap().intrebare, "Ce înseamnă proverbul «Ce-i val ca valul trece...»?");
    assert!(proverb("Proverbe latine", "Festina lente.", "Grăbește-te încet").is_none());
    assert!(proverb("Proverbe românești", "Un proverb fără tâlc.", "  ").is_none());
    assert!(proverb("Proverbe românești", "Un proverb […] cu gol.", "ceva").is_none());
}

#[test]
fn t1_t2_felul_randurilor() {
    assert_eq!(fel_rand("SCENA VII"), Rand::Scena);
    assert_eq!(fel_rand("Scena 4"), Rand::Scena);
    assert_eq!(fel_rand("ACTUL ÎNTÂI"), Rand::Scena);
    assert_eq!(fel_rand("Scena asta e frumoasă, zise el."), Rand::Text("Scena asta e frumoasă, zise el."));
    assert_eq!(fel_rand("TOMA, ANA, VASILE"), Rand::Scena);
    assert_eq!(fel_rand(":ACEIAȘI - ANA"), Rand::Text(":ACEIAȘI - ANA"));
    assert_eq!(fel_rand("ACEIAȘI - ANA"), Rand::Scena);
    assert_eq!(fel_rand("TOMA: Bună ziua!"), Rand::Vorbitor("TOMA", ": Bună ziua!"));
    assert_eq!(fel_rand(" DOCTORUL VASE (încet) : Vino."), Rand::Vorbitor("DOCTORUL VASE", "(încet) : Vino."));
    assert_eq!(fel_rand("ANA"), Rand::Vorbitor("ANA", ""));
    assert_eq!(fel_rand("ANA:"), Rand::Vorbitor("ANA", ":"));
    assert_eq!(fel_rand("TOMA și ANA: Da!"), Rand::Vorbitor("TOMA și ANA", ": Da!"));
    assert_eq!(fel_rand("TOMA — ANA"), Rand::Vorbitor("TOMA — ANA", ""));
    assert_eq!(fel_rand("ANA Bine, bine."), Rand::Text("ANA Bine, bine."));
    assert_eq!(fel_rand("Doctorul VASE, doctorul POP."), Rand::Text("Doctorul VASE, doctorul POP."));
    assert_eq!(fel_rand("A! vine."), Rand::Text("A! vine."));
    assert_eq!(fel_rand("II"), Rand::Text("II"));
    assert_eq!(fel_rand("CORTINA"), Rand::Text("CORTINA"));
    assert_eq!(fel_rand("   "), Rand::Gol);
}

#[test]
fn t4_didascaliile_si_linia_de_dialog() {
    assert_eq!(curata_replica(": Vino (se uită în jur) aici."), "Vino aici.");
    assert_eq!(curata_replica("(intră încet,\ncu lucrul în mână): Cine-i aici?"), "Cine-i aici?");
    assert_eq!(curata_replica(":— Da, stăpâne."), "Da, stăpâne.");
    assert_eq!(curata_replica("(pauză)"), "");
    assert_eq!(curata_replica("\nVersul întâi,\n(oftează)\nversul al doilea."), "Versul întâi,\nversul al doilea.");
}

const PIESA: &str = "Personajele: cine vrea.\nSCENA I\nTOMA, ANA\nTOMA: Unde ai fost?\nANA (râde): La piață.\nTOMA\n(se miră)\nȘi ce-ai luat?\nANA: Nimic.\n(Iese.)\nANA: Mai nimic, zău.\nSCENA II\nVASILE: Bună seara.\nTOMA: Bună.\n";

#[test]
fn t3_t5_replicile_unei_piese() {
    let (r, p) = replici(PIESA);
    let v: Vec<(&str, &str, u32)> = r.iter().map(|x| (x.vorbitor.as_str(), x.text.as_str(), x.scena)).collect();
    assert_eq!(v, vec![
        ("TOMA", "Unde ai fost?", 2), ("ANA", "La piață.", 2), ("TOMA", "Și ce-ai luat?", 2),
        ("ANA", "Nimic.\nMai nimic, zău.", 2), ("VASILE", "Bună seara.", 3), ("TOMA", "Bună.", 3),
    ]);
    // necuprins: „Personajele: cine vrea.” (3) + „SCENA I” (2) + „TOMA, ANA” (2) + „SCENA II” (2)
    assert_eq!(p.necuprins, 9);
    assert_eq!(p.cuvinte, 35);
    assert_eq!(p.didascalii, 3);
    // „SCENA I”, „TOMA, ANA” (lista personajelor) și „SCENA II” închid fiecare o scenă → 4
    assert_eq!(p.scene, 4);
    assert_eq!(p.acoperire_miimi(), 1000 - 9 * 1000 / 35);
}

#[test]
fn t6_perechile_fara_suprapunere_si_in_aceeasi_scena() {
    let (r, _) = replici(PIESA);
    assert_eq!(perechi_teatru(&r), vec![(0, 1), (2, 3), (4, 5)]);
    // un nume de o singură literă nu e vorbitor (T2)
    assert_eq!(replici("A: Ce?\nB: Nimic.").0.len(), 0);
    // o replică de peste 80 de cuvinte nu intră: se trece mai departe
    let lung = "cuvânt ".repeat(81);
    let t = alloc_text(&["AL: Ce?", &format!("BO: {lung}"), "AL: Bine.", "BO: Da."]);
    let (r, _) = replici(&t);
    assert_eq!(perechi_teatru(&r), vec![(2, 3)]);
    // scena închisă între două replici: nicio pereche peste ea
    let (r, _) = replici("AL: Ce?\nSCENA II\nBO: Nimic.");
    assert!(perechi_teatru(&r).is_empty());
}

fn alloc_text(l: &[&str]) -> String { l.join("\n") }

#[test]
fn t7_piesa_neprinsa_are_acoperire_mica() {
    let (_, p) = replici("Doctorul Vase intră.\nEl spune ceva lung aici.\nApoi pleacă.");
    assert_eq!(p.replici, 0);
    assert_eq!(p.acoperire_miimi(), 0);
    assert!(p.acoperire_miimi() < ACOPERIRE_MINIMA);
}
