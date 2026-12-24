use curata_refdesk::{birou, cuvinte, fire, Reguli};

fn ch(t: &str) -> Vec<char> { t.chars().collect() }

#[test]
fn birou_din_titlu() {
    assert_eq!(birou("Wikipedia:Reference desk/Archives/Science/2006 August 12"), "Science");
    assert_eq!(birou("fara"), "");
}

#[test]
fn cuvinte_ca_martorul() {
    assert_eq!(cuvinte(&ch("It's 2 o'clock — naïve")), 5); // „naïve” se rupe la „ï”, ca [A-Za-z0-9']+
}

#[test]
fn semnatura_si_numele_ies() {
    let r = Reguli::noi();
    let p = "== Q ==\nWhat is the capital city of the country that has the longest coastline of Europe? \
             [[User:Ana|Ana]] 10:15, 3 March 2012 (UTC)\n:Norway has the longest coastline in Europe and its capital is Oslo, \
             which Ana may want to visit in summer when the days are long. [[User:Bob|Bob]] 11:00, 3 March 2012 (UTC)\n";
    let (u, fs) = fire(&r, p);
    assert_eq!(u, vec!["Ana".to_string(), "Bob".to_string()]);
    let z = r.judeca(&fs[0].0, &fs[0].1, "Humanities", &u);
    assert!(z.motive.is_empty(), "{:?}", z.motive);
    assert!(!z.text.contains("User") && !z.text.contains("UTC"));
    assert!(z.text.contains("which <NUME> may want"));
    assert_eq!(z.nume, 1);
}

#[test]
fn ip_ramasa_scoate_firul() {
    let r = Reguli::noi();
    let p = "== Q ==\nHow far is the moon from the earth on average, in kilometres, and does it change much? \
             [[User:Ana|Ana]] 10:15, 3 March 2012 (UTC)\n:About 384,400 km on average; it changes by tens of thousands of km \
             during the month, my old address was 198.51.100.23 by the way. [[User:Bob|Bob]] 11:00, 3 March 2012 (UTC)\n";
    let (u, fs) = fire(&r, p);
    let z = r.judeca(&fs[0].0, &fs[0].1, "Science", &u);
    assert_eq!(z.motive, vec!["R10-IP"]);
}
