// Teste pentru Taskmaster-3 (M1–M10), pe dialoguri inventate de noi (niciun text din sursă). Valorile așteptate sunt
// socotite de mână.
use dialog_tm1::tm3::*;

#[test]
fn curata_si_varsta() {
    assert_eq!(curata("Hello,\\r\\rI want two"), "Hello, I want two");
    assert_eq!(curata("1:30pm\\r4:30pm\\n7:30pm"), "1:30pm 4:30pm 7:30pm");
    assert_eq!(curata("a \\\\r b"), "a \\ b"); // a doua bară inversă cu „r” e restul
    assert_eq!(curata("C:\\x  ok"), "C:\\x ok"); // altă literă: rămâne
    assert!(varsta("my son is 7 years old"));
    assert!(varsta("a 5-year-old and a 10 year old"));
    assert!(varsta("They are 3 YEARS-OLD"));
    assert!(varsta("he is 9 yrs old"));
    assert!(!varsta("it came out years older")); // „old” urmat de literă
    assert!(varsta("a 123-year-old tree")); // ramura întâi: „-” face graniță înaintea lui „year” (ca `re`)
    assert!(!varsta("the old theater, years ago"));
    assert!(!varsta("10years old")); // fără graniță înaintea lui „years”
}

fn dialog(id: &str, scen: &str, instr: &str, r: &[(&str, &str)]) -> String {
    let u: Vec<String> = r
        .iter()
        .enumerate()
        .map(|(i, (s, t))| format!("{{\"index\":{},\"speaker\":\"{}\",\"text\":\"{}\",\"segments\":[]}}", i, s, t))
        .collect();
    format!(
        "{{\"conversation_id\":\"{}\",\"vertical\":\"Movie Tickets\",\"scenario\":\"{}\",\"instructions\":\"{}\",\"utterances\":[{}]}}",
        id, scen, instr, u.join(",")
    )
}

#[test]
fn regulile_pe_rand() {
    let bun = [("user", "Two tickets for tonight please."), ("assistant", "Sure, which movie?"), ("user", "TRUE")];
    let d1 = vec![
        dialog("dlg-09", "Time Change", "Write a dialog.", &bun),
        dialog("dlg-01", "Auto template 3 with error", "x", &bun),
        dialog("dlg-02", "Successful Purchase with fake KB table - 1", "x", &bun),
        dialog("dlg-03", "Recommendation", "Start with: Hi there friend now and go on.", &[("user", "Hi there friend now"), ("assistant", "Sure, which movie?")]),
        dialog("dlg-04", "Recommendation", "x", &[("user", "Hi"), ("assistant", "Hi")]), // „Hi” are 1 cuvânt: M4 nu se aplică
    ];
    let d2 = vec![
        dialog("dlg-05", "Misunderstanding", "x", &[("user", "Book it under the name Ion"), ("assistant", "Done.")]),
        dialog("dlg-06", "Misunderstanding", "x", &[("user", "My kids are 5 years old"), ("assistant", "Fine.")]),
        dialog("dlg-07", "Misunderstanding", "x", &[("user", "Call 555 123 4567"), ("assistant", "Ok.")]),
        dialog("dlg-08", "Misunderstanding", "x", &[("user", "only me"), ("user", "and me")]),
        dialog("dlg-10", "Time Change", "Other words.", &bun), // la fel ca dlg-09 (fără „TRUE”) → M10
    ];
    let a: Vec<String> = d1.iter().chain(d2.iter()).cloned().collect();
    let f1 = format!("[{}]", a[..5].join(","));
    let f2 = format!("[{}]", a[5..].join(","));
    let mut iesire = Vec::new();
    let mut oprite = Vec::new();
    let c = proceseaza(&[&f1, &f2], |r| iesire.push(r.to_string()), &mut oprite).unwrap();
    let o: Vec<(String, &str)> = oprite.iter().map(|(a, b)| (a.clone(), *b)).collect();
    assert_eq!(
        o,
        vec![
            ("dlg-01".to_string(), "M3"),
            ("dlg-02".to_string(), "M3"),
            ("dlg-03".to_string(), "M4"),
            ("dlg-05".to_string(), "M5"),
            ("dlg-06".to_string(), "M5b"),
            ("dlg-07".to_string(), "M7"),
            ("dlg-08".to_string(), "M2"),
            ("dlg-10".to_string(), "M10"),
        ]
    );
    assert_eq!(c.total, 10);
    assert_eq!((c.ramase, c.rostiri, c.cuvinte, c.rostiri_true), (2, 4, 10, 4));
    assert_eq!(
        iesire,
        vec![
            "{\"id\":\"dlg-04\",\"sursa\":\"Taskmaster-3 (TicketTalk)\",\"licenta\":\"CC BY 4.0\",\"scenariu\":\"Recommendation\",\"rostiri\":[{\"cine\":\"U\",\"text\":\"Hi\"},{\"cine\":\"S\",\"text\":\"Hi\"}]}",
            "{\"id\":\"dlg-09\",\"sursa\":\"Taskmaster-3 (TicketTalk)\",\"licenta\":\"CC BY 4.0\",\"scenariu\":\"Time Change\",\"rostiri\":[{\"cine\":\"U\",\"text\":\"Two tickets for tonight please.\"},{\"cine\":\"S\",\"text\":\"Sure, which movie?\"}]}",
        ]
    );
    assert_eq!(
        c.json(),
        "{\"total\":10,\"M2\":1,\"M3\":2,\"M4\":1,\"M5\":1,\"M5b\":1,\"M6\":0,\"M7\":1,\"M8\":0,\"M9\":0,\"M10\":1,\"ramase\":2,\"rostiri\":4,\"rostiri_goale\":0,\"rostiri_true\":4,\"cuvinte\":10}"
    );
}
