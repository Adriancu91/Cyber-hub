//! R16-1 (e25-revizie-os, round 5, pass 15): the output files of `note-r4`, `note-examene`, `construieste-r4` (bindings of
//! e25-integrator) written over the FAT32 model in `disc.rs`, with a power cut at every point of one run, then a whole run
//! after it. Two versions of the program's write (today's bindings, and with e25-integrator's R15-1 repair) times two
//! versions of the kernel's `remove` (today, and with R16-1). A rename in the model is not whole: it is its own writes
//! (new entry, its size, flush, old entry freed, flush), as in `kernel/src/fs/fat32.rs` at 49ad1288.
//! Counted: states after the second run in which the output is not whole with the second run's content, or another file
//! of the folder is damaged (a cluster used by two names, or a name pointing at free clusters).
mod disc;
use disc::{Disk, Entry, Fs, W, E};

/// The write of today's bindings (`write_out` / `write_file` at the legare.diff of 22:55): `.part` written and read back,
/// the old file removed, `.part` renamed.
fn write_today(fs: &mut Fs, path: &str, data: &[u8]) -> Result<(), E> {
    let part = format!("{}.part", path);
    let _ = fs.remove(&part);
    fs.create(&part)?;
    fs.write_new(&part, data)?;
    if read_back(fs, &part) != data {
        return Err(E::Io);
    }
    if fs.has(path) {
        fs.remove(path)?;
    }
    fs.rename(&part, path)?;
    fs.flush();
    Ok(())
}

/// The same with R15-1 (`legari/reparatii/R15-1/reparatie.diff`): the old file waits as `.vechi`.
fn write_r15(fs: &mut Fs, path: &str, data: &[u8]) -> Result<(), E> {
    let (part, old) = (format!("{}.part", path), format!("{}.vechi", path));
    if !fs.has(path) && fs.has(&old) {
        fs.rename(&old, path)?;
    }
    let _ = fs.remove(&part);
    fs.create(&part)?;
    fs.write_new(&part, data)?;
    if read_back(fs, &part) != data {
        return Err(E::Io);
    }
    let there = fs.has(path);
    if there {
        let _ = fs.remove(&old);
        if let Err(e) = fs.rename(path, &old) {
            let _ = fs.remove(&part);
            return Err(e);
        }
    }
    if let Err(e) = fs.rename(&part, path) {
        if there {
            let _ = fs.rename(&old, path);
        }
        let _ = fs.remove(&part);
        return Err(e);
    }
    if there {
        let _ = fs.remove(&old);
    }
    fs.flush();
    Ok(())
}

/// The program's read-back: the bytes the name points at (the OS's `read` checks no other name, unlike `read_whole`).
fn read_back(fs: &Fs, name: &str) -> Vec<u8> {
    let d = &fs.view;
    let Some(i) = d.lookup(name) else { return Vec::new() };
    let mut out = Vec::new();
    let mut c = d.dir[i].first;
    while out.len() < d.dir[i].size as usize && c != 0 && (c as usize) < d.fat.len() {
        out.extend_from_slice(&d.data[c as usize]);
        c = d.fat[c as usize];
    }
    out.truncate(d.dir[i].size as usize);
    out
}

type Writer = fn(&mut Fs, &str, &[u8]) -> Result<(), E>;

fn start() -> Disk {
    let mut fs = Fs::new(Disk::new(48), true);
    fs.create("alt.txt").unwrap();
    fs.write_new("alt.txt", b"alt fisier, al nimanui").unwrap();
    fs.create("note.txt").unwrap();
    fs.write_new("note.txt", b"note versiunea 1").unwrap();
    fs.view
}

/// Every other live name must be whole and alone on its clusters.
fn damaged(d: &Disk, want: &[u8]) -> Option<String> {
    match d.read_whole("note.txt") {
        Ok(v) if v == want => {}
        Ok(_) => return Some(String::from("note.txt: alt continut")),
        Err(e) => return Some(format!("note.txt: {}", e)),
    }
    for e in d.dir.iter().filter(|e| e.live) {
        if let Err(why) = d.read_whole(&e.name) {
            return Some(format!("{}: {}", e.name, why));
        }
    }
    if d.read_whole("alt.txt").ok().as_deref() != Some(&b"alt fisier, al nimanui"[..]) {
        return Some(String::from("alt.txt: stricat"));
    }
    None
}

fn count(w: Writer, r16: bool) -> (usize, usize, Option<String>) {
    let base = start();
    let mut first = Fs::new(base.clone(), true);
    first.r16_1 = r16;
    w(&mut first, "note.txt", b"note versiunea 2, mai lunga").unwrap();
    let log: Vec<W> = first.log.clone();
    let (mut bad, mut all, mut example) = (0, 0, None);
    for k in 0..=log.len() {
        let mut d = base.clone();
        for x in &log[..k] {
            d.apply(x);
        }
        // the second run, whole; then a third file is written (it takes the free clusters first)
        let mut fs = Fs::new(d, true);
        fs.r16_1 = r16;
        let ok = w(&mut fs, "note.txt", b"note versiunea 3, cea mai lunga dintre toate").is_ok();
        let _ = fs.create("raport.txt");
        let _ = fs.write_new("raport.txt", b"raport scris dupa, 0123456789abcdef");
        all += 1;
        let why = if ok { damaged(&fs.view, b"note versiunea 3, cea mai lunga dintre toate") } else { Some(String::from("a doua rulare a dat eroare")) };
        if let Some(why) = why {
            bad += 1;
            if std::env::var("TOATE").is_ok() { eprintln!("    k={} {:?}", k, why); }
            example.get_or_insert(format!("taiere dupa scrierea {} din {}: {}", k, log.len(), why));
        }
    }
    (bad, all, example)
}

fn main() {
    if std::env::args().any(|a| a == "debug") { debug(); return; }
    let _ = Entry { name: String::new(), first: 0, size: 0, live: false };
    println!("== R16-1: o taiere de curent oriunde in prima rulare, apoi o rulare intreaga si un fisier nou (disc in ordine)");
    let mut res = Vec::new();
    for (wn, w) in [("legarile de azi", write_today as Writer), ("cu R15-1", write_r15 as Writer)] {
        for r16 in [false, true] {
            let (bad, all, ex) = count(w, r16);
            println!(
                "  scrierea: {:<16} remove: {:<12} {} din {} stari rele{}",
                wn,
                if r16 { "cu R16-1" } else { "azi" },
                bad,
                all,
                ex.map(|e| format!("  (de exemplu {})", e)).unwrap_or_default()
            );
            res.push(bad);
        }
    }
    let today_fails = res[0] > 0 && res[2] > 0;
    let fixed = res[1] == 0 && res[3] == 0;
    println!(
        "R16-1: azi pica = {}, cu reparatia merge = {} -> {}",
        today_fails,
        fixed,
        if today_fails && fixed { "TRECE" } else { "PICA" }
    );
    std::process::exit(if today_fails && fixed { 0 } else { 1 });
}

#[allow(dead_code)]
pub fn debug() {
    let base = start();
    let mut first = Fs::new(base.clone(), true);
    write_today(&mut first, "note.txt", b"note versiunea 2, mai lunga").unwrap();
    for (k, x) in first.log.iter().enumerate() { println!("{} {:?}", k, x); }
    let mut d = base.clone();
    for x in &first.log[..15] { d.apply(x); }
    println!("{:?}", d.dir);
    let mut fs = Fs::new(d, true);
    println!("{:?}", write_today(&mut fs, "note.txt", b"note versiunea 3, cea mai lunga dintre toate"));
    println!("{:?} {:?}", fs.view.dir, fs.view.fat);
}
