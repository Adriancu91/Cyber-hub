// Probe for trecerea 78 (e25-revizie-os): P6-719's add_missing (copied from OS a50ee5f1, kernel/src/shell/antrenare_verifica_pachet.rs)
// run on the library's own verdict, host build.
use pachet_kronos::noapte::{verifica, Intrare, Fisier, Asteptari};
use pachet_kronos::sha256::sha256_hex;
include!("p719.rs");
fn run(name: &str, recipe: Vec<u8>, sums_fix: bool) {
    let dir = "/home/claude/os/tests/disk/verifica-pachet/pachete/bun";
    let mut files = Vec::new();
    let mut data = std::collections::BTreeMap::new();
    for e in std::fs::read_dir(dir).unwrap() {
        let e = e.unwrap(); let n = e.file_name().into_string().unwrap();
        let b = if n == "reteta.json" { recipe.clone() } else { std::fs::read(e.path()).unwrap() };
        data.insert(n, b);
    }
    if sums_fix {
        let mut s = String::new();
        for (n, b) in &data { if n != "SHA256SUMS" { s.push_str(&format!("{}  {}\n", sha256_hex(b), n)); } }
        data.insert("SHA256SUMS".into(), s.into_bytes());
    }
    for (n, b) in &data { files.push(Fisier { nume: n.clone(), marime: b.len() as u64, sha256: sha256_hex(b) }); }
    let g = |n: &str| data.get(n).map(|v| &v[..]);
    let input = Intrare { fisiere: files, subdosare: vec![], sume: g("SHA256SUMS"), ferestre: g("ferestre.bin"), reteta: g("reteta.json"),
        index: g("index.json"), start_antet: g("start_f32.kgr"), start_nefinite: Some(0), asteptari: Asteptari { vocabular: Some(64), ..Asteptari::default() } };
    let mut r = verifica(&input);
    let before = r.refuzuri.clone();
    add_missing(&mut r, g("reteta.json").unwrap(), true);
    println!("== {}: biblioteca {} refuzuri -> cu P6-719 {} refuzuri (bun: {})", name, before.len(), r.refuzuri.len(), r.bun());
    for x in &r.refuzuri { println!("   REFUZ {}", x); }
}
fn main() {
    let orig = std::fs::read("/home/claude/os/tests/disk/verifica-pachet/pachete/bun/reteta.json").unwrap();
    run("bun, neschimbat", orig.clone(), false);
    let t = String::from_utf8(orig.clone()).unwrap();
    // remove argumente.straturi (first occurrence of the key inside argumente)
    let i = t.find("\"straturi\"").unwrap();
    let j = i + t[i..].find(',').unwrap() + 1;
    let fara = format!("{}{}", &t[..i], &t[j..]);
    run("fara argumente.straturi (sume refacute)", fara.into_bytes(), true);
}
