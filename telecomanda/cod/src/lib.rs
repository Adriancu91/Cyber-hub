//! PARKED (the user's decision, 25 Dec 2026): not in the protocol, not in the page, not for the OS. See `README.md`.
//!
//! The control code: a code of the user's own that control from afar asks for, besides everything it asks
//! for today. **Off:** without a [`Lock`] nothing changes, not a byte.
//!
//! [`Lock`] = what the OS keeps in its file: never the code, only what tells whether a code is the right one, and how many
//! wrong ones came. It is made, opened and taken out only at the computer's own keyboard.
//! [`Door`] = one session: it says when to ask for the code and whether control may begin.
//!
//! What it holds to, whatever the page sends:
//! - each control asks for the code again;
//! - a try is counted in the file before it is looked at; if the file cannot be written, the code is not looked at;
//! - after [`TRIES`] wrong codes in a row control stays closed, over restarts too, until it is opened at the computer;
//! - a damaged file means closed, not "no code".
//!
//! `no_std` + `alloc`, no dependencies, no `unsafe`, no panic on any text. HMAC-SHA256 and the random bytes come from the OS.
//! Times are seconds of the clock that never goes back.

#![no_std]
#![forbid(unsafe_code)]

extern crate alloc;

use alloc::format;
use alloc::string::String;
use core::fmt;

/// HMAC-SHA256 (RFC 2104) of a key and the pieces of a message, one after another.
pub type Hmac = fn(&[u8], &[&[u8]]) -> [u8; 32];

/// Wrong codes in a row until control is closed.
pub const TRIES: u8 = 5;
/// The shortest and the longest code, in characters.
pub const MIN: usize = 6;
pub const MAX: usize = 32;
/// How long the question waits for the code, and then the right code for the password.
pub const WAIT: u64 = 180;
/// How much work one look at a code costs.
pub const PASSES: u32 = 50_000;
/// More than this in a file is a damaged file: it would keep the OS busy for minutes.
const MOST_PASSES: u32 = 1_000_000;
const HEAD: &str = "CYBER-COD 1";

/// Why a code cannot be set; the text is for the terminal.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Bad {
    Letters,
    Length,
    Easy,
}

impl fmt::Display for Bad {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            Bad::Letters => f.write_str("doar litere fara diacritice si cifre"),
            Bad::Length => write!(f, "intre {MIN} si {MAX} semne"),
            Bad::Easy => f.write_str("prea usor: semne la fel sau unul dupa altul"),
        }
    }
}

/// A code as it is compared: a phone writes a capital first and people put spaces, so neither counts.
struct Plain {
    text: [u8; MAX],
    len: usize,
}

impl Plain {
    fn read(text: &str) -> Result<Plain, Bad> {
        let mut out = Plain { text: [0; MAX], len: 0 };
        for c in text.chars().filter(|c| !matches!(c, ' ' | '-')) {
            if !c.is_ascii_alphanumeric() {
                return Err(Bad::Letters);
            }
            *out.text.get_mut(out.len).ok_or(Bad::Length)? = c.to_ascii_lowercase() as u8;
            out.len += 1;
        }
        if out.len < MIN { Err(Bad::Length) } else { Ok(out) }
    }

    fn bytes(&self) -> &[u8] {
        &self.text[..self.len]
    }

    /// Fewer than three different characters, or each one right after (or right before) the last: `111222`, `123456`, `fedcba`.
    fn easy(&self) -> bool {
        let t = self.bytes();
        let different = (0..t.len()).filter(|&i| !t[..i].contains(&t[i])).count();
        let steps = |up: bool| t.windows(2).all(|w| if up { w[0] + 1 == w[1] } else { w[1] + 1 == w[0] });
        different < 3 || steps(true) || steps(false)
    }

    /// PBKDF2-HMAC-SHA256 (RFC 8018 §5.2), one block.
    fn sum(&self, salt: &[u8; 16], passes: u32, hmac: Hmac) -> [u8; 32] {
        let mut u = hmac(self.bytes(), &[salt, &1u32.to_be_bytes()]);
        let mut out = u;
        for _ in 1..passes {
            u = hmac(self.bytes(), &[&u]);
            out.iter_mut().zip(u).for_each(|(o, x)| *o ^= x);
        }
        out
    }
}

impl Drop for Plain {
    fn drop(&mut self) {
        self.text = [0; MAX];
        core::hint::black_box(&self.text);
    }
}

/// What the OS keeps about the code. Kept as well as the key of the remote control is.
#[derive(Clone, PartialEq, Eq)]
pub struct Lock {
    salt: [u8; 16],
    passes: u32,
    sum: [u8; 32],
    missed: u8,
}

impl fmt::Debug for Lock {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "Lock(missed: {})", self.missed)
    }
}

/// The file is there, but it is not one of ours, or not whole.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub struct Damaged;

/// What came of one try.
#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Try {
    Right,
    /// This many are left.
    Wrong(u8),
    /// Not a code at all (too short, other characters): not counted.
    NotACode,
    Closed,
    /// The file could not be written: the code was not looked at.
    NotKept,
}

impl Lock {
    /// A new code, written twice at the computer's keyboard. `salt` = random bytes.
    pub fn new(text: &str, salt: [u8; 16], hmac: Hmac) -> Result<Lock, Bad> {
        Lock::with(text, salt, PASSES, hmac)
    }

    fn with(text: &str, salt: [u8; 16], passes: u32, hmac: Hmac) -> Result<Lock, Bad> {
        let plain = Plain::read(text)?;
        if plain.easy() {
            return Err(Bad::Easy);
        }
        Ok(Lock { salt, passes, sum: plain.sum(&salt, passes, hmac), missed: 0 })
    }

    /// The whole file. A file that is there and cannot be read keeps control closed: see [`Door::ask`].
    pub fn read(file: &str) -> Result<Lock, Damaged> {
        let mut lines = file.lines();
        let (head, line, end) = (lines.next(), lines.next().ok_or(Damaged)?, lines.next());
        let mut f = line.split(' ');
        let mut next = || f.next().ok_or(Damaged);
        let (salt, passes, sum, missed) = (from_hex(next()?)?, number(next()?)?, from_hex(next()?)?, number(next()?)?);
        if head != Some(HEAD) || end.is_some() || f.next().is_some() || !file.ends_with('\n') || !(1..=MOST_PASSES).contains(&passes) || missed > u32::from(TRIES) {
            return Err(Damaged);
        }
        Ok(Lock { salt, passes, sum, missed: missed as u8 })
    }

    /// To be written whole in a new file, then put in the place of the old one.
    pub fn file(&self) -> String {
        format!("{HEAD}\n{} {} {} {}\n", hex(&self.salt), self.passes, hex(&self.sum), self.missed)
    }

    pub fn left(&self) -> u8 {
        TRIES.saturating_sub(self.missed)
    }

    /// At the computer's keyboard: the tries are whole again.
    pub fn open(&mut self) {
        self.missed = 0;
    }

    /// One try. `keep` writes [`Lock::file`] and says whether it was written; it is called before the code is looked at.
    pub fn attempt(&mut self, text: &str, hmac: Hmac, mut keep: impl FnMut(&str) -> bool) -> Try {
        if self.left() == 0 {
            return Try::Closed;
        }
        let Ok(plain) = Plain::read(text) else { return Try::NotACode };
        self.missed += 1;
        if !keep(&self.file()) {
            return Try::NotKept;
        }
        let sum = plain.sum(&self.salt, self.passes, hmac);
        // Every byte is looked at, wherever the first difference is.
        let differ = core::hint::black_box(sum.iter().zip(&self.sum).fold(0, |d, (a, b)| d | (a ^ b)));
        if differ != 0 {
            return Try::Wrong(self.left());
        }
        self.missed = 0;
        // If this is not written, the count only stays one too high.
        keep(&self.file());
        Try::Right
    }
}

/// What the OS has: no code, a code, or a file it cannot read.
pub type Kept = Option<Result<Lock, Damaged>>;

/// For the terminal: `telecomanda cod`.
pub fn state(kept: &Kept) -> String {
    match kept {
        None => "Codul de control nu e pus: controlul se cere ca pana acum.".into(),
        Some(Err(Damaged)) => "Fisierul codului e stricat: controlul de departe e inchis pana pui alt cod.".into(),
        Some(Ok(l)) if l.left() == 0 => format!("Codul de control e inchis dupa {TRIES} greseli. Se deschide de aici."),
        Some(Ok(l)) => format!("Codul de control e pus; {} din {TRIES} incercari.", l.left()),
    }
}

/// The answer to `control` and to `cod <text>`.
#[derive(Clone, Debug, PartialEq, Eq)]
pub enum Say {
    /// Go on as today (the password).
    Go,
    /// Send this message, `COD `, and wait for `cod <text>`.
    Ask(String),
    /// The text goes after `TXT CONTROL REFUZAT: `.
    Refuse(String),
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum At {
    Shut,
    Asked { until: u64 },
    /// The right code, for the lock with this salt.
    Known { until: u64, salt: [u8; 16] },
}

/// One session.
#[derive(Debug)]
pub struct Door(At);

const CLOSED: &str = "codul de control e inchis; se deschide de la tastatura calculatorului";
const AGAIN: &str = "cere din nou controlul";

impl Default for Door {
    fn default() -> Door {
        Door(At::Shut)
    }
}

impl Door {
    /// Control was asked for and nothing else stands against it. `knows` = the page can ask for the code (`control … cod`).
    pub fn ask(&mut self, now: u64, kept: &Kept, knows: bool) -> Say {
        self.0 = At::Shut;
        match kept {
            None => Say::Go,
            Some(Ok(l)) if l.left() > 0 => {
                if !knows {
                    return Say::Refuse("pagina aceasta nu stie sa ceara codul de control".into());
                }
                self.0 = At::Asked { until: now + WAIT };
                Say::Ask(format!("COD {}", l.left()))
            }
            _ => Say::Refuse(CLOSED.into()),
        }
    }

    /// The row `cod <text>`; `text` = all that is after the first space.
    pub fn code(&mut self, now: u64, text: &str, kept: &mut Kept, hmac: Hmac, keep: impl FnMut(&str) -> bool) -> Say {
        let asked = matches!(self.0, At::Asked { until } if now < until);
        self.0 = At::Shut;
        let Some(Ok(lock)) = kept else { return Say::Refuse(if kept.is_none() { AGAIN } else { CLOSED }.into()) };
        if !asked {
            return Say::Refuse(AGAIN.into());
        }
        match lock.attempt(text, hmac, keep) {
            Try::Right => {
                self.0 = At::Known { until: now + WAIT, salt: lock.salt };
                Say::Go
            }
            Try::Wrong(0) | Try::Closed => Say::Refuse(CLOSED.into()),
            Try::Wrong(left) => {
                self.0 = At::Asked { until: now + WAIT };
                Say::Ask(format!("COD {left}"))
            }
            Try::NotACode => {
                self.0 = At::Asked { until: now + WAIT };
                Say::Ask(format!("COD {}", lock.left()))
            }
            Try::NotKept => Say::Refuse("codul nu se poate verifica acum: nu pot scrie pe disc".into()),
        }
    }

    /// The password was right: may control begin? Good for one control. `Err` = the text after `TXT CONTROL REFUZAT: `.
    pub fn begin(&mut self, now: u64, kept: &Kept) -> Result<(), &'static str> {
        let at = core::mem::replace(&mut self.0, At::Shut);
        match (kept, at) {
            (None, _) => Ok(()),
            (Some(Ok(l)), At::Known { until, salt }) if now < until && salt == l.salt => Ok(()),
            (Some(Err(Damaged)), _) => Err(CLOSED),
            _ => Err(AGAIN),
        }
    }
}

fn hex(bytes: &[u8]) -> String {
    bytes.iter().flat_map(|b| [b >> 4, b & 15]).map(|d| char::from(b"0123456789abcdef"[usize::from(d)])).collect()
}

fn from_hex<const N: usize>(text: &str) -> Result<[u8; N], Damaged> {
    let t = text.as_bytes();
    if t.len() != 2 * N || !t.iter().all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f')) {
        return Err(Damaged);
    }
    let digit = |b: u8| if b < b'a' { b - b'0' } else { b - b'a' + 10 };
    Ok(core::array::from_fn(|i| digit(t[2 * i]) << 4 | digit(t[2 * i + 1])))
}

/// Digits only, no sign, no zero in front.
fn number(text: &str) -> Result<u32, Damaged> {
    let good = !text.is_empty() && text.bytes().all(|b| b.is_ascii_digit()) && (text == "0" || !text.starts_with('0'));
    text.parse().ok().filter(|_| good).ok_or(Damaged)
}
