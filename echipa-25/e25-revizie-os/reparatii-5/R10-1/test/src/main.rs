// e25-revizie-os, trecerea 10 (P6-607, OS `be9219b7`): a CPU model of two decisions, written from the code read.
// SIMULARE on the processor; it does not replace QEMU.
//  R10-1: `train_513_resident`, the `ckpt_513_find` Err arms + `ckpt_513_guard` (gpu_i14.rs:18147-18205, 22237-22264),
//         with `--nefinit-unde` (no checkpoint is ever written by such a run).
//  R10-2: `coada::state` / `restarted_after` / `failures_in_a_row_after` / `next` (coada.rs:220-297).
use std::collections::BTreeMap;

// ---------- R10-1 ----------
#[derive(Clone)]
struct Disk {
    files: BTreeMap<&'static str, String>, // name -> contents (only the head of punct.ck matters)
}
struct Head {
    step: usize,
    sig: &'static str,
}
#[derive(Debug, PartialEq)]
enum Out {
    Resume(usize),
    FromStep1,
    Refused,
}
const PUNCT: &str = "punct.ck";
const MODEL: &str = "model_513_pas_88000.kgr";
const AGREE: &str = "acord-punct-nou.txt";
const AGREE_USED: &str = "acord-punct-nou-folosit.txt";

fn head(d: &Disk) -> Option<Head> {
    d.files.get(PUNCT).map(|s| {
        let (st, sig) = s.split_once('|').unwrap();
        Head { step: st.parse().unwrap(), sig: Box::leak(sig.to_string().into_boxed_str()) }
    })
}
fn find(d: &Disk, sig: &str, steps: usize) -> Result<usize, String> {
    let h = head(d).ok_or("niciun punct")?;
    if h.sig != sig {
        return Err(String::from("alta semnatura"));
    }
    if h.step == 0 || h.step >= steps {
        return Err(String::from("rulare terminata"));
    }
    Ok(h.step)
}
fn guard(d: &mut Disk) -> Result<(), ()> {
    let Some(h) = head(d) else { return Ok(()) };
    if h.step == 0 {
        return Ok(());
    }
    if d.files.contains_key(MODEL) {
        return Ok(()); // the old checkpoint's model is out
    }
    if d.files.get(AGREE).is_some_and(|t| t == &format!("acord {} {}", h.step, h.sig)) {
        d.files.remove(AGREE_USED);
        let t = d.files.remove(AGREE).unwrap();
        d.files.insert(AGREE_USED, t); // the rename
        return Ok(());
    }
    Err(())
}
/// `repaired` = the R10-1 arm `Err(why) if nf_where => refuse` first among the Err arms.
fn start(d: &mut Disk, sig: &str, steps: usize, nf_where: bool, repaired: bool) -> Out {
    match find(d, sig, steps) {
        Ok(k) => Out::Resume(k),
        Err(_) if repaired && nf_where => Out::Refused,
        Err(_) => match guard(d) {
            Ok(()) => Out::FromStep1,
            Err(()) => Out::Refused,
        },
    }
}

// ---------- R10-2 (the queue, as in coada.rs) ----------
#[derive(PartialEq, Clone, Copy, Debug)]
enum End { Started, Done, Failed }
fn row_id(w: &str) -> Option<u32> {
    let n = w.strip_prefix("Q-")?;
    if n.is_empty() || n.len() > 6 || !n.bytes().all(|b| b.is_ascii_digit()) { return None; }
    n.parse().ok()
}
fn state(text: &str, after: u32) -> (bool, Vec<(u32, End)>) {
    let (mut stopped, mut newest, mut out) = (false, 0u32, Vec::new());
    for line in text.lines() {
        let line = line.trim().trim_start_matches("- ");
        if line.starts_with("coada: OPRITA") {
            stopped = stopped || after == 0 || newest > after;
            continue;
        }
        let p: Vec<&str> = line.split('\u{b7}').map(str::trim).collect();
        let (Some(id), Some(what)) = (p.first().and_then(|w| row_id(w)), p.get(1)) else { continue };
        let end = if what.starts_with("PORNIT") { End::Started } else if what.starts_with("GATA") { End::Done } else if what.starts_with("ESUAT") { End::Failed } else { continue };
        newest = newest.max(id);
        out.push((id, end));
    }
    (stopped, out)
}
fn restarted_after(q: &str) -> u32 {
    q.lines()
        .filter_map(|l| l.trim().trim_start_matches("- ").strip_prefix("coada: REPORNITA dupa Q-"))
        .filter_map(|r| row_id(&format!("Q-{}", r.split(|c: char| !c.is_ascii_digit()).next().unwrap_or(""))))
        .max()
        .unwrap_or(0)
}
fn failures_after(s: &str, after: u32) -> usize {
    let (_, lines) = state(s, after);
    let mut n = 0;
    for (_, e) in lines.iter().rev().filter(|(id, _)| *id > after) {
        match e { End::Failed => n += 1, End::Done => break, _ => {} }
    }
    n
}
/// true = the queue is stopped (`next` gives `Stopped`).
fn stopped(q: &str, s: &str) -> bool {
    let after = restarted_after(q);
    state(s, after).0 || failures_after(s, after) >= 2
}

fn main() {
    let a2 = "straturi 12; pasi 170000; ...; ferestre pachet; bucati 4"; // the signature of the run cut at 88.000
    let other = "straturi 12; pasi 91000; ...; ferestre pachet; bucati 4"; // the same row with another --pasi-513
    let base = || {
        let mut f = BTreeMap::new();
        f.insert(PUNCT, format!("88000|{}", a2));
        Disk { files: f }
    };
    let with = |extra: &[(&'static str, String)]| {
        let mut d = base();
        for (k, v) in extra { d.files.insert(k, v.clone()); }
        d
    };
    let cases: Vec<(&str, Disk, &str, bool, Out)> = vec![
        ("(a) randul exact + --nefinit-unde", base(), a2, true, Out::Resume(88000)),
        ("(b) alt --pasi-513 + --nefinit-unde, modelul 88.000 scos", with(&[(MODEL, String::new())]), other, true, Out::Refused),
        ("(c) alt --pasi-513 + --nefinit-unde, acord punct-nou pentru 88.000", with(&[(AGREE, format!("acord 88000 {}", a2))]), other, true, Out::Refused),
        ("(d) alt --pasi-513 + --nefinit-unde, fara model, fara acord", base(), other, true, Out::Refused),
        ("(e) fara --nefinit-unde, alt rand, modelul scos (neschimbat)", with(&[(MODEL, String::new())]), other, false, Out::FromStep1),
        ("(f) fara --nefinit-unde, alt rand, acord (neschimbat)", with(&[(AGREE, format!("acord 88000 {}", a2))]), other, false, Out::FromStep1),
    ];
    let mut bad_today = 0;
    let mut bad_fixed = 0;
    println!("R10-1 (--nefinit-unde si punctul de pe disc)");
    for (name, disk, sig, nf, want) in cases {
        for repaired in [false, true] {
            let mut d = disk.clone();
            let got = start(&mut d, sig, 170000.max(91000), nf, repaired);
            let untouched = d.files == disk.files || !nf; // with --nefinit-unde nothing on the disk may change
            let ok = got == want && untouched;
            println!(
                "  {:<8} {:<68} -> {:?}{}  {}",
                if repaired { "reparat" } else { "azi" }, name, got,
                if d.files != disk.files { format!(" [disc schimbat: {:?}]", d.files.keys().collect::<Vec<_>>()) } else { String::new() },
                if ok { "BINE" } else { "GRESIT" }
            );
            if !ok { if repaired { bad_fixed += 1 } else { bad_today += 1 } }
        }
    }
    println!("  R10-1: azi {} gresite, reparat {} gresite", bad_today, bad_fixed);

    println!("R10-2 (coada: REPORNITA dupa un numar peste randuri nerulate)");
    let q = "- Q-26 \u{b7} os-1 \u{b7} test-placa a\n- Q-27 \u{b7} os-1 \u{b7} test-placa b\n- Q-28 \u{b7} os-1 \u{b7} test-placa c\n";
    let s_stop = "Q-24 \u{b7} ESUAT 10:00 \u{b7} x\nQ-25 \u{b7} ESUAT 11:00 \u{b7} y\ncoada: OPRITA (2 esecuri)\n";
    let s_two_new = format!("{}Q-26 \u{b7} ESUAT 19:00 \u{b7} z\nQ-27 \u{b7} ESUAT 20:00 \u{b7} w\n", s_stop);
    let r25 = format!("{}- coada: REPORNITA dupa Q-25 \u{b7} centru\n", q);
    let r28 = format!("{}- coada: REPORNITA dupa Q-28 \u{b7} centru (numar gresit)\n", q);
    let rows = [
        ("oprita, fara repornire", q.to_string(), s_stop.to_string(), true),
        ("repornita dupa Q-25: Q-26 poate porni", r25.clone(), s_stop.to_string(), false),
        ("repornita dupa Q-25, Q-26 + Q-27 pica: se opreste", r25, s_two_new.clone(), true),
        ("repornita dupa Q-28 (rand nerulat), Q-26 + Q-27 pica: se opreste?", r28, s_two_new, true),
    ];
    let mut r2_bad = 0;
    for (name, q, s, want) in rows {
        let got = stopped(&q, &s);
        println!("  {:<70} oprita = {:<5} (asteptat {}) {}", name, got, want, if got == want { "BINE" } else { "GRESIT" });
        if got != want { r2_bad += 1; }
    }
    println!("  R10-2: {} gresite (azi; reparatia e in cuvinte)", r2_bad);
}
