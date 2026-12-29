// Test pe texte inventate de sesiunea `biblioteca` (30 dec 2026); niciun text din vreo sursă și niciun mesaj real.
// `--fara-titlu` (0.2.1): implicit oprit — ieșirea fără el rămâne cea de dinainte; cu el, titlul nu intră în JSONL.
use std::process::Command;

fn dosar(nume: &str) -> std::path::PathBuf {
    let d = std::env::temp_dir().join(format!("primire_fara_titlu_{}_{}", std::process::id(), nume));
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).unwrap();
    d
}

fn ruleaza(intrare: &std::path::Path, iesire: &std::path::Path, voie: &std::path::Path, cu: bool) -> (String, String) {
    let mut c = Command::new(env!("CARGO_BIN_EXE_primire_text"));
    c.args(["--raft", "prieteni", "--dosar", intrare.to_str().unwrap(), "--iesire", iesire.to_str().unwrap()]);
    c.args(["--voie", voie.to_str().unwrap()]);
    if cu {
        c.arg("--fara-titlu");
    }
    let o = c.output().unwrap();
    assert!(o.status.success(), "{}", String::from_utf8_lossy(&o.stderr));
    let mut j = std::fs::read_to_string(iesire.join("invatare/prieteni.jsonl")).unwrap();
    j.push_str(&std::fs::read_to_string(iesire.join("DOAR-PENTRU-MASURARE/prieteni.jsonl")).unwrap());
    (j, std::fs::read_to_string(iesire.join("numaratori.json")).unwrap())
}

#[test]
fn titlul_afara_doar_la_cerere() {
    let r = dosar("intrare");
    let corp_a = "A: buna, ce mai faci azi dupa drum\nB: bine, am ajuns acasa si m-am odihnit putin\n";
    let corp_b = "A: mergem maine la piata dimineata devreme\nB: da, dar numai daca nu ploua prea tare\n";
    std::fs::write(r.join("w01-drum-01.txt"), format!("Conversație\n\n{}", corp_a)).unwrap();
    std::fs::write(r.join("w02-piata-01.txt"), format!("Conversație\n\n{}", corp_b)).unwrap();
    // același corp sub alt titlu: fără `--fara-titlu` intră (textul întreg diferă), cu el e DUBLURA
    std::fs::write(r.join("w03-piata-01.txt"), format!("Alt titlu\n\n{}", corp_b)).unwrap();
    let voie = dosar("voie").join("voie.tsv");
    std::fs::write(&voie, "w01\t2026-12-30\tspus lui Adrian\nw02\t2026-12-30\tspus lui Adrian\nw03\t2026-12-30\tspus lui Adrian\n").unwrap();

    let (j0, n0) = ruleaza(&r, &dosar("fara_optiune"), &voie, false);
    let (j1, n1) = ruleaza(&r, &dosar("cu_optiune"), &voie, true);
    // implicit: titlul e în text, nu apare câmpul nou
    assert_eq!(j0.matches("Conversație\\n\\n").count(), 2);
    assert!(!n0.contains("fara_titlu"));
    assert!(n0.contains("\"primite\": 3"));
    // cu opțiunea: niciun titlu în JSONL, câmpul scris, a treia e dublură
    assert!(!j1.contains("Conversație") && !j1.contains("Alt titlu"));
    assert!(j1.contains("\"text\": \"A: buna"));
    assert!(n1.contains("\"fara_titlu\": true,"));
    assert!(n1.contains("\"primite\": 2") && n1.contains("\"DUBLURA\": 1"));
    // cuvintele: exact cele 2 titluri de un cuvânt mai puțin, pentru w01 + w02 (w03 a ieșit)
    let cuv = |n: &str| -> usize {
        // suma „cuvinte” din invatare + validare
        n.match_indices("\"cuvinte\": ").map(|(i, m)| n[i + m.len()..].split(|c: char| !c.is_ascii_digit()).next().unwrap().parse::<usize>().unwrap()).sum()
    };
    let w01_w02 = corp_a.split_whitespace().count() + corp_b.split_whitespace().count();
    assert_eq!(cuv(&n1), w01_w02);
    assert_eq!(cuv(&n0), w01_w02 + 2 + "Alt titlu".split_whitespace().count() + corp_b.split_whitespace().count());
}
