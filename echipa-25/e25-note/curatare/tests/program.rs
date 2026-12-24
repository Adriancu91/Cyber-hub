//! Programul `curata` cap la cap: fișierele scrise, refuzul unui fișier care nu e UTF-8, `--cod`, `--intoarce`.

use std::process::Command;

fn dosar(n: &str) -> std::path::PathBuf {
    let d = std::env::temp_dir().join(format!("curatare-test-{}-{}", n, std::process::id()));
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).unwrap();
    d
}

#[test]
fn cap_la_cap() {
    let d = dosar("a");
    let intrare = "È˜tiinÈ›a ºi ţara\n";
    std::fs::write(d.join("in.txt"), intrare).unwrap();
    let p = d.join("iesire");
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg(d.join("in.txt")).arg(&p).status().unwrap();
    assert_eq!(st.code(), Some(0));
    let r = curatare::curata(intrare);
    let citeste = |s: &str| std::fs::read_to_string(format!("{}{}", p.display(), s)).unwrap();
    assert_eq!(citeste(".txt"), r.text());
    assert_eq!(citeste(".jurnal.jsonl"), r.jurnal());
    assert_eq!(citeste(".ambigue.jsonl"), r.ambigue());
    assert_eq!(citeste(".rezumat.json"), r.rezumat());
    assert_eq!(r.text(), "Știința și țara\n");
    let st = Command::new(env!("CARGO_BIN_EXE_curata"))
        .args(["--intoarce"]).arg(format!("{}.txt", p.display())).arg(format!("{}.jurnal.jsonl", p.display())).arg(d.join("inapoi.txt"))
        .status().unwrap();
    assert_eq!(st.code(), Some(0));
    assert_eq!(std::fs::read_to_string(d.join("inapoi.txt")).unwrap(), intrare);
}

#[test]
fn fisier_cp1250() {
    let d = dosar("b");
    std::fs::write(d.join("in.txt"), b"\xAAtiin\xFEa \xBAi \xE3\n").unwrap(); // „Ştiinţa şi ă” în cp1250
    let p = d.join("iesire");
    let o = Command::new(env!("CARGO_BIN_EXE_curata")).arg(d.join("in.txt")).arg(&p).output().unwrap();
    assert_eq!(o.status.code(), Some(2));
    assert!(String::from_utf8_lossy(&o.stderr).contains("nu e UTF-8 valid (octetul 0)"));
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg(d.join("in.txt")).arg(&p).args(["--cod", "cp1250"]).status().unwrap();
    assert_eq!(st.code(), Some(0));
    assert_eq!(std::fs::read_to_string(format!("{}.txt", p.display())).unwrap(), "Știința și ă\n");
    let o = Command::new(env!("CARGO_BIN_EXE_curata")).arg(d.join("in.txt")).arg(&p).args(["--cod", "x"]).output().unwrap();
    assert_eq!(o.status.code(), Some(2));
}

#[test]
fn fara_o_parte() {
    let d = dosar("c");
    std::fs::write(d.join("in.txt"), "Ştiin-
ţa  



şi ă
").unwrap();
    let p = d.join("iesire");
    let rul = |extra: &[&str]| {
        let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg(d.join("in.txt")).arg(&p).args(extra).status().unwrap();
        (st.code(), std::fs::read_to_string(format!("{}.txt", p.display())).unwrap_or_default())
    };
    assert_eq!(rul(&[]), (Some(0), String::from("Știința

și ă
")));
    assert_eq!(rul(&["--fara", "forma"]), (Some(0), String::from("Știin-
ța  



și ă
")));
    assert_eq!(rul(&["--fara", "diacritice"]), (Some(0), String::from("Ştiinţa

şi ă
")));
    assert_eq!(rul(&["--fara", "x"]).0, Some(2));
}

#[test]
fn dubluri_cap_la_cap() {
    let d = dosar("d");
    let t = "{\"id\":\"a\",\"text\":\"unu doi trei patru cinci șase șapte\"}\n{\"id\":\"b\",\"text\":\"Unu, doi trei patru cinci şase şapte\"}\n{\"id\":\"c\",\"text\":\"\"}\n";
    std::fs::write(d.join("t.jsonl"), t).unwrap();
    let p = d.join("r");
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg("--dubluri").arg(d.join("t.jsonl")).arg(&p).status().unwrap();
    assert_eq!(st.code(), Some(0));
    let r = std::fs::read_to_string(format!("{}.dubluri.jsonl", p.display())).unwrap();
    assert_eq!(r, "{\"id\":\"b\",\"fel\":\"identic\",\"dublura_lui\":\"a\"}\n{\"id\":\"c\",\"fel\":\"gol\"}\n");
    std::fs::write(d.join("rau.jsonl"), "{\"id\":3}\n").unwrap();
    let o = Command::new(env!("CARGO_BIN_EXE_curata")).arg("--dubluri").arg(d.join("rau.jsonl")).arg(&p).output().unwrap();
    assert_eq!(o.status.code(), Some(2));
}

#[test]
fn limba_cap_la_cap() {
    let d = dosar("e");
    let t = "{\"id\":\"a\",\"text\":\"Aceasta este o propoziție scrisă în limba română, cu diacritice.\"}\n{\"id\":\"b\",\"text\":\"This is a sentence written in plain English, nothing more.\"}\n{\"id\":\"c\",\"text\":\"scurt\"}\n";
    std::fs::write(d.join("t.jsonl"), t).unwrap();
    let p = d.join("r");
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg("--limba").arg(d.join("t.jsonl")).arg(&p).status().unwrap();
    assert_eq!(st.code(), Some(0));
    let r = std::fs::read_to_string(format!("{}.limba.jsonl", p.display())).unwrap();
    let l: Vec<&str> = r.lines().collect();
    assert!(l[0].contains("\"limba\":\"ro\"") && l[1].contains("\"limba\":\"en\"") && l[2].contains("\"limba\":\"scurt\""), "{}", r);
}

#[test]
fn sita_cap_la_cap() {
    let d = dosar("s");
    let ro = "Dimineața am plecat devreme spre gară, fiindcă trenul spre Iași pleca la șapte. Bunica ne-a pus în traistă pâine caldă, brânză și câteva mere din grădină. Pe drum am văzut o căruță.";
    let en = "We left early in the morning because the train was due at seven. The old man fixed the fence and then sat down to rest in the shade of the tree.";
    let t = format!("{{\"id\":\"a\",\"text\":\"{}\"}}\n{{\"id\":\"b\",\"text\":\"{}\"}}\n{{\"id\":\"c\",\"text\":\"scurt\"}}\n", ro, en);
    std::fs::write(d.join("t.jsonl"), &t).unwrap();
    let p = d.join("r");
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg("--sita").arg(d.join("t.jsonl")).arg(&p).status().unwrap();
    assert_eq!(st.code(), Some(0));
    let r = std::fs::read_to_string(format!("{}.sita.jsonl", p.display())).unwrap();
    let l: Vec<&str> = r.lines().collect();
    assert!(l[0].contains("\"verdict\":\"trece\"") && l[1].contains("\"LIMBA\"") && l[2].contains("\"SCURT\""), "{}", r);
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg("--sita").arg(d.join("t.jsonl")).arg(&p).args(["--limba", "en"]).status().unwrap();
    assert_eq!(st.code(), Some(0));
    let r = std::fs::read_to_string(format!("{}.sita.jsonl", p.display())).unwrap();
    assert!(r.lines().nth(0).unwrap().contains("\"LIMBA\"") && r.lines().nth(1).unwrap().contains("\"trece\""), "{}", r);
    let rez = std::fs::read_to_string(format!("{}.sita-rezumat.json", p.display())).unwrap();
    assert!(rez.contains("\"limba_raftului\": \"en\""));
    let o = Command::new(env!("CARGO_BIN_EXE_curata")).arg("--sita").arg(d.join("t.jsonl")).arg(&p).args(["--limba", "fr"]).output().unwrap();
    assert_eq!(o.status.code(), Some(2));
}

#[test]
fn lipeste_cap_la_cap() {
    let d = dosar("l");
    let r = "Dimineața am plecat devreme spre gară, fiindcă trenul\nspre Iași pleca la șapte. Bunica ne-a pus în traistă\npâine caldă, brânză și câteva mere din grădină. Pe drum\nam văzut o căruță încărcată cu lemne, trasă de doi cai\nobosiți.\n\nÎnvățătoarea le-a cerut elevilor să scrie o compunere\ndespre iarnă, iar copiii au alergat pe câmp până seara.\n";
    std::fs::write(d.join("in.txt"), r).unwrap();
    let p = d.join("o");
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg(d.join("in.txt")).arg(&p).arg("--lipeste").status().unwrap();
    assert_eq!(st.code(), Some(0));
    let o = std::fs::read_to_string(format!("{}.txt", p.display())).unwrap();
    assert_eq!(o.matches('\n').count(), 3, "{}", o);
    assert!(o.contains("trenul spre Iași") && o.contains("obosiți.\n\nÎnvățătoarea"));
    let rez = std::fs::read_to_string(format!("{}.rezumat.json", p.display())).unwrap();
    assert!(rez.contains("\"forma.lipire_rand\": 5"), "{}", rez);
    let st = Command::new(env!("CARGO_BIN_EXE_curata"))
        .arg("--intoarce").arg(format!("{}.txt", p.display())).arg(format!("{}.jurnal.jsonl", p.display())).arg(d.join("inapoi.txt"))
        .status().unwrap();
    assert_eq!(st.code(), Some(0));
    assert_eq!(std::fs::read_to_string(d.join("inapoi.txt")).unwrap(), r);
    let st = Command::new(env!("CARGO_BIN_EXE_curata")).arg(d.join("in.txt")).arg(&p).status().unwrap();
    assert_eq!(st.code(), Some(0));
    let rez = std::fs::read_to_string(format!("{}.rezumat.json", p.display())).unwrap();
    assert!(!rez.contains("lipire"), "fără --lipeste rezumatul rămâne ca înainte");
}
