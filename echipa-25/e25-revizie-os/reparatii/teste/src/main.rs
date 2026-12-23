//! e25-revizie-os, runda a treia: testele pe procesor ale reparațiilor din `reparatii/<Zx-y>/reparatie.diff`.
//! SIMULARE pe procesor: logica fiecărei bucăți de cod, portată de mână în aceeași ordine a pașilor (nu nucleul întreg).
//! Fiecare test rulează codul de azi și codul reparat; trece doar dacă azi pică și cu reparația merge.
//! Rulare: `cargo run --release` în acest dosar (fără dependențe). Ieșirea e în `../IESIRE-TESTE.txt`.

mod disc;

use disc::{recover, write_safe, Disk, Fs, W};
use std::alloc::{GlobalAlloc, Layout, System};
use std::collections::BTreeMap;
use std::sync::atomic::{AtomicBool, Ordering};

// ---------- Z7-3: an allocator that refuses big requests (as the kernel heap when it has no more room) ----------
struct Limited;
static LIMIT_ON: AtomicBool = AtomicBool::new(false);
const LIMIT: usize = 64 << 20;
unsafe impl GlobalAlloc for Limited {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        if LIMIT_ON.load(Ordering::Relaxed) && l.size() > LIMIT {
            return std::ptr::null_mut();
        }
        unsafe { System.alloc(l) }
    }
    unsafe fn alloc_zeroed(&self, l: Layout) -> *mut u8 {
        if LIMIT_ON.load(Ordering::Relaxed) && l.size() > LIMIT {
            return std::ptr::null_mut();
        }
        unsafe { System.alloc_zeroed(l) }
    }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) {
        unsafe { System.dealloc(p, l) }
    }
}
#[global_allocator]
static A: Limited = Limited;

const OLD: &[u8] = b"VECHI-01";
const NEW: &[u8] = b"NOU-0123456789";
const P: &str = "punct.ck";

fn start_disk() -> Disk {
    let mut fs = Fs::new(Disk::new(24), false);
    fs.create(P).unwrap();
    fs.write_new(P, OLD).unwrap();
    fs.view
}

/// The disk states a power cut can leave during `log`: in order (every prefix) or with a volatile cache (everything
/// before the last flush, plus any subset of the writes after it).
fn cut_states(d0: &Disk, log: &[W], volatile: bool) -> Vec<Disk> {
    let mut out = Vec::new();
    if !volatile {
        let writes: Vec<&W> = log.iter().filter(|w| !matches!(w, W::Flush)).collect();
        for k in 0..=writes.len() {
            let mut d = d0.clone();
            writes[..k].iter().for_each(|w| d.apply(w));
            out.push(d);
        }
        return out;
    }
    let mut segs: Vec<Vec<&W>> = vec![Vec::new()];
    for w in log {
        if matches!(w, W::Flush) {
            segs.push(Vec::new());
        } else {
            segs.last_mut().unwrap().push(w);
        }
    }
    let mut base = d0.clone();
    for seg in &segs {
        assert!(seg.len() <= 16, "segment prea lung pentru toate submultimile");
        for mask in 0u32..(1 << seg.len()) {
            let mut d = base.clone();
            for (i, w) in seg.iter().enumerate() {
                if mask & (1 << i) != 0 {
                    d.apply(w);
                }
            }
            out.push(d);
        }
        seg.iter().for_each(|w| base.apply(w));
    }
    out
}

/// Z9-1 / Z9-2: how many cut states, after `recover`, leave `punct.ck` without a whole version (old or new).
fn z9(z9_1: bool, z9_2: bool, volatile: bool) -> (usize, usize) {
    let d0 = start_disk();
    let mut fs = Fs::new(d0.clone(), z9_2);
    write_safe(&mut fs, P, NEW, z9_1, None).unwrap();
    assert_eq!(fs.read(P).unwrap(), NEW);
    let states = cut_states(&d0, &fs.log, volatile);
    let mut bad = 0;
    for d in &states {
        let mut f = Fs::new(d.clone(), z9_2);
        let ok = recover(&mut f, P, z9_1).is_ok() && matches!(f.view.read_whole(P), Ok(ref b) if b == OLD || b == NEW);
        if !ok {
            bad += 1;
        }
    }
    (bad, states.len())
}

/// Z4-1: the disk spoils one byte of the new file without an error. Today the check comes after the renames; with the
/// repair before them. Returns whether the old checkpoint is still whole at the end.
fn z4_1(repaired: bool) -> (bool, String) {
    let mut fs = Fs::new(start_disk(), false);
    fs.spoil = Some(format!("{}.nou", P));
    let check = |f: &Fs, n: &str| f.read(n).map(|b| b == NEW).unwrap_or(false);
    let said = if repaired {
        match write_safe(&mut fs, P, NEW, false, Some(&check)) {
            Ok(()) => String::from("scris"),
            Err(e) => format!("refuzat inainte de inlocuire ({:?})", e),
        }
    } else {
        write_safe(&mut fs, P, NEW, false, None).unwrap();
        // punct_control.rs today: `load` + `same_bits` after the renames.
        if fs.read(P).map(|b| b == NEW).unwrap_or(false) { String::from("recitit bine") } else { String::from("recitit, dar diferit") }
    };
    (fs.read(P).map(|b| b == OLD).unwrap_or(false), said)
}

/// Z5-1: a long run cut (watchdog, panic) after its 2nd of 3 checkpoints. Files on the own disk after the cut.
fn z5_1(repaired: bool) -> BTreeMap<String, usize> {
    let mut disk: BTreeMap<String, usize> = BTreeMap::new(); // name -> rows in it
    let mut lines: Vec<String> = Vec::new();
    let mut draft: Option<String> = None;
    for step in 1..=300 {
        lines.push(format!("pasul {}", step));
        if step % 100 == 0 {
            // the checkpoint; with the repair, `randuri::draft` (the same name for the whole run)
            if repaired {
                let p = draft.get_or_insert_with(|| String::from("ciclu-auto-X-randuri-513-pe-parcurs.txt")).clone();
                disk.insert(p, lines.len());
            }
            if step == 200 {
                return disk; // the cut
            }
        }
    }
    unreachable!()
}

/// Z5-2: the list's report (`auto::Report::add`) on a stick that refuses one write (the `k`-th), or every write from
/// the `k`-th on. Returns the report's text and how many writes were tried.
fn z5_2(repaired: bool, k: usize, dead: bool) -> (String, usize) {
    let rows = ["randul 1\n", "randul 2\n", "randul 3\n", "randul 4\n", "REZULTAT: toti pasii au trecut\n"];
    let mut file: Vec<u8> = Vec::new();
    let mut tries = 0usize;
    let (mut ok, mut pending, mut fails) = (true, Vec::<u8>::new(), 0u8);
    for r in rows {
        if !ok {
            continue;
        }
        let mut write = |data: &[u8]| -> Result<usize, ()> {
            tries += 1;
            if tries == k || (dead && tries >= k) {
                return Err(());
            }
            file.extend_from_slice(data);
            Ok(data.len())
        };
        if repaired {
            pending.extend_from_slice(r.as_bytes());
            match write(&pending) {
                Ok(n) => {
                    pending.drain(..n.min(pending.len()));
                    fails = 0;
                }
                Err(()) => {
                    fails += 1;
                    if fails >= 3 {
                        ok = false;
                    }
                }
            }
        } else if write(r.as_bytes()).is_err() {
            ok = false;
        }
    }
    (String::from_utf8(file).unwrap(), tries)
}

/// Z4-2: a run with checkpoints of `ck` bytes (the model `model`) on a disk with `free` bytes; today it starts and
/// every checkpoint from the second one fails; with the repair it is refused before the first step.
fn z4_2(repaired: bool, n_params: u64, free: u64, checkpoints: usize) -> (bool, usize) {
    let ck = 12 * n_params + (1 << 20);
    let model = 4 * n_params + (1 << 20);
    if repaired {
        let there = 0u64.min(ck);
        let need = 2 * ck - there + model + (256 << 20);
        if free < need {
            return (false, 0);
        }
    }
    // write_safe: the new one next to the old one, then the old one goes
    let (mut free, mut on_disk, mut failed) = (free, 0u64, 0);
    for _ in 0..checkpoints {
        if free < ck {
            failed += 1;
            continue;
        }
        free -= ck;
        free += on_disk;
        on_disk = ck;
    }
    (true, failed)
}

/// Z7-3: `zeroed` of gpu_i14.rs (the repair).
fn zeroed(n: u64) -> Result<Vec<u8>, String> {
    let mut v = Vec::new();
    v.try_reserve_exact(n as usize).map_err(|_| format!("OutOfMemory {{ requested: {} }}", n))?;
    v.resize(n as usize, 0);
    Ok(v)
}

fn main() {
    if std::env::args().nth(1).as_deref() == Some("z7-3-azi") {
        LIMIT_ON.store(true, Ordering::SeqCst);
        let image = vec![0u8; 128 << 20]; // gpu_i14.rs today: `alloc::vec![0u8; arena_bytes as usize]`
        println!("nu trebuia sa ajung aici: {}", image.len());
        return;
    }
    let mut all = true;
    let mut verdict = |name: &str, today_fails: bool, repaired_ok: bool| {
        let pass = today_fails && repaired_ok;
        all &= pass;
        println!("{}: azi pica = {}, cu reparatia merge = {} -> {}", name, today_fails, repaired_ok, if pass { "TRECE" } else { "NU TRECE" });
    };

    println!("== Z9-1 / Z9-2: recover dupa o pana in timpul lui write_safe (stari rele / stari)");
    let mut r = BTreeMap::new();
    for (z1, z2) in [(false, false), (true, false), (false, true), (true, true)] {
        for vol in [false, true] {
            let (bad, n) = z9(z1, z2, vol);
            println!(
                "  Z9-1 {} Z9-2 {} disc {}: {} din {} stari fara nicio versiune buna",
                if z1 { "da" } else { "nu" }, if z2 { "da" } else { "nu" }, if vol { "cu cache volatil" } else { "in ordine" }, bad, n
            );
            r.insert((z1, z2, vol), bad);
        }
    }
    verdict("Z9-1 (disc in ordine)", r[&(false, false, false)] > 0, r[&(true, false, false)] == 0);
    verdict("Z9-2 (cache volatil, impreuna cu Z9-1)", r[&(true, false, true)] > 0, r[&(true, true, true)] == 0 && r[&(true, true, false)] == 0);

    println!("== Z4-1: un octet stricat la scrierea punctului nou");
    let (a, sa) = z4_1(false);
    let (b, sb) = z4_1(true);
    println!("  azi: {}; punctul vechi intreg = {}", sa, a);
    println!("  reparat: {}; punctul vechi intreg = {}", sb, b);
    verdict("Z4-1", !a, b);

    println!("== Z5-1: rulare lunga taiata dupa al 2-lea din 3 puncte de control (300 de pasi)");
    let a = z5_1(false);
    let b = z5_1(true);
    println!("  azi: pe disc {:?}", a);
    println!("  reparat: pe disc {:?}", b);
    verdict("Z5-1", a.is_empty(), b.values().next() == Some(&200));

    println!("== Z5-2: raportul listei cand stick-ul refuza scrierea a 2-a");
    let (ta, _) = z5_2(false, 2, false);
    let (tb, _) = z5_2(true, 2, false);
    println!("  azi: {:?}", ta);
    println!("  reparat: {:?}", tb);
    let (_, dead_a) = z5_2(false, 2, true);
    let (td, dead_b) = z5_2(true, 2, true);
    println!("  stick mort de la scrierea a 2-a: incercari azi {}, reparat {} (raportul: {:?})", dead_a, dead_b, td);
    verdict("Z5-2", !ta.contains("REZULTAT"), tb.contains("REZULTAT") && tb.matches("randul").count() == 4 && dead_b <= 4);

    println!("== Z4-2: rulare #513 (92 M parametri, punct de ~1,1 GB, ca in CONSTATARI Z4-1) pe un disc cu 2 GiB liberi, 6 puncte de control");
    let (n, free) = (92_000_000u64, 2u64 << 30);
    let (sa, fa) = z4_2(false, n, free, 6);
    let (sb, fb) = z4_2(true, n, free, 6);
    println!("  azi: porneste = {}, puncte de control nereusite = {} din 6", sa, fa);
    println!("  reparat: porneste = {}, puncte de control nereusite = {}", sb, fb);
    let (sc, fc) = z4_2(true, n, 4u64 << 30, 6);
    println!("  reparat, disc cu 4 GiB liberi: porneste = {}, nereusite = {}", sc, fc);
    verdict("Z4-2", sa && fa > 0, !sb && sc && fc == 0);

    println!("== Z7-3: un tampon de 128 MiB cand alocatorul refuza peste 64 MiB");
    let child = std::process::Command::new(std::env::current_exe().unwrap()).arg("z7-3-azi").output().unwrap();
    let crashed = !child.status.success();
    println!("  azi (vec![0u8; n]): programul s-a oprit brusc = {} ({})", crashed, child.status);
    LIMIT_ON.store(true, Ordering::SeqCst);
    let got = zeroed(128 << 20);
    let small = zeroed(1 << 20).map(|v| v.len());
    LIMIT_ON.store(false, Ordering::SeqCst);
    println!("  reparat (zeroed): {:?}; un tampon mic merge: {:?}", got.as_ref().map(|v| v.len()), small);
    verdict("Z7-3", crashed, got.is_err() && small == Ok(1 << 20));

    println!("REZULTAT: {}", if all { "TOATE TREC" } else { "NU TOATE TREC" });
    std::process::exit(if all { 0 } else { 1 });
}
