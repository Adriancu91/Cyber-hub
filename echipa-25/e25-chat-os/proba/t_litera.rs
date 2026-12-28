//! e25-chat-os, diff 07 (C215-4): the test on the processor (a SIMULATION; nothing runs in the OS).
//! `answer_text` is the one of the patched `kronos.rs` (taken by `ia-functiile.py`).
//!   python3 ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs answer_text
//!   rustc -O --edition 2021 t_litera.rs && ./t_litera
#![allow(dead_code)]
extern crate alloc;

include!("luat.rs");

fn main() {
    let mut failed = 0;
    let mut check = |nr: usize, what: &str, ok: bool, detail: String| {
        println!("{} {}. {} — {}", if ok { "TRECE" } else { "PICA " }, nr, what, detail);
        if !ok {
            failed += 1;
        }
    };
    // What the decoder gives when the budget ends after the first byte of `ș` (0xC8 0x99): the text + U+FFFD.
    let text = " Da, așa e, și";
    let cut = String::from_utf8_lossy(&text.as_bytes()[..text.rfind('ș').unwrap() + 1]).into_owned();
    let ends_bad = cut.ends_with('\u{FFFD}');
    let (one, many) = (answer_text(&cut, 1), answer_text(&format!(" Primul rând.\n{}", cut.trim_start()), 8));
    check(1, "raspuns taiat in mijlocul unei litere: fara semnul de litera stricata la capat", ends_bad && one == "Da, așa e," && many == "Primul rând.\nDa, așa e,", format!("{:?} -> {:?}; pe doua randuri: {:?}", cut, one, many));
    let whole = [" Da, așa e, și altfel.", "Șapte.", " Unu.\nDoi.\n\nTrei.", ""];
    let same = whole.iter().all(|t| !answer_text(t, 8).contains('\u{FFFD}') && answer_text(t, 1) == t.trim_start().lines().next().unwrap_or("").trim());
    check(2, "raspuns intreg: neschimbat", same, format!("{} texte", whole.len()));
    let mid = answer_text(" unu \u{FFFD} doi", 1);
    check(3, "semnul din mijlocul textului ramane", mid == "unu \u{FFFD} doi", format!("{:?}", mid));
    println!("{}", if failed == 0 { "TOATE TREC".to_string() } else { format!("{} PICA", failed) });
    std::process::exit(if failed == 0 { 0 } else { 1 });
}
