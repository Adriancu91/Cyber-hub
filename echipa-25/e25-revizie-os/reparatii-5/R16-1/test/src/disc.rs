//! A small model of the FAT32 volume of `kernel/src/fs/fat32.rs` (cyber-universe `main` at 6a08c8b1), written for these
//! tests: clusters, the FAT, one directory with one slot per name. Every change is a list of sector writes in the same
//! order as the kernel's code (data, then FAT, then the entry; rename = new entry, its size, the old entry freed;
//! remove = entry freed, then the chain). A power cut is any prefix of the writes (a disk that writes in order) or, for a
//! disk with a volatile cache, any subset of the writes since the last flush.
//!
//! On top of it, `write_safe` and `recover` of `kernel/src/fs/bucati.rs`, today and with the repairs Z9-1 and Z4-1.
//! Copied for R16-1 (round 5, pass 15, base 49ad1288) with one switch more: `r16_1` = `remove` frees the chain only when no
//! other live name in the folder points at the same first cluster.

pub const CL: usize = 4; // bytes per cluster (small, so that a file has several)
const END: u32 = u32::MAX;

#[derive(Clone, Debug, PartialEq)]
pub struct Entry {
    pub name: String,
    pub first: u32,
    pub size: u32,
    pub live: bool,
}

#[derive(Clone, Debug, Default)]
pub struct Disk {
    pub fat: Vec<u32>,       // 0 = free, END = last cluster, else the next one; clusters 0 and 1 are not used
    pub data: Vec<[u8; CL]>, // per cluster
    pub dir: Vec<Entry>,     // slots
}

#[derive(Clone, Debug)]
pub enum W {
    Fat(usize, u32),
    Data(usize, [u8; CL]),
    Slot(usize, Entry),
    Flush,
}

impl Disk {
    pub fn new(clusters: usize) -> Disk {
        Disk { fat: vec![0; clusters], data: vec![[0; CL]; clusters], dir: Vec::new() }
    }
    pub fn apply(&mut self, w: &W) {
        match w {
            W::Fat(c, v) => self.fat[*c] = *v,
            W::Data(c, d) => self.data[*c] = *d,
            W::Slot(i, e) => {
                while self.dir.len() <= *i {
                    self.dir.push(Entry { name: String::new(), first: 0, size: 0, live: false });
                }
                self.dir[*i] = e.clone();
            }
            W::Flush => {}
        }
    }
    pub fn lookup(&self, name: &str) -> Option<usize> {
        self.dir.iter().position(|e| e.live && e.name == name)
    }
    pub fn chain(&self, first: u32) -> Vec<usize> {
        let mut out = Vec::new();
        let mut c = first;
        while c != 0 && c != END && (c as usize) < self.fat.len() && out.len() < self.fat.len() {
            out.push(c as usize);
            c = self.fat[c as usize];
        }
        out
    }
    /// The content of `name`, or why it is not whole: a name missing, a cluster of its chain free, a cluster used by two
    /// names (the first change of one of them would change the other).
    pub fn read_whole(&self, name: &str) -> Result<Vec<u8>, String> {
        let i = self.lookup(name).ok_or("lipseste")?;
        let e = &self.dir[i];
        let need = (e.size as usize).div_ceil(CL);
        let mut c = e.first;
        let mut out = Vec::new();
        for _ in 0..need {
            if c == 0 || c == END || self.fat[c as usize] == 0 {
                return Err(String::from("arata spre clustere libere"));
            }
            out.extend_from_slice(&self.data[c as usize]);
            c = self.fat[c as usize];
        }
        out.truncate(e.size as usize);
        for (j, o) in self.dir.iter().enumerate() {
            if j != i && o.live && e.first != 0 && self.chain(o.first).iter().any(|c| self.chain(e.first).contains(c)) {
                return Err(format!("impartit cu {}", o.name));
            }
        }
        Ok(out)
    }
}

/// The view the code works on (its own writes, as the cache gives them back) and the log of what it sent to the disk.
pub struct Fs {
    pub view: Disk,
    pub log: Vec<W>,
    /// Z9-2: the flushes inside `rename` and `remove`.
    pub z9_2: bool,
    /// Z4-1 test: the disk changes the first byte of the next data write of this file (a bad copy without an error).
    pub spoil: Option<String>,
    /// R16-1: `remove` leaves the chain when another name shares its first cluster.
    pub r16_1: bool,
}

#[derive(Debug, PartialEq)]
pub enum E {
    NotFound,
    Exists,
    NoSpace,
    Io,
}

impl Fs {
    pub fn new(d: Disk, z9_2: bool) -> Fs {
        Fs { view: d, log: Vec::new(), z9_2, spoil: None, r16_1: false }
    }
    fn put(&mut self, w: W) {
        self.view.apply(&w);
        self.log.push(w);
    }
    pub fn has(&self, n: &str) -> bool {
        self.view.lookup(n).is_some()
    }
    fn free_slot(&self) -> usize {
        self.view.dir.iter().position(|e| !e.live).unwrap_or(self.view.dir.len())
    }
    pub fn create(&mut self, n: &str) -> Result<(), E> {
        if self.has(n) {
            return Err(E::Exists);
        }
        let i = self.free_slot();
        self.put(W::Slot(i, Entry { name: n.into(), first: 0, size: 0, live: true }));
        Ok(())
    }
    /// The whole content of an empty file: data, then FAT, then the entry (fat32.rs `write`).
    pub fn write_new(&mut self, n: &str, data: &[u8]) -> Result<(), E> {
        let i = self.view.lookup(n).ok_or(E::NotFound)?;
        let k = data.len().div_ceil(CL);
        let mut cs = Vec::new();
        for c in 2..self.view.fat.len() {
            if cs.len() == k {
                break;
            }
            if self.view.fat[c] == 0 {
                cs.push(c);
            }
        }
        if cs.len() < k {
            return Err(E::NoSpace);
        }
        for (j, &c) in cs.iter().enumerate() {
            let mut b = [0u8; CL];
            let part = &data[j * CL..((j + 1) * CL).min(data.len())];
            b[..part.len()].copy_from_slice(part);
            if j == 0 && self.spoil.as_deref() == Some(n) {
                b[0] ^= 0xFF;
                self.spoil = None;
            }
            self.put(W::Data(c, b));
        }
        for (j, &c) in cs.iter().enumerate() {
            self.put(W::Fat(c, if j + 1 == cs.len() { END } else { cs[j + 1] as u32 }));
        }
        let mut e = self.view.dir[i].clone();
        e.first = cs.first().map_or(0, |&c| c as u32);
        e.size = data.len() as u32;
        self.put(W::Slot(i, e));
        Ok(())
    }
    pub fn read(&self, n: &str) -> Result<Vec<u8>, E> {
        self.view.read_whole(n).map_err(|_| E::Io)
    }
    pub fn flush(&mut self) {
        self.put(W::Flush);
    }
    /// fat32.rs `remove`: the entry first, then the chain (Z9-2: a flush between them).
    pub fn remove(&mut self, n: &str) -> Result<(), E> {
        let i = self.view.lookup(n).ok_or(E::NotFound)?;
        let mut e = self.view.dir[i].clone();
        let first = e.first;
        let shared = self.r16_1
            && first != 0
            && self.view.dir.iter().enumerate().any(|(j, o)| j != i && o.live && o.first == first);
        e.live = false;
        self.put(W::Slot(i, e));
        if self.z9_2 {
            self.flush();
        }
        if !shared {
            for c in self.view.chain(first) {
                self.put(W::Fat(c, 0));
            }
        }
        Ok(())
    }
    /// fat32.rs `rename`: the new entry (size 0), its size, then the old entry freed (Z9-2: a flush before and after the
    /// old one is freed).
    pub fn rename(&mut self, from: &str, to: &str) -> Result<(), E> {
        let i = self.view.lookup(from).ok_or(E::NotFound)?;
        if self.has(to) {
            return Err(E::Exists);
        }
        let old = self.view.dir[i].clone();
        let j = self.free_slot();
        self.put(W::Slot(j, Entry { name: to.into(), first: old.first, size: 0, live: true }));
        self.put(W::Slot(j, Entry { name: to.into(), first: old.first, size: old.size, live: true }));
        if self.z9_2 {
            self.flush();
        }
        self.put(W::Slot(i, Entry { live: false, ..old }));
        if self.z9_2 {
            self.flush();
        }
        Ok(())
    }
    /// Z9-1: the new FAT32 operation (only the name goes when both names share their first cluster).
    pub fn drop_name_if_shared(&mut self, name: &str, other: &str) -> Result<bool, E> {
        let (a, b) = (self.view.lookup(name).ok_or(E::NotFound)?, self.view.lookup(other).ok_or(E::NotFound)?);
        let (ea, eb) = (self.view.dir[a].clone(), &self.view.dir[b]);
        if ea.first == 0 || ea.first != eb.first || a == b {
            return Ok(false);
        }
        self.put(W::Slot(a, Entry { live: false, ..ea }));
        Ok(true)
    }
}

fn nou(p: &str) -> String {
    format!("{}.nou", p)
}
fn vechi(p: &str) -> String {
    format!("{}.vechi", p)
}

/// bucati.rs `recover`: today (`z9_1` false) or with the repair Z9-1.
pub fn recover(fs: &mut Fs, path: &str, z9_1: bool) -> Result<(), E> {
    let (new, old) = (nou(path), vechi(path));
    let mut did = false;
    if fs.has(&old) {
        if fs.has(path) {
            if !(z9_1 && fs.drop_name_if_shared(&old, path)?) {
                fs.remove(&old)?;
            }
        } else {
            fs.rename(&old, path)?;
        }
        did = true;
    }
    if fs.has(&new) {
        if z9_1 && fs.has(path) && fs.drop_name_if_shared(path, &new)? {
            fs.rename(&new, path)?;
        } else {
            fs.remove(&new)?;
        }
        did = true;
    }
    if did {
        fs.flush();
    }
    Ok(())
}

/// bucati.rs `write_safe_parts` (`check` = None) / Z4-1 `write_safe_checked` (`check` = Some), with `recover` today or Z9-1.
pub fn write_safe(fs: &mut Fs, path: &str, data: &[u8], z9_1: bool, check: Option<&dyn Fn(&Fs, &str) -> bool>) -> Result<(), E> {
    recover(fs, path, z9_1)?;
    let (new, old) = (nou(path), vechi(path));
    if fs.has(&new) {
        fs.remove(&new)?;
    }
    fs.create(&new)?;
    fs.write_new(&new, data)?;
    fs.flush();
    if let Some(check) = check {
        if !check(fs, &new) {
            let _ = fs.remove(&new);
            fs.flush();
            return Err(E::Io);
        }
    }
    let had_old = fs.has(path);
    if had_old {
        fs.rename(path, &old)?;
    }
    fs.rename(&new, path)?;
    fs.flush();
    if had_old {
        fs.remove(&old)?;
        fs.flush();
    }
    Ok(())
}
