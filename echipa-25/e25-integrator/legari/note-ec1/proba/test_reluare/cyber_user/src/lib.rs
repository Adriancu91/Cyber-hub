//! Stand-in for the OS's program library: only the calls `ec1.rs` and `ec1_reluare.rs` make, over a disk in memory that can
//! be cut at any change (create, write, rename, remove, sync). After a cut, what a file got since its last `sync` is there only in part.
use std::collections::BTreeMap;
use std::sync::Mutex;

#[derive(Clone, Default)]
pub struct Disk {
    /// name -> (bytes, how many of them were synced)
    pub files: BTreeMap<String, (Vec<u8>, usize)>,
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
        let names: Vec<String> = self.files.keys().cloned().collect();
        for n in names {
            let (len, synced) = { let f = &self.files[&n]; (f.0.len(), f.1) };
            if synced < len {
                let keep = synced + self.random(len - synced + 1);
                let f = self.files.get_mut(&n).unwrap();
                f.0.truncate(keep);
                f.1 = keep;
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
    with(|d| d.files.get(p).map_or(-2, |f| f.0.len() as i64))
}
pub fn create(p: &str, _dir: bool) -> i64 {
    change(|d| if d.files.contains_key(p) { -17 } else { d.files.insert(p.into(), (Vec::new(), 0)); 0 })
}
pub fn open(p: &str) -> i64 {
    with(|d| {
        if !d.files.contains_key(p) { return -2; }
        d.next_fd += 1;
        d.fds.insert(d.next_fd, p.into());
        d.next_fd
    })
}
pub fn write(fd: u64, b: &[u8]) -> i64 {
    change(|d| {
        let Some(p) = d.fds.get(&(fd as i64)).cloned() else { return -9 };
        let Some(f) = d.files.get_mut(&p) else { return -2 };
        f.0.extend_from_slice(b);
        b.len() as i64
    })
}
pub fn close(fd: i64) -> i64 {
    with(|d| d.fds.remove(&fd).map_or(-9, |_| 0))
}
pub fn sync(p: &str) -> i64 {
    change(|d| match d.files.get_mut(p) { Some(f) => { f.1 = f.0.len(); 0 } None => -2 })
}
pub fn rename(a: &str, b: &str) -> i64 {
    change(|d| {
        if d.files.contains_key(b) { return -17; }
        match d.files.remove(a) { Some(f) => { d.files.insert(b.into(), f); 0 } None => -2 }
    })
}
pub fn remove(p: &str) -> i64 {
    change(|d| d.files.remove(p).map_or(-2, |_| 0))
}
pub fn error_text(e: i64) -> String {
    format!("eroarea {e}")
}
pub fn log(s: String) {
    with(|d| d.log.push(s));
}

#[macro_export]
macro_rules! println { ($($a:tt)*) => { $crate::log(::std::format!($($a)*)) } }
