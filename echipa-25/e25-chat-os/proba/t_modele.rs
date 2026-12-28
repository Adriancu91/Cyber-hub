//! e25-chat-os, diff 03: the test on the processor (a SIMULATION: folders in memory; no window, nothing runs in the OS).
//! The functions under test are the ones of the patched `kronos.rs`, taken as they are by `ia-functiile.py`:
//!   python3 ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs TRAINED_DIR list_names model_list model_file model_history default_model
//!   rustc -O --edition 2021 t_modele.rs && ./t_modele
#![allow(dead_code)]
extern crate alloc;

/// `list` of the OS over folders in memory: the names one per line ('/' after folders), as many whole lines as fit.
mod cyber_user {
    use std::cell::RefCell;
    use std::collections::BTreeMap;

    thread_local!(pub static DIRS: RefCell<BTreeMap<String, Vec<String>>> = RefCell::new(BTreeMap::new()));

    pub fn list(path: &str, buf: &mut [u8]) -> i64 {
        DIRS.with(|d| match d.borrow().get(path.trim_end_matches('/')) {
            None => -3,
            Some(names) => {
                let mut n = 0;
                for name in names {
                    let line = format!("{}\n", name);
                    if n + line.len() > buf.len() {
                        break;
                    }
                    buf[n..n + line.len()].copy_from_slice(line.as_bytes());
                    n += line.len();
                }
                n as i64
            }
        })
    }
}

/// Only what `default_model` reads of the OS's list of published models: the three file names, in its order
/// (`KNOWN[0..3].file` at OS `e34476c`).
struct Known {
    file: &'static str,
}
const KNOWN: [Known; 3] = [Known { file: "kronos_513_q8_0.kgr" }, Known { file: "kronos_477_q8_0.kgr" }, Known { file: "kronos_459_q8_0.kgr" }];

include!("luat.rs");

fn disk(dirs: &[(&str, &[&str])]) {
    cyber_user::DIRS.with(|d| {
        let mut d = d.borrow_mut();
        d.clear();
        for (dir, names) in dirs {
            d.insert((*dir).into(), names.iter().map(|n| String::from(*n)).collect());
        }
    });
}

fn main() {
    let mut failed = 0;
    let mut check = |nr: usize, what: &str, ok: bool, detail: String| {
        println!("{} {}. {} — {}", if ok { "TRECE" } else { "PICA " }, nr, what, detail);
        if !ok {
            failed += 1;
        }
    };
    let usb: &[&str] = &["conversatie.txt", "kronos_477_q8_0.kgr", "kronos_513_q8_0.kgr", "kronos_513_q8_0.kgr.sha256"];
    let trained: &[&str] = &["jurnal.txt", "model_513_pas_117064.kgr", "stare.bin"];
    let full: &[(&str, &[&str])] = &[
        ("/usb/kronos", usb),
        ("/disk/kronos", &["kronos_513_q8_0.kgr"]),
        ("/disk/antrenare", &["jurnal.txt", "punct-513/", "punct-600/"]),
        ("/disk/antrenare/punct-513", trained),
        ("/disk/antrenare/punct-600", &[]),
    ];

    // 1. the list: the folder in use first, then the usual two, then the trained ones; each file once
    disk(full);
    let from_usb = model_list("/usb/kronos");
    let from_disk = model_list("/disk/kronos/");
    let want_usb = ["/usb/kronos/kronos_477_q8_0.kgr", "/usb/kronos/kronos_513_q8_0.kgr", "/disk/kronos/kronos_513_q8_0.kgr", "/disk/antrenare/punct-513/model_513_pas_117064.kgr"];
    let want_disk = ["/disk/kronos/kronos_513_q8_0.kgr", "/usb/kronos/kronos_477_q8_0.kgr", "/usb/kronos/kronos_513_q8_0.kgr", "/disk/antrenare/punct-513/model_513_pas_117064.kgr"];
    check(1, "lista: dosarul in folosinta, /disk/kronos, /usb/kronos, modelele antrenate; fara dubluri", from_usb == want_usb && from_disk == want_disk, format!("{:?}", from_usb));

    // 2. the model taken when nothing is chosen: as before, whatever else is on the disk
    let d1 = default_model("/usb/kronos").map(|x| x.0);
    disk(&[("/usb/kronos", &["altul.kgr", "kronos_459_q8_0.kgr", "kronos_477_q8_0.kgr"]), ("/disk/antrenare", &["punct-513/"]), ("/disk/antrenare/punct-513", trained)]);
    let d2 = default_model("/usb/kronos").map(|x| x.0);
    disk(&[("/usb/kronos", &["b.kgr", "a.KGR", "note.txt"]), ("/disk/antrenare", &["punct-513/"]), ("/disk/antrenare/punct-513", trained)]);
    let d3 = default_model("/usb/kronos").map(|x| x.0);
    let d4 = default_model("/disk/kronos").map(|x| x.0);
    check(2, "modelul implicit: 513, apoi 477, apoi primul .kgr; niciodata unul antrenat ales singur", d1.as_deref() == Some("/usb/kronos/kronos_513_q8_0.kgr") && d2.as_deref() == Some("/usb/kronos/kronos_477_q8_0.kgr") && d3.as_deref() == Some("/usb/kronos/b.kgr") && d4.is_none(), format!("{:?} / {:?} / {:?} / {:?}", d1, d2, d3, d4));

    // 3. no model anywhere, and no folders at all: an empty list, no error
    disk(&[("/usb/kronos", &["conversatie.txt"]), ("/disk/antrenare", &["punct-600/"]), ("/disk/antrenare/punct-600", &[])]);
    let a = model_list("/usb/kronos");
    disk(&[]);
    let b = model_list("/usb/kronos");
    check(3, "niciun model / niciun dosar: lista goala", a.is_empty() && b.is_empty(), format!("{} si {} modele", a.len(), b.len()));

    // 4. the history of a model chosen from the list carries the model's name
    let h1 = model_history("/usb/kronos", "/disk/antrenare/punct-513/model_513_pas_117064.kgr");
    let h2 = model_history("/disk/kronos/", "/disk/kronos/A.KGR");
    check(4, "istoricul unui model ales: conversatie-<model>.txt", h1 == "/usb/kronos/conversatie-model_513_pas_117064.txt" && h2 == "/disk/kronos/conversatie-A.txt" && model_file("/a/b/c.kgr") == "c.kgr" && model_file("c.kgr") == "c.kgr", format!("{} ; {}", h1, h2));

    // 5. a folder with many checkpoints: the list holds what fits in the 16 KiB of names, whole names only
    let many: Vec<String> = (0..2000).map(|i| format!("model_513_pas_{:06}.kgr", i)).collect();
    let many_refs: Vec<&str> = many.iter().map(|s| s.as_str()).collect();
    disk(&[("/disk/antrenare", &["punct-513/"]), ("/disk/antrenare/punct-513", &many_refs)]);
    let l = model_list("/usb/kronos");
    check(5, "2000 de puncte intr-un dosar: nume intregi, cate incap in 16 KiB", !l.is_empty() && l.len() < 2000 && l.iter().all(|p| p.ends_with(".kgr") && p.len() == "/disk/antrenare/punct-513/model_513_pas_000000.kgr".len()), format!("{} din 2000 in lista (restul nu se vad)", l.len()));

    println!("{}", if failed == 0 { "TOATE TREC".to_string() } else { format!("{} PICA", failed) });
    std::process::exit(if failed == 0 { 0 } else { 1 });
}
