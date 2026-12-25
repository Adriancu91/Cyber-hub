// Teste pe rostiri inventate de noi (niciun text din sursă). Valorile așteptate sunt socotite de mână.
use dialog_tm1::*;
use std::collections::BTreeSet;

#[test]
fn cifre_si_email() {
    assert_eq!(cifre_lungi("call 555-123-4567 now"), 10);
    assert_eq!(cifre_lungi("(555) 123 4567"), 10);
    assert_eq!(cifre_lungi("at 7:30 for 2"), 2); // „:” nu leagă cifrele
    assert_eq!(cifre_lungi("card 1234 5678 9012 3456."), 16);
    assert_eq!(cifre_lungi("12/25/2019"), 4);
    assert_eq!(cifre_lungi("1-2 people"), 2);
    assert!(email("write to ana.pop@exemplu.com please"));
    assert!(email("x@a-b.co"));
    assert!(!email("meet @ 5 pm"));
    assert!(!email("a@b.c")); // o singură literă după punct
    assert!(!email(" @gmail.com")); // nimic înaintea lui @
    assert!(email("u1@sub.dom.org"));
    assert!(!email("u1@sub..org"));
}

#[test]
fn strada_si_nume() {
    assert!(strada("pick me up at 12 Oak Tree Ave."));
    assert!(strada("It is 4010 north main st, please"));
    assert!(!strada("we are 4 people in the main street")); // cuvântul străzii e prea departe (5 cuvinte)
    assert!(!strada("table for 1234567 at the place")); // 7 cifre: nu e număr de casă
    assert!(strada("she lives at the corner"));
    assert!(!strada("I live in a big city"));
    assert!(nume("My name is Ion", &[]));
    assert!(nume("ok", &["name.customer.accept"]));
    assert!(nume("ok", &["restaurant_reservation.name.reservation"]));
    assert!(!nume("Which restaurant?", &["name.restaurant"]));
}

#[test]
fn spatii_si_cuvinte() {
    assert_eq!(norm("  a \t b\u{1f}c \n"), "a b c");
    assert_eq!(cuvinte("a  b\tc"), 3);
    assert_eq!(cuvinte_mici("\"Hello,\" (World)!"), vec!["hello", "world"]);
}

fn ruleaza(data: &str, antr: &[&str]) -> (Numaratori, Vec<String>, Vec<(String, &'static str)>) {
    let a: BTreeSet<String> = antr.iter().map(|s| s.to_string()).collect();
    let mut out = Vec::new();
    let mut op = Vec::new();
    let c = proceseaza(data, &a, |r| out.push(r.to_string()), &mut op).unwrap();
    (c, out, op.into_iter().map(|o| (o.id, o.regula)).collect())
}

#[test]
fn reguli_pe_dialoguri_inventate() {
    let u = |s: &str, t: &str| format!("{{\"index\":0,\"speaker\":\"{}\",\"text\":\"{}\"}}", s, t);
    let d = |id: &str, us: &[String]| format!("{{\"conversation_id\":\"{}\",\"instruction_id\":\"pizza-1\",\"utterances\":[{}]}}", id, us.join(","));
    let ok = [u("USER", "One  large pizza, please."), u("ASSISTANT", "Sure, anything else?")];
    let data = format!(
        "[{}, {}, {}, {}, {}, {}, {}, {}]",
        d("d8", &ok),
        d("d1", &ok), // același cu d8: d8 vine după în ordinea id-urilor → TM8
        d("d2", &[u("USER", "Hi"), u("USER", "Anyone?")]),
        d("d3", &[u("USER", "My name is Ana"), u("ASSISTANT", "Thanks")]),
        d("d4", &[u("USER", "Call 555 1234"), u("ASSISTANT", "Ok")]),
        d("d5", &[u("USER", "Pay with 4111 1111 1111 1111"), u("ASSISTANT", "Ok")]),
        d("d6", &[u("USER", "It is 3 Elm St"), u("ASSISTANT", " "), u("ASSISTANT", "Ok")]),
        d("d9", &ok),
    );
    let (c, out, op) = ruleaza(&data, &["d1", "d2", "d3", "d4", "d5", "d6", "d8"]);
    assert_eq!((c.total, c.tm0, c.tm2, c.tm3, c.tm4, c.tm5, c.tm6, c.tm7, c.tm8, c.ramase), (8, 1, 1, 1, 1, 1, 0, 1, 1, 1));
    assert_eq!((c.rostiri, c.cuvinte, c.rostiri_goale), (2, 7, 1));
    assert_eq!(out, vec![String::from(
        "{\"id\":\"d1\",\"sursa\":\"Taskmaster-1 (self-dialogs)\",\"licenta\":\"CC BY 4.0\",\"scenariu\":\"pizza-1\",\"rostiri\":[{\"cine\":\"U\",\"text\":\"One large pizza, please.\"},{\"cine\":\"S\",\"text\":\"Sure, anything else?\"}]}"
    )]);
    let r: Vec<&str> = op.iter().map(|x| x.1).collect();
    assert_eq!(r, vec!["TM2", "TM3", "TM4", "TM5", "TM7", "TM8", "TM0"]);
}
