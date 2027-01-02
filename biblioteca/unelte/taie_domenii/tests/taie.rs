//! Testele lui `taie_domenii` (texte inventate de noi; fișierele de probă ale lui `numara_domenii`, tot inventate).
use std::fs;
use std::process::Command;
use taie_domenii::*;

#[test]
fn r2_r3_golurile_si_randul() {
    assert_eq!(goluri("a […] b […]"), 2);
    assert_eq!(goluri("fără"), 0);
    let t = Taiat { id: "7", titlu: "X \"y\"", domenii: vec!["D04-a", "D06-b"], cuvinte: 3, in_w2: true, calitate: false, text: "unu […]\ndoi" };
    assert_eq!(linie(&t), "{\"id\": \"7\", \"title\": \"X \\\"y\\\"\", \"domenii\": [\"D04-a\", \"D06-b\"], \"cuvinte\": 3, \"ciot\": true, \"in_w2\": true, \"calitate\": false, \"goluri\": 1, \"text\": \"unu […]\\ndoi\"}");
}

#[test]
fn r1_r4_pe_fisierele_de_proba_ale_lui_numara_domenii() {
    let p = concat!(env!("CARGO_MANIFEST_DIR"), "/../numara_domenii/tests/proba/");
    let d = std::env::temp_dir().join(format!("taie_domenii_test_{}", std::process::id()));
    let _ = fs::remove_dir_all(&d);
    // aceleași intrări ca ruleaza.sh (regula 2b): numara_domenii 0.4.0 scoate id 6 și numără reuniunea
    let mut art = fs::read_to_string(format!("{p}articole.jsonl")).unwrap();
    art = art.replacen("\"text\": \"Lorem Lorem", "\"text\": \"[…] Lorem Lorem", 1); // primul articol (id 1) primește un gol
    fs::create_dir_all(&d).unwrap();
    fs::write(d.join("articole.jsonl"), &art).unwrap();
    let o = Command::new(env!("CARGO_BIN_EXE_taie_domenii")).args([
        "--rafturi", &format!("{p}rafturi.tsv"), "--domenii", &format!("{p}domenii.tsv"), "--articole", d.join("articole.jsonl").to_str().unwrap(),
        "--w2", &format!("{p}w2_id_titlu.tsv"), "--categorii", &format!("{p}categorii_2b.jsonl"), "--calitate", &format!("{p}calitate.txt"),
        "--iesire", d.join("o").to_str().unwrap()]).output().unwrap();
    assert!(o.status.success(), "{}", String::from_utf8_lossy(&o.stderr));
    let m = fs::read_to_string(d.join("o/manifest.json")).unwrap();
    let a = fs::read_to_string(d.join("o/articole.jsonl")).unwrap();
    let g = fs::read_to_string(d.join("o/cu_goluri.jsonl")).unwrap();
    // id 1 are gol → cu_goluri; id 6 (n. 1950, fără „Decese”) iese prin 2b; id 3 (semn în viață), 4 (automat), 2 (scurt), 5 (fără domeniu) ies; 7 doar Dx
    assert!(g.starts_with("{\"id\": \"1\", \"title\": \"Fizica\", \"domenii\": [\"D04-fizica-chimie-stiinta-de-baza\"]"), "{g}");
    assert_eq!(g.lines().count(), 1);
    assert!(a.contains("\"id\": \"9\"") && !a.contains("\"id\": \"6\"") && !a.contains("\"id\": \"7\"") && !a.contains("\"id\": \"3\""), "{a}");
    assert!(m.contains("\"in_viata_nascut\": 1,"), "{m}");
    assert!(m.contains("\"semne_gol\": 1,"), "{m}");
    python_json(&d.join("o/manifest.json"));
    let _ = fs::remove_dir_all(&d);
}

fn python_json(f: &std::path::Path) {
    let o = Command::new("python3").args(["-I", "-c", "import json,sys; json.load(open(sys.argv[1]))", f.to_str().unwrap()]).output();
    if let Ok(o) = o { assert!(o.status.success(), "manifest.json nu e JSON"); }
}
