// T57 (e25-revizie-os, trecerea 57) — RO57-1: how many copies of a checkpoint are alive in the heap while
// `punct_control::save_inner` writes it "in one file" (a stream under fs::bucati::CHUNK_MAX, ~4 GiB: every #513 checkpoint
// up to 24 x 768). A model of the logic only, on the processor (SIMULARE): the disk is a buffer reserved before the
// measurement, the hash is FNV-1a 64 (the kernel uses SHA-256: only the number of copies matters here).
// "azi" = the order of operations on main 76e92796; "reparat" = with reparatie.diff.
// Build and run: rustc --edition 2021 -O t57.rs -o t57 && ./t57
use std::alloc::{GlobalAlloc, Layout, System};
use std::cell::RefCell;
use std::sync::atomic::{AtomicUsize, Ordering::SeqCst};

struct Count;
static LIVE: AtomicUsize = AtomicUsize::new(0);
static PEAK: AtomicUsize = AtomicUsize::new(0);
unsafe impl GlobalAlloc for Count {
    unsafe fn alloc(&self, l: Layout) -> *mut u8 {
        let p = unsafe { System.alloc(l) };
        if !p.is_null() {
            let now = LIVE.fetch_add(l.size(), SeqCst) + l.size();
            PEAK.fetch_max(now, SeqCst);
        }
        p
    }
    unsafe fn dealloc(&self, p: *mut u8, l: Layout) {
        unsafe { System.dealloc(p, l) };
        LIVE.fetch_sub(l.size(), SeqCst);
    }
    unsafe fn alloc_zeroed(&self, l: Layout) -> *mut u8 {
        let p = unsafe { System.alloc_zeroed(l) };
        if !p.is_null() {
            let now = LIVE.fetch_add(l.size(), SeqCst) + l.size();
            PEAK.fetch_max(now, SeqCst);
        }
        p
    }
}
#[global_allocator]
static A: Count = Count;

// ---- the disk: one arena reserved before the measurement, files = (name, start, len) ----
struct Disk {
    arena: Vec<u8>,
    files: Vec<(String, usize, usize)>,
}
thread_local! { static DISK: RefCell<Option<Disk>> = const { RefCell::new(None) }; }
fn disk<R>(f: impl FnOnce(&mut Disk) -> R) -> R {
    DISK.with(|d| f(d.borrow_mut().as_mut().unwrap()))
}
fn size(path: &str) -> Option<usize> {
    disk(|d| d.files.iter().find(|x| x.0 == path).map(|x| x.2))
}
fn read(path: &str, off: usize, buf: &mut [u8]) -> usize {
    disk(|d| {
        let Some(&(_, s, l)) = d.files.iter().find(|x| x.0 == path) else { return 0 };
        let n = buf.len().min(l.saturating_sub(off));
        buf[..n].copy_from_slice(&d.arena[s + off..s + off + n]);
        n
    })
}
fn read_all(path: &str) -> Option<Vec<u8>> {
    let n = size(path)?;
    let mut v = vec![0u8; n];
    read(path, 0, &mut v);
    Some(v)
}
fn write_file(path: &str, data: &[u8]) {
    disk(|d| {
        let s = d.arena.len();
        assert!(s + data.len() <= d.arena.capacity(), "the arena must not grow");
        d.arena.extend_from_slice(data);
        d.files.retain(|x| x.0 != path);
        d.files.push((String::from(path), s, data.len()));
    })
}
fn rename(from: &str, to: &str) {
    disk(|d| {
        d.files.retain(|x| x.0 != to);
        if let Some(x) = d.files.iter_mut().find(|x| x.0 == from) {
            x.0 = String::from(to);
        }
    })
}
fn remove(path: &str) {
    disk(|d| d.files.retain(|x| x.0 != path))
}
fn flip(path: &str, at: usize) {
    disk(|d| {
        let s = d.files.iter().find(|x| x.0 == path).unwrap().1;
        d.arena[s + at] ^= 0x10;
    })
}

// ---- the checkpoint and its stream (meta, then tensors as f32 little endian) ----
struct Ck {
    meta: Vec<(String, String)>,
    tensors: Vec<(String, Vec<f32>)>,
}
fn fnv(h: &mut u64, b: &[u8]) {
    for x in b {
        *h ^= u64::from(*x);
        *h = h.wrapping_mul(0x100000001b3);
    }
}
fn encode_stream(c: &Ck, piece: usize, out: &mut dyn FnMut(&[u8])) -> u64 {
    let mut h = 0xcbf29ce484222325u64;
    let mut buf: Vec<u8> = Vec::with_capacity(piece);
    let push = |b: &[u8], buf: &mut Vec<u8>, h: &mut u64, out: &mut dyn FnMut(&[u8])| {
        for chunk in b.chunks(piece) {
            if buf.len() + chunk.len() > piece {
                fnv(h, buf);
                out(buf);
                buf.clear();
            }
            buf.extend_from_slice(chunk);
        }
    };
    push(b"CYBKCK01", &mut buf, &mut h, out);
    push(&(c.meta.len() as u32).to_le_bytes(), &mut buf, &mut h, out);
    for (k, v) in &c.meta {
        for s in [k, v] {
            push(&(s.len() as u32).to_le_bytes(), &mut buf, &mut h, out);
            push(s.as_bytes(), &mut buf, &mut h, out);
        }
    }
    push(&(c.tensors.len() as u32).to_le_bytes(), &mut buf, &mut h, out);
    for (name, t) in &c.tensors {
        push(&(name.len() as u32).to_le_bytes(), &mut buf, &mut h, out);
        push(name.as_bytes(), &mut buf, &mut h, out);
        push(&(t.len() as u64).to_le_bytes(), &mut buf, &mut h, out);
        // SAFETY: f32 has no padding; little endian on x86_64, as in the kernel.
        let bytes = unsafe { std::slice::from_raw_parts(t.as_ptr() as *const u8, t.len() * 4) };
        push(bytes, &mut buf, &mut h, out);
    }
    if !buf.is_empty() {
        fnv(&mut h, &buf);
        out(&buf);
    }
    h
}
fn decode(b: &[u8]) -> Option<Ck> {
    let mut at = 8usize;
    let u32_at = |at: &mut usize| -> Option<u32> {
        let v = u32::from_le_bytes(b.get(*at..*at + 4)?.try_into().ok()?);
        *at += 4;
        Some(v)
    };
    if b.get(..8)? != b"CYBKCK01" {
        return None;
    }
    let mut meta = Vec::new();
    for _ in 0..u32_at(&mut at)? {
        let mut kv = Vec::new();
        for _ in 0..2 {
            let n = u32_at(&mut at)? as usize;
            kv.push(String::from_utf8(b.get(at..at + n)?.to_vec()).ok()?);
            at += n;
        }
        let v = kv.pop()?;
        meta.push((kv.pop()?, v));
    }
    let mut tensors = Vec::new();
    for _ in 0..u32_at(&mut at)? {
        let n = u32_at(&mut at)? as usize;
        let name = String::from_utf8(b.get(at..at + n)?.to_vec()).ok()?;
        at += n;
        let len = u64::from_le_bytes(b.get(at..at + 8)?.try_into().ok()?) as usize;
        at += 8;
        let mut t = vec![0f32; len];
        for (i, x) in t.iter_mut().enumerate() {
            *x = f32::from_le_bytes(b.get(at + 4 * i..at + 4 * i + 4)?.try_into().ok()?);
        }
        at += 4 * len;
        tensors.push((name, t));
    }
    Some(Ck { meta, tensors })
}
fn same_bits(a: &Ck, b: &Ck) -> bool {
    a.meta == b.meta
        && a.tensors.len() == b.tensors.len()
        && a.tensors.iter().zip(&b.tensors).all(|(x, y)| x.0 == y.0 && x.1.len() == y.1.len() && x.1.iter().zip(&y.1).all(|(p, q)| p.to_bits() == q.to_bits()))
}
const INDEX_MAGIC: &[u8; 8] = b"CYBKIX01";
const INDEX_LEN: usize = 96;
fn file_hash(path: &str) -> Option<u64> {
    let total = size(path)?;
    let mut h = 0xcbf29ce484222325u64;
    let mut buf = vec![0u8; 4 << 20];
    let mut off = 0;
    while off < total {
        let n = read(path, off, &mut buf);
        if n == 0 {
            return None;
        }
        fnv(&mut h, &buf[..n]);
        off += n;
    }
    Some(h)
}

// ---- save_inner, one-file branch, the two orders ----
#[derive(Clone, Copy, PartialEq)]
enum Way {
    Azi,
    Reparat,
}
fn save_one_file(way: Way, path: &str, c: &Ck, flip_byte: bool) -> Result<(), String> {
    // The generation in place now.
    let _old_gen = match way {
        Way::Azi => read_all(path).map(|b| b.len() >= 8 && &b[..8] == INDEX_MAGIC),
        Way::Reparat => size(path).map(|n| {
            let mut b = vec![0u8; n.min(INDEX_LEN)];
            read(path, 0, &mut b);
            b.len() >= 8 && &b[..8] == INDEX_MAGIC
        }),
    };
    // As in the kernel: `Vec::with_capacity(encoded_len(c))` (no growth while encoding).
    let mut total = 0usize;
    encode_stream(c, 1 << 20, &mut |b| total += b.len());
    let mut bytes = Vec::with_capacity(total);
    let whole = encode_stream(c, 1 << 20, &mut |b| bytes.extend_from_slice(b));
    let new = format!("{}.nou", path);
    write_file(&new, &bytes);
    assert_eq!(total, bytes.len());
    drop(bytes);
    if flip_byte {
        flip(&new, total / 2);
    }
    let checked = match way {
        Way::Azi => match read_all(&new).and_then(|b| decode(&b)) {
            Some(back) if same_bits(c, &back) => Ok(()),
            Some(_) => Err(format!("{}: recitit, dar diferit de ce s-a scris", path)),
            None => Err(format!("{}: recitit: nu se citeste", path)),
        },
        Way::Reparat => match file_hash(&new) {
            Some(h) if h == whole => Ok(()),
            Some(_) => Err(format!("{}: recitit, dar diferit de ce s-a scris", path)),
            None => Err(format!("{}: recitit: nu se citeste", path)),
        },
    };
    if let Err(e) = checked {
        remove(&new);
        return Err(e);
    }
    rename(&new, path);
    Ok(())
}

fn make(seed: u32, n: usize) -> Ck {
    let t = |k: u32| (0..n).map(|i| f32::from_bits(0x3c00_0000 ^ (i as u32).wrapping_mul(2654435761).wrapping_add(seed * 7 + k))).collect();
    Ck {
        meta: vec![(String::from("pas"), format!("{}", seed)), (String::from("semnatura"), String::from("proba"))],
        tensors: vec![(String::from("greutati"), t(1)), (String::from("adam.m"), t(2)), (String::from("adam.v"), t(3))],
    }
}

fn run(way: Way) -> (f64, bool) {
    DISK.with(|d| *d.borrow_mut() = Some(Disk { arena: Vec::with_capacity(400 << 20), files: Vec::with_capacity(64) }));
    let n = 4 << 20; // 4 Mi floats per tensor: 48 MiB of tensors, ~the real one scaled down 44 times
    let path = "/disk/antrenare/punct-513/punct-proba.ck";
    // The checkpoint already on disk (the one of the probe before), then the new one: alive as `ck` in the run.
    let first = make(1, n);
    save_one_file(way, path, &first, false).unwrap();
    drop(first);
    let c = make(2, n);
    let ck_bytes: usize = c.tensors.iter().map(|t| t.1.len() * 4).sum();
    let base = LIVE.load(SeqCst);
    PEAK.store(base, SeqCst);
    save_one_file(way, path, &c, false).unwrap();
    let peak = PEAK.load(SeqCst) - base + ck_bytes; // `c` itself counts: it is the copy VRAM -> RAM
    let ratio = peak as f64 / ck_bytes as f64;
    // Z4-1: one byte changed on disk after the write: refused at the read-back, the old one whole.
    let c3 = make(3, n);
    let refused = matches!(save_one_file(way, path, &c3, true), Err(e) if e.contains("recitit"));
    let old_whole = read_all(path).and_then(|b| decode(&b)).is_some_and(|b| same_bits(&b, &c));
    let no_leftover = size(&format!("{}.nou", path)).is_none();
    (ratio, refused && old_whole && no_leftover)
}

fn main() {
    let mut all = true;
    for (way, name) in [(Way::Azi, "azi (76e92796)"), (Way::Reparat, "reparat (reparatie.diff)")] {
        let (ratio, z41) = run(way);
        let fits = ratio <= 2.1;
        println!("{}: varful heap-ului la scrierea punctului = {:.2} x punctul; la 24 x 768 (2095 MiB): ~{:.0} MiB; Z4-1 (octet stricat refuzat, punctul vechi intreg, fara rest): {}", name, ratio, ratio * 2095.0, if z41 { "DA" } else { "NU" });
        let want_fits = way == Way::Reparat;
        let ok = fits == want_fits && z41;
        println!("  asteptat: {} -> {}", if want_fits { "cel mult 2,1 x" } else { "peste 2,1 x (testul pica pe codul de azi)" }, if ok { "TRECE" } else { "NU TRECE" });
        all &= ok;
    }
    println!("{}", if all { "TOATE TREC" } else { "UNELE NU TREC" });
    std::process::exit(if all { 0 } else { 1 });
}
