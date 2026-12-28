// Teste pentru modul JSONL (0.2.0), pe perechi inventate de sesiunea `biblioteca` (28 dec 2026); niciun text din vreo sursă.
use primire_text::*;
use std::process::Command;

#[test]
fn cautarea_pe_pereche() {
    assert!(verifica_pereche("Ce faci azi?", "Citesc o carte despre mări.", &[]).is_empty());
    let g = verifica_pereche("Unde stă Vasile Pop?", "Nu știu.", &[]);
    assert_eq!(g.len(), 1);
    assert_eq!((g[0].0, g[0].1.ce.as_str(), parte(g[0].1.rand)), ("NUME_OAMENI", "Vasile Pop", "întrebarea"));
    let g = verifica_pereche("Ce număr are?", "Sună la 0712345678 sau scrie la a@b.ro", &[]);
    assert_eq!((g[0].0, parte(g[0].1.rand)), ("DATE_OAMENI", "răspunsul"));
    let g = verifica_pereche("Vezi https://exemplu.ro", "Bine.", &[]);
    assert_eq!(g[0].0, "LEGATURA");
    // un rând nou în răspuns nu schimbă unde e găsit
    let g = verifica_pereche("Spune ceva.", "Primul rând.\nApoi Maria Ionescu a venit.", &[]);
    assert_eq!(parte(g[0].1.rand), "răspunsul");
    // cuvintele lăsate de Adrian ridică un nume de personaj
    let lasate = vec![String::from("vasile"), String::from("pop")];
    assert!(verifica_pereche("Unde stă Vasile Pop?", "Nu știu.", &lasate).is_empty());
    assert_eq!(amprenta_pereche("a", "b"), amprenta("a\nb"));
    assert_eq!(amprenta_pereche("a", "b").len(), 12);
}

fn rand(eticheta: &str, nr: usize, q: &str, r: &str) -> String {
    let mut o = String::from("{\"eticheta\":");
    aduna_set_scrie(&mut o, eticheta);
    o.push_str(&format!(",\"fel\":\"lasat\",\"nr_original\":{},\"nr_indreptat\":{},\"discutie\":1,\"intrebare\":", nr, nr));
    aduna_set_scrie(&mut o, q);
    o.push_str(",\"raspuns\":");
    aduna_set_scrie(&mut o, r);
    o.push('}');
    o
}

fn aduna_set_scrie(o: &mut String, t: &str) {
    o.push('"');
    for c in t.chars() {
        match c {
            '"' => o.push_str("\\\""),
            '\\' => o.push_str("\\\\"),
            '\n' => o.push_str("\\n"),
            c => o.push(c),
        }
    }
    o.push('"');
}

fn dosar(nume: &str) -> std::path::PathBuf {
    let d = std::env::temp_dir().join(format!("primire_jsonl_test_{}_{}", nume, std::process::id()));
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).unwrap();
    d
}

#[test]
fn programul_intreg() {
    let k = compara_chat::ETICHETA_KRONOS;
    let a = compara_chat::ETICHETA_ADRIAN;
    let d = dosar("intreg");
    let intr = d.join("in");
    std::fs::create_dir_all(&intr).unwrap();
    let kr = [rand(k, 1, "Ce e apa?", "Un lichid."), rand(k, 2, "Cine e Ion Rusu?", "Un vecin.")].join("\n") + "\n";
    let ad = rand(a, 3, "Câte zile are o săptămână?", "Șapte.") + "\n";
    std::fs::write(intr.join("kronos-primit.jsonl"), &kr).unwrap();
    std::fs::write(intr.join("adrian-scris.jsonl"), &ad).unwrap();
    let exe = env!("CARGO_BIN_EXE_primire_jsonl");
    let ies = d.join("out");
    let st = Command::new(exe).args(["--intrare", intr.to_str().unwrap(), "--iesire", ies.to_str().unwrap()]).output().unwrap();
    assert!(st.status.success(), "{}", String::from_utf8_lossy(&st.stderr));
    let raft_k = std::fs::read_to_string(ies.join("raft/kronos-primit.jsonl")).unwrap();
    assert_eq!(raft_k, rand(k, 1, "Ce e apa?", "Un lichid.") + "\n"); // copiat la octet; perechea 2 oprită
    assert_eq!(std::fs::read_to_string(ies.join("raft/adrian-scris.jsonl")).unwrap(), ad);
    let num = std::fs::read_to_string(ies.join("numaratori.json")).unwrap();
    assert!(num.contains("\"kronos-primit.jsonl\": {\"randuri\": 2, \"primite\": 1, \"ridicate_prin_lasa\": 0, \"oprite\": {\"LEGATURA\": 0, \"DATE_OAMENI\": 0, \"NUME_OAMENI\": 1}"));
    assert!(!num.contains("Rusu") && !num.contains("apa")); // în numărători niciun cuvânt din text
    // ridicarea prin „lasă”, cu amprenta perechii
    let lasa = d.join("lasa.txt");
    std::fs::write(&lasa, format!("# scris de Adrian\nkronos-primit.jsonl#2 {}\n", amprenta_pereche("Cine e Ion Rusu?", "Un vecin."))).unwrap();
    let ies2 = d.join("out2");
    let st = Command::new(exe)
        .args(["--intrare", intr.to_str().unwrap(), "--iesire", ies2.to_str().unwrap(), "--lasa", lasa.to_str().unwrap()])
        .output()
        .unwrap();
    assert!(st.status.success());
    assert_eq!(std::fs::read_to_string(ies2.join("raft/kronos-primit.jsonl")).unwrap(), kr);
    // nimic scris peste un dosar plin
    let st = Command::new(exe).args(["--intrare", intr.to_str().unwrap(), "--iesire", ies.to_str().unwrap()]).output().unwrap();
    assert!(!st.status.success());
    // o etichetă greșită (text de model dat drept text de om) oprește tot
    std::fs::write(intr.join("adrian-scris.jsonl"), rand(k, 3, "Câte zile?", "Șapte.") + "\n").unwrap();
    let st = Command::new(exe).args(["--intrare", intr.to_str().unwrap(), "--iesire", d.join("out3").to_str().unwrap()]).output().unwrap();
    assert!(!st.status.success());
    let _ = std::fs::remove_dir_all(&d);
}
