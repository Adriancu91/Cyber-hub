//! Stand-in for the OS's program library: only the calls `ec1.rs` and `ec1_reluare.rs` make, over a disk in memory that can
//! be cut at any change (create, write, rename, remove, sync). After a cut, what a file got since its last `sync` is there only in part.
//!
//! Like a FAT, a name points at a chain of data and has its own size; a freed chain is the first one the next file takes (one
//! chain is one whole file here, a real FAT hands out single clusters). With `steps`, a cut rename can also stop as the OS's does
//! (R21-1): the new name there with size 0, or both names whole, on the SAME chain. `r16_1`: `remove` leaves a chain another
//! name still points at (reparatii-5/R16-1); without it the chain is freed, as in the OS today.
use std::collections::{BTreeMap, BTreeSet};
use std::sync::Mutex;

#[derive(Clone, Default)]
pub struct Disk {
    /// name -> (its chain; None = no data yet, its size)
    pub names: BTreeMap<String, (Option<usize>, usize)>,
    /// (bytes, how many of them were synced)
    pub chains: Vec<(Vec<u8>, usize)>,
    pub free: BTreeSet<usize>,
    pub steps: bool,
    pub r16_1: bool,
    /// Which of its states a cut rename left, counted: not begun, done, size 0, two names.
    pub renames: [u32; 4],
    /// The state the cut rename must leave (else one at random), and which changes of this run were renames.
    pub force: Option<usize>,
    pub rename_ops: Vec<u64>,
    pub fds: BTreeMap<i64, String>,
    pub next_fd: i64,
    /// Changes made so far; the one with the number `cut` does not finish.
    pub ops: u64,
    pub cut: Option<u64>,
    pub rng: u64,
    pub log: Vec<String>,
}

/// The payload of the panic that stands for a power cut.
pub struct Cut;

pub static DISK: Mutex<Option<Disk>> = Mutex::new(None);

pub fn with<T>(f: impl FnOnce(&mut Disk) -> T) -> T {
    let mut d = DISK.lock().unwrap_or_else(|e| e.into_inner());
    f(d.get_or_insert_with(Disk::default))
}

impl Disk {
    pub fn get(&self, p: &str) -> Option<Vec<u8>> {
        let &(c, size) = self.names.get(p)?;
        Some(c.map_or(Vec::new(), |c| { let b = &self.chains[c].0; b[..size.min(b.len())].to_vec() }))
    }
    pub fn has(&self, p: &str) -> bool { self.names.contains_key(p) }
    pub fn list(&self) -> Vec<String> { self.names.keys().cloned().collect() }
    fn append(&mut self, p: &str, b: &[u8]) {
        let (c, _) = self.names[p];
        let c = c.unwrap_or_else(|| match self.free.pop_first() {
            Some(c) => { self.chains[c] = (Vec::new(), 0); c }
            None => { self.chains.push((Vec::new(), 0)); self.chains.len() - 1 }
        });
        self.chains[c].0.extend_from_slice(b);
        self.names.insert(p.into(), (Some(c), self.chains[c].0.len()));
    }
    /// A file put there whole, down to the disk.
    pub fn put(&mut self, p: &str, b: &[u8]) {
        self.drop_name(p);
        self.names.insert(p.into(), (None, 0));
        if !b.is_empty() { self.append(p, b) }
        if let (Some(c), n) = self.names[p] { self.chains[c].1 = n }
    }
    fn drop_name(&mut self, p: &str) -> bool {
        let Some((c, _)) = self.names.remove(p) else { return false };
        if let Some(c) = c {
            if !(self.r16_1 && self.names.values().any(|x| x.0 == Some(c))) { self.free.insert(c); }
        }
        true
    }
    pub fn flip(&mut self, p: &str, at: usize, bit: usize) {
        if let (Some(c), _) = self.names[p] { self.chains[c].0[at] ^= 1 << bit }
    }
    /// A name on a free chain: the next file takes its data.
    pub fn on_free(&self) -> bool { self.names.values().any(|x| x.0.is_some_and(|c| self.free.contains(&c))) }
    /// Two names on one chain.
    pub fn shared(&self) -> bool {
        let mut seen = BTreeSet::new();
        self.names.values().filter_map(|x| x.0).any(|c| !seen.insert(c))
    }
    pub fn random(&mut self, below: usize) -> usize {
        self.rng = self.rng.wrapping_mul(6364136223846793005).wrapping_add(1442695040888963407);
        ((self.rng >> 33) as usize) % below.max(1)
    }

    /// Counts a change; true = the power goes in the middle of it.
    fn tick(&mut self) -> bool {
        self.ops += 1;
        self.cut == Some(self.ops)
    }

    /// What is left after the power went.
    pub fn after_cut(&mut self) {
        for c in 0..self.chains.len() {
            let (len, synced) = (self.chains[c].0.len(), self.chains[c].1);
            if synced < len {
                let keep = synced + self.random(len - synced + 1);
                self.chains[c].0.truncate(keep);
                self.chains[c].1 = keep;
                for n in self.names.values_mut() { if n.0 == Some(c) { n.1 = n.1.min(keep) } }
            }
        }
        self.fds.clear();
        self.cut = None;
    }
}

/// Runs `f` on the disk; if the change is the one that is cut, half of the time it happened and half not.
fn change(f: impl FnOnce(&mut Disk) -> i64) -> i64 {
    let r = with(|d| {
        if d.tick() {
            if d.random(2) == 1 {
                f(d);
            }
            None
        } else {
            Some(f(d))
        }
    });
    r.unwrap_or_else(|| std::panic::panic_any(Cut))
}

pub fn stat(p: &str) -> i64 {
    with(|d| d.names.get(p).map_or(-2, |f| f.1 as i64))
}
pub fn create(p: &str, _dir: bool) -> i64 {
    change(|d| if d.has(p) { -17 } else { d.names.insert(p.into(), (None, 0)); 0 })
}
pub fn open(p: &str) -> i64 {
    with(|d| {
        if !d.has(p) { return -2; }
        d.next_fd += 1;
        d.fds.insert(d.next_fd, p.into());
        d.next_fd
    })
}
pub fn write(fd: u64, b: &[u8]) -> i64 {
    change(|d| {
        let Some(p) = d.fds.get(&(fd as i64)).cloned() else { return -9 };
        if !d.has(&p) { return -2 }
        d.append(&p, b);
        b.len() as i64
    })
}
pub fn close(fd: i64) -> i64 {
    with(|d| d.fds.remove(&fd).map_or(-9, |_| 0))
}
pub fn sync(p: &str) -> i64 {
    change(|d| match d.names.get(p) { Some(&(c, _)) => { if let Some(c) = c { d.chains[c].1 = d.chains[c].0.len() } 0 } None => -2 })
}
pub fn rename(a: &str, b: &str) -> i64 {
    let r = with(|d| {
        let cut = d.tick();
        d.rename_ops.push(d.ops);
        let (from, to) = (d.names.get(a).copied(), d.has(b));
        let Some(f) = from.filter(|_| !to) else { return (!cut).then_some(if to { -17 } else { -2 }) };
        let state = if !cut { 1 } else if let Some(s) = d.force { s } else if d.steps { d.random(4) } else { d.random(2) };
        match state {
            0 => {}
            1 => { d.names.remove(a); d.names.insert(b.into(), f); }
            2 => { d.names.insert(b.into(), (f.0, 0)); }
            _ => { d.names.insert(b.into(), f); }
        }
        if cut { d.renames[state] += 1; None } else { Some(0) }
    });
    r.unwrap_or_else(|| std::panic::panic_any(Cut))
}
pub fn remove(p: &str) -> i64 {
    change(|d| if d.drop_name(p) { 0 } else { -2 })
}
pub fn error_text(e: i64) -> String {
    format!("eroarea {e}")
}
pub fn log(s: String) {
    with(|d| d.log.push(s));
}

#[macro_export]
macro_rules! println { ($($a:tt)*) => { $crate::log(::std::format!($($a)*)) } }
