//! The probe packages of the OS scenario `verifica-pachet` (hub `echipa-25/e25-integrator/legari/verifica-pachet/`).
//!
//!   fa_pachete <a2/jumatate> <out>            out/pachete/{bun,octet,fereastra,start-nan} + out/antrenare/pachet (= bun)
//!   fa_pachete <a2/jumatate> <out> --mare     out/mare: the recipe as it is (12 x 768, context 16) with a start of the real
//!                                             size (vocabulary 16384: 97.651.200 numbers, ~390 MB); not for the hub
//!
//! `<a2/jumatate>` = `echipa-25/e25-pachete/pachet_kronos/tests/aur/a2/jumatate` (made by Kronos's `unelte/pachet_os_a2.py`:
//! `FORMAT.md`, `ferestre.bin`, `index.json`, `reteta.json`). The small packages move the recipe to a 2 x 16 model (2 heads;
//! the command and `setari_model` made again from `argumente`, as the tool does) and get a start of that shape (vocabulary 64),
//! written here after the KGR1 format (`format_greutati.md` of Kronos, as `e25-pachete` reads it). Each broken package is
//! broken in exactly one way and its sums are made again where the break is not the sum itself.

use std::fs;
use std::io::{BufWriter, Write};
use std::path::{Path, PathBuf};

use pachet_kronos::json::{self, Json};
use pachet_kronos::kfe1::Ferestre;
use pachet_kronos::noapte::{parametri_gpt, tensori_asteptati};
use pachet_kronos::{pyjson, reteta, sha256::sha256_hex};

fn put_text(o: &mut Vec<u8>, s: &str) {
    o.extend_from_slice(&(s.len() as u64).to_le_bytes());
    o.extend_from_slice(s.as_bytes());
}

/// A KGR1 `kronos_gpt` F32 start of the given shape; `nan` puts one NaN in the middle of the data.
fn start(path: &Path, l: u64, h: u64, e: u64, ctx: u64, v: u64, nan: bool) {
    let keys: Vec<(&str, Json)> = vec![
        ("arhitectura", Json::text("kronos_gpt")), ("fel", Json::text("f32")), ("sursa", Json::text("proba e25-integrator (nu un model)")),
        ("n_straturi", Json::Int(l as i64)), ("n_capete", Json::Int(h as i64)), ("n_emb", Json::Int(e as i64)),
        ("context", Json::Int(ctx as i64)), ("vocabular", Json::Int(v as i64)), ("cap_legat", Json::Int(1)),
        ("kronos.setari", Json::text("{}")), ("kronos.vocabular", Json::text("[]")), ("kronos.ordine", Json::text("[]")),
    ];
    let tensors = tensori_asteptati(l, e, v, ctx);
    let mut o = Vec::new();
    o.extend_from_slice(b"KGR1");
    o.extend_from_slice(&1u32.to_le_bytes());
    o.extend_from_slice(&(keys.len() as u64).to_le_bytes());
    o.extend_from_slice(&(tensors.len() as u64).to_le_bytes());
    for (k, val) in &keys {
        put_text(&mut o, k);
        match val {
            Json::Int(x) => {
                o.extend_from_slice(&1u32.to_le_bytes());
                o.extend_from_slice(&x.to_le_bytes());
            }
            Json::Text(s) => {
                o.extend_from_slice(&3u32.to_le_bytes());
                put_text(&mut o, s);
            }
            _ => unreachable!(),
        }
    }
    let mut at = 0u64;
    for (n, shape) in &tensors {
        put_text(&mut o, n);
        o.extend_from_slice(&(shape.len() as u32).to_le_bytes());
        for x in shape {
            o.extend_from_slice(&x.to_le_bytes());
        }
        o.extend_from_slice(&0u32.to_le_bytes()); // F32
        o.extend_from_slice(&at.to_le_bytes());
        at += 4 * shape.iter().product::<u64>();
    }
    while o.len() % 32 != 0 {
        o.push(0);
    }
    let p = parametri_gpt(l, e, v, ctx);
    assert_eq!(at, 4 * p);
    let mut w = BufWriter::with_capacity(1 << 20, fs::File::create(path).unwrap());
    w.write_all(&o).unwrap();
    let mut block = Vec::with_capacity(1 << 20);
    for i in 0..p {
        let x: f32 = if nan && i == p / 2 { f32::NAN } else { ((i % 89) as f32 - 44.0) * 1e-3 };
        block.extend_from_slice(&x.to_le_bytes());
        if block.len() >= 1 << 20 {
            w.write_all(&block).unwrap();
            block.clear();
        }
    }
    w.write_all(&block).unwrap();
    w.flush().unwrap();
}

fn read_json(p: &Path) -> Json {
    json::citeste(&fs::read_to_string(p).unwrap()).unwrap()
}

/// The recipe moved to another model shape (and lot), as the tool would have written it.
fn small_recipe(j: &mut Json, l: i64, h: i64, e: i64) {
    let mut a = j.cheie("argumente").unwrap().clone();
    // the probe's mix is written "en=0.4, wiki=..." (with spaces): the command glued with spaces would have a word the OS
    // does not know (`noapte::comanda_os` refuses it since the crate of 24 Dec 13:33), so the spaces go
    if let Some(t) = a.cheie("amestec").and_then(|x| x.ca_text()).map(|t| t.replace(' ', "")) {
        a.pune("amestec", Json::Text(t));
    }
    a.pune("straturi", Json::Int(l));
    a.pune("capete", Json::Int(h));
    a.pune("n_emb", Json::Int(e));
    let mut s = reteta::setari_model(&a).unwrap();
    s.pune("cale_tokenizer", Json::text(reteta::TOKENIZER));
    s.pune("dispozitiv", a.cheie("dispozitiv").unwrap().clone());
    j.pune("comanda_windows", Json::Text(format!("python -X utf8 unelte/laborator_date.py {}", reteta::argv_din(&a).join(" "))));
    j.pune("setari_model", s);
    j.pune("argumente", a);
}

/// The recipe's `sha256` (for the files it already names) and `SHA256SUMS` (every file of the folder) made again.
fn redo_sums(d: &Path) {
    let mut r = read_json(&d.join("reteta.json"));
    if let Some(Json::Obiect(s)) = r.cheie("sha256").cloned() {
        let new: Vec<(String, Json)> = s.iter().map(|(n, _)| (n.clone(), Json::Text(sha256_hex(&fs::read(d.join(n)).unwrap())))).collect();
        r.pune("sha256", Json::Obiect(new));
    }
    fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
    let mut names: Vec<String> = fs::read_dir(d).unwrap().filter_map(|e| {
        let e = e.unwrap();
        e.file_type().unwrap().is_file().then(|| e.file_name().into_string().unwrap())
    }).filter(|n| n != "SHA256SUMS").collect();
    names.sort();
    let mut s = String::new();
    for n in names {
        s.push_str(&format!("{}  {}\n", sha256_hex(&fs::read(d.join(&n)).unwrap()), n));
    }
    fs::write(d.join("SHA256SUMS"), s).unwrap();
}

fn base(src: &Path, d: &Path) {
    let _ = fs::remove_dir_all(d);
    fs::create_dir_all(d).unwrap();
    for f in ["FORMAT.md", "ferestre.bin", "index.json", "reteta.json"] {
        fs::copy(src.join(f), d.join(f)).unwrap();
    }
}

fn good(src: &Path, d: &Path, nan: bool) {
    base(src, d);
    let mut r = read_json(&d.join("reteta.json"));
    small_recipe(&mut r, 2, 2, 16);
    fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
    start(&d.join("start_f32.kgr"), 2, 2, 16, 16, 64, nan);
    redo_sums(d);
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let (src, out) = (PathBuf::from(&a[1]), PathBuf::from(&a[2]));
    if a.get(3).map(String::as_str) == Some("--mare") {
        let d = out.join("mare");
        base(&src, &d);
        start(&d.join("start_f32.kgr"), 12, 12, 768, 16, 16384, false);
        redo_sums(&d);
        println!("{}: 12 x 768, vocabular 16384, {} numere", d.display(), parametri_gpt(12, 768, 16384, 16));
        return;
    }
    let p = out.join("pachete");
    // the good one, and the same one where the night reads it (`antrenare verifica-pachet` without a name)
    good(&src, &p.join("bun"), false);
    good(&src, &out.join("antrenare/pachet"), false);
    // 1. one byte of ferestre.bin changed, the sums left as they were
    let d = p.join("octet");
    good(&src, &d, false);
    let mut f = fs::read(d.join("ferestre.bin")).unwrap();
    let n = f.len();
    f[n - 1] ^= 1;
    fs::write(d.join("ferestre.bin"), f).unwrap();
    // 2. one window that goes past the end of the sequence (3721 symbols, a window has 16 + 4), sums made again
    let d = p.join("fereastra");
    good(&src, &d, false);
    let mut fe = Ferestre::citeste(&fs::read(d.join("ferestre.bin")).unwrap()).unwrap();
    fe.inceputuri[100] = 3721 - 19;
    fs::write(d.join("ferestre.bin"), fe.scrie().unwrap()).unwrap();
    redo_sums(&d);
    // 3. a NaN in the start, sums made again
    good(&src, &p.join("start-nan"), true);
    println!("{}: bun, octet, fereastra, start-nan + antrenare/pachet", out.display());
}
