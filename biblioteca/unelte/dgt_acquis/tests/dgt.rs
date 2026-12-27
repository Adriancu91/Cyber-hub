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

#[test]
fn da5_serie_si_anul() {
    assert_eq!(serie_an("l-2007-129-01003702"), ("l", 2007));
    assert_eq!(serie_an("ce-2010-012-toc"), ("ce", 2010));
    assert_eq!(serie_an("ciudat"), ("ciudat", 0));
    let t = lung("și legea", 60);
    let mut v = Vec::new();
    let l = vec![String::from("l")];
    assert_eq!(motiv_v2("c-2008-001-01", &t, true, &l, &mut v), Some(("SERIE", None)));
    assert_eq!(motiv_v2("l-2008-001-01", &t, true, &l, &mut v), None);
    assert_eq!(motiv_v2("l-2008-001-toc", &t, true, &[], &mut v), Some(("CUPRINS", None)));
}

#[test]
fn da7_proza_romaneasca() {
    // 12 cuvinte de legătură din 100: trece; 11 din 100: iese
    let trece = format!("{} {}", lung("și", 12), lung("regulament", 88));
    let iese = format!("{} {}", lung("Şi", 11), lung("regulament", 89));
    assert!(e_proza_ro(&trece));
    assert!(!e_proza_ro(&iese));
    let mut v = Vec::new();
    assert_eq!(motiv_v2("l-2009-1-1", &iese, false, &[], &mut v), Some(("NU_E_PROZA_RO", None)));
    assert!(!e_proza_ro(""));
}

#[test]
fn da8_dubluri_si_ordinea() {
    let t = lung("în articol", 60);
    let mut v = Vec::new();
    assert_eq!(motiv_v2("l-2009-1-1", &t, false, &[], &mut v), None);
    assert_eq!(motiv_v2("l-2009-1-2", &t, false, &[], &mut v), Some(("DUBLURA", None)));
    let alt = format!("{} x", t);
    assert_eq!(motiv_v2("l-2009-1-3", &alt, false, &[], &mut v), None);
    // SCURT înaintea DUBLURII: un text scurt nu intră în amprente
    assert_eq!(motiv_v2("l-2009-1-4", "și de la", false, &[], &mut v), Some(("SCURT", None)));
    assert_eq!(v.len(), 2);
    assert_eq!(amprenta(""), 0xcbf29ce484222325);
}

#[test]
fn da9_titlul_repetat() {
    let mut p: Vec<String> = ["Decizia  Consiliului din 1\u{a0}mai privind ceva", "Decizia Consiliului", "din 1 mai", "PRIVIND ceva", "Articolul 1"]
        .iter()
        .map(|x| String::from(*x))
        .collect();
    assert!(scoate_titlu_dublu(&mut p));
    assert_eq!(p[0], "Decizia Consiliului");
    assert_eq!(p.len(), 4);
    // nu se potrivește: rămâne totul
    let mut q: Vec<String> = ["Titlu lung al actului", "Titlu", "scurt"].iter().map(|x| String::from(*x)).collect();
    assert!(!scoate_titlu_dublu(&mut q));
    assert_eq!(q.len(), 3);
    // un singur paragraf: nimic
    let mut r = vec![String::from("Unul")];
    assert!(!scoate_titlu_dublu(&mut r));
}

#[test]
fn da10_titluri_lipite() {
    // „Producătorul” deschide 50 de paragrafe, „Chrysler” doar 3: numai primul intră în listă
    let lista = lista_inceputuri(&[(String::from("Producătorul"), 50), (String::from("Chrysler"), 3)]);
    assert_eq!(lista.len(), 11);
    let mut p = vec![
        String::from("Intrarea în vigoarePrezentul regulament intră"),
        String::from("DefinițiiÎn sensul; DaimlerChrysler și componenteProducătorul"),
    ];
    assert_eq!(desparte_lipite(&mut p, &lista), 3);
    assert_eq!(p, ["Intrarea în vigoare", "Prezentul regulament intră", "Definiții", "În sensul; DaimlerChrysler și componente", "Producătorul"]);
    // urmat de literă sau semn, nu; sub 3 litere mici, nu
    let mut q = vec![String::from("vigoarePrezentare"), String::from("AbÎn x"), String::from("tePrezentul,")];
    assert_eq!(desparte_lipite(&mut q, &lista), 0);
    assert_eq!(q.len(), 3);
    assert_eq!(cuvant_de_inceput("  Producătorul trebuie"), Some("Producătorul"));
    assert_eq!(cuvant_de_inceput("ANEXA I"), None);
    assert_eq!(cuvant_de_inceput("Î nimic"), None);
}

#[test]
fn da11_formule_in_alte_limbi() {
    let mut p: Vec<String> = [
        "Articolul 3 se aplică de la data semnării.",
        "Întocmit la Bruxelles, douăzeci și doi februarie.",
        "Hecho en Bruselas, el veintidós de febrero.",
        "Done at Brussels on the twenty-second day of February.",
        "Fait à Bruxelles, le vingt-deux février.",
        "Por la Comunidad Europea",
        "For the European Community",
        "Für die Europäische Gemeinschaft",
        "Pentru Comunitatea Europeană",
        "Euroopan yhteisön puolesta",
        "Za Evropské společenství",
        "Voor de Europese Gemeenschap",
        "W imieniu Wspólnoty Europejskiej",
        "Pela Comunidade Europeia",
        "Articolul 11",
        "87031010",
    ]
    .iter()
    .map(|x| String::from(*x))
    .collect();
    let (np, nc) = scoate_formule(&mut p);
    // ies cele 11 rânduri străine (și codul, aflat în fereastră); rămân cele 4 românești
    assert_eq!(np, 12);
    assert_eq!(nc, 7 + 9 + 6 + 4 + 4 + 4 + 3 + 3 + 4 + 4 + 3 + 1);
    assert_eq!(
        p,
        ["Articolul 3 se aplică de la data semnării.", "Întocmit la Bruxelles, douăzeci și doi februarie.", "Pentru Comunitatea Europeană", "Articolul 11"]
    );
    // fără destule semne în fereastră: nimic nu iese
    let mut q: Vec<String> = ["87031010", "Gavia stellata", "Done at Brussels", "For the European Community"].iter().map(|x| String::from(*x)).collect();
    assert_eq!(scoate_formule(&mut q), (0, 0));
}

#[test]
fn da12_sedila_virgula() {
    let mut p = vec![String::from("Preşedintele ŞI Ţara"), String::from("nimic")];
    assert_eq!(virgula(&mut p), 3);
    assert_eq!(p[0], "Președintele ȘI Țara");
}

#[test]
fn da13_acte_sablon() {
    let v = |a: &[&str]| -> Vec<String> { a.iter().map(|x| String::from(*x)).collect() };
    let a = v(&["Regulamentul nr. 106/2009", "din 4 februarie 2009", "se stabilesc valorile (anexa 2).", "Adoptat la 4 februarie.", "Pentru Comisie", "Jean-Luc Demarty"]);
    let b = v(&["Regulamentul nr. 578/2009", "din 2 iulie 2009", "se stabilesc valorile (anexa 2).", "Adoptat la 2 iulie.", "Pentru Comisie", "Președintele"]);
    assert_eq!(cheie_sablon(&a), cheie_sablon(&b));
    assert_eq!(cheie_sablon(&a), "Regulamentul nr. /\ndin\nse stabilesc valorile (anexa ).\nAdoptat la");
    let c = v(&["unu 1", "doi"]); // sub 5 paragrafe: nu se taie semnătura
    assert_eq!(cheie_sablon(&c), "unu\ndoi");
    let (ta, tb) = (format!("{} {}", a.join(" "), lung("și text", 60)), format!("{} {}", b.join(" "), lung("și text", 60)));
    let (mut vz, mut sb) = (Vec::new(), Vec::new());
    let (ka, kb) = (cheie_sablon(&a), cheie_sablon(&b));
    assert_eq!(motiv_v3("l-1-1-1", &ta, Some(&ka), false, &[], &mut vz, &mut sb), None);
    assert_eq!(motiv_v3("l-1-1-2", &tb, Some(&kb), false, &[], &mut vz, &mut sb), Some(("APROAPE_DUBLURA", None)));
    assert_eq!(motiv_v3("l-1-1-3", &ta, Some(&ka), false, &[], &mut vz, &mut sb), Some(("DUBLURA", None)));
}
