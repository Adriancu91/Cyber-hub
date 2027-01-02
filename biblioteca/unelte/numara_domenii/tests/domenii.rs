use numara_domenii::*;

fn dom() -> Vec<(String, String)> {
    citeste_domenii("# comentariu\nt6-fizica\tD04\nt6-chimie\tD04\nt3-oameni\tD08\nt4-matematica\tDx-mat\n\nfara-tab\n")
}

#[test]
fn domenii_din_fisier() {
    let d = dom();
    assert_eq!(d.len(), 4);
    assert_eq!(nume_domenii(&d), vec!["D04".to_string(), "D08".into(), "Dx-mat".into()]);
}

#[test]
fn randul_de_raft() {
    let r = rand_raft("12\tTitlu\tt6-fizica,t3-oameni\tSEMN-in-viata").unwrap();
    assert_eq!(r.id, "12");
    assert_eq!(r.rafturi, vec!["t6-fizica", "t3-oameni"]);
    assert_eq!(r.semne, vec!["SEMN-in-viata"]);
    let r = rand_raft("13\tT\t\t").unwrap();
    assert!(r.rafturi.is_empty() && r.semne.is_empty());
    let r = rand_raft("14\tT\tt6-chimie").unwrap();
    assert_eq!(r.rafturi, vec!["t6-chimie"]);
    assert!(rand_raft("").is_none());
}

#[test]
fn regulile_in_ordine() {
    let d = dom(); let n = nume_domenii(&d);
    let r = |s: &str| rand_raft(s).unwrap();
    assert_eq!(loc(&r("1\tT\tt6-fizica,AFARA-automat\t"), 900, &d, &n), Loc::AfaraAutomat);
    assert_eq!(loc(&r("1\tT\tt6-fizica\tAFARA-automat"), 900, &d, &n), Loc::AfaraAutomat);
    assert_eq!(loc(&r("1\tT\tt3-oameni\tSEMN-in-viata"), 900, &d, &n), Loc::InViata);
    assert_eq!(loc(&r("1\tT\tt6-fizica\t"), 299, &d, &n), Loc::PreaScurt);
    assert_eq!(loc(&r("1\tT\tt3-sport\t"), 900, &d, &n), Loc::FaraDomeniu);
    // fizica + chimie = un singur domeniu D04, o data
    assert_eq!(loc(&r("1\tT\tt6-chimie,t6-fizica,t3-oameni\t"), 300, &d, &n), Loc::Domenii(vec![0, 1]));
}

#[test]
fn json_plat_si_escapari() {
    let (id, t) = id_si_text(r#"{"id": "7", "title": "A \"b\"", "text": "x\ny\tz \u0103\ud83d\ude00 \\ /"}"#).unwrap();
    assert_eq!(id, "7");
    assert_eq!(t, "x\ny\tz ă😀 \\ /");
    let (id, _) = id_si_text(r#"{"text": "a", "id": 42}"#).unwrap();
    assert_eq!(id, "42");
    assert!(id_si_text(r#"{"id": "1"}"#).is_none());
    assert!(id_si_text("nu e json").is_none());
    assert!(id_si_text(r#"{"id": "1", "text": "rupt"#).is_none());
}

#[test]
fn cuvintele() {
    assert_eq!(cuvinte("  Ana are\tmere.\nși  pere "), 5);
    assert_eq!(cuvinte(""), 0);
}

#[test]
fn socoteala_total_fara_dx() {
    let d = dom(); let n = nume_domenii(&d);
    let mut s = Socoteala::noua(&n);
    s.pune(&Loc::Domenii(vec![0, 1]), 150, true, true);
    s.pune(&Loc::Domenii(vec![0]), 50, false, false);
    s.pune(&Loc::Domenii(vec![2]), 500, false, false);
    s.pune(&Loc::PreaScurt, 3, false, true);
    assert_eq!(s.pe_domeniu[0].articole, 2);
    assert_eq!(s.pe_domeniu[0].cuvinte, 200);
    assert_eq!(s.pe_domeniu[0].cuvinte_w2, 150);
    assert_eq!(s.pe_domeniu[0].cioturi, 1);
    assert_eq!(s.total.articole, 2);
    assert_eq!(s.total.cuvinte, 200);
    assert_eq!(s.doar_dx, 1);
    assert_eq!(s.prea_scurt, 1);
    let j = s.json(&n, "");
    assert_eq!(s.pe_domeniu[0].calitate, 1);
    assert_eq!(s.pe_domeniu[0].cuvinte_calitate, 150);
    assert_eq!(s.total.calitate, 1);
    assert!(j.contains("\"DOAR_DX\": 1"));
    assert!(j.contains("\"Dx-mat\": {\"articole\": 1, \"cuvinte\": 500"));
}

#[test]
fn categorii_si_calitate() {
    let (id, c) = id_si_categorii(r#"{"id": "5", "title": "T", "categorii": ["Fizică", "Articole_de_calitate"], "din_formate": ["Control de autoritate"]}"#).unwrap();
    assert_eq!(id, "5");
    assert_eq!(c, vec!["Fizică", "Articole de calitate", "Control de autoritate"]);
    let l = vec!["Articole de calitate".to_string(), "Articole_bune".to_string()];
    assert!(are_calitate(&c, &l));
    assert!(!are_calitate(&["Fizică".to_string()], &l));
    assert!(are_calitate(&["Articole bune".to_string()], &l));
    let (_, c) = id_si_categorii(r#"{"id": "6", "categorii": []}"#).unwrap();
    assert!(c.is_empty());
    assert!(id_si_categorii(r#"{"id": "7", "categorii": ["a", 3]}"#).is_none());
}

// ------------------------------------------------------------------ 0.3.0: proba la întâmplare (regula 7)

#[test]
fn sha256_dupa_standard() {
    // valorile de probă din FIPS 180-4 / NIST („abc”) și șirul gol
    assert_eq!(sha256_hex(b"abc"), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
    assert_eq!(sha256_hex(b""), "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855");
}

fn nume3() -> Vec<String> { vec!["D04-x".to_string(), "D08-y".to_string(), "Dx-z".to_string()] }

#[test]
fn proba_nu_depinde_de_ordine_si_tine_cele_mai_mici_ranguri() {
    let n = nume3();
    let g = vec![grup("D04-x", &n).unwrap(), grup("D04-x:ciot", &n).unwrap(), grup("D08-y", &n).unwrap()];
    let art: Vec<(String, u64, Vec<usize>)> = (0..60u64).map(|i| (format!("{}", 1000 + i * 7), 40 + (i * 37) % 150, if i % 3 == 0 { vec![0, 1] } else { vec![0] })).collect();
    let mut a = Proba::noua(5, g.clone());
    let mut b = Proba::noua(5, g);
    for (id, c, d) in &art { a.pune("20270102", &Loc::Domenii(d.clone()), id, "t", *c, false, false); }
    for (id, c, d) in art.iter().rev() { b.pune("20270102", &Loc::Domenii(d.clone()), id, "t", *c, false, false); }
    assert_eq!(a.tsv("20270102"), b.tsv("20270102"));
    // grupul 0 = toate cele 60; cele 5 alese sunt primele 5 după rang
    let mut toate: Vec<String> = art.iter().map(|(id, _, _)| rang("20270102", id)).collect();
    toate.sort();
    let alese: Vec<String> = a.alese[0].iter().map(|x| x.rang.clone()).collect();
    assert_eq!(alese, toate[..5].to_vec());
    assert_eq!(a.din[0], 60);
    // grupul 1 = doar cioturile din D04 (sub 100 de cuvinte)
    assert!(a.alese[1].iter().all(|x| x.cuvinte < 100));
    assert_eq!(a.din[1], art.iter().filter(|(_, c, _)| *c < 100).count() as u64);
    // grupul 2 (D08) = doar cele cu domeniul 1 (una din trei)
    assert_eq!(a.din[2], 20);
    assert_eq!(a.alese[2].len(), 5);
}

#[test]
fn proba_ocoleste_articolele_scoase() {
    let n = nume3();
    let mut p = Proba::noua(3, vec![grup("D04-x", &n).unwrap()]);
    for l in [Loc::AfaraAutomat, Loc::InViata, Loc::PreaScurt, Loc::FaraDomeniu] { p.pune("s", &l, "1", "t", 10, false, false); }
    assert_eq!(p.din[0], 0);
    assert!(grup("D05-nu", &n).is_none());
}

#[test]
fn grupul_total_ia_reuniunea_fara_dx() {
    let n = nume3();
    let g = grup("TOTAL", &n).unwrap();
    assert_eq!(g.domenii, vec![0, 1]);
    let mut p = Proba::noua(10, vec![g]);
    p.pune("s", &Loc::Domenii(vec![2]), "1", "t", 200, false, false); // doar Dx: nu intră
    p.pune("s", &Loc::Domenii(vec![1, 2]), "2", "t", 200, false, false);
    p.pune("s", &Loc::Domenii(vec![0]), "3", "t", 20, false, false);
    assert_eq!(p.din[0], 2);
}

#[test]
fn json_sir_se_citeste_inapoi() {
    let t = "ghilimele \" bară \\ rând\nnou\ttab \u{1} ș ț 😀";
    let l = format!("{{\"id\": \"7\", \"text\": {}}}", json_sir(t));
    assert_eq!(id_si_text(&l), Some(("7".to_string(), t.to_string())));
}

// ------------------------------------------------------------------ 0.4.0: om care poate fi în viață (regula 2b)
#[test]
fn regula_2b_nasteri_decese_si_paranteza() {
    use numara_domenii::{nastere_din_text, poate_in_viata, semne_nastere};
    let c = |v: &[&str]| v.iter().map(|x| x.to_string()).collect::<Vec<String>>();
    assert_eq!(semne_nastere(&c(&["Nașteri în 1943", "Deputați"])), (Some(1943), false));
    assert_eq!(semne_nastere(&c(&["Nașteri în 1958", "Decese în 2018"])), (Some(1958), true));
    assert_eq!(semne_nastere(&c(&["Nașteri în secolul al XIX-lea"])), (None, false));
    assert_eq!(nastere_din_text("Ion Pop (n. 31 decembrie 1979 la Brăila) este un cântăreț."), Some((Some(1979), false)));
    assert_eq!(nastere_din_text("Ion Pop (n. 8 mai 1944, Iași – d. 21 martie 2026, Iași) a fost un actor."), Some((Some(1944), true)));
    assert_eq!(nastere_din_text("Ion Pop (n. 185 î.Hr.; † 129 î.Hr.) a fost un general."), Some((None, true)));
    assert_eq!(nastere_din_text("Fizica este o știință."), None);
    // categoria „Nașteri” ≥ 1926 și nimic despre moarte → poate fi în viață
    assert!(poate_in_viata((Some(1943), false), "Ion Pop (n. 1943) este un deputat."));
    // fără categorii: anul din paranteză
    assert!(poate_in_viata((None, false), "Ion Pop (n. 31 decembrie 1979 la Brăila) este un cântăreț."));
    // „Decese” sau „d.” în paranteză → nu
    assert!(!poate_in_viata((Some(1958), true), "Ion Pop a fost un atlet."));
    assert!(!poate_in_viata((None, false), "Ion Pop (n. 8 mai 1944, Iași – d. 21 martie 2026, Iași) a fost un actor."));
    // născut înainte de 1926 → nu; niciun an → nu
    assert!(!poate_in_viata((Some(1904), false), "Ion Pop a fost un chimist."));
    assert!(!poate_in_viata((None, false), "Fizica este o știință."));
}
