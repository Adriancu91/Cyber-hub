// The disk in memory (copied from hub echipa-25/e25-chat-os/proba/disc.rs) + the kernel limit of one write: RO56.
/// The OS calls the functions use, over a disk in memory that can be made to fail.
mod cyber_user {
    use std::cell::RefCell;
    use std::collections::BTreeMap;

    pub const E_NOT_FOUND: i64 = -3;
    pub const E_IO: i64 = -5;
    pub const E_FULL: i64 = -7;

    #[derive(Default)]
    pub struct Disk {
        pub files: BTreeMap<String, Vec<u8>>,
        fds: Vec<Option<(String, usize)>>,
        /// Bytes that can still be written (None = no limit).
        pub space: Option<usize>,
        /// What `stat` answers for a file that is not there (None = E_NOT_FOUND).
        pub stat_error: Option<i64>,
        pub stats: usize,
        pub synced: Vec<String>,
    }

    thread_local!(pub static DISK: RefCell<Disk> = RefCell::new(Disk::default()));

    pub fn error_text(e: i64) -> &'static str {
        match e {
            E_NOT_FOUND => "nu exista",
            E_IO => "eroare de citire",
            E_FULL => "disc plin",
            _ => "eroare",
        }
    }
    pub fn stat(path: &str) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            d.stats += 1;
            match d.files.get(path) {
                Some(f) => f.len() as i64,
                None => d.stat_error.unwrap_or(E_NOT_FOUND),
            }
        })
    }
    pub fn create(path: &str, _dir: bool) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            if d.files.contains_key(path) {
                return -1;
            }
            d.files.insert(path.into(), Vec::new());
            0
        })
    }
    pub fn remove(path: &str) -> i64 {
        DISK.with(|d| if d.borrow_mut().files.remove(path).is_some() { 0 } else { E_NOT_FOUND })
    }
    pub fn open(path: &str) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            if !d.files.contains_key(path) {
                return E_NOT_FOUND;
            }
            d.fds.push(Some((path.into(), 0)));
            d.fds.len() as i64 + 2
        })
    }
    pub fn seek(fd: i64, offset: i64, whence: u64) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            let (name, at) = d.fds[fd as usize - 3].clone().unwrap();
            let len = d.files[&name].len() as i64;
            let to = match whence {
                0 => offset,
                1 => at as i64 + offset,
                _ => len + offset,
            };
            d.fds[fd as usize - 3] = Some((name, to as usize));
            to
        })
    }
    /// The kernel (cyber-universe kernel/src/syscall/mod.rs, write): more than 64 KiB in one call = E_INVALID, nothing written.
    pub const E_INVALID: i64 = -1;
    pub fn write(fd: u64, bytes: &[u8]) -> i64 {
        if bytes.len() > 64 * 1024 {
            return E_INVALID;
        }
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            let (name, at) = d.fds[fd as usize - 3].clone().unwrap();
            let n = bytes.len().min(d.space.unwrap_or(usize::MAX));
            if n == 0 && !bytes.is_empty() {
                return E_FULL;
            }
            if let Some(s) = d.space.as_mut() {
                *s -= n;
            }
            let f = d.files.get_mut(&name).unwrap();
            if f.len() < at + n {
                f.resize(at + n, 0);
            }
            f[at..at + n].copy_from_slice(&bytes[..n]);
            d.fds[fd as usize - 3] = Some((name, at + n));
            n as i64
        })
    }
    pub fn read(fd: i64, buf: &mut [u8]) -> i64 {
        DISK.with(|d| {
            let mut d = d.borrow_mut();
            let (name, at) = d.fds[fd as usize - 3].clone().unwrap();
            let f = &d.files[&name];
            let n = buf.len().min(f.len() - at);
            buf[..n].copy_from_slice(&f[at..at + n]);
            d.fds[fd as usize - 3] = Some((name, at + n));
            n as i64
        })
    }
    pub fn close(fd: i64) -> i64 {
        DISK.with(|d| d.borrow_mut().fds[fd as usize - 3] = None);
        0
    }
    pub fn sync(path: &str) -> i64 {
        DISK.with(|d| d.borrow_mut().synced.push(path.into()));
        0
    }
}
