// Teste pe rânduri inventate (niciun text din sursă).
use dgt_acquis::*;

fn lung(cuvant: &str, n: usize) -> String {
    vec![cuvant; n].join(" ")
}

fn toate(randuri: &[(&str, &str)]) -> (Vec<Document>, Grupare) {
    let mut g = Grupare::default();
    let mut v = Vec::new();
    for (a, r) in randuri {
        if let Some(d) = g.rand(a, r) {
            v.push(d);
        }
    }
    if let Some(d) = g.sfarsit() {
        v.push(d);
    }
    (v, g)
}

#[test]
fn da1_da2_documente_la_rand_si_randuri_goale() {
    let (v, g) = toate(&[("f1", "unu"), ("f1", "  "), ("f1", "doi\r"), ("f2", ""), ("f3", "trei")]);
    assert_eq!(v.len(), 2);
    assert_eq!(v[0], Document { id: "f1".into(), paragrafe: vec!["unu".into(), "doi".into()] });
    assert_eq!(v[0].text(), "unu\ndoi");
    assert_eq!(v[1].id, "f3");
    assert_eq!((g.randuri_goale, g.fara_ro, g.reluate), (2, 1, 0));
}

#[test]
fn da1_nume_reluat() {
    let (v, g) = toate(&[("a", "x"), ("b", "y"), ("a", "z"), ("a", "w"), ("b", "q"), ("a", "r")]);
    let id: Vec<&str> = v.iter().map(|d| d.id.as_str()).collect();
    assert_eq!(id, ["a", "b", "a~2", "b~2", "a~3"]);
    assert_eq!(v[2].paragrafe, ["z", "w"]);
    assert_eq!(g.reluate, 3);
}

#[test]
fn da3_scurt_si_da4_persoane() {
    assert_eq!(motiv_afara(&lung("cuvânt", 99), false), Some(("SCURT", None)));
    assert_eq!(motiv_afara(&lung("cuvânt", 100), false), None);
    let s = format!("{} Data Naşterii: 1 ianuarie", lung("articol", 100));
    assert_eq!(motiv_afara(&s, false), None); // fără opțiune, nu se caută
    assert_eq!(motiv_afara(&s, true), Some(("PERSOANE", Some("data nașterii"))));
    let n = format!("Decizia PRIVIND NUMIREA unui membru {}", lung("text", 100));
    assert_eq!(motiv_afara(&n, true), Some(("PERSOANE", Some("privind numirea"))));
    assert_eq!(motiv_afara(&lung("regulament", 120), true), None);
}

#[test]
fn cautarea_nu_schimba_textul() {
    assert_eq!(pentru_cautare("ŞŢ Ăă"), "șț ăă");
}
