//! e25-chat-os, diff 06 (C215-1): the test on the processor (a SIMULATION: a disk in memory; nothing runs in the OS).
//! `append`, `write_new`, `read_text`, `history_turns` are the ones of the patched `kronos.rs` (taken by
//! `ia-functiile.py`); the save before the diff (`save`, OS `e34476c`: remove, create, write everything) is copied below.
//!   python3 ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs append write_new read_text history_turns
//!   rustc -O --edition 2021 t_istoric.rs && ./t_istoric
#![allow(dead_code)]
extern crate alloc;

include!("disc.rs");
include!("luat.rs");

use cyber_user::DISK;

const HIST: &str = "/usb/kronos/conversatie.txt";

/// The save before the diff: the whole history written again. (`remove` here = the file leaves the disk in memory.)
fn old_save(path: &str, data: &[u8]) -> Result<(), String> {
    DISK.with(|d| d.borrow_mut().files.remove(path));
    let r = cyber_user::create(path, false);
    if r < 0 {
        return Err(format!("{}: {}", path, cyber_user::error_text(r)));
    }
    let fd = cyber_user::open(path);
    let w = cyber_user::write(fd as u64, data);
    cyber_user::close(fd);
    if w != data.len() as i64 { Err(format!("{}: scriere incompleta", path)) } else { Ok(()) }
}

fn exchange(i: usize) -> String {
    format!("{}Întrebarea {}?\n{}Răspunsul {}.\n\n", ASK_Q, i, ASK_A, i)
}

fn fresh(history: Option<&[u8]>) {
    DISK.with(|d| {
        let mut d = d.borrow_mut();
        *d = cyber_user::Disk::default();
        if let Some(h) = history {
            d.files.insert(HIST.into(), h.to_vec());
        }
    });
}

fn file() -> Vec<u8> {
    DISK.with(|d| d.borrow().files.get(HIST).cloned().unwrap_or_default())
}

fn main() {
    let mut failed = 0;
    let mut check = |nr: usize, what: &str, ok: bool, detail: String| {
        println!("{} {}. {} — {}", if ok { "TRECE" } else { "PICA " }, nr, what, detail);
        if !ok {
            failed += 1;
        }
    };
    let three: String = (1..=3).map(exchange).collect();

    // 1. the disk fills at the 4th exchange
    fresh(Some(three.as_bytes()));
    DISK.with(|d| d.borrow_mut().space = Some(0));
    let r_old = old_save(HIST, (three.clone() + &exchange(4)).as_bytes());
    let left_old = file().len();
    fresh(Some(three.as_bytes()));
    DISK.with(|d| d.borrow_mut().space = Some(0));
    let r_new = append(HIST, exchange(4).as_bytes());
    let left_new = file();
    check(1, "disc plin la al 4-lea schimb: inainte tot istoricul pierdut, acum intreg", r_old.is_err() && left_old == 0 && r_new.is_err() && left_new == three.as_bytes(), format!("vechi: raman {} din {} octeti; nou: raman {} din {} ({:?})", left_old, three.len(), left_new.len(), three.len(), r_new));

    // 2. without errors: the same bytes as the old save, and the file synced
    fresh(None);
    for i in 1..=3 {
        append(HIST, exchange(i).as_bytes()).unwrap();
    }
    let synced = DISK.with(|d| d.borrow().synced.len());
    check(2, "fara erori: fisierul e la octet cel scris de salvarea veche; sincronizat la fiecare schimb", file() == three.as_bytes() && synced == 3, format!("{} octeti, {} sincronizari", file().len(), synced));

    // 3. no history yet: made, with the exchange in it
    fresh(None);
    let r = append(HIST, exchange(1).as_bytes());
    check(3, "istoric care nu exista: creat, cu schimbul in el", r.is_ok() && history_turns(&read_text(HIST)).len() == 1, format!("{:?}; {} octeti", r, file().len()));

    // 4. a history cut in the middle of a line by an earlier failed write
    let cut = format!("{}{}Întrebarea 2?\n{}Răsp", exchange(1), ASK_Q, ASK_A);
    fresh(Some(cut.as_bytes()));
    let r = append(HIST, exchange(3).as_bytes());
    let turns = history_turns(&read_text(HIST));
    check(4, "istoric taiat la mijlocul unui rand: schimbul nou pe rand propriu, citit inapoi", r.is_ok() && file().starts_with(cut.as_bytes()) && turns.len() == 3 && turns[2] == (String::from("Întrebarea 3?"), String::from("Răspunsul 3.")), format!("{} schimburi citite; ultimul: {:?}", turns.len(), turns.last()));

    // 5. bytes that are not UTF-8 stay as they are on the disk
    let mut odd = exchange(1).into_bytes();
    odd.extend_from_slice(b"Intrebare: \xBAi acum?\nRaspuns: A\xFEa.\n\n");
    fresh(Some(&odd));
    let r = append(HIST, exchange(3).as_bytes());
    check(5, "octeti care nu sunt UTF-8: neschimbati pe disc", r.is_ok() && file().starts_with(&odd) && file().len() == odd.len() + exchange(3).len(), format!("{} octeti vechi pastrati la octet", odd.len()));

    // 6. write_new (the export of diff 01) still refuses a name that is taken
    fresh(Some(three.as_bytes()));
    let r = write_new(HIST, b"x");
    check(6, "write_new: un nume luat e refuzat, fisierul neatins", r.is_err() && file() == three.as_bytes(), format!("{:?}", r));

    println!("{}", if failed == 0 { "TOATE TREC".to_string() } else { format!("{} PICA", failed) });
    std::process::exit(if failed == 0 { 0 } else { 1 });
}
