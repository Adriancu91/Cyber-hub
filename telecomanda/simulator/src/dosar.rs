//! What `schimb/` asks of the OS, for the stand-in one: a clipboard in memory and one folder on the disk.

use cyber_telecomanda_schimb::Store;
use std::fs::{self, File};
use std::io::{Read, Seek, SeekFrom, Write};
use std::path::PathBuf;

pub struct Folder {
    pub dir: PathBuf,
    pub clip: String,
    pub limit: u32,
    coming: Option<File>,
    going: Option<File>,
}

impl Folder {
    pub fn new(dir: PathBuf, limit: u32) -> Folder {
        Folder { dir, limit, clip: String::new(), coming: None, going: None }
    }
    fn part(&self) -> PathBuf {
        self.dir.join(".parte")
    }
}

impl Store for Folder {
    fn clipboard(&mut self) -> String {
        self.clip.clone()
    }
    fn set_clipboard(&mut self, text: String) {
        self.clip = text;
    }
    fn clipboard_limit(&self) -> u32 {
        self.limit
    }
    fn list(&mut self) -> Vec<(String, u64)> {
        let mut all: Vec<_> = fs::read_dir(&self.dir)
            .into_iter()
            .flatten()
            .filter_map(|e| {
                let (e, m) = (e.as_ref().ok()?, e.as_ref().ok()?.metadata().ok()?);
                m.is_file().then_some((m.modified().ok()?, e.file_name().into_string().ok()?, m.len()))
            })
            .collect();
        all.sort_by(|a, b| b.cmp(a));
        all.into_iter().map(|(_, name, size)| (name, size)).collect()
    }
    fn exists(&mut self, name: &str) -> bool {
        self.dir.join(name).exists()
    }
    fn open(&mut self, name: &str) -> Option<u64> {
        let f = File::open(self.dir.join(name)).ok()?;
        let size = f.metadata().ok().filter(|m| m.is_file())?.len();
        self.going = Some(f);
        Some(size)
    }
    fn read(&mut self, at: u32, buf: &mut [u8]) -> bool {
        self.going.as_mut().is_some_and(|f| f.seek(SeekFrom::Start(at.into())).is_ok() && f.read_exact(buf).is_ok())
    }
    fn close(&mut self) {
        self.going = None;
    }
    fn create(&mut self, _size: u32) -> bool {
        self.coming = File::create(self.part()).ok();
        self.coming.is_some()
    }
    fn write(&mut self, bytes: &[u8]) -> bool {
        self.coming.as_mut().is_some_and(|f| f.write_all(bytes).is_ok())
    }
    fn keep(&mut self, name: &str) -> bool {
        self.coming = None;
        fs::rename(self.part(), self.dir.join(name)).is_ok()
    }
    fn discard(&mut self) {
        self.coming = None;
        let _ = fs::remove_file(self.part());
    }
}
