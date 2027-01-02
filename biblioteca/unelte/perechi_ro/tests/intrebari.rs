//! Teste 0.3.2 (F1–F15, G1, A1–A5) pe texte inventate de noi (nimic din surse).
use perechi_ro::*;

fn r(n: usize) -> String { let mut s = String::from("Da, se poate face asta și este destul de simplu dacă"); for _ in 0..n { s.push_str(" pui apa"); } s }

#[test]
fn fir_bun_si_motive() {
    let mut v = Vec::new();
    let q = "De ce este cerul albastru ziua?";
    assert_eq!(pereche_fir(Some(2010), "Cerul", q, &r(10), &mut v), Ok(false));
    assert_eq!(pereche_fir(Some(2010), "Cerul", q, &r(10), &mut v), Err(MotivFir::Dublu));
    let mut v = Vec::new();
    assert_eq!(pereche_fir(None, "x", q, &r(10), &mut v), Err(MotivFir::FaraAn));
    assert_eq!(pereche_fir(Some(2023), "x", q, &r(10), &mut v), Err(MotivFir::Dupa2022));
    assert_eq!(pereche_fir(Some(2010), "x", "De ce [NUME] spune că e cerul albastru?", &r(10), &mut v), Err(MotivFir::Nume));
    assert_eq!(pereche_fir(Some(2010), "x", "Sunați-mă la 0722 123 456 dacă știți ce e?", &r(10), &mut v), Err(MotivFir::Date));
    assert_eq!(pereche_fir(Some(2010), "x", "Why is the sky blue during the day?", &r(10), &mut v), Err(MotivFir::Limba));
    assert_eq!(pereche_fir(Some(2010), "x", "Cerul este albastru ziua și noaptea e negru.", &r(10), &mut v), Err(MotivFir::FaraSemn));
    assert_eq!(pereche_fir(Some(2010), "x", q, "Din cauza luminii.", &mut v), Err(MotivFir::Scurt));
    assert_eq!(pereche_fir(Some(2010), "x", q, &r(200), &mut v), Err(MotivFir::Lung));
    assert_eq!(pereche_fir(Some(2010), "x", q, "Vezi mai sus, am scris deja despre asta în altă secțiune a paginii, cu toate explicațiile de care ai nevoie.", &mut v), Err(MotivFir::Trimitere));
    let lipit = format!("{}\nsalut, am și eu nevoie de o definiție", r(10));
    assert_eq!(pereche_fir(Some(2010), "x", q, &lipit, &mut v), Err(MotivFir::Lipit));
    assert_eq!(pereche_fir(Some(2010), "Cum editez un articol", q, &r(10), &mut v), Err(MotivFir::Intern));
    let cu_pagina = format!("{} Citiți și Wikipedia:Reguli.", r(10));
    assert_eq!(pereche_fir(Some(2010), "x", "De ce este cerul albastru noaptea?", &cu_pagina, &mut v), Err(MotivFir::Intern));
    assert_eq!(pereche_fir(Some(2010), "x", "De ce ești așa de prost la fizică?", &r(10), &mut v), Err(MotivFir::Cearta));
    let gaura = format!("{} și […] apoi", r(10));
    assert_eq!(pereche_fir(Some(2010), "x", "De ce e marea sărată?", &gaura, &mut v), Err(MotivFir::Resturi));
    let pirat = format!("{} de pe un torrent", r(10));
    assert_eq!(pereche_fir(Some(2010), "x", "Unde găsesc filme vechi românești?", &pirat, &mut v), Err(MotivFir::Piraterie));
    let del = format!("{} la biserică", r(10));
    assert_eq!(pereche_fir(Some(2010), "x", "Ce se face de Paști în sat?", &del, &mut v), Ok(true));
}

#[test]
fn liste_pe_cuvinte_intregi() {
    // „informații” nu e „format”; „armăsar” nu e „armă”
    assert!(!are_din_lista("Caut informații despre un armăsar", INTERN));
    assert!(!are_din_lista("Caut informații despre un armăsar", DELICAT));
    assert!(are_din_lista("Formatul paginii", INTERN));
    assert!(are_din_lista("o armă veche", DELICAT));
}

#[test]
fn date_numere_si_adrese() {
    assert!(are_date("scrie-mi la ion@exemplu.ro"));
    assert!(are_date("ip 10.1.22.3 de acasă"));
    assert!(are_date("tel. 0722 123 456"));
    assert!(!are_date("acum 6.000-10.000 de ani"));
    assert!(!are_date("ISBN 9780309096584"));
    assert!(!are_date("oldid=123456789"));
    assert!(!are_date("41530000000000 km"));
}

#[test]
fn romana_scurta() {
    assert!(e_romana("Cât trăiesc păianjenii?"));
    assert!(!e_romana("God bless America!"));
}

#[test]
fn titlul_deasupra() {
    assert_eq!(intrebare_cu_titlu("Browsere", "Care e cel mai bun?"), (String::from("Browsere\nCare e cel mai bun?"), 1));
    assert_eq!(intrebare_cu_titlu("Cerul", "Cerul e albastru?").1, 0);
    assert_eq!(intrebare_cu_titlu("", "Ce e?").1, 0);
}

#[test]
fn definitii_alese() {
    let d = vec![String::from("D04-stiinta")];
    let c = vec![String::from("D04"), String::from("D05")];
    assert_eq!(definitie_aleasa("Fizică", 300, &d, &c, &[]), Ok(()));
    assert_eq!(definitie_aleasa("Fizică", 300, &[String::from("D08-biografii")], &c, &[]), Err(MotivAles::AltDomeniu));
    assert_eq!(definitie_aleasa("Fizică", 50, &d, &c, &[]), Err(MotivAles::Ciot));
    assert_eq!(definitie_aleasa("12345 Ionescu", 300, &d, &c, &[]), Err(MotivAles::TitluCifre));
    assert_eq!(definitie_aleasa("Andromeda", 300, &d, &c, &[String::from("Galaxii spirale")]), Err(MotivAles::Categorie));
    assert_eq!(definitie_aleasa("Teoria generală a relativității speciale (fizică)", 300, &d, &c, &[]), Err(MotivAles::TitluLung));
}
