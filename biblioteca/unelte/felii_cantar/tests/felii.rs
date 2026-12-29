use felii_cantar::*;

#[test]
fn fnv_vector_public() {
    // vectorul public FNV-1a 64: "a" -> 0xaf63dc4c8601ec8c
    assert_eq!(fnv1a64(b"", b"a"), 0xaf63dc4c8601ec8c);
    assert_eq!(fnv1a64(b"", b""), 0xcbf29ce484222325);
}

#[test]
fn taie_la_spatiu_merge() {
    assert_eq!(taie_la_spatiu("ana are mere", 7), "ana are");
    assert_eq!(taie_la_spatiu("ana are mere", 6), "ana");
    assert_eq!(taie_la_spatiu("ana are mere", 2), "");
    assert_eq!(taie_la_spatiu("ăăă ăăă", 7), "ăăă");
    assert_eq!(taie_la_spatiu("scurt", 100), "scurt");
}

fn text(k: usize, n: usize) -> String {
    let mut s = String::new();
    for i in 0..n {
        s.push_str(&format!("cuvânt{}x{} ", k, i));
    }
    s.trim_end().to_string()
}

#[test]
fn feliile_sunt_despartite_si_nu_trec_de_limita() {
    let v: Vec<String> = (0..60).map(|k| text(k, 5 + (k * 7) % 40)).collect();
    let t: Vec<&str> = v.iter().map(|s| s.as_str()).collect();
    let (b, n) = felii(&t, 2000, 3, false);
    assert_eq!(n.felii.len(), 3);
    for (p, f) in n.felii.iter().enumerate() {
        assert!(f.2 <= 2000);
        assert!(f.1 <= 1);
        let s: usize = b.iter().filter(|x| x.parte == p).map(|x| x.text.len()).sum();
        assert_eq!(s, f.2);
    }
    let mut nrs: Vec<usize> = b.iter().map(|x| x.nr).collect();
    let k = nrs.len();
    nrs.sort();
    nrs.dedup();
    assert_eq!(nrs.len(), k, "un text în două felii");
    for x in b.iter() {
        assert!(t[x.nr].starts_with(x.text));
        assert_eq!(x.taiat, x.text.len() < t[x.nr].len());
    }
}

#[test]
fn ordinea_nu_depinde_de_locul_din_fisier() {
    let v: Vec<String> = (0..40).map(|k| text(k, 10)).collect();
    let t: Vec<&str> = v.iter().map(|s| s.as_str()).collect();
    let mut r = t.clone();
    r.reverse();
    let (a, _) = felii(&t, 1500, 1, false);
    let (b, _) = felii(&r, 1500, 1, false);
    let ta: Vec<&str> = a.iter().map(|x| x.text).collect();
    let tb: Vec<&str> = b.iter().map(|x| x.text).collect();
    assert_eq!(ta, tb);
}

#[test]
fn busola_reguli() {
    let bun = "Râul curge încet prin vale, iar satul își trăiește zilele liniștit, cu oameni harnici și cu povești vechi.\n".repeat(20);
    assert_eq!(motiv_busola(&bun), None);
    assert_eq!(motiv_busola("scurt și ăla"), Some("LUNGIME"));
    let cifre = format!("{}{}", bun, "1234567890 ".repeat(40));
    assert_eq!(motiv_busola(&cifre), Some("CIFRE"));
    let semne = format!("{}{}", bun, "— — — ... ;;; ".repeat(150));
    assert_eq!(motiv_busola(&semne), Some("LITERE"));
    let fara = "The river runs slowly through the valley and the village lives its days in peace with old stories.\n".repeat(20);
    assert_eq!(motiv_busola(&fara), Some("FARA_DIACRITICE"));
    let lista = "Țară și oraș\n".repeat(150);
    assert_eq!(motiv_busola(&lista), Some("RANDURI_SCURTE"));
    let v = vec![bun.as_str(), "  ", lista.as_str()];
    let (b, n) = felii(&v, 1_000_000, 1, true);
    assert_eq!((n.gol, n.busola_trec, b.len()), (1, 1, 1));
}

#[test]
fn randul_e_json_bun() {
    let b = Bucata { nr: 3, parte: 1, text: "a \"b\"\nc", taiat: true };
    let r = rand("wikisource", &b);
    assert_eq!(r, "{\"raft\": \"wikisource\", \"parte\": 1, \"nr\": 3, \"taiat\": true, \"text\": \"a \\\"b\\\"\\nc\"}\n");
    assert!(json::citeste(r.trim_end()).is_ok());
}

#[test]
fn literele_sunt_lista_scrisa() {
    for c in ['a', 'Z', 'ș', 'Ț', 'é', 'ж', 'λ'] {
        assert!(litera(c), "{}", c);
    }
    for c in ['1', '×', '÷', '中', '-', '\u{0301}', ' '] {
        assert!(!litera(c), "{}", c);
    }
}
