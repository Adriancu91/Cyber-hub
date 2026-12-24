//! The control code of the stand-in OS, with `../../cod`.
//!
//! `--cod FILE`: where it is kept; the page hears `cod` in the greeting. Lines of `--tastatura FILE`, "at the computer":
//! `cod pune <text>`, `cod deschide`, `cod scoate`, `cod` (says how it stands).

use crate::{cripto, random};
use cyber_telecomanda_cod::{Kept, Lock, Say, state};

pub struct Code {
    file: Option<String>,
    pub kept: Kept,
}

/// The new file whole, then in the place of the old one.
fn write(file: &Option<String>, text: &str) -> bool {
    file.as_ref().is_some_and(|f| {
        let new = format!("{f}.nou");
        std::fs::write(&new, text).and_then(|()| std::fs::rename(&new, f)).is_ok()
    })
}

impl Code {
    pub fn open(file: Option<String>) -> Code {
        // A file that is there but cannot be read as text is a damaged one, not a missing one.
        let kept = file.as_ref().filter(|f| std::path::Path::new(f).exists()).map(|f| Lock::read(&std::fs::read_to_string(f).unwrap_or_default()));
        Code { file, kept }
    }

    pub fn pressed(&mut self, line: &str) {
        match line.split_once(' ').unwrap_or((line, "")) {
            ("pune", text) => match Lock::new(text, random().unwrap(), cripto::hmac) {
                Ok(l) if write(&self.file, &l.file()) => self.kept = Some(Ok(l)),
                Ok(_) => println!("os-de-proba: monitor: nu pot scrie codul"),
                Err(why) => println!("os-de-proba: monitor: codul nu e bun: {why}"),
            },
            ("deschide", _) => {
                if let Some(Ok(l)) = &mut self.kept {
                    l.open();
                    write(&self.file, &l.file());
                }
            }
            ("scoate", _) => {
                if self.file.as_ref().is_some_and(|f| std::fs::remove_file(f).is_ok()) {
                    self.kept = None;
                }
            }
            _ => {}
        }
        println!("os-de-proba: monitor: {}", state(&self.kept));
    }

    pub fn look(&mut self, door: &mut cyber_telecomanda_cod::Door, now: u64, text: &str) -> Say {
        let t = std::time::Instant::now();
        let file = &self.file;
        let said = door.code(now, text, &mut self.kept, cripto::hmac, |f| write(file, f));
        println!("os-de-proba: cod incercat in {:.0} ms", t.elapsed().as_secs_f64() * 1e3);
        said
    }
}
