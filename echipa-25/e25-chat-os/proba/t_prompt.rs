//! e25-chat-os, diff 05 (C215-3): the test on the processor (a SIMULATION; nothing runs in the OS).
//! `ask_prompt` is the one of the patched `kronos.rs` (taken by `ia-functiile.py`); the one before the diff is copied
//! below (OS `e34476c`). The tokenizer here is a test one (a token per word or sign), NOT the model's BPE.
//!   python3 ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs ask_prompt
//!   rustc -O --edition 2021 t_prompt.rs && ./t_prompt
#![allow(dead_code)]
extern crate alloc;
use std::cell::Cell;

/// A token per word and per sign that is not a letter or digit; counts the calls and the bytes it was given.
struct Tokenizer {
    calls: Cell<usize>,
    bytes: Cell<usize>,
}
impl Tokenizer {
    fn new() -> Tokenizer {
        Tokenizer { calls: Cell::new(0), bytes: Cell::new(0) }
    }
    fn encode(&self, text: &str) -> Vec<u32> {
        self.calls.set(self.calls.get() + 1);
        self.bytes.set(self.bytes.get() + text.len());
        let mut ids = Vec::new();
        let mut in_word = false;
        for ch in text.chars() {
            if ch.is_alphanumeric() {
                if !in_word {
                    ids.push(1);
                }
                in_word = true;
            } else {
                in_word = false;
                if !ch.is_whitespace() {
                    ids.push(2);
                }
            }
        }
        ids
    }
}

include!("luat.rs");

/// `ask_prompt` before the diff (OS `e34476c`).
fn old_prompt(tok: &Tokenizer, turns: &[(String, String)], question: &str, context: usize) -> (String, usize) {
    let tail = alloc::format!("{}{}\n{}", ASK_Q, question, ASK_A.trim_end());
    let mut first = 0;
    loop {
        let mut p = String::new();
        for (q, a) in &turns[first..] {
            p += &alloc::format!("{}{}\n{}{}\n\n", ASK_Q, q, ASK_A, a);
        }
        p += &tail;
        if first == turns.len() || tok.encode(&p).len() <= context * 3 / 4 {
            return (p, turns.len() - first);
        }
        first += 1;
    }
}

fn main() {
    let mut failed = 0;
    let mut check = |nr: usize, what: &str, ok: bool, detail: String| {
        println!("{} {}. {} — {}", if ok { "TRECE" } else { "PICA " }, nr, what, detail);
        if !ok {
            failed += 1;
        }
    };
    let mut seed = 2026u32;
    let mut next = |m: u32| {
        seed = seed.wrapping_mul(1664525).wrapping_add(1013904223);
        (seed >> 8) % m
    };
    let history = |n: usize, next: &mut dyn FnMut(u32) -> u32| -> Vec<(String, String)> {
        (0..n)
            .map(|i| {
                let q: String = (0..2 + next(12)).map(|k| format!("cuvant{} ", k)).collect();
                let a: String = (0..next(40)).map(|k| if k % 7 == 6 { format!("vorba{}.\n", k) } else { format!("vorba{} ", k) }).collect();
                (format!("{} {}?", q.trim(), i), String::from(a.trim()))
            })
            .collect()
    };

    // 1. the same prompt and the same number of exchanges as before
    let mut same = 0;
    let mut with_cut = 0;
    for _ in 0..300 {
        let turns = history(next(61) as usize, &mut next);
        let context = [64, 128, 256, 512, 1024][next(5) as usize];
        let t = Tokenizer::new();
        let (o, n) = (old_prompt(&t, &turns, "Si acum ce urmeaza?", context), ask_prompt(&t, &turns, "Si acum ce urmeaza?", context));
        same += (o == n) as usize;
        with_cut += (n.1 < turns.len()) as usize;
    }
    check(1, "acelasi prompt si acelasi numar de schimburi ca functia veche", same == 300 && with_cut >= 100, format!("{} din 300 la fel; la {} dintre ele istoricul nu incapea intreg", same, with_cut));

    // 2. the work: a history of 300 exchanges
    let turns = history(300, &mut next);
    let (to, tn) = (Tokenizer::new(), Tokenizer::new());
    let o = old_prompt(&to, &turns, "Si acum ce urmeaza?", 1024);
    let n = ask_prompt(&tn, &turns, "Si acum ce urmeaza?", 1024);
    check(2, "300 de schimburi, context 1024: mult mai putine codari", o == n && to.calls.get() > 250 && tn.calls.get() < 30 && to.bytes.get() > 100 * tn.bytes.get(), format!("vechi: {} codari, {} octeti; nou: {} codari, {} octeti; {} schimburi folosite", to.calls.get(), to.bytes.get(), tn.calls.get(), tn.bytes.get(), n.1));

    // 3. the edges: no history; a question that does not fit by itself
    let t = Tokenizer::new();
    let empty: Vec<(String, String)> = Vec::new();
    let big: String = (0..200).map(|k| format!("cuvant{} ", k)).collect();
    let one = history(3, &mut next);
    let ok = ask_prompt(&t, &empty, "Buna?", 64) == old_prompt(&t, &empty, "Buna?", 64) && ask_prompt(&t, &empty, "Buna?", 64) == (String::from("Intrebare: Buna?\nRaspuns:"), 0) && ask_prompt(&t, &one, &big, 64) == old_prompt(&t, &one, &big, 64) && ask_prompt(&t, &one, &big, 64).1 == 0;
    check(3, "fara istoric / intrebare care nu incape singura: ca inainte", ok, String::from("promptul = doar intrebarea, 0 schimburi folosite"));

    println!("{}", if failed == 0 { "TOATE TREC".to_string() } else { format!("{} PICA", failed) });
    std::process::exit(if failed == 0 { 0 } else { 1 });
}
