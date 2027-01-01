// Proba trecerii 87 (e25-revizie-os): `last_model` (P6-737 `antrenare model-pe-stick ultimul`, P6-549 `run kronos ... ultimul-513`)
// socoteste "rulare terminata" altfel decat `run_end` (regula lui `punct-nou`, T47-3). `azi.rs` si `reparat.rs` sunt taiate de
// ruleaza.sh din antrenare_model513.rs (neschimbate): `last_model` + `run_end`, la a938bad2 si cu RO87-1.diff aplicat.
// Aici doar o imitatie a capului de punct si `exported_model` care gaseste mereu modelul, ca sa se vada doar hotararea.
#![allow(dead_code)]
use std::cell::RefCell;
mod drivers { pub mod gpu_i14 {
    pub const CKPT_513_DIR: &str = "/disk/antrenare/punct-513";
    pub const CKPT_513_AT_PHASE_END: &str = "faza pe bucati incheiata";
} }
thread_local! { static HEAD: RefCell<Vec<(String, String)>> = RefCell::new(Vec::new()); }
pub mod pc {
    pub struct Head { pub kv: Vec<(String, String)> }
    impl Head { pub fn get(&self, k: &str) -> Option<&str> { self.kv.iter().find(|(a, _)| a == k).map(|(_, b)| b.as_str()) } }
    pub fn head(_p: &str) -> Result<Head, String> { Ok(Head { kv: super::HEAD.with(|h| h.borrow().clone()) }) }
}
const CKPT_513_PATH: &str = "/disk/antrenare/punct-513/punct.ck";
const CKPT_513_KIND: &str = "kronos-513";
fn exported_model(dir: &str, done: usize, _sig: &str, _start: Option<&str>) -> Option<String> { Some(format!("{}/model_513_pas_{}.kgr", dir, done)) }
mod azi { use super::*; include!(concat!(env!("OUT_DIR_T87"), "/azi.rs")); }
mod reparat { use super::*; include!(concat!(env!("OUT_DIR_T87"), "/reparat.rs")); }

fn main() {
    // (nume, pas, semnatura, oprit, corect = "e capatul rularii, modelul se poate lua")
    let cases: [(&str, &str, &str, Option<&str>, bool); 6] = [
        ("1 ultimul pas, fara oprit", "126500", "vocabular 9; pasi 126500; bucati 4", None, true),
        ("2 in mijloc, fara oprit", "60000", "vocabular 9; pasi 126500; bucati 4", None, false),
        ("3 oprit la buget", "117064", "vocabular 9; pasi 126500", Some("buget"), true),
        ("4 oprit de ore-max / din hub", "90000", "vocabular 9; pasi 126500", Some("ore-max"), true),
        ("5 capatul fazei pe bucati", "2400", "vocabular 9; pasi 126500; bucati 4", Some("faza pe bucati incheiata"), false),
        ("6 fara pasi in semnatura, fara oprit", "5000", "vocabular 9; bucati 4", None, false),
    ];
    let (mut bad_today, mut bad_fixed, mut differ_end) = (0, 0, 0);
    for (name, pas, sig, oprit, want) in cases {
        let mut kv = vec![("fel".to_string(), CKPT_513_KIND.to_string()), ("pas".to_string(), pas.to_string()), ("semnatura".to_string(), sig.to_string())];
        if let Some(o) = oprit { kv.push(("oprit".to_string(), o.to_string())); }
        HEAD.with(|h| *h.borrow_mut() = kv.clone());
        let t = azi::last_model();
        let f = reparat::last_model();
        let end = azi::run_end(&pc::Head { kv });
        let ok = |r: &Result<String, String>| r.is_ok();
        if ok(&t) != want { bad_today += 1; }
        if ok(&f) != want { bad_fixed += 1; }
        if ok(&t) != (end == Some(true)) { differ_end += 1; }
        println!("{:<40} azi: {:<55} reparat: {:<70} run_end: {:?}  corect: {}", name,
            match &t { Ok(m) => format!("IA {}", m), Err(e) => format!("REFUZ {}", e) },
            match &f { Ok(m) => format!("IA {}", m), Err(e) => format!("REFUZ {}", e) }, end, if want { "ia" } else { "refuza" });
    }
    println!("REZULTAT: azi {} gresite din 6 (fata de run_end: {} deosebiri); reparat {} gresite din 6", bad_today, differ_end, bad_fixed);
}
