//! The resume of `kronos --note-ec1` on the host: `ec1.rs`, `ec1_date.rs`, `ec1_reluare.rs` and the crate `note_ec1` exactly as
//! in `legare.diff`, over a disk in memory that loses power at a chosen change, and an invented engine (a hash of everything in its
//! cache, so an answer taken with a wrong cache shows). See `ruleaza.sh`. SIMULATION on the processor: nothing of the OS runs here.
extern crate alloc;

#[path = "../../user/src/ec1.rs"]
mod ec1;
#[path = "../../user/src/ec1_date.rs"]
mod ec1_date;
#[path = "../../user/src/ec1_reluare.rs"]
#[allow(dead_code)]
mod ec1_reluare;

use cyber_crypto::{Digest, sha2::Sha256};
use cyber_json::Value;
use cyber_user::{Cut, DISK, Disk, with};
use std::cell::Cell;
use std::panic::{AssertUnwindSafe, catch_unwind};

const VOCAB: usize = 256;
const MODEL: &str = "/m/mic.kgr";
const REPORT: &str = "/d/ec1/note_taiata.json";

thread_local! {
    static CLOCK: Cell<u64> = const { Cell::new(0) };
    /// Questions the engine really calculated.
    static ASKED: Cell<u64> = const { Cell::new(0) };
}

// --- what ec1.rs takes from bin/kronos.rs ---
pub struct Config { pub context: usize, pub vocab: usize }
pub struct Model<'a> { pub cfg: Config, pub tokenizer: &'a str, salt: u64, h: u64, n: usize }
pub struct Tokenizer;
#[allow(dead_code)]
pub struct ExamCount { nats: f64, correct: u64, counted: u64, bytes_hit: u64, bytes_counted: u64 }

fn mix(h: u64, v: u64) -> u64 {
    let x = (h ^ v).wrapping_mul(0x9E37_79B9_7F4A_7C15);
    x ^ (x >> 29)
}

impl Model<'_> {
    fn row(&self) -> Vec<f32> {
        (0..VOCAB as u64).map(|i| {
            // letters, blanks and now and then an end of line
            let ok = (i >= 97 && i < 123) || i == 32 || i == 10;
            (mix(self.h, i) >> 44) as f32 / 65536.0 + if ok { 20.0 } else { 0.0 }
        }).collect()
    }
    fn push(&mut self, id: u32) {
        assert!(self.n < self.cfg.context, "motor: peste context");
        self.h = mix(self.h, id as u64 + 1);
        self.n += 1;
    }
    pub fn reset(&mut self) { self.h = self.salt; self.n = 0 }
    pub fn forward(&mut self, new: &[u32], _: bool) -> Result<Vec<f32>, String> {
        assert!(!new.is_empty(), "motor: nimic de calculat");
        CLOCK.set(CLOCK.get() + 4000);
        ASKED.set(ASKED.get() + 1);
        new.iter().for_each(|&i| self.push(i));
        Ok(self.row())
    }
    pub fn forward_rows(&mut self, seen: &[u32], each: &mut dyn FnMut(usize, &[f32])) -> Result<(), String> {
        CLOCK.set(CLOCK.get() + 20000);
        ASKED.set(ASKED.get() + 1);
        for (at, &i) in seen.iter().enumerate() {
            self.push(i);
            each(at, &self.row());
        }
        Ok(())
    }
}

impl Tokenizer {
    fn encode(&self, t: &str) -> Vec<u32> { t.bytes().map(u32::from).collect() }
    fn decode(&self, ids: &[u32]) -> String { String::from_utf8_lossy(&ids.iter().map(|&i| i as u8).collect::<Vec<_>>()).into() }
}

mod kgr {
    pub fn argmax(l: &[f32]) -> u32 {
        l.iter().enumerate().fold(0, |b, (i, x)| if *x > l[b] { i } else { b }) as u32
    }
}

fn exam_positions(l: &[f32], vocab: usize, targets: &[u32], _: &Tokenizer, c: &mut ExamCount, _: Option<()>) {
    for (row, &t) in l.chunks(vocab).zip(targets) {
        let sum: f64 = row.iter().map(|&x| (x as f64).exp()).sum();
        c.nats += sum.ln() - row[t as usize] as f64;
        c.counted += 1;
    }
}

fn now_ms() -> u64 { CLOCK.get() }
fn hex(b: &[u8]) -> String { b.iter().map(|x| format!("{x:02x}")).collect() }
fn read_all(p: &str) -> Result<&'static [u8], String> {
    with(|d| d.files.get(p).map(|f| &*Box::leak(f.0.clone().into_boxed_slice()))).ok_or(format!("{p}: lipseste"))
}
fn read_prefix_sha(p: &str, _: usize) -> Result<(Vec<u8>, [u8; 32]), String> {
    let mut s = Sha256::new();
    s.update(read_all(p)?);
    Ok((Vec::new(), s.finish()))
}

// --- the proof ---
fn load(from: &std::path::Path, to: &str, d: &mut Disk) {
    for e in std::fs::read_dir(from).expect("dosarul de proba").flatten() {
        let name = format!("{}/{}", to, e.file_name().to_string_lossy());
        if e.path().is_dir() { load(&e.path(), &name, d) } else {
            let b = std::fs::read(e.path()).unwrap();
            d.files.insert(name, (b.clone(), b.len()));
        }
    }
}

enum End { Code(i64), Cut }

/// One start of the program on the disk `d`, cut at its change number `cut`.
fn start(d: Disk, cut: Option<u64>, engine: u64, from_zero: bool) -> (Disk, End) {
    *DISK.lock().unwrap_or_else(|e| e.into_inner()) = Some(Disk { ops: 0, cut, log: Vec::new(), ..d });
    ASKED.set(0);
    let r = catch_unwind(AssertUnwindSafe(|| {
        let mut m = Model { cfg: Config { context: 256, vocab: VOCAB }, tokenizer: "{}", salt: engine, h: engine, n: 0 };
        let sum = hex(&read_prefix_sha(MODEL, 0).unwrap().1);
        ec1::run(&mut m, &Tokenizer, MODEL, &sum, "/d/ec1", Some(REPORT), from_zero)
    }));
    let mut d = with(std::mem::take);
    match r {
        Ok(code) => (d, End::Code(code)),
        Err(e) if e.is::<Cut>() => { d.after_cut(); (d, End::Cut) }
        Err(e) => std::panic::resume_unwind(e),
    }
}

/// The report without where / how long it ran.
fn report(d: &Disk) -> Value {
    let f = d.files.get(REPORT).expect("raportul lipseste");
    let Ok(Value::Object(mut o)) = cyber_json::parse(std::str::from_utf8(&f.0).unwrap()) else { panic!("raport stricat") };
    o.retain(|(k, _)| k != "dispozitiv" && k != "secunde");
    Value::Object(o)
}
fn twenty(d: &Disk) -> Vec<u8> {
    d.files.iter().find(|(n, _)| n.contains("20_raspunsuri")).expect("cele 20 lipsesc").1.0.clone()
}
fn partials(d: &Disk) -> usize {
    d.files.keys().filter(|n| n.ends_with(".partial")).count()
}
fn said(d: &Disk, what: &str) -> bool { d.log.iter().any(|l| l.contains(what)) }

fn save(d: &Disk, to: &std::path::Path) {
    let mut b = Vec::new();
    for (n, (f, _)) in &d.files {
        for part in [n.as_bytes(), f] { b.extend((part.len() as u32).to_le_bytes()); b.extend_from_slice(part) }
    }
    std::fs::write(to, b).unwrap();
}
fn restore(from: &std::path::Path) -> Disk {
    let (b, mut at, mut d) = (std::fs::read(from).unwrap(), 0, Disk::default());
    let mut next = || (at < b.len()).then(|| {
        let n = u32::from_le_bytes(b[at..at + 4].try_into().unwrap()) as usize;
        at += 4 + n;
        b[at - n..at].to_vec()
    });
    while let Some(name) = next() {
        let f = next().unwrap();
        d.files.insert(String::from_utf8(name).unwrap(), (f.clone(), f.len()));
    }
    d
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let (mode, data, cuts, engine) = (a[1].as_str(), std::path::Path::new(&a[2]), std::path::Path::new(&a[3]), a[4].parse::<u64>().unwrap());
    std::panic::set_hook(Box::new(|i| if !i.payload().is::<Cut>() { eprintln!("PANIC: {i}") }));
    assert_eq!(hex(&{ let mut s = Sha256::new(); s.update(b"abc"); s.finish() })[..16], *"ba7816bf8f01cfea");
    let mut clean = Disk::default();
    load(data, "/d/ec1", &mut clean);
    clean.files.insert(MODEL.into(), (b"model inventat".to_vec(), 14));

    let (whole, end) = start(clean.clone(), None, engine, false);
    let End::Code(0) = end else { panic!("rularea neintrerupta nu a mers: {:?}", whole.log) };
    let (want, want20, changes, asked) = (report(&whole), twenty(&whole), whole.ops, ASKED.get());
    assert_eq!(partials(&whole), 0);

    if mode == "taieri" {
        println!("rularea neintrerupta: {changes} schimbari pe disc, {asked} intrebari la motor");
        let (mut same, mut saved, mut named, mut runs, mut late, mut spoiled) = (0, 0u64, 0, 0, 0, 0);
        // with `--examen-verifica` (every token from an empty cache) every fifth change: much slower
        for (from_zero, step) in [(false, 1), (true, 5)] {
            for cut in (1..=changes).step_by(step) {
                for seed in 1..=6u64 {
                    runs += 1;
                    let mut d = Disk { rng: seed * 977 + cut, ..clean.clone() };
                    let mut at = Some(cut);
                    let mut calculated = 0;
                    loop {
                        let (after, end) = start(d, at, engine, from_zero);
                        d = after;
                        calculated += ASKED.get();
                        match end {
                            End::Cut => {
                                // seeds 3..: cut again on the way; seeds 5..: a bit of the journal turns on the disk too
                                at = (seed >= 3 && d.random(3) > 0).then(|| 1 + d.random(changes as usize) as u64);
                                if seed >= 5 {
                                    let names: Vec<String> = d.files.keys().filter(|n| n.ends_with(".partial")).cloned().collect();
                                    if !names.is_empty() {
                                        let k = d.random(names.len());
                                        let len = d.files[&names[k]].0.len();
                                        if len > 0 {
                                            let (i, b) = (d.random(len), d.random(8));
                                            d.files.get_mut(&names[k]).unwrap().0[i] ^= 1 << b;
                                            spoiled += 1;
                                        }
                                    }
                                }
                            }
                            End::Code(0) => { assert_eq!(partials(&d), 0, "jurnal ramas"); break }
                            End::Code(2) => {
                                // the cut came after the report had its name
                                late += 1;
                                let left = partials(&d) > 0;
                                assert!(said(&d, ".*.partial"), "refuzul nu numeste fisierele");
                                named += left as u32;
                                break;
                            }
                            End::Code(c) => panic!("cod {c}: {:?}", d.log),
                        }
                    }
                    same += (report(&d) == want && twenty(&d) == want20 && !d.files.contains_key(&format!("{REPORT}.part"))) as u32;
                    saved += (calculated < 2 * asked) as u64;
                }
            }
        }
        println!("taieri: {same} / {runs} rapoarte si cele 20 = rularea neintrerupta (biti intorsi in jurnal: {spoiled})");
        println!("raport gata cand s-a taiat: {late}, din care cu .partial ramase, numite la refuz: {named}");
        println!("mai putin de doua rulari intregi de calcul: {saved} / {runs}");
        std::process::exit((same != runs) as i32);
    }
    if mode == "lasa" {
        // leaves cut disks for the other program
        std::fs::create_dir_all(cuts).unwrap();
        let mut n = 0;
        for cut in 1..=changes {
            let (d, end) = start(Disk { rng: cut, ..clean.clone() }, Some(cut), engine, false);
            if matches!(end, End::Cut) && partials(&d) > 0 && !d.files.contains_key(REPORT) { save(&d, &cuts.join(format!("{cut}.disc"))); n += 1 }
        }
        println!("discuri taiate cu jurnal, lasate: {n}");
        return;
    }
    // "reia": goes on from the disks another program left; the report must be this engine's
    let (mut n, mut mine, mut resumed, mut left, mut unnamed) = (0, 0, 0, 0, 0);
    // The 20 written whole by the other engine just before the cut are kept, and the report does not name them (EC1-2).
    let bare = |v: &Value| { let Value::Object(o) = v else { panic!() }; o.iter().filter(|(k, _)| k != "douazeci").cloned().collect::<Vec<_>>() };
    for e in std::fs::read_dir(cuts).unwrap().flatten() {
        let (d, end) = start(restore(&e.path()), None, engine, false);
        assert!(matches!(end, End::Code(0)), "{:?}", d.log);
        n += 1;
        mine += (bare(&report(&d)) == bare(&want)) as u32;
        unnamed += (report(&d) != want && bare(&report(&d)) == bare(&want) && said(&d, "are ALTE raspunsuri")) as u32;
        resumed += said(&d, "reluare:") as u32;
        left += (partials(&d) > 0) as u32;
    }
    println!("reluate: {n}; raportul = al motorului de acum: {mine} (din care fara numele celor 20, scrise deja de celalalt motor: {unnamed}); au luat rezultate din jurnalul gasit: {resumed}; cu jurnalul celuilalt ramas: {left}");
}
