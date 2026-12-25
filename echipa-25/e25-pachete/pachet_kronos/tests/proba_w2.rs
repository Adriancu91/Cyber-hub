//! Proba lui `proba_w2` (runda 18, partea a doua, `../RAMASE.md` §7): tăierea în felii, tragerea (aceleași numere ca
//! `random.Random(s).sample(range(n), k)` din Python 3.12, scoase în sesiune cu `python3 -c`) și programul, pe fișierul
//! parquet de probă scris de noi (`tests/aur/parquet/snappy_dict.parquet`, `proba/valori_parquet.py`).

use std::path::Path;
use std::process::Command;

use pachet_kronos::proba_felii;

#[test]
fn taierea() {
    assert_eq!(proba_felii::taie(&[], 10), vec![]);
    assert_eq!(proba_felii::taie(&[3, 3, 3, 3, 3], 6), vec![(0, 2), (2, 4), (4, 5)]);
    assert_eq!(proba_felii::taie(&[50, 1, 1], 10), vec![(0, 1), (1, 3)]);
    // un text mai lung decât ținta e o felie întreagă, nerupt
    assert_eq!(proba_felii::taie(&[1, 100_000, 1], 40_000), vec![(0, 2), (2, 3)]);
}

#[test]
fn tragerea_ca_python() {
    let plus1 = |v: Vec<u64>| v.into_iter().map(|x| x + 1).collect::<Vec<_>>();
    assert_eq!(proba_felii::trage(3000, 40, 20261225).unwrap(), vec![1612, 367, 1059, 698, 1257, 692, 2615, 324, 1430,
        2398, 1043, 2575, 3, 1725, 1846, 1671, 371, 992, 2414, 2886, 804, 2491, 828, 1124, 1618, 2876, 1412, 1793, 792, 1862,
        50, 2422, 755, 1852, 993, 2362, 1173, 2849, 2018, 2228]);
    assert_eq!(proba_felii::trage(100, 40, 1).unwrap(), vec![17, 72, 97, 8, 32, 15, 63, 57, 60, 83, 48, 26, 12, 62, 3, 49,
        55, 77, 0, 92, 34, 29, 75, 13, 40, 85, 2, 74, 69, 1, 89, 27, 54, 98, 28, 56, 93, 35, 14, 22]);
    assert_eq!(proba_felii::trage(41, 40, 7).unwrap(), vec![20, 9, 25, 3, 4, 34, 6, 23, 37, 13, 1, 2, 31, 28, 29, 7, 26,
        17, 27, 30, 18, 32, 38, 21, 12, 33, 19, 0, 8, 24, 36, 35, 11, 15, 10, 16, 39, 40, 22, 5]);
    assert_eq!(proba_felii::trage(5, 5, 2230).unwrap(), vec![1, 2, 3, 0, 4]);
    assert_eq!(plus1(proba_felii::trage(15, 5, 7).unwrap()), vec![6, 3, 7, 11, 1]);
    assert!(proba_felii::trage(3, 4, 1).is_err());
}

fn ruleaza(extra: &[&str], nume: &str) -> (std::process::Output, std::path::PathBuf) {
    let pq = Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/aur/parquet/snappy_dict.parquet");
    let ies = std::env::temp_dir().join(format!("proba_w2_{}_{}", nume, std::process::id()));
    let _ = std::fs::remove_dir_all(&ies);
    let mut c = Command::new(env!("CARGO_BIN_EXE_proba_w2"));
    c.arg("--parquet").arg(&pq).args(["--samanta", "7", "--felii", "5", "--cuvinte", "20", "--brut", "--iesire"]).arg(&ies);
    c.args(extra);
    (c.output().unwrap(), ies)
}

#[test]
fn programul() {
    let (o, ies) = ruleaza(&[], "tot");
    assert!(o.status.success(), "{}", String::from_utf8_lossy(&o.stderr));
    let m = std::fs::read_to_string(ies.join("manifest.json")).unwrap();
    for x in ["\"randuri_parquet\": 300,", "\"texte_in_felii\": 300,", "\"felii\": 15,", "\"samanta\": \"7\",",
              "\"alese_texte\": ", "\"curatare\": \"fara (--brut)\","] {
        assert!(m.contains(x), "{} lipsește din\n{}", x, m);
    }
    assert!(m.contains("\"ordinea_tragerii\": [\n  6,\n  3,\n  7,\n  11,\n  1\n ],"), "{}", m);
    let mut f: Vec<String> = std::fs::read_dir(&ies).unwrap().map(|e| e.unwrap().file_name().to_string_lossy().into_owned()).collect();
    f.sort();
    assert_eq!(f, vec!["felia-0001.jsonl", "felia-0003.jsonl", "felia-0006.jsonl", "felia-0007.jsonl", "felia-0011.jsonl",
        "felii.tsv", "manifest.json"]);
    // felia 1: primele 22 de rânduri (textul 0 e gol, deci 0 cuvinte), cu id-urile și titlurile din parquet
    let f1 = std::fs::read_to_string(ies.join("felia-0001.jsonl")).unwrap();
    assert_eq!(f1.lines().count(), 22);
    assert!(f1.starts_with("{\"id\": \"1000\", \"title\": \"Brașov\", \"text\": \"\"}\n{\"id\": \"1007\", \"title\": \"Iași (0)\", \"text\": \"ș\"}\n"));
    let t = std::fs::read_to_string(ies.join("felii.tsv")).unwrap();
    assert_eq!(t.lines().count(), 16);
    assert!(t.contains("\n1\t22\t20\t1000\t1147\n"));
    // a doua oară în același dosar: refuzat
    let mut c = Command::new(env!("CARGO_BIN_EXE_proba_w2"));
    let pq = Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/aur/parquet/snappy_dict.parquet");
    let o = c.arg("--parquet").arg(&pq).args(["--samanta", "7", "--brut", "--iesire"]).arg(&ies).output().unwrap();
    assert_eq!(o.status.code(), Some(1));
    std::fs::remove_dir_all(&ies).unwrap();
}

#[test]
fn programul_fara_ids_si_curatarea() {
    let dir = std::env::temp_dir().join(format!("proba_w2_lista_{}", std::process::id()));
    std::fs::create_dir_all(&dir).unwrap();
    let fara = dir.join("afara.tsv");
    let s: String = (0..300).step_by(10).map(|i| format!("{}\tAFARA-automat\n", 1000 + 7 * i)).collect();
    std::fs::write(&fara, s).unwrap();
    let (o, ies) = ruleaza(&["--fara", fara.to_str().unwrap()], "fara");
    assert!(o.status.success(), "{}", String::from_utf8_lossy(&o.stderr));
    let m = std::fs::read_to_string(ies.join("manifest.json")).unwrap();
    for x in ["\"scoase_fara\": 30,", "\"texte_in_felii\": 270,", "\"felii\": 13,"] {
        assert!(m.contains(x), "{} lipsește din\n{}", x, m);
    }
    assert!(m.contains("\"ordinea_tragerii\": [\n  6,\n  3,\n  7,\n  1,\n  2\n ],"), "{}", m);
    std::fs::remove_dir_all(&ies).unwrap();
    // cu curățarea `wikipedia_ro`, textele de probă (sub 300 de litere) sunt toate prea scurte: nicio felie
    let pq = Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/aur/parquet/snappy_dict.parquet");
    let ies2 = dir.join("cur");
    let o = Command::new(env!("CARGO_BIN_EXE_proba_w2")).arg("--parquet").arg(&pq).args(["--samanta", "1", "--iesire"])
        .arg(&ies2).output().unwrap();
    assert!(o.status.success(), "{}", String::from_utf8_lossy(&o.stderr));
    let m = std::fs::read_to_string(ies2.join("manifest.json")).unwrap();
    for x in ["\"prea_scurte\": 300,", "\"antrenare\": 0,", "\"felii\": 0,"] {
        assert!(m.contains(x), "{} lipsește din\n{}", x, m);
    }
    std::fs::remove_dir_all(&dir).unwrap();
}
