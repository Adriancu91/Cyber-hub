//! Teste pe pagini inventate (niciun text din surse).
use curata_wiki_en::*;

fn we8() -> Vec<String> {
    vec![String::from("{{lang"), String::from("{{FRA}}")]
}

fn lung(s: &str) -> String {
    let mut o = String::new();
    for _ in 0..40 {
        o.push_str(s);
        o.push(' ');
    }
    o
}

#[test]
fn coada_si_categorii() {
    let corp = lung("Alpha beta gamma");
    let text = format!("{}\nCats\n\nReferences\nCats\nMore", corp);
    let mut n = Numar::default();
    let t = curata("X", &text, "[[Category:Cats]]", &we8(), &mut n).unwrap();
    assert_eq!(t, corp.trim_end());
    assert_eq!((n.we2, n.we3), (1, 1));
}

#[test]
fn dezambiguare_si_sabloane() {
    let mut n = Numar::default();
    assert_eq!(curata("A (disambiguation)", &lung("x y"), "", &we8(), &mut n), Err("WE1"));
    assert_eq!(curata("A", &lung("x y"), "{{Disambig}}", &we8(), &mut n), Err("WE1"));
    assert_eq!(curata("A", &lung("x y"), "a {{FRA}} b", &we8(), &mut n), Err("WE8"));
    assert_eq!(curata("A", &lung("x y"), "{{lang-fr|x}}", &we8(), &mut n), Err("WE8"));
    assert_eq!((n.we1, n.we8), (2, 2));
}

#[test]
fn tabel_intretinere_goluri() {
    let corp = lung("Alpha beta gamma");
    let text = format!("{}\n|a||b\n! x\nThis list is not finished; you can help Wikipedia by adding to it.\n\n\n\nEnd line\n\n", corp);
    let mut n = Numar::default();
    let t = curata("X", &text, "", &we8(), &mut n).unwrap();
    assert_eq!(t, format!("{}\n\nEnd line", corp.trim_end()));
    assert_eq!((n.we9, n.we10), (2, 1));
    let g = format!("{} […] […] […] […] […]", corp);
    assert_eq!(curata("X", &g, "", &we8(), &mut n), Err("WE4"));
    assert_eq!(curata("X", "short text", "", &we8(), &mut n), Err("WE6"));
}

#[test]
fn cuvinte_litere_iesire() {
    assert_eq!(cuvinte(" a\tb\r\nc  "), 3);
    assert_eq!(cuvinte("a\u{a0}b"), 1);
    assert!(litera('é') && litera('z') && !litera('×') && !litera('—') && !litera('1'));
    assert_eq!(rand_iesire("1", "T\"", 2, "a\nb"), "{\"id\": \"1\", \"title\": \"T\\\"\", \"cuvinte\": 2, \"text\": \"a\\nb\"}");
    assert_eq!(categorii("[[category: A |s]] [[Category:B]]"), vec![String::from("A"), String::from("B")]);
}
