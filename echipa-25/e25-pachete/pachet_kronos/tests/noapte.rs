//! Runda a treisprezecea: `verifica_noapte` pe pachete mici făcute aici — unul bun și câte unul stricat într-un singur fel.
//! Pachetul bun: dosarul `a2/jumatate` (făcut de `unelte/pachet_os_a2.py`: `FORMAT.md`, `ferestre.bin`, `index.json`,
//! `reteta.json`, `SHA256SUMS`), cu rețeta mutată pe un model mic (2 × 32, 4 capete; comanda și `setari_model` refăcute
//! din argumente, ca unealta) și un `start_f32.kgr` de forma aceea (vocabular 64), scris aici după `format_greutati.md`.

use std::path::{Path, PathBuf};
use std::process::Command;

use pachet_kronos::json::{self, Json};
use pachet_kronos::noapte::{parametri_gpt, tensori_asteptati};
use pachet_kronos::pyjson;
use pachet_kronos::reteta;
use pachet_kronos::sha256::sha256_hex;

fn aur() -> PathBuf {
    Path::new(env!("CARGO_MANIFEST_DIR")).join("tests/aur")
}

fn kgr_text(o: &mut Vec<u8>, s: &str) {
    o.extend_from_slice(&(s.len() as u64).to_le_bytes());
    o.extend_from_slice(s.as_bytes());
}

/// Un `start_f32.kgr` kronos_gpt F32 de forma dată (numerele: mici, finite; `nan` = unul NaN).
fn start(l: u64, h: u64, e: u64, ctx: u64, v: u64, nan: bool) -> Vec<u8> {
    let chei: Vec<(&str, Json)> = vec![
        ("arhitectura", Json::text("kronos_gpt")), ("fel", Json::text("f32")), ("sursa", Json::text("proba e25-pachete (nu un model)")),
        ("n_straturi", Json::Int(l as i64)), ("n_capete", Json::Int(h as i64)), ("n_emb", Json::Int(e as i64)),
        ("context", Json::Int(ctx as i64)), ("vocabular", Json::Int(v as i64)), ("cap_legat", Json::Int(1)),
        ("kronos.setari", Json::text("{}")), ("kronos.vocabular", Json::text("[]")), ("kronos.ordine", Json::text("[]")),
    ];
    let t = tensori_asteptati(l, e, v, ctx);
    let mut o = Vec::new();
    o.extend_from_slice(b"KGR1");
    o.extend_from_slice(&1u32.to_le_bytes());
    o.extend_from_slice(&(chei.len() as u64).to_le_bytes());
    o.extend_from_slice(&(t.len() as u64).to_le_bytes());
    for (k, val) in &chei {
        kgr_text(&mut o, k);
        match val {
            Json::Int(x) => {
                o.extend_from_slice(&1u32.to_le_bytes());
                o.extend_from_slice(&x.to_le_bytes());
            }
            Json::Text(s) => {
                o.extend_from_slice(&3u32.to_le_bytes());
                kgr_text(&mut o, s);
            }
            _ => unreachable!(),
        }
    }
    let mut loc = 0u64;
    for (n, f) in &t {
        kgr_text(&mut o, n);
        o.extend_from_slice(&(f.len() as u32).to_le_bytes());
        for x in f {
            o.extend_from_slice(&x.to_le_bytes());
        }
        o.extend_from_slice(&0u32.to_le_bytes());
        o.extend_from_slice(&loc.to_le_bytes());
        loc += 4 * f.iter().product::<u64>();
    }
    while o.len() % 32 != 0 {
        o.push(0);
    }
    let p = parametri_gpt(l, e, v, ctx);
    assert_eq!(loc, 4 * p);
    for i in 0..p {
        let x: f32 = if nan && i == p / 2 { f32::NAN } else { ((i % 97) as f32 - 48.0) * 1e-3 };
        o.extend_from_slice(&x.to_le_bytes());
    }
    o
}

fn reteta_mica(j: &mut Json, l: i64, h: i64, e: i64, lot: Option<i64>) {
    let mut a = j.cheie("argumente").unwrap().clone();
    a.pune("straturi", Json::Int(l));
    a.pune("capete", Json::Int(h));
    a.pune("n_emb", Json::Int(e));
    if let Some(x) = lot {
        a.pune("lot", Json::Int(x));
    }
    let mut s = reteta::setari_model(&a).unwrap();
    s.pune("cale_tokenizer", Json::text(reteta::TOKENIZER));
    s.pune("dispozitiv", a.cheie("dispozitiv").unwrap().clone());
    j.pune("comanda_windows", Json::Text(format!("python -X utf8 unelte/laborator_date.py {}", reteta::argv_din(&a).join(" "))));
    j.pune("setari_model", s);
    j.pune("argumente", a);
}

fn citeste_json(p: &Path) -> Json {
    json::citeste(&std::fs::read_to_string(p).unwrap()).unwrap()
}

/// Refă sumele: `reteta.json` → `sha256` (pentru fișierele pe care le are deja) și `SHA256SUMS` (toate fișierele).
fn refa_sume(d: &Path, fara: &[&str]) {
    let mut r = citeste_json(&d.join("reteta.json"));
    if let Some(Json::Obiect(s)) = r.cheie("sha256").cloned() {
        let nou: Vec<(String, Json)> = s.iter().map(|(n, _)| (n.clone(), Json::Text(sha256_hex(&std::fs::read(d.join(n)).unwrap())))).collect();
        r.pune("sha256", Json::Obiect(nou));
    }
    std::fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
    let mut nume: Vec<String> = std::fs::read_dir(d).unwrap().filter_map(|e| {
        let e = e.unwrap();
        if e.file_type().unwrap().is_file() { Some(e.file_name().into_string().unwrap()) } else { None }
    }).filter(|n| n != "SHA256SUMS" && !fara.contains(&n.as_str())).collect();
    nume.sort();
    let mut s = String::new();
    for n in nume {
        s.push_str(&format!("{}  {}\n", sha256_hex(&std::fs::read(d.join(&n)).unwrap()), n));
    }
    std::fs::write(d.join("SHA256SUMS"), s).unwrap();
}

fn pachet_bun(nume: &str) -> PathBuf {
    let d = std::env::temp_dir().join(format!("verifica_noapte_{}_{}", std::process::id(), nume));
    let _ = std::fs::remove_dir_all(&d);
    std::fs::create_dir_all(&d).unwrap();
    let src = aur().join("a2/jumatate");
    for f in ["FORMAT.md", "ferestre.bin", "index.json", "reteta.json"] {
        std::fs::copy(src.join(f), d.join(f)).unwrap();
    }
    let mut r = citeste_json(&d.join("reteta.json"));
    reteta_mica(&mut r, 2, 4, 32, None);
    std::fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
    std::fs::write(d.join("start_f32.kgr"), start(2, 4, 32, 16, 64, false)).unwrap();
    refa_sume(&d, &[]);
    d
}

fn ruleaza(d: &Path, extra: &[&str]) -> (i32, String) {
    let o = Command::new(env!("CARGO_BIN_EXE_verifica_noapte")).arg(d).args(extra).output().unwrap();
    (o.status.code().unwrap_or(-1), String::from_utf8_lossy(&o.stdout).into_owned())
}

fn refuzuri(out: &str) -> Vec<&str> {
    out.lines().filter(|l| l.starts_with("  REFUZ")).collect()
}

#[test]
fn parametrii_ca_in_fisierele_adevarate() {
    // vectorii de control S39 (2 × 32, vocabular 16.384, context 64): 551.808 de numere, 28 de tensori, ca în fișier
    let b = std::fs::read(aur().join("../../../../../integrare/kronos/vectori/mic_f32.kgr")).unwrap();
    let k = pachet_kronos::kgr::Kgr::citeste(&b).unwrap();
    assert_eq!(parametri_gpt(2, 32, 16384, 64), 551_808);
    let ast = tensori_asteptati(2, 32, 16384, 64);
    assert_eq!(k.tensori.len(), ast.len());
    for (t, (n, f)) in k.tensori.iter().zip(&ast) {
        assert_eq!((&t.nume, &t.forma), (n, f));
    }
    assert_eq!(b.len() as u64, k.inceput_date as u64 + 4 * 551_808);
    // 12 × 768 (modelul nopților): 98.032.128 de parametri = 392.128.512 octeți fără antet; K-C1 are 392.361.792 (placa/COADA.md),
    // deci antetul lui ar fi 233.280 = 32 × 7.290 (multiplu de 32, cum cere formatul)
    assert_eq!(parametri_gpt(12, 768, 16384, 512), 98_032_128);
    assert_eq!(parametri_gpt(16, 768, 16384, 512), 98_032_128 + 4 * (12 * 768 * 768 + 13 * 768));
}

#[test]
fn pachetul_bun_trece() {
    let d = pachet_bun("bun");
    let (c, out) = ruleaza(&d, &[]);
    assert_eq!(c, 0, "{}", out);
    assert!(out.contains("BUN: dosarul se poate pune pe stick"), "{}", out);
    assert!(out.contains("5 din 5 sume la fel"), "{}", out);
    assert!(out.contains("toate numerele finite"), "{}", out);
    let (c, out) = ruleaza(&d, &["--minute", "60", "--forma", "2x32"]);
    assert_eq!(c, 0, "{}", out);
    // și sumele scrise cu „ *” (sha256sum -b) sunt primite
    let s = std::fs::read_to_string(d.join("SHA256SUMS")).unwrap().replace("  ", " *");
    std::fs::write(d.join("SHA256SUMS"), s).unwrap();
    assert_eq!(ruleaza(&d, &[]).0, 0);
    std::fs::remove_dir_all(&d).unwrap();
}

/// Fiecare stricare, cu bucata de text pe care trebuie s-o aibă un refuz.
#[test]
fn pachetele_stricate_sunt_refuzate() {
    type Strica = fn(&Path) -> Vec<&'static str>;
    let cazuri: Vec<(&str, Strica, &str)> = vec![
        ("octet_schimbat", |d| {
            let mut f = std::fs::read(d.join("ferestre.bin")).unwrap();
            let n = f.len();
            f[n - 1] ^= 1;
            std::fs::write(d.join("ferestre.bin"), f).unwrap();
            vec![]
        }, "ferestre.bin: suma SHA-256 diferită"),
        ("fisier_in_plus", |d| {
            std::fs::write(d.join("nota.txt"), "uitat aici").unwrap();
            vec![]
        }, "nota.txt e în dosar, dar nu e în SHA256SUMS"),
        ("start_nesumat", |d| {
            refa_sume(d, &["start_f32.kgr"]);
            vec![]
        }, "start_f32.kgr lipsește din SHA256SUMS"),
        ("fara_index", |d| {
            std::fs::remove_file(d.join("index.json")).unwrap();
            let mut r = citeste_json(&d.join("reteta.json"));
            if let Some(Json::Obiect(mut s)) = r.cheie("sha256").cloned() {
                s.retain(|(n, _)| n != "index.json");
                r.pune("sha256", Json::Obiect(s));
            }
            std::fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "lipsește index.json din dosar"),
        ("fereastra_afara", |d| {
            let mut f = std::fs::read(d.join("ferestre.bin")).unwrap();
            let fe = pachet_kronos::kfe1::Ferestre::citeste(&f).unwrap();
            let mut fe2 = fe.clone();
            fe2.inceputuri[100] = 3721 - 19; // încape doar cu 19, fereastra are 16 + 4
            f = fe2.scrie().unwrap();
            std::fs::write(d.join("ferestre.bin"), f).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "ferestre ies din șir"),
        ("lot_altul", |d| {
            let mut r = citeste_json(&d.join("reteta.json"));
            reteta_mica(&mut r, 2, 4, 32, Some(6));
            std::fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "ferestre.bin: lotul = 3, rețeta cere 6"),
        ("comanda_schimbata", |d| {
            let mut r = citeste_json(&d.join("reteta.json"));
            let c = r.cheie("comanda_windows").unwrap().ca_text().unwrap().replace("--minute-bucati 15.2", "--minute-bucati 30.0");
            r.pune("comanda_windows", Json::Text(c));
            std::fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "comanda_windows nu e cea din argumente"),
        ("minute", |_| vec!["--minute", "304"], "60 minute, noaptea cere 304"),
        ("forma_ceruta", |_| vec!["--forma", "16x32"], "modelul e 2 × 32, noaptea cere 16 × 32"),
        ("start_alta_forma", |d| {
            std::fs::write(d.join("start_f32.kgr"), start(3, 4, 32, 16, 64, false)).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "start_f32.kgr: n_straturi = Some(3), rețeta / noaptea cere 2"),
        ("start_taiat", |d| {
            let mut s = start(2, 4, 32, 16, 64, false);
            s.truncate(s.len() - 4);
            std::fs::write(d.join("start_f32.kgr"), s).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "start_f32.kgr nu se citește"),
        ("start_mai_lung", |d| {
            let mut s = start(2, 4, 32, 16, 64, false);
            s.extend_from_slice(&[0u8; 32]);
            std::fs::write(d.join("start_f32.kgr"), s).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "parametri = "),
        ("start_nan", |d| {
            std::fs::write(d.join("start_f32.kgr"), start(2, 4, 32, 16, 64, true)).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "1 numere nefinite"),
        ("pe_grupe", |d| {
            let mut r = citeste_json(&d.join("reteta.json"));
            let mut f = r.cheie("ferestre").unwrap().clone();
            let mut pg = f.cheie("pe_grupe").unwrap().clone();
            pg.pune("en", Json::Int(127));
            pg.pune("wiki", Json::Int(36));
            f.pune("pe_grupe", pg);
            r.pune("ferestre", f);
            std::fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "ferestre.pe_grupe.en = 127, în ferestre.bin sunt 128"),
        ("buget_faze", |d| {
            let mut r = citeste_json(&d.join("reteta.json"));
            let mut f = r.cheie("faze").unwrap().clone();
            f.pune("buget_secunde", Json::Real(18240.0));
            r.pune("faze", f);
            std::fs::write(d.join("reteta.json"), pyjson::scrie(&r)).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "faze.buget_secunde = 18240, iar minute × 60 = 3600"),
        ("subdosar", |d| {
            std::fs::create_dir(d.join("vechi")).unwrap();
            vec![]
        }, "subdosarul „vechi”"),
        ("suma_stricata", |d| {
            let s = std::fs::read_to_string(d.join("SHA256SUMS")).unwrap().replacen("  ", " ", 1);
            std::fs::write(d.join("SHA256SUMS"), s).unwrap();
            vec![]
        }, "SHA256SUMS: rând stricat"),
        ("index_partial", |d| {
            let t = std::fs::read_to_string(d.join("index.json")).unwrap().replace("\"partial\": false", "\"partial\": true");
            std::fs::write(d.join("index.json"), t).unwrap();
            refa_sume(d, &[]);
            vec![]
        }, "index.json: șirul e parțial"),
    ];
    for (nume, strica, asteptat) in cazuri {
        let d = pachet_bun(nume);
        let extra = strica(&d);
        let (c, out) = ruleaza(&d, &extra);
        assert_eq!(c, 1, "{}: trebuia refuzat\n{}", nume, out);
        let rf = refuzuri(&out);
        assert!(rf.iter().any(|l| l.contains(asteptat)), "{}: niciun refuz cu „{}”\n{}", nume, asteptat, out);
        assert!(out.contains("REFUZAT:"), "{}", out);
        std::fs::remove_dir_all(&d).unwrap();
    }
}

#[test]
fn dosar_care_nu_exista() {
    let (c, out) = ruleaza(Path::new("/nu/exista/deloc"), &[]);
    assert_eq!(c, 1);
    assert!(out.contains("REFUZAT"));
}
