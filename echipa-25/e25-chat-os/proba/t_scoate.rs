//! e25-chat-os, diff 01: the test on the processor (a SIMULATION: a disk in memory; nothing runs in the OS here).
//! The functions under test are the ones of the patched `kronos.rs`, taken as they are by `ia-functiile.py` (luat.rs).
//!   python3 ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs && rustc -O --edition 2021 t_scoate.rs && ./t_scoate
#![allow(dead_code)]
extern crate alloc;

/// The OS calls the functions use, over a disk in memory that can be made to fail.
mod cyber_user {
    use std::cell::RefCell;
    use std::collections::BTreeMap;

    pub const E_NOT_FOUND: i64 = -3;
    pub const E_IO: i64 = -5;
    pub const E_FULL: i64 = -7;

    #[derive(Default)]
    pub struct Disk {
        pub files: BTreeMap<String, Vec<u8>>,
        fds: Vec<Option<(String, usize)>>,
        /// Bytes that can still be written (None = no limit).
        pub space: Option<usize>,
        /// What `stat` answers for a file that is not there (None = E_NOT_FOUND).
        pub stat_error: Option<i64>,
        pub stats: usize,
        pub synced: Vec<String>,
    }

    thread_local!(pub static DISK: RefCell<Disk> = RefCell::new(Disk::default()));

    pub fn error_text(e: i64) -> &'static str {
        match e {
            E_NOT_FOUND => "nu exista",
            E_IO => "eroare de citire",
            E_FULL => "disc plin",
            _ => "eroare",
        }
    }
    pub fn stat(path: &str) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            d.stats += 1;
            match d.files.get(path) {
                Some(f) => f.len() as i64,
                None => d.stat_error.unwrap_or(E_NOT_FOUND),
            }
        })
    }
    pub fn create(path: &str, _dir: bool) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            if d.files.contains_key(path) {
                return -1;
            }
            d.files.insert(path.into(), Vec::new());
            0
        })
    }
    pub fn open(path: &str) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            if !d.files.contains_key(path) {
                return E_NOT_FOUND;
            }
            d.fds.push(Some((path.into(), 0)));
            d.fds.len() as i64 + 2
        })
    }
    pub fn seek(fd: i64, offset: i64, whence: u64) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            let (name, at) = d.fds[fd as usize - 3].clone().unwrap();
            let len = d.files[&name].len() as i64;
            let to = match whence {
                0 => offset,
                1 => at as i64 + offset,
                _ => len + offset,
            };
            d.fds[fd as usize - 3] = Some((name, to as usize));
            to
        })
    }
    pub fn write(fd: u64, bytes: &[u8]) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            let (name, at) = d.fds[fd as usize - 3].clone().unwrap();
            let n = bytes.len().min(d.space.unwrap_or(usize::MAX));
            if n == 0 && !bytes.is_empty() {
                return E_FULL;
            }
            if let Some(s) = d.space.as_mut() {
                *s -= n;
            }
            let f = d.files.get_mut(&name).unwrap();
            if f.len() < at + n {
                f.resize(at + n, 0);
            }
            f[at..at + n].copy_from_slice(&bytes[..n]);
            d.fds[fd as usize - 3] = Some((name, at + n));
            n as i64
        })
    }
    pub fn read(fd: i64, buf: &mut [u8]) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            let (name, at) = d.fds[fd as usize - 3].clone().unwrap();
            let f = &d.files[&name];
            let n = buf.len().min(f.len() - at);
            buf[..n].copy_from_slice(&f[at..at + n]);
            d.fds[fd as usize - 3] = Some((name, at + n));
            n as i64
        })
    }
    pub fn close(fd: i64) -> i64 {
        DISK.with(|d| d.borrow_mut().fds[fd as usize - 3] = None);
        0
    }
    pub fn sync(path: &str) -> i64 {
        DISK.with(|d| d.borrow_mut().synced.push(path.into()));
        0
    }
}

include!("luat.rs");

use cyber_user::DISK;

const HIST: &str = "/usb/kronos/conversatie.txt";

fn fresh(history: Option<&str>) {
    DISK.with(|d| {
        let mut d = d.borrow_mut();
        *d = cyber_user::Disk::default();
        if let Some(h) = history {
            d.files.insert(HIST.into(), h.as_bytes().to_vec());
        }
    });
}

fn file(path: &str) -> Option<Vec<u8>> {
    DISK.with(|d| d.borrow().files.get(path).cloned())
}

fn names() -> Vec<String> {
    DISK.with(|d| d.borrow().files.keys().cloned().collect())
}

/// A reader written here from the rules of the hub's `echipa-25/e25-chat-unelte/FORMA.md` (not the tool's code):
/// `Întrebare:` / `Intrebare:` opens a pair, `Răspuns:` / `Raspuns:` closes it, other lines that are not empty continue.
fn forma_pairs(text: &str) -> Vec<(String, String)> {
    let mut pairs: Vec<(String, Option<String>)> = Vec::new();
    for line in text.trim_start_matches('\u{FEFF}').lines() {
        let line = line.trim_end_matches('\r');
        let label = |names: [&str; 2]| names.iter().find_map(|n| line.strip_prefix(n)).map(|x| String::from(x.trim()));
        if let Some(q) = label(["Întrebare:", "Intrebare:"]) {
            pairs.push((q, None));
        } else if let Some(a) = label(["Răspuns:", "Raspuns:"]) {
            if let Some(p) = pairs.last_mut().filter(|p| p.1.is_none()) {
                p.1 = Some(a);
            }
        } else if !line.trim().is_empty() {
            if let Some(p) = pairs.last_mut() {
                let part = match &mut p.1 {
                    Some(a) => a,
                    None => &mut p.0,
                };
                part.push(' ');
                part.push_str(line.trim());
            }
        }
    }
    pairs.into_iter().map(|(q, a)| (q, a.unwrap_or_default())).collect()
}

fn main() {
    let three = "Intrebare: Ce e un râu?\nRaspuns: O apă care curge spre mare.\n\nIntrebare: Câte zile are o săptămână?\nRaspuns: Șapte.\n\nIntrebare: Cine a scris asta?\nRaspuns: Nu știu, dar pot căuta: în carte.\n\n";
    let mut failed = 0;
    let mut check = |nr: usize, what: &str, ok: bool, detail: String| {
        println!("{} {}. {} — {}", if ok { "TRECE" } else { "PICA " }, nr, what, detail);
        if !ok {
            failed += 1;
        }
    };

    // 1. three exchanges -> three pairs, an empty line between, nothing else
    fresh(Some(three));
    let r = export_history(HIST);
    let out = file("/usb/kronos/conversatie-scoasa-1.txt").map(|b| String::from_utf8(b).unwrap()).unwrap_or_default();
    let want = "Întrebare: Ce e un râu?\nRăspuns: O apă care curge spre mare.\n\nÎntrebare: Câte zile are o săptămână?\nRăspuns: Șapte.\n\nÎntrebare: Cine a scris asta?\nRăspuns: Nu știu, dar pot căuta: în carte.\n";
    check(1, "3 schimburi -> 3 perechi, o linie goala intre ele", r == Ok(("/usb/kronos/conversatie-scoasa-1.txt".into(), 3)) && out == want, format!("{:?}; {} octeti scrisi, {} asteptati", r, out.len(), want.len()));
    println!("---- fisierul scos (cazul 1) ----\n{}---- sfarsit ----", out);

    // 2. the history is the same bytes, and the new file was synced
    let synced = DISK.with(|d| d.borrow().synced.clone());
    check(2, "istoricul la octet acelasi; fisierul nou sincronizat", file(HIST).as_deref() == Some(three.as_bytes()) && synced == ["/usb/kronos/conversatie-scoasa-1.txt"], format!("istoric {} octeti; sync: {:?}", file(HIST).map(|f| f.len()).unwrap_or(0), synced));

    // 3. a second export: a new file, the first one untouched
    let first = file("/usb/kronos/conversatie-scoasa-1.txt");
    let r = export_history(HIST);
    check(3, "a doua scoatere: fisier nou, primul neatins", r == Ok(("/usb/kronos/conversatie-scoasa-2.txt".into(), 3)) && file("/usb/kronos/conversatie-scoasa-1.txt") == first && file("/usb/kronos/conversatie-scoasa-2.txt") == first, format!("{:?}; fisiere: {:?}", r, names()));

    // 4. the disk fills during the write: an error, the history untouched
    fresh(Some(three));
    DISK.with(|d| d.borrow_mut().space = Some(40));
    let r = export_history(HIST);
    check(4, "disc plin la scriere: eroare spusa, istoricul neatins", r.is_err() && file(HIST).as_deref() == Some(three.as_bytes()), format!("{:?}; in fisierul nou: {} octeti", r, file("/usb/kronos/conversatie-scoasa-1.txt").map(|f| f.len()).unwrap_or(0)));

    // 5. stat answers another error (the stick pulled out): stops, no endless loop, nothing created
    fresh(Some(three));
    DISK.with(|d| d.borrow_mut().stat_error = Some(cyber_user::E_IO));
    let r = export_history(HIST);
    let stats = DISK.with(|d| d.borrow().stats);
    check(5, "stat cu alta eroare: oprire, fara bucla, nimic creat", r.is_err() && stats <= 3 && names() == [HIST], format!("{:?}; {} apeluri stat", r, stats));

    // 6. an empty or missing history: nothing to export, no file created
    fresh(None);
    let r1 = export_history(HIST);
    let none = names().is_empty();
    fresh(Some("un titlu\n\n"));
    let r2 = export_history(HIST);
    check(6, "istoric lipsa sau fara perechi: nimic de scos, niciun fisier", r1.is_err() && r2.is_err() && none && names() == [HIST], format!("{:?} / {:?}", r1, r2));

    // 7. an empty answer: `Răspuns:` without a space after it
    fresh(Some("Intrebare: Si acum?\nRaspuns: \n\nIntrebare: Dar asa?\nRaspuns: Da.\n\n"));
    let r = export_history(HIST);
    let out = file("/usb/kronos/conversatie-scoasa-1.txt").map(|b| String::from_utf8(b).unwrap()).unwrap_or_default();
    check(7, "raspuns gol: `Răspuns:` fara spatiu la capat", r.is_ok() && out == "Întrebare: Si acum?\nRăspuns:\n\nÎntrebare: Dar asa?\nRăspuns: Da.\n", format!("{:?}", out));

    // 8. the exported file read by the FORMA rules gives the same pairs as the history
    fresh(Some(three));
    let _ = export_history(HIST);
    let out = String::from_utf8(file("/usb/kronos/conversatie-scoasa-1.txt").unwrap_or_default()).unwrap();
    let back = forma_pairs(&out);
    check(8, "citit dupa FORMA.md: aceleasi perechi ca in istoric", back == history_turns(three) && back.len() == 3, format!("{} perechi citite inapoi", back.len()));

    // 9. the name search has an end (10 000 names taken)
    fresh(Some(three));
    DISK.with(|d| {
        let mut d = d.borrow_mut();
        for i in 1..=OUT_MAX {
            d.files.insert(format!("/usb/kronos/conversatie-scoasa-{}.txt", i), Vec::new());
        }
    });
    let r = export_history(HIST);
    check(9, "toate numele luate: se opreste cu eroare", r.is_err(), format!("{:?}", r));

    println!("{}", if failed == 0 { "TOATE TREC".to_string() } else { format!("{} PICA", failed) });
    std::process::exit(if failed == 0 { 0 } else { 1 });
}
