//! The probe pairs of the OS scenario `aduna-pachet` (hub `echipa-25/e25-integrator/legari/aduna-pachet/`).
//!
//!   fa_perechi <a2/jumatate> <out>
//!
//! `<a2/jumatate>` = `echipa-25/e25-pachete/pachet_kronos/tests/aur/a2/jumatate` (as `fa_pachete` of `verifica-pachet`, whose
//! code this reuses: the recipe moved to a small model, a KGR1 start of that shape written here, the sums made again).
//! - `out/aduna/vechi`: the old package (night "A", a 2 x 16 model), whole;
//! - `out/intreg`: what must come out (night "B": the same windows, the recipe on 3 x 16 and a 3 x 16 start); NOT on the disk;
//! - `out/aduna/nou`: Kronos's three files of B (`reteta.json`, `start_f32.kgr`, `SHA256SUMS`);
//! - broken new folders, each in one way: `nou-fara-start` (the start missing), `nou-nelistat` (a file the sums do not list),
//!   `nou-suma` (one byte of the recipe changed), `nou-nan` (a NaN in the start, sums made again); `vechi-stricat` (one byte of
//!   the old `ferestre.bin` changed, its old sums left);
//! - `out/aduna/plin/x`: a folder that is not empty (an output that must be refused).

use std::fs;
use std::io::{BufWriter, Write};
use std::path::{Path, PathBuf};

use pachet_kronos::json::{self, Json};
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

/// A whole good package with an `l x 16` model (2 heads, vocabulary 64); `nan` puts one NaN in the start.
fn good(src: &Path, d: &Path, l: i64, nan: bool) {
    base(src, d);
    let mut r = read_json(&d.join("reteta.json"));
    small_recipe(&mut r, l, 2, 16);
    fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
    start(&d.join("start_f32.kgr"), l as u64, 2, 16, 16, 64, nan);
    redo_sums(d);
}

/// Kronos's part of a package: only `reteta.json`, `start_f32.kgr` and `SHA256SUMS` (which lists the whole package).
fn new_part(whole: &Path, d: &Path) {
    let _ = fs::remove_dir_all(d);
    fs::create_dir_all(d).unwrap();
    for f in ["reteta.json", "start_f32.kgr", "SHA256SUMS"] {
        fs::copy(whole.join(f), d.join(f)).unwrap();
    }
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let (src, out) = (PathBuf::from(&a[1]), PathBuf::from(&a[2]));
    let p = out.join("aduna");
    let _ = fs::remove_dir_all(&p);
    good(&src, &p.join("vechi"), 2, false);
    let whole = out.join("intreg");
    good(&src, &whole, 3, false);
    new_part(&whole, &p.join("nou"));
    // 1. the start missing (the sums still list it: the old one would be taken silently)
    let d = p.join("nou-fara-start");
    new_part(&whole, &d);
    fs::remove_file(d.join("start_f32.kgr")).unwrap();
    // 2. a file the new sums do not list
    let d = p.join("nou-nelistat");
    new_part(&whole, &d);
    fs::write(d.join("nota.txt"), "o nota uitata in dosar\n").unwrap();
    // 3. one byte of the new recipe changed (the sums left)
    let d = p.join("nou-suma");
    new_part(&whole, &d);
    let mut r = fs::read(d.join("reteta.json")).unwrap();
    let k = r.iter().rposition(|&b| b == b'}').unwrap();
    r.insert(k, b' ');
    fs::write(d.join("reteta.json"), r).unwrap();
    // 4. a NaN in the new start, the sums made again (the plan is good, the judgement refuses)
    let nan = out.join("intreg-nan");
    good(&src, &nan, 3, true);
    new_part(&nan, &p.join("nou-nan"));
    let _ = fs::remove_dir_all(&nan);
    // 5. the old folder broken: one byte of ferestre.bin, its old SHA256SUMS left
    let d = p.join("vechi-stricat");
    good(&src, &d, 2, false);
    let mut f = fs::read(d.join("ferestre.bin")).unwrap();
    let n = f.len();
    f[n - 1] ^= 1;
    fs::write(d.join("ferestre.bin"), f).unwrap();
    // an output that is not empty
    fs::create_dir_all(p.join("plin")).unwrap();
    fs::write(p.join("plin/x"), "deja aici\n").unwrap();
    println!("{}: vechi, nou, nou-fara-start, nou-nelistat, nou-suma, nou-nan, vechi-stricat, plin; {}: pachetul asteptat", p.display(), whole.display());
}
