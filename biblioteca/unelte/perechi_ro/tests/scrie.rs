//! Testele scrierii (`perechi_ro` 0.2.0, regulile S1–S4 și regula 2b pe definiții): texte inventate de noi, nu din surse.
use perechi_ro::*;
use std::fs;
use std::path::PathBuf;
use std::process::Command;

#[test]
fn s1_s2_id_uri_si_randul_jsonl() {
    assert_eq!(id_definitie("42"), "d:42");
    assert_eq!(id_proverb(7), "p:7");
    assert_eq!(id_teatru("1378", 3), "t:1378:3");
    let p = Pereche { intrebare: String::from("Ce este Lunca?"), raspuns: String::from("Lunca este o vale \"largă\".\nAlt rând"), cuvinte_tipar: 2 };
    let s = Scrisa { id: id_definitie("42"), parte: "definitii", sursa: String::from("Wikipedia RO: Lunca"), domenii: vec![String::from("D05-geografie")], pereche: p.clone(), cu_semn: None };
    assert_eq!(linie_jsonl(&s), "{\"id\": \"d:42\", \"parte\": \"definitii\", \"sursa\": \"Wikipedia RO: Lunca\", \"domenii\": [\"D05-geografie\"], \"intrebare\": \"Ce este Lunca?\", \"raspuns\": \"Lunca este o vale \\\"largă\\\".\\nAlt rând\", \"cuvinte_tipar\": 2}");
    let t = Scrisa { id: id_teatru("9", 1), parte: "teatru", sursa: String::from("x"), domenii: vec![], pereche: p, cu_semn: Some(true) };
    assert!(linie_jsonl(&t).ends_with("\"cuvinte_tipar\": 2, \"cu_semn\": true}"));
    assert!(!linie_jsonl(&t).contains("domenii"));
}

#[test]
fn s3_lista_de_scos() {
    let l = citeste_scoase("# comentariu\nrand\tcod\n98\tVULGAR\n\n208\tINDOIALA\r\nstricat\tX\n499\tURA\n");
    assert_eq!(l, vec![(98, String::from("VULGAR")), (208, String::from("INDOIALA")), (499, String::from("URA"))]);
}

#[test]
fn s4_proba_dupa_rang_nu_dupa_ordine() {
    let ids: Vec<String> = (1..=50).map(|i| format!("p:{i}")).collect();
    let a = alege_proba("sămânță", &ids, 5);
    assert_eq!(a.len(), 5);
    let mut inv = ids.clone();
    inv.reverse();
    let b: Vec<String> = alege_proba("sămânță", &inv, 5).into_iter().map(|i| inv[i].clone()).collect();
    let a: Vec<String> = a.into_iter().map(|i| ids[i].clone()).collect();
    assert_eq!(a, b);
    assert_ne!(a, alege_proba("alta", &ids, 5).into_iter().map(|i| ids[i].clone()).collect::<Vec<_>>());
    assert_eq!(alege_proba("x", &ids[..3], 10).len(), 3);
}

fn dosar(n: &str) -> PathBuf {
    let d = std::env::temp_dir().join(format!("perechi_ro_test_{}_{n}", std::process::id()));
    let _ = fs::remove_dir_all(&d);
    fs::create_dir_all(&d).unwrap();
    d
}

fn ruleaza(args: &[&str]) -> String {
    let o = Command::new(env!("CARGO_BIN_EXE_perechi_ro")).args(args).output().unwrap();
    assert!(o.status.success(), "{}", String::from_utf8_lossy(&o.stderr));
    String::from_utf8(o.stdout).unwrap()
}

const LUNG: &str = " Textul continuă cu destule cuvinte ca articolul să treacă pragul de trei sute de caractere al raftului, fără să schimbe nimic din prima frază, care rămâne singura luată de program pentru pereche, iar restul textului e doar umplutură scrisă de noi pentru test, cu încă o bucată adăugată ca să fie sigur peste prag.";

fn intrari(d: &PathBuf) -> [String; 6] {
    let art = [
        ("1", "Lunca", format!("Lunca este o vale largă de râu.{LUNG}")),
        ("2", "Ion Popescu (actor)", format!("Ion Popescu (n. 1980) este un actor inventat.{LUNG}")),
        ("3", "Ion Vechiul", format!("Ion Vechiul (n. 1901 – d. 1970) este un autor inventat.{LUNG}")),
        ("4", "Listă de râuri", format!("Lista este o listă.{LUNG}")),
        ("5", "Dealul", format!("Dealul este o formă de relief.{LUNG}")),
    ];
    let mut a = String::new();
    for (id, t, x) in &art { a.push_str(&format!("{{\"id\": {id}, \"title\": \"{t}\", \"text\": \"{x}\"}}\n")); }
    let raft = "1\tLunca\tgeo\n2\tIon Popescu (actor)\toameni\n3\tIon Vechiul\toameni\n4\tListă de râuri\tgeo\n5\tDealul\tgeo,locuri\n";
    let dom = "geo\tD05-geografie\noameni\tD08-biografii\nlocuri\tDx-locuri-asezari\n";
    let cat = "{\"id\": \"2\", \"categorii\": [\"Nașteri_în_1980\"]}\n{\"id\": \"3\", \"categorii\": [\"Nașteri_în_1901\", \"Decese_în_1970\"]}\n";
    let prov = "{\"pagina\": \"Proverbe românești\", \"text\": \"Apa trece, pietrele rămân.\", \"explicatie\": \"Ce e trainic rămâne\"}\n\
{\"pagina\": \"Proverbe românești\", \"text\": \"Un proverb de scos.\", \"explicatie\": \"De scos\"}\n\
{\"pagina\": \"Proverbe latine\", \"text\": \"Altul.\", \"explicatie\": \"Nu\"}\n\
{\"pagina\": \"Proverbe românești\", \"text\": \"Un proverb la limită.\", \"explicatie\": \"La limită\"}\n";
    let scos = "# test\nrand\tcod\n2\tVULGAR\n4\tINDOIALA\n";
    let mut f = Vec::new();
    for (n, t) in [("articole.jsonl", a.as_str()), ("rafturi.tsv", raft), ("domenii.tsv", dom), ("categorii.jsonl", cat), ("proverbe.jsonl", prov), ("scos.tsv", scos)] {
        let p = d.join(n);
        fs::write(&p, t).unwrap();
        f.push(p.to_string_lossy().into_owned());
    }
    [f[0].clone(), f[1].clone(), f[2].clone(), f[3].clone(), f[4].clone(), f[5].clone()]
}

#[test]
fn fara_optiunile_noi_numerele_sunt_ca_in_0_1() {
    let d = dosar("vechi");
    let [a, r, dm, _, p, _] = intrari(&d);
    let o = ruleaza(&["--articole", &a, "--rafturi", &r, "--domenii", &dm, "--proverbe", &p]);
    assert!(o.contains("\"numarate_pe_raft\": 5,"), "{o}");
    assert!(o.contains("\"total\": {\"perechi\": 4,"), "{o}");
    assert!(!o.contains("scrise") && !o.contains("in_viata_nascut") && !o.contains("scoase_din_lista"));
    assert!(o.contains("\"proverbe\": {\"citite\": 4, \"randuri_stricate\": 0, \"pe_pagina\": 3, \"fara_explicatie_sau_cu_gol\": 0, \"total\": {\"perechi\": 3,"), "{o}");
    let _ = fs::remove_dir_all(&d);
}

#[test]
fn scrie_cu_regula_2b_lista_de_scos_si_proba() {
    let d = dosar("nou");
    let [a, r, dm, c, p, s] = intrari(&d);
    let out = d.join("iesire");
    let pr = d.join("proba");
    let args = ["--articole", &a, "--rafturi", &r, "--domenii", &dm, "--categorii", &c, "--in-viata-nasteri",
        "--proverbe", &p, "--proverbe-scoase", &s, "--scrie", out.to_str().unwrap(),
        "--proba-saminta", "t1", "--proba-n", "10", "--proba-iesire", pr.to_str().unwrap()];
    let o = ruleaza(&args);
    // 2b: Ion Popescu (n. 1980, fără deces) iese; Ion Vechiul are „Decese” și rămâne (dar „este” → pereche)
    assert!(o.contains("\"in_viata_nascut\": 1, \"numarate_pe_raft\": 4,"), "{o}");
    let def = fs::read_to_string(out.join("definitii.jsonl")).unwrap();
    assert_eq!(def.lines().count(), 3);
    assert!(def.contains("\"id\": \"d:1\"") && def.contains("\"id\": \"d:3\"") && def.contains("\"id\": \"d:5\"") && !def.contains("d:2"));
    assert!(def.contains("\"domenii\": [\"D05-geografie\"], \"intrebare\": \"Ce este Dealul?\", \"raspuns\": \"Dealul este o formă de relief.\""));
    // S3: rândul 2 (VULGAR) și rândul 4 (INDOIALA) nu se scriu
    let pv = fs::read_to_string(out.join("proverbe.jsonl")).unwrap();
    assert_eq!(pv.lines().count(), 1);
    assert!(pv.starts_with("{\"id\": \"p:1\", \"parte\": \"proverbe\""));
    assert!(o.contains("\"in_lista_de_scos\": 2, \"scoase_din_lista\": {\"INDOIALA\": 1, \"VULGAR\": 1}, \"total\": {\"perechi\": 1,"), "{o}");
    // sumele scrise în numărători sunt ale fișierelor
    assert!(o.contains(&format!("\"definitii.jsonl\": {{\"randuri\": 3, \"octeti\": {}, \"sha256\": \"{}\"}}", def.len(), numara_domenii::sha256_hex(def.as_bytes()))), "{o}");
    assert!(fs::read_to_string(out.join("ATRIBUIRE.txt")).unwrap().contains("CC BY-SA 4.0"));
    // S4: proba are toate perechile (mai puține decât n) și se reface la fel
    let md = fs::read_to_string(pr.join("proba.md")).unwrap();
    assert!(md.contains("## definitii (3 alese din 3)") && md.contains("## proverbe (1 alese din 1)"));
    let t1 = fs::read_to_string(pr.join("proba_ids.tsv")).unwrap();
    assert_eq!(t1.lines().count(), 2 + 4);
    let o2 = ruleaza(&args);
    assert_eq!(o, o2);
    assert_eq!(t1, fs::read_to_string(pr.join("proba_ids.tsv")).unwrap());
    // --pastreaza-cod INDOIALA: rândul 4 revine
    let o3 = ruleaza(&["--proverbe", &p, "--proverbe-scoase", &s, "--pastreaza-cod", "INDOIALA", "--scrie", out.to_str().unwrap()]);
    assert!(o3.contains("\"in_lista_de_scos\": 1, \"scoase_din_lista\": {\"VULGAR\": 1}, \"coduri_pastrate\": [\"INDOIALA\"], \"total\": {\"perechi\": 2,"), "{o3}");
    let _ = fs::remove_dir_all(&d);
}
