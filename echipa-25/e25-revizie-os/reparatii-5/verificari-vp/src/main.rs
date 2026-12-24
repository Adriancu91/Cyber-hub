//! Trecerea 7 (e25-revizie-os): the block-wise reading of `antrenare verifica-pachet` (legare `verifica-pachet`,
//! `kernel/src/shell/antrenare_verifica_pachet.rs`, functions `sum` and `start_head`), isolated on the processor.
//! The two functions below are that file's, with `fs::read` replaced by a fake disk that gives back fewer bytes than
//! asked (random counts, also not multiples of 4) and the SHA-256 replaced by collecting the bytes it is fed
//! (equal bytes fed in the same order = equal sum). The reference is the whole file at once, as `verifica_noapte` on Linux.
//! Point 4: a model of `note-r4`'s `write_out` cut at every step.

const BLOCK: usize = 1 << 20;
const HEAD_MAX: u64 = 64 << 20;

/// A tiny xorshift, so the run is the same every time.
struct Rng(u64);
impl Rng {
    fn next(&mut self) -> u64 {
        self.0 ^= self.0 << 13;
        self.0 ^= self.0 >> 7;
        self.0 ^= self.0 << 17;
        self.0
    }
    fn below(&mut self, n: u64) -> u64 {
        if n == 0 { 0 } else { self.next() % n }
    }
}

/// A file on the fake disk: `data` is what is really there (may be shorter than the size the folder listing says).
struct Disk<'a> {
    data: &'a [u8],
    rng: Rng,
    reads: u64,
    max_asked: usize,
}
impl Disk<'_> {
    fn read(&mut self, at: u64, buf: &mut [u8]) -> Result<usize, ()> {
        self.reads += 1;
        self.max_asked = self.max_asked.max(buf.len());
        if at as usize >= self.data.len() {
            return Ok(0);
        }
        let left = self.data.len() - at as usize;
        let mut n = buf.len().min(left);
        if n > 1 && self.rng.below(3) == 0 {
            n = 1 + self.rng.below(n as u64 - 1) as usize; // a short read
        }
        buf[..n].copy_from_slice(&self.data[at as usize..at as usize + n]);
        Ok(n)
    }
}

/// = `sum` of the binding, the hasher replaced by `fed`.
fn sum(disk: &mut Disk, len: u64, data_from: Option<u64>, fed: &mut Vec<u8>) -> Result<u64, String> {
    let mut buf = vec![0u8; BLOCK];
    let (mut at, mut bad, mut rest) = (0u64, 0u64, Vec::<u8>::new());
    while at < len {
        let want = (len - at).min(BLOCK as u64) as usize;
        let n = disk.read(at, &mut buf[..want]).map_err(|_| String::from("nu pot citi"))?;
        if n == 0 {
            return Err(format!("s-a terminat la {} din {} octeti", at, len));
        }
        fed.extend_from_slice(&buf[..n]);
        if let Some(d) = data_from {
            let a = if at + n as u64 <= d { n } else if at >= d { 0 } else { (d - at) as usize };
            if a < n {
                rest.extend_from_slice(&buf[a..n]);
                let m = rest.len() / 4 * 4;
                bad += rest[..m].chunks_exact(4).filter(|x| !f32::from_le_bytes([x[0], x[1], x[2], x[3]]).is_finite()).count() as u64;
                rest.drain(..m);
            }
        }
        at += n as u64;
    }
    Ok(bad)
}

/// = `start_head` of the binding; `parses(b)` stands for `Kgr::citeste_antet(&b, len).is_ok()` (the head fits in `b`).
fn start_head(disk: &mut Disk, len: u64, parses: &dyn Fn(&[u8]) -> bool) -> Option<(Vec<u8>, u64)> {
    let mut take = (1u64 << 20).min(len);
    loop {
        let mut b = vec![0u8; take as usize];
        let mut got = 0usize;
        while got < b.len() {
            match disk.read(got as u64, &mut b[got..]) {
                Ok(0) | Err(_) => return None,
                Ok(n) => got += n,
            }
        }
        if parses(&b) || take >= len.min(HEAD_MAX) {
            return Some((b, len));
        }
        take = (take * 4).min(len.min(HEAD_MAX));
    }
}

/// Linux: the non-finite F32 numbers of the whole file from `d` on.
fn reference_bad(data: &[u8], d: usize) -> u64 {
    if d >= data.len() { return 0; }
    data[d..].chunks_exact(4).filter(|x| !f32::from_le_bytes([x[0], x[1], x[2], x[3]]).is_finite()).count() as u64
}

fn point2() -> (u32, u32, u32) {
    let mut rng = Rng(0x9e3779b97f4a7c15);
    let (mut ok, mut bad_cases, mut short_ok) = (0u32, 0u32, 0u32);
    for case in 0..2000u32 {
        // sizes from 0 to ~3.5 MiB, so a file spans several blocks of 1 MiB
        let len = if case % 10 == 0 { rng.below(64) } else { rng.below(3 * BLOCK as u64 + BLOCK as u64 / 2) } as usize;
        let mut data = vec![0u8; len];
        for x in data.iter_mut() { *x = rng.next() as u8; }
        // put some NaN / inf in, at random places (aligned or not to the data's start)
        for _ in 0..rng.below(20) {
            if len >= 4 {
                let p = rng.below(len as u64 - 3) as usize;
                let v = if rng.below(2) == 0 { f32::NAN } else { f32::INFINITY };
                data[p..p + 4].copy_from_slice(&v.to_le_bytes());
            }
        }
        let d = match rng.below(4) { 0 => None, 1 => Some(0u64), 2 => Some(rng.below(len as u64 + 1)), _ => Some(rng.below(64) * 16) };
        let mut disk = Disk { data: &data, rng: Rng(rng.next() | 1), reads: 0, max_asked: 0 };
        let mut fed = Vec::new();
        match sum(&mut disk, len as u64, d, &mut fed) {
            Ok(bad) => {
                let want = d.map_or(0, |d| reference_bad(&data, d as usize));
                if fed == data && bad == want && disk.max_asked <= BLOCK { ok += 1 } else { bad_cases += 1; eprintln!("caz {}: len {} d {:?}: {} / {} nefinite, sumele {}", case, len, d, bad, want, fed == data) }
            }
            Err(e) => { bad_cases += 1; eprintln!("caz {}: eroare {}", case, e) }
        }
        // the same file, but the listing says it is longer than what is really there
        if len > 0 {
            let cut = rng.below(len as u64) as usize;
            let mut disk = Disk { data: &data[..cut], rng: Rng(rng.next() | 1), reads: 0, max_asked: 0 };
            let mut fed = Vec::new();
            match sum(&mut disk, len as u64, d, &mut fed) { Err(_) => short_ok += 1, Ok(_) => eprintln!("caz {}: fisier scurt dat drept bun", case) }
        } else { short_ok += 1 }
    }
    (ok, bad_cases, short_ok)
}

fn point3() -> (u32, u32) {
    let mut rng = Rng(0x1234567);
    let (mut ok, mut bad) = (0u32, 0u32);
    let sizes: Vec<u64> = vec![0, 1, 100, 1 << 20, (1 << 20) + 1, 5 << 20, 64 << 20, (64 << 20) + 7, 390_614_016];
    for (i, &len) in sizes.iter().enumerate() {
        for &h in &[0u64, 10, 1 << 20, (1 << 20) + 1, 3 << 20, 63 << 20, 64 << 20, 70 << 20, u64::MAX] {
            // a virtual file: only the head's length matters, so the data is not kept (sparse fake)
            let real = len.min((70 << 20) + 1) as usize;
            let data = vec![7u8; real];
            let mut disk = Disk { data: &data, rng: Rng(rng.next() | 1), reads: 0, max_asked: 0 };
            let parses = |b: &[u8]| (b.len() as u64) >= h && h <= len;
            if len > real as u64 { continue; }
            let r = start_head(&mut disk, len, &parses);
            let good = match &r {
                None => false,
                Some((b, _)) => {
                    let n = b.len() as u64;
                    let within = n <= len.min(HEAD_MAX);
                    let covers = if h <= len.min(HEAD_MAX) { n >= h } else { n == len.min(HEAD_MAX) };
                    within && covers
                }
            };
            if good { ok += 1 } else { bad += 1; eprintln!("start {} (marime {}, antet {}): {:?}", i, len, h, r.map(|x| x.0.len())) }
        }
    }
    // a short read: the listing says 5 MiB, there are 3 MiB -> nothing, as read_exact on Linux
    let data = vec![1u8; 3 << 20];
    let mut disk = Disk { data: &data, rng: Rng(5), reads: 0, max_asked: 0 };
    if start_head(&mut disk, 5 << 20, &|_b: &[u8]| false).is_none() { ok += 1 } else { bad += 1; eprintln!("citire scurta data drept antet") }
    (ok, bad)
}

/// `write_out` of note-r4 as steps on a model disk; the run is cut after step `k` (0 = before anything), then the next
/// run's first step (`remove(.part)`) happens. Counts the cuts after which no complete result is under the name.
fn point4() -> (u32, u32) {
    #[derive(Clone)]
    struct D { name: Option<&'static str>, part: Option<&'static str> }
    let steps: [fn(&mut D); 8] = [
        |d| d.part = None,                // remove(part)
        |d| d.part = Some(""),            // create(part)
        |d| d.part = Some("NOU-jumatate"), // write (in the middle)
        |d| d.part = Some("NOU"),         // write done
        |_d| {},                          // sync(part)
        |_d| {},                          // read back
        |d| d.name = None,                // remove(path)
        |d| { d.name = d.part.take(); },  // rename(part, path)
    ];
    let (mut cuts, mut empty) = (0u32, 0u32);
    for k in 0..=steps.len() {
        let mut d = D { name: Some("VECHI"), part: None };
        for s in &steps[..k] { s(&mut d) }
        // cut here; the next run starts with remove(part)
        let after_cut = d.clone();
        d.part = None;
        cuts += 1;
        let ok = matches!(d.name, Some("VECHI") | Some("NOU"));
        if !ok { empty += 1; println!("  taiere dupa pasul {}: sub nume {:?}, .part {:?}; rularea urmatoare sterge .part -> sub nume {:?}", k, after_cut.name, after_cut.part, d.name) }
    }
    (cuts, empty)
}

fn main() {
    let (ok, bad, short_ok) = point2();
    println!("2. sum pe bucati, citiri scurte la intamplare: {} / 2000 la fel ca pe tot fisierul, {} diferite; fisier mai scurt decat marimea: {} / 2000 eroare", ok, bad, short_ok);
    let (ok3, bad3) = point3();
    println!("3. start_head: {} bune, {} gresite (se opreste, <= 64 MiB, <= marimea, cuprinde antetul; citirea scurta = nimic)", ok3, bad3);
    println!("4. note-r4 write_out, taiat dupa fiecare pas:");
    let (c, e) = point4();
    println!("4. {} locuri de taiere, {} lasa dosarul fara rezultat sub nume", c, e);
    let all = bad == 0 && short_ok == 2000 && bad3 == 0;
    println!("{}", if all { "VERIFICARI 2-3: DA" } else { "VERIFICARI 2-3: NU" });
}
