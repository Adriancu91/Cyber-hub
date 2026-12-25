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
    with(|d| d.get(p).map(|f| &*Box::leak(f.into_boxed_slice()))).ok_or(format!("{p}: lipseste"))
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
            d.put(&name, &std::fs::read(e.path()).unwrap());
        }
    }
}

enum End { Code(i64), Cut }

/// One start of the program on the disk `d`, cut at its change number `cut`.
fn start(d: Disk, cut: Option<u64>, engine: u64, from_zero: bool) -> (Disk, End) {
    *DISK.lock().unwrap_or_else(|e| e.into_inner()) = Some(Disk { ops: 0, cut, log: Vec::new(), rename_ops: Vec::new(), ..d });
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
    let f = d.get(REPORT).expect("raportul lipseste");
    let Ok(Value::Object(mut o)) = cyber_json::parse(std::str::from_utf8(&f).unwrap_or("?")) else { return Value::Null };
    o.retain(|(k, _)| k != "dispozitiv" && k != "secunde");
    Value::Object(o)
}
fn twenty(d: &Disk) -> Vec<u8> {
    let n = d.list().into_iter().find(|n| n.contains("20_raspunsuri") && !n.ends_with(".part")).expect("cele 20 lipsesc");
    d.get(&n).unwrap()
}
fn partials(d: &Disk) -> usize {
    d.list().iter().filter(|n| n.ends_with(".partial")).count()
}
fn said(d: &Disk, what: &str) -> bool { d.log.iter().any(|l| l.contains(what)) }

fn save(d: &Disk, to: &std::path::Path) {
    let mut b = Vec::new();
    for n in d.list() {
        for part in [n.as_bytes(), &d.get(&n).unwrap()] { b.extend((part.len() as u32).to_le_bytes()); b.extend_from_slice(part) }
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
        d.put(&String::from_utf8(name).unwrap(), &f);
    }
    d
}

fn main() {
    let a: Vec<String> = std::env::args().collect();
    let (mode, data, cuts, engine) = (a[1].as_str(), std::path::Path::new(&a[2]), std::path::Path::new(&a[3]), a[4].parse::<u64>().unwrap());
    std::panic::set_hook(Box::new(|i| if !i.payload().is::<Cut>() { eprintln!("PANIC: {i}") }));
    assert_eq!(hex(&{ let mut s = Sha256::new(); s.update(b"abc"); s.finish() })[..16], *"ba7816bf8f01cfea");
    // RENAME_TREPTE=1: a cut rename stops as the OS's FAT does (R21-1); R16_1=0: `remove` as it is in the OS today
    let on = |k: &str, or: &str| std::env::var(k).unwrap_or(or.into()) == "1";
    let mut clean = Disk { steps: on("RENAME_TREPTE", "0"), r16_1: on("R16_1", "1"), ..Disk::default() };
    load(data, "/d/ec1", &mut clean);
    clean.put(MODEL, b"model inventat");

    let (whole, end) = start(clean.clone(), None, engine, false);
    let End::Code(0) = end else { panic!("rularea neintrerupta nu a mers: {:?}", whole.log) };
    let (want, want20, changes, asked) = (report(&whole), twenty(&whole), whole.ops, ASKED.get());
    assert_eq!(partials(&whole), 0);

    let mut bad = false;
    if mode == "taieri" {
        println!("rularea neintrerupta: {changes} schimbari pe disc, {asked} intrebari la motor");
        let (mut same, mut saved, mut named, mut runs, mut late, mut spoiled) = (0, 0u64, 0, 0, 0, 0);
        let (mut good, mut part_left, mut empty20, mut freed, mut twins, mut states) = (0, 0, 0, 0, 0, [0u32; 4]);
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
                                    let names: Vec<String> = d.list().into_iter().filter(|n| n.ends_with(".partial")).collect();
                                    if !names.is_empty() {
                                        let k = d.random(names.len());
                                        let len = d.get(&names[k]).unwrap().len();
                                        if len > 0 {
                                            let (i, b) = (d.random(len), d.random(8));
                                            d.flip(&names[k], i, b);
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
                    same += (report(&d) == want && twenty(&d) == want20 && !d.has(&format!("{REPORT}.part"))) as u32;
                    // R21-1: apart from a `.part` left next to a whole file; and is the disk whole after somebody else writes a file?
                    part_left += d.list().iter().any(|n| n.ends_with(".part")) as u32;
                    empty20 += twenty(&d).is_empty() as u32;
                    freed += d.on_free() as u32;
                    twins += d.shared() as u32;
                    let strangers = ["/d/strain-1", "/d/strain-2"];
                    for f in strangers { d.put(f, f.as_bytes()) }
                    good += (report(&d) == want && twenty(&d) == want20 && strangers.iter().all(|f| d.get(f).unwrap() == f.as_bytes())) as u32;
                    (0..4).for_each(|i| states[i] += d.renames[i]);
                    saved += (calculated < 2 * asked) as u64;
                }
            }
        }
        println!("taieri: {same} / {runs} rapoarte si cele 20 = rularea neintrerupta (biti intorsi in jurnal: {spoiled})");
        println!("raport gata cand s-a taiat: {late}, din care cu .partial ramase, numite la refuz: {named}");
        println!("mai putin de doua rulari intregi de calcul: {saved} / {runs}");
        println!("redenumiri taiate: neinceputa {}, facuta {}, numele nou cu 0 octeti {}, doua nume {}", states[0], states[1], states[2], states[3]);
        println!("R21-1: raportul si cele 20 intregi, si dupa doua fisiere straine: {good} / {runs}; cele 20 goale: {empty20}; un .part ramas: {part_left}; doua nume pe aceleasi date la capat: {twins}; un nume pe date eliberate: {freed}");
        std::process::exit(if clean.steps { good != runs } else { same != runs || good != runs } as i32);
    }
    if mode == "redenumiri" {
        // R21-1: the two renames (the 20, the report) cut in each of the four states, then the run after them cut at each of
        // its changes too (a rename again in the four states), or not at all; then runs until the report is there.
        let all: Vec<Option<usize>> = (0..4).map(Some).collect();
        for r16_1 in [true, false] {
            let (mut runs, mut good, mut empty20, mut part_left, mut freed, mut worst) = (0, 0, 0, 0, 0, 0);
            for &op in &whole.rename_ops {
                for &s1 in &all {
                    let d1 = start(Disk { r16_1, force: s1, ..clean.clone() }, Some(op), engine, false).0;
                    let probe = start(Disk { force: None, ..d1.clone() }, None, engine, false).0;
                    worst = worst.max(probe.ops);
                    for cut in std::iter::once(None).chain((1..=probe.ops).map(Some)) {
                        let again = cut.is_some_and(|c| probe.rename_ops.contains(&c));
                        for &s2 in if again { &all[..] } else { &[None][..] } {
                            for seed in 1..=if again || cut.is_none() { 1 } else { 4 } {
                                let mut d = start(Disk { force: s2, rng: seed, ..d1.clone() }, cut, engine, false).0;
                                d.force = None;
                                d.put("/d/strain-0", b"/d/strain-0"); // somebody else's file, before the program runs again
                                let code = loop {
                                    let (after, end) = start(d, None, engine, false);
                                    d = after;
                                    if let End::Code(c) = end { break c }
                                };
                                runs += 1;
                                part_left += d.list().iter().any(|n| n.ends_with(".part")) as u32;
                                empty20 += twenty(&d).is_empty() as u32;
                                freed += d.on_free() as u32;
                                for f in ["/d/strain-1", "/d/strain-2"] { d.put(f, f.as_bytes()) }
                                let strangers = ["/d/strain-0", "/d/strain-1", "/d/strain-2"];
                                let ok = (code == 0 || code == 2) && report(&d) == want && twenty(&d) == want20 && strangers.iter().all(|f| d.get(f).unwrap() == f.as_bytes());
                                if !ok && runs - good < 3 { println!("  rau: redenumirea {op} starea {s1:?}, apoi {cut:?} starea {s2:?}, cod {code}") }
                                good += ok as u32;
                            }
                        }
                    }
                }
            }
            println!("redenumiri taiate in toate cele patru stari, apoi inca o taiere, `remove` {}: raportul si cele 20 intregi, si trei fisiere straine la fel: {good} / {runs}; cele 20 goale: {empty20}; un .part ramas: {part_left}; un nume pe date eliberate: {freed} (rularea a doua: cel mult {worst} schimbari)", if r16_1 { "cu R16-1" } else { "ca azi" });
            bad |= r16_1 && good != runs;
        }
        std::process::exit(bad as i32);
    }
    if mode == "lasa" {
        // leaves cut disks for the other program
        std::fs::create_dir_all(cuts).unwrap();
        let mut n = 0;
        for cut in 1..=changes {
            let (d, end) = start(Disk { rng: cut, ..clean.clone() }, Some(cut), engine, false);
            if matches!(end, End::Cut) && partials(&d) > 0 && !d.has(REPORT) { save(&d, &cuts.join(format!("{cut}.disc"))); n += 1 }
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
