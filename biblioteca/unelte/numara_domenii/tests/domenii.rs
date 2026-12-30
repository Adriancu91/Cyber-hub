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
