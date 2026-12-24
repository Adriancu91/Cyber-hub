// Fire inventate de noi (nu din vreo sursă), cu rezultatul socotit de mână.
use sita_intern::{are_date_oameni, e_jargon, json, judeca, rand_verdict, Cititor, Fir, Motiv};

fn fir(q: &str, r: &[(&str, bool)]) -> Fir {
    Fir { id: "1#1".into(), intrebare: q.into(), raspunsuri: r.iter().map(|(t, b)| (t.to_string(), *b)).collect() }
}
const LUNG: &str = "Da, se poate, dar trebuie să ai grijă la cele două lucruri despre care am vorbit ieri și să le scrii pe amândouă în pagina ta.";

#[test]
fn jargonul() {
    for w in ["[[Pagina]]", "{{citare", "Format:Cutie", "Special:Contributii", "WP:NPOV,", "https://exemplu.ro", "www.x.ro", "AWB", "Utilizator:Ion", "|"] {
        assert!(e_jargon(w), "{}", w);
    }
    for w in ["vector", "format", "formatul", "special", "Discuție", "pagina", "mulțumesc", "ora:"] {
        assert!(!e_jargon(w), "{}", w);
    }
}

#[test]
fn date_despre_oameni() {
    assert!(are_date_oameni("scrie-mi la ion.pop@exemplu.ro te rog"));
    assert!(are_date_oameni("de la 192.168.10.7 a venit"));
    assert!(are_date_oameni("sună la 0722 123 456"));
    assert!(!are_date_oameni("în anul 1918, pe 1 decembrie, la ora 10.30"));
    assert!(!are_date_oameni("versiunea 3.12 e mai nouă decât 3.11"));
    assert!(!are_date_oameni("@Ion ai dreptate"));
}

#[test]
fn ordinea_regulilor() {
    // trece: doi vorbitori, un răspuns lung, fără jargon
    let f = fir("Cum se scrie corect numele țării?", &[(LUNG, false), ("Mulțumesc!", true)]);
    let j = judeca(&f, None);
    assert_eq!(j.motiv, Motiv::Trece);
    assert_eq!(j.cuvinte, 6 + 26 + 1);
    // un singur vorbitor
    assert_eq!(judeca(&fir("Întrebare?", &[(LUNG, true)]), None).motiv, Motiv::UnVorbitor);
    // răspunsul altcuiva are 20 de cuvinte exact → nu e „peste 20”
    let douazeci = "a b c d e f g h i j k l m n o p r s t u";
    assert_eq!(judeca(&fir("Î?", &[(douazeci, false)]), None).motiv, Motiv::FaraRaspunsLung);
    // jargon: 3 din 32 de cuvinte > 5 %
    let f = fir("Vezi Format:A și Special:B și WP:C?", &[(LUNG, false)]);
    let j = judeca(&f, None);
    assert_eq!((j.jargon, j.cuvinte), (3, 32));
    assert_eq!(j.motiv, Motiv::Jargon);
    // 1 din 33: sub 5 % → trece (1 × 20 ≤ 33)
    assert_eq!(judeca(&fir("Vezi Format:A și asta, și asta?", &[(LUNG, false)]), None).motiv, Motiv::Trece);
    // e-mail
    let f = fir("Cine mă ajută? ion@exemplu.ro", &[(LUNG, false)]);
    assert_eq!(judeca(&f, None).motiv, Motiv::Oameni);
    // cititorii
    let f = fir("Cum se scrie?", &[(LUNG, false)]);
    assert_eq!(judeca(&f, Some(Cititor::Scot)).motiv, Motiv::ScotCititor);
    assert_eq!(judeca(&f, Some(Cititor::SemnNume)).motiv, Motiv::NumeCititor);
    assert_eq!(judeca(&f, Some(Cititor::Semn)).motiv, Motiv::Trece);
}

#[test]
fn verdictele() {
    assert_eq!(rand_verdict("123#4 · 210 · SEMN · INTERN · 0"), Some(("123#4".into(), Cititor::Semn, true)));
    assert_eq!(rand_verdict("9#1 · 50 · SEMN · NUME · 0"), Some(("9#1".into(), Cititor::SemnNume, false)));
    assert_eq!(rand_verdict("9#2 · 50 · SCOT · OAMENI · 0"), Some(("9#2".into(), Cititor::Scot, false)));
    assert_eq!(rand_verdict("9#3 · 50 · PĂSTREZ · - · 1"), Some(("9#3".into(), Cititor::Pastrez, false)));
    assert_eq!(rand_verdict("rezumat: 40 de texte"), None);
}

#[test]
fn json_fir() {
    let r = r#"{"id": "77#2", "pagina": "Wikipedia:Cafenea", "titlu": "T", "an": 2012, "intrebare": "Ce e \"asta\"? \u0219i \ud83d\ude00", "raspunsuri": [{"text": "x", "adancime": 1, "de_la_intrebator": false}, {"text": "y", "adancime": 2, "de_la_intrebator": true}]}"#;
    let f = json::fir_din(r).unwrap();
    assert_eq!(f.id, "77#2");
    assert_eq!(f.intrebare, "Ce e \"asta\"? și 😀");
    assert_eq!(f.raspunsuri, vec![("x".to_string(), false), ("y".to_string(), true)]);
    assert!(json::fir_din("{\"id\": 3}").is_err());
    assert!(json::citeste("[1, 2,]").is_err());
}
