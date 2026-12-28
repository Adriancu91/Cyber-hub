// C-215 (A), e25-revizie-os: the chat window's logic of user/src/bin/kronos.rs (OS main c8d2cb75), copied as it is
// (only cyber_user replaced by a disk in memory that can fail one call), then the same cases with the proposed repairs.
// Plain Rust on the processor: rustc -O --edition 2021 t_chat.rs && ./t_chat
use std::cell::RefCell;
use std::collections::HashMap;

// ---- a disk in memory ------------------------------------------------------------------------------------------
#[derive(Default)]
struct Disk { files: HashMap<String, Vec<u8>>, fds: HashMap<i64, (String, usize)>, next: i64, fail_write: bool, fail_open: u32 }
thread_local!(static D: RefCell<Disk> = RefCell::new(Disk { next: 3, ..Default::default() }));
const E_NOT_FOUND: i64 = -2;
mod cu {
    use super::*;
    pub fn stat(p: &str) -> i64 { D.with(|d| d.borrow().files.get(p).map(|f| f.len() as i64).unwrap_or(E_NOT_FOUND)) }
    pub fn remove(p: &str) -> i64 { D.with(|d| if d.borrow_mut().files.remove(p).is_some() { 0 } else { E_NOT_FOUND }) }
    pub fn create(p: &str) -> i64 { D.with(|d| { d.borrow_mut().files.insert(p.into(), vec![]); 0 }) }
    pub fn open(p: &str) -> i64 {
        D.with(|d| {
            let mut d = d.borrow_mut();
            if d.fail_open > 0 { d.fail_open -= 1; return -5; }
            if !d.files.contains_key(p) { return E_NOT_FOUND; }
            let fd = d.next; d.next += 1; d.fds.insert(fd, (p.into(), 0)); fd
        })
    }
    pub fn read(fd: i64, buf: &mut [u8]) -> i64 {
        D.with(|d| {
            let mut d = d.borrow_mut();
            let (p, at) = d.fds[&fd].clone();
            let f = &d.files[&p];
            let n = buf.len().min(f.len() - at);
            buf[..n].copy_from_slice(&f[at..at + n]);
            d.fds.get_mut(&fd).unwrap().1 += n; n as i64
        })
    }
    pub fn write(fd: i64, b: &[u8]) -> i64 {
        D.with(|d| {
            let mut d = d.borrow_mut();
            if d.fail_write { return -28; } // disk full
            let (p, at) = d.fds[&fd].clone();
            let f = d.files.get_mut(&p).unwrap();
            if f.len() < at + b.len() { f.resize(at + b.len(), 0); }
            f[at..at + b.len()].copy_from_slice(b);
            d.fds.get_mut(&fd).unwrap().1 += b.len(); b.len() as i64
        })
    }
    pub fn seek_end(fd: i64) -> i64 { D.with(|d| { let mut d = d.borrow_mut(); let p = d.fds[&fd].0.clone(); let n = d.files[&p].len(); d.fds.get_mut(&fd).unwrap().1 = n; n as i64 }) }
    pub fn close(fd: i64) { D.with(|d| { d.borrow_mut().fds.remove(&fd); }) }
}
fn put(p: &str, b: &[u8]) { D.with(|d| { d.borrow_mut().files.insert(p.into(), b.to_vec()); }) }
fn get(p: &str) -> Vec<u8> { D.with(|d| d.borrow().files.get(p).cloned().unwrap_or_default()) }
fn fail_write(v: bool) { D.with(|d| d.borrow_mut().fail_write = v) }
fn fail_open(n: u32) { D.with(|d| d.borrow_mut().fail_open = n) }

// ---- a tokenizer for the test: one symbol per 4 bytes; counts the bytes it encodes --------------------------------
thread_local!(static ENC: RefCell<(usize, usize)> = RefCell::new((0, 0)));
fn encode(s: &str) -> Vec<u32> { ENC.with(|e| { let mut e = e.borrow_mut(); e.0 += 1; e.1 += s.len(); }); vec![0; (s.len() + 3) / 4] }
fn decode_bytes(b: &[u8]) -> String { String::from_utf8_lossy(b).into_owned() } // as bpe.rs decode

const ASK_Q: &str = "Intrebare: ";
const ASK_A: &str = "Raspuns: ";

// ---- copied from kronos.rs (c8d2cb75) ----------------------------------------------------------------------------
fn save(path: &str, data: &[u8]) -> Result<(), String> { // r. 108
    let _ = cu::remove(path);
    let r = cu::create(path);
    if r < 0 { return Err(format!("{}: {}", path, r)); }
    let fd = cu::open(path);
    if fd < 0 { return Err(format!("{}: {}", path, fd)); }
    let w = cu::write(fd, data);
    cu::close(fd);
    if w != data.len() as i64 { Err(format!("{}: scriere incompleta", path)) } else { Ok(()) }
}
fn read_text(path: &str) -> String { // r. 1272
    let size = cu::stat(path);
    if size <= 0 { return String::new(); }
    let fd = cu::open(path);
    if fd < 0 { return String::new(); }
    let mut buf = vec![0u8; size as usize];
    let mut at = 0;
    while at < buf.len() { let n = cu::read(fd, &mut buf[at..]); if n <= 0 { break; } at += n as usize; }
    cu::close(fd);
    buf.truncate(at);
    String::from_utf8_lossy(&buf).into_owned()
}
fn history_turns(text: &str) -> Vec<(String, String)> { // r. 1206
    let mut turns = Vec::new();
    let mut q: Option<String> = None;
    for line in text.lines() {
        if let Some(x) = line.strip_prefix(ASK_Q) { q = Some(x.trim().into()); }
        else if let (Some(x), Some(qq)) = (line.strip_prefix(ASK_A), q.take()) { turns.push((qq, String::from(x.trim()))); }
    }
    turns
}
fn ask_prompt(turns: &[(String, String)], question: &str, context: usize) -> (String, usize) { // r. 1220
    let tail = format!("{}{}\n{}", ASK_Q, question, ASK_A.trim_end());
    let mut first = 0;
    loop {
        let mut p = String::new();
        for (q, a) in &turns[first..] { p += &format!("{}{}\n{}{}\n\n", ASK_Q, q, ASK_A, a); }
        p += &tail;
        if first == turns.len() || encode(&p).len() <= context * 3 / 4 { return (p, turns.len() - first); }
        first += 1;
    }
}
/// answer_one (r. 1297) with the model replaced by a fixed answer; returns the text and the save error.
fn answer_one(hist: &str, q: &str, model_bytes: &[u8], context: usize) -> (String, Option<String>) {
    let old = read_text(hist);
    let turns = history_turns(&old);
    let (_prompt, _used) = ask_prompt(&turns, q, context);
    let text = String::from(decode_bytes(model_bytes).trim_start().lines().next().unwrap_or("").trim());
    let all = old + &format!("{}{}\n{}{}\n\n", ASK_Q, q, ASK_A, text);
    let e = save(hist, all.as_bytes()).err();
    (text, e)
}
fn wrap(s: &str, width: usize) -> Vec<String> { // chat_win::wrap, r. 1409
    let mut lines = Vec::new();
    let mut cur = String::new();
    for word in s.split(' ').filter(|w| !w.is_empty()) {
        let mut word: Vec<char> = word.chars().collect();
        while word.len() > width {
            if !cur.is_empty() { lines.push(std::mem::take(&mut cur)); }
            lines.push(word[..width].iter().collect());
            word.drain(..width);
        }
        let wlen = word.len();
        if wlen == 0 { continue; }
        if !cur.is_empty() && cur.chars().count() + 1 + wlen > width { lines.push(std::mem::take(&mut cur)); }
        if !cur.is_empty() { cur.push(' '); }
        cur.extend(word);
    }
    if !cur.is_empty() || lines.is_empty() { lines.push(cur); }
    lines
}
const H: usize = 480; const TOP: usize = 48; const LINE: usize = 22; const INPUT_Y: usize = H - 84; const CHARS: usize = 46;
/// The walk of draw() (r. 1469-1507): returns the drawn bubbles as (mine, lines), newest first.
fn bubbles(turns: &[(String, String)], repaired: bool) -> Vec<(bool, usize)> {
    let mut rows: Vec<(bool, String)> = Vec::new();
    for (q, a) in turns {
        for l in wrap(q, CHARS) { rows.push((true, l)); }
        rows.push((true, String::new()));
        for l in wrap(if a.is_empty() { "(fara raspuns)" } else { a }, CHARS) { rows.push((false, l)); }
        rows.push((false, String::new()));
    }
    let fit = (INPUT_Y - 12 - TOP) / LINE;
    let mut drawn = 0; let mut y = INPUT_Y - 12; let mut i = rows.len(); let mut out = vec![];
    while i > 0 && drawn < fit {
        let mine = rows[i - 1].0;
        let mut j = i - 1;
        while j > 0 && !rows[j - 1].1.is_empty() && rows[j - 1].0 == mine { j -= 1; }
        let mut lines = &rows[j..i - 1];
        if drawn + lines.len() > fit {
            if !repaired || drawn > 0 { break; }
            lines = &lines[lines.len() - (fit - 1)..]; // REPAIR: the newest bubble alone is too tall: its last lines
        }
        let h = lines.len() * LINE + 6;
        y -= h + 6;
        assert!(y >= TOP - 6, "sub bara de sus");
        out.push((mine, lines.len()));
        drawn += lines.len() + 1;
        i = j;
    }
    out
}

// ---- the repairs ---------------------------------------------------------------------------------------------------
/// REPAIR C215-1: the new exchange is appended at the end; the old bytes are never removed or rewritten.
fn append(path: &str, data: &[u8]) -> Result<(), String> {
    if cu::stat(path) < 0 { let r = cu::create(path); if r < 0 { return Err(format!("{}: {}", path, r)); } }
    let fd = cu::open(path);
    if fd < 0 { return Err(format!("{}: {}", path, fd)); }
    let end = cu::seek_end(fd);
    if end < 0 { cu::close(fd); return Err(format!("{}: {}", path, end)); }
    let w = cu::write(fd, data);
    cu::close(fd);
    if w != data.len() as i64 { Err(format!("{}: scriere incompleta", path)) } else { Ok(()) }
}
fn answer_one_new(hist: &str, q: &str, model_bytes: &[u8], context: usize) -> (String, Option<String>) {
    let old = read_text(hist);
    let turns = history_turns(&old);
    let (_prompt, _used) = ask_prompt_new(&turns, q, context);
    let text = String::from(decode_bytes(model_bytes).trim_start().lines().next().unwrap_or("").trim().trim_end_matches('\u{FFFD}').trim_end()); // C215-4
    let e = append(hist, format!("{}{}\n{}{}\n\n", ASK_Q, q, ASK_A, text).as_bytes()).err();
    (text, e)
}
/// REPAIR C215-3: from the newest exchange backwards (the same prompt when the length grows with every exchange).
fn ask_prompt_new(turns: &[(String, String)], question: &str, context: usize) -> (String, usize) {
    let tail = format!("{}{}\n{}", ASK_Q, question, ASK_A.trim_end());
    let build = |first: usize| {
        let mut p = String::new();
        for (q, a) in &turns[first..] { p += &format!("{}{}\n{}{}\n\n", ASK_Q, q, ASK_A, a); }
        p + &tail
    };
    let mut first = turns.len();
    while first > 0 && encode(&build(first - 1)).len() <= context * 3 / 4 { first -= 1; }
    (build(first), turns.len() - first)
}

fn ok(b: bool) -> &'static str { if b { "DA" } else { "NU" } }
fn main() {
    let hist = "/usb/kronos/conversatie.txt";
    let three = "Intrebare: unu\nRaspuns: a\n\nIntrebare: doi\nRaspuns: b\n\nIntrebare: trei\nRaspuns: c\n\n";
    for repaired in [false, true] {
        let ans = |q: &str, m: &[u8]| if repaired { answer_one_new(hist, q, m, 512) } else { answer_one(hist, q, m, 512) };
        println!("== {} ==", if repaired { "CU REPARATII" } else { "CODUL DE AZI (c8d2cb75)" });
        // 1. the disk is full at the write
        put(hist, three.as_bytes()); fail_write(true);
        let (_, e) = ans("patru", b" d");
        fail_write(false);
        let left = get(hist);
        println!("1 disc plin la scriere: eroare {:?}; raman {} din {} octeti vechi; cele 3 schimburi vechi pastrate: {}", e.is_some(), left.len(), three.len(), ok(left.starts_with(three.as_bytes())));
        // 2. open fails once (stat is good)
        put(hist, three.as_bytes()); fail_open(1);
        let (_, e) = ans("patru", b" d");
        fail_open(0);
        let t = history_turns(&String::from_utf8_lossy(&get(hist)));
        println!("2 deschiderea cade o data: eroare raportata {:?}; schimburi in istoric dupa: {} (inainte 3 + 1 nou); vechile pastrate: {}", e.is_some(), t.len(), ok(t.len() == 4));
        // 3. a byte that is not UTF-8 (0xBA = s-cedilla in the old Windows code page)
        let mut w = b"Intrebare: \xBAcoala\nRaspuns: x\n\n".to_vec();
        put(hist, &w);
        let _ = ans("doi", b" y");
        let now = get(hist);
        println!("3 octet ne-UTF-8 in istoric: octetul 0xBA mai e pe disc: {}; U+FFFD scris pe disc: {}", ok(now.contains(&0xBA)), ok(String::from_utf8_lossy(&now).contains('\u{FFFD}') && now.windows(3).any(|x| x == [0xEF, 0xBF, 0xBD])));
        w.clear();
        // 6. the answer cut at the budget inside a two-byte letter (ș = C8 99, cut after C8)
        put(hist, b"");
        let (text, _) = ans("unu", b" sunt la \xC8");
        println!("6 raspuns taiat in mijlocul lui s-virgula: textul se termina in U+FFFD: {} ({:?})", ok(text.ends_with('\u{FFFD}')), text);
    }
    // 4. an answer of 400 characters (e.g. --n 100, or the history written by --conversatie with a larger --n)
    for words in [60, 140] {
        let long = "cuvant ".repeat(words);
        let turns = vec![("intrebare veche".to_string(), "raspuns vechi".to_string()), ("ce mai faci".to_string(), long.trim().to_string())];
        let a = bubbles(&turns, false);
        let b = bubbles(&turns, true);
        println!("4 raspuns de {} caractere ({} randuri; incap {}): bule desenate azi {:?}; cu reparatia {:?}", long.trim().len(), wrap(long.trim(), CHARS).len(), (INPUT_Y - 12 - TOP) / LINE, a, b);
    }
    // 5. ask_prompt with 300 exchanges in the history
    let turns: Vec<(String, String)> = (0..300).map(|k| (format!("intrebarea numarul {} despre ceva", k), format!("raspunsul {} cu cateva cuvinte in plus ca sa fie lung", k))).collect();
    ENC.with(|e| *e.borrow_mut() = (0, 0));
    let (p1, u1) = ask_prompt(&turns, "una noua", 512);
    let c1 = ENC.with(|e| *e.borrow());
    ENC.with(|e| *e.borrow_mut() = (0, 0));
    let (p2, u2) = ask_prompt_new(&turns, "una noua", 512);
    let c2 = ENC.with(|e| *e.borrow());
    println!("5 300 de schimburi: azi {} codari, {} octeti codati, {} schimburi in prompt; cu reparatia {} codari, {} octeti, {} schimburi; acelasi prompt: {}", c1.0, c1.1, u1, c2.0, c2.1, u2, ok(p1 == p2));
}
