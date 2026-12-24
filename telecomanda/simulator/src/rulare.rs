//! What the stand-in OS "works" at, for `../../avertizare`: a file that the test may change at any time.
//!
//! `--rulare FILE`, one line: `liber`, `pauza <rows left>`, or
//! `<antrenare|masuratoare|altceva> <n>/<of> <seconds since it began> <seconds since its last checkpoint, or -> <reia: 0|1> <seconds left on the
//! list's clock, or -> <name>`. A changed line is a new row. Without the file nothing runs.

use cyber_telecomanda_avertizare::{Kind, Row, Work};

/// So that a row may have begun before this program did.
pub const EARLIER: u64 = 1_000_000;

pub struct Running {
    file: Option<String>,
    line: String,
    pub work: Work,
}

impl Running {
    pub fn new(file: Option<String>) -> Running {
        Running { file, line: String::new(), work: Work::Free }
    }

    /// Looks at the file again; `now` = seconds.
    pub fn look(&mut self, now: u64) {
        let Some(line) = self.file.as_ref().and_then(|f| std::fs::read_to_string(f).ok()) else { return };
        if line != self.line {
            self.work = read(line.trim(), now).unwrap_or(Work::Free);
            self.line = line;
        }
    }
}

fn read(line: &str, now: u64) -> Option<Work> {
    let f: Vec<&str> = line.splitn(7, ' ').collect();
    if let ["pauza", left] = f[..] {
        return Some(Work::Pause { left: left.parse().ok()? });
    }
    let [kind, row, lasts, point, again, clock, name] = f[..] else { return None };
    let (n, of) = row.split_once('/')?;
    let kind = match kind {
        "antrenare" => Kind::Training,
        "masuratoare" => Kind::Measure,
        _ => Kind::Other,
    };
    let ago = |v: &str| Some(now - v.parse::<u64>().ok()?);
    Some(Work::Row(Row {
        n: n.parse().ok()?,
        of: of.parse().ok()?,
        kind,
        name: name.into(),
        began: ago(lasts)?,
        point: ago(point),
        again: again == "1",
        clock: clock.parse::<u64>().ok().map(|c| now + c),
    }))
}

/// The commands of the stand-in terminal that stop something. Which they are in the OS, the OS knows.
pub fn stops(line: &str) -> bool {
    matches!(line.split_whitespace().next(), Some("reporneste" | "reboot" | "opreste-antrenarea" | "opreste"))
}
