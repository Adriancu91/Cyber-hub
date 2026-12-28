//! e25-chat-os, diff 04 (C215-2): the test on the processor (a SIMULATION: no screen, nothing runs in the OS).
//! `bubble_skip` and `wrap` are the ones of the patched `kronos.rs` (taken by `ia-functiile.py`); the loop of
//! `Chat::draw` that walks the bubbles is copied here without the drawing, once with the old rule, once with the new.
//!   python3 ia-functiile.py <cyber-universe>/user/src/bin/kronos.rs luat.rs bubble_skip wrap
//!   rustc -O --edition 2021 t_bula.rs && ./t_bula
#![allow(dead_code)]
extern crate alloc;

include!("luat.rs");

const CHARS: usize = 46;
const FIT: usize = 15; // (INPUT_Y - 12 - TOP) / LINE = (396 - 12 - 48) / 22

/// The bubbles `draw` would show, newest first: (mine, lines drawn). `new` = with `bubble_skip`, else the old rule.
fn shown(turns: &[(String, String)], new: bool) -> Vec<(bool, usize)> {
    let mut rows: Vec<(bool, String)> = Vec::new();
    for (q, a) in turns {
        for l in wrap(q, CHARS) {
            rows.push((true, l));
        }
        rows.push((true, String::new()));
        let text: &str = if a.is_empty() { "(fara raspuns)" } else { a };
        for part in text.lines() {
            for l in wrap(part, CHARS) {
                rows.push((false, l));
            }
        }
        rows.push((false, String::new()));
    }
    let mut out = Vec::new();
    let mut drawn = 0;
    let mut i = rows.len();
    while i > 0 && drawn < FIT {
        let mine = rows[i - 1].0;
        let mut j = i - 1;
        while j > 0 && !rows[j - 1].1.is_empty() && rows[j - 1].0 == mine {
            j -= 1;
        }
        let lines = &rows[j..i - 1];
        let skip = if new {
            match bubble_skip(lines.len(), drawn, FIT) {
                Some(s) => s,
                None => break,
            }
        } else {
            if drawn + lines.len() > FIT {
                break;
            }
            0
        };
        let lines = &lines[skip..];
        out.push((mine, lines.len()));
        drawn += lines.len() + 1;
        i = j;
    }
    out
}

fn main() {
    let mut failed = 0;
    let mut check = |nr: usize, what: &str, ok: bool, detail: String| {
        println!("{} {}. {} — {}", if ok { "TRECE" } else { "PICA " }, nr, what, detail);
        if !ok {
            failed += 1;
        }
    };

    // 1. the newest answer taller than the window
    let long: String = (0..140).map(|i| format!("cuvant{} ", i % 10)).collect();
    let turns = vec![(String::from("Scurta?"), String::from("Da.")), (String::from("Una lunga?"), String::from(long.trim()))];
    let rows = wrap(long.trim(), CHARS).len();
    let (old, new) = (shown(&turns, false), shown(&turns, true));
    check(1, "raspuns mai inalt decat fereastra: inainte nimic, acum ultimele 14 randuri", old.is_empty() && new == [(false, 14)], format!("{} caractere, {} randuri de bula; vechi {:?}, nou {:?}", long.trim().chars().count(), rows, old, new));

    // 2. histories whose bubbles fit: the same bubbles as before
    let mut same = 0;
    let mut fits = 0;
    let mut seed = 12345u32;
    let mut next = |m: u32| {
        seed = seed.wrapping_mul(1664525).wrapping_add(1013904223);
        (seed >> 8) % m
    };
    for _ in 0..200 {
        let n = 1 + next(8) as usize;
        let turns: Vec<(String, String)> = (0..n)
            .map(|_| {
                let q: String = (0..1 + next(30)).map(|i| format!("vorba{} ", i)).collect();
                let a: String = (0..next(90)).map(|i| format!("raspuns{} ", i)).collect();
                (String::from(q.trim()), String::from(a.trim()))
            })
            .collect();
        let newest_fits = shown(&turns, false).len() > 0;
        fits += newest_fits as usize;
        if !newest_fits || shown(&turns, false) == shown(&turns, true) {
            same += 1;
        }
    }
    check(2, "istorice obisnuite: aceleasi bule ca inainte", same == 200 && fits >= 100, format!("{} din 200 istorice au cea mai noua bula incaputa; la toate acestea, aceleasi bule (celelalte {} sunt cazul 1)", fits, 200 - fits));

    // 3. the rule itself
    let rule = bubble_skip(3, 0, 15) == Some(0) && bubble_skip(15, 0, 15) == Some(0) && bubble_skip(16, 0, 15) == Some(2) && bubble_skip(40, 0, 15) == Some(26) && bubble_skip(5, 12, 15) == None && bubble_skip(3, 12, 15) == Some(0);
    check(3, "regula: incape = toata; cea mai noua prea inalta = ultimele 14; altfel oprire", rule, String::from("6 cazuri"));

    println!("{}", if failed == 0 { "TOATE TREC".to_string() } else { format!("{} PICA", failed) });
    std::process::exit(if failed == 0 { 0 } else { 1 });
}
