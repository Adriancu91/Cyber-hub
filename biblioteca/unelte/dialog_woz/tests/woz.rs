//! Testele regulilor MW0–MW6, pe dialoguri scrise de noi (`tests/proba/`, nimic din sursă; licența MIT a uneltei).
use dialog_woz::*;
use std::collections::BTreeSet;

fn ruleaza() -> (Vec<String>, Numaratori, Vec<(String, &'static str)>) {
    let d = std::fs::read_to_string("tests/proba/data.json").unwrap();
    let mut afara = BTreeSet::new();
    afara.insert("TV1.json".to_string());
    let mut r = Vec::new();
    let mut o = Vec::new();
    let c = proceseaza(&d, &afara, |x| r.push(x.to_string()), &mut o).unwrap();
    (r, c, o.into_iter().map(|x| (x.id, x.regula)).collect())
}

#[test]
fn regulile() {
    let (r, c, o) = ruleaza();
    assert_eq!(c.total, 9);
    let reg: Vec<(&str, &str)> = o.iter().map(|(a, b)| (a.as_str(), *b)).collect();
    assert_eq!(
        reg,
        vec![("T01.json", "MW3"), ("T02.json", "MW4"), ("T03.json", "MW6"), ("T05.json", "MW5"), ("T07.json", "MW4"),
             ("TV1.json", "MW0")]
    );
    assert_eq!(r.len(), 3);
    assert!(r[0].starts_with("{\"id\":\"T04.json\""));
    assert!(r[0].contains("{\"cine\":\"U\",\"text\":\"No, thanks!\"}"));
    assert!(r[1].contains("\\\"Kings\\\" pool \\b is open."));
    assert_eq!(c.cuvinte, 21 + 14 + 6);
    assert_eq!((c.ramase, c.rostiri), (3, 10));
}

#[test]
fn incheierea() {
    assert!(inchis(&["a", "Have a good one, bye"]));
    assert!(inchis(&["That is all, thanks", "Ok."]));
    assert!(!inchis(&["Thanks, I also need a taxi", "Ok."]));
    assert!(!inchis(&["Thanks?", "Ok."]));
    assert!(!inchis(&["thankful", "Ok."]));          // vorba întreagă
    assert!(inchis(&["THANKS", "Ok."]));             // litere mari
    assert!(!inchis(&["x", "unwelcome"]));
}

#[test]
fn vorbele_si_spatiile() {
    assert_eq!(norm("  a\t\tb\n c \u{1c}d  "), "a b c d");
    assert_eq!(cuvinte("a b  c"), 3);
    assert_eq!(tok("Go <b>NOW</b>, it's 9pm<"), vec!["go", "now", "it's", "9pm"]);
    assert_eq!(sablon("You want a cheap place to sleep now", &["I want a cheap place to sleep now ok", "x"], 6), (7, 9));
    assert!(tabel("trainID leaveAt arriveBy"));
    assert!(!tabel("the trainID is TR1"));
}
