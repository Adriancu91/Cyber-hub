//! The code on the screen and the keys made from it.

use crate::Hmac;
use alloc::string::String;
use core::fmt;

/// Characters in a code: 12 of 32 = 60 bits.
pub const LEN: usize = 12;
/// Digits and capitals without I, L, O, U, which are taken for one another.
const LETTERS: &[u8; 32] = b"0123456789ABCDEFGHJKMNPQRSTVWXYZ";
/// How much work one guess costs.
pub const PASSES: u32 = 10_000;
const SALT: &[u8] = b"cyber-ecran imperechere 1";

/// What a phone needs to be paired, once.
#[derive(Clone, PartialEq, Eq)]
pub struct Code([u8; LEN]);

impl Code {
    /// From random bytes; 5 bits of each are used, so every code is as likely as any other.
    pub fn new(random: &[u8; LEN]) -> Code {
        Code(random.map(|b| b & 31))
    }

    /// As a person writes it: small letters, spaces and dashes anywhere, O for 0, I and L for 1.
    pub fn parse(text: &str) -> Option<Code> {
        let mut out = [0; LEN];
        let mut n = 0;
        for c in text.chars().filter(|c| !matches!(c, ' ' | '-')) {
            let c = match c.to_ascii_uppercase() {
                'O' => '0',
                'I' | 'L' => '1',
                c => c,
            };
            *out.get_mut(n)? = LETTERS.iter().position(|&l| char::from(l) == c)? as u8;
            n += 1;
        }
        (n == LEN).then_some(Code(out))
    }

    /// The 12 characters without anything between them, as the square carries them.
    pub fn plain(&self) -> String {
        self.0.iter().map(|&v| char::from(LETTERS[usize::from(v & 31)])).collect()
    }

    /// For the screen: `7K3M-Q9TX-2HBW`.
    pub fn text(&self) -> String {
        let mut out = String::new();
        for (i, c) in self.plain().chars().enumerate() {
            if i > 0 && i % 4 == 0 {
                out.push('-');
            }
            out.push(c);
        }
        out
    }

    /// The key of the pairing session: PBKDF2-HMAC-SHA256 (RFC 8018 §5.2) of the 12 characters.
    pub fn key(&self, hmac: Hmac) -> Key {
        let plain = self.plain();
        let mut u = hmac(plain.as_bytes(), &[SALT, &1u32.to_be_bytes()]);
        let mut out = u;
        for _ in 1..PASSES {
            u = hmac(plain.as_bytes(), &[&u]);
            out.iter_mut().zip(u).for_each(|(o, x)| *o ^= x);
        }
        Key(out)
    }
}

impl fmt::Debug for Code {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        f.write_str("Code(..)")
    }
}

/// A key of 256 bits. In the greeting of today it is used as its 64 hex digits, where the key from the file is used.
#[derive(Clone, PartialEq, Eq)]
pub struct Key(pub(crate) [u8; 32]);

impl Key {
    /// 64 small hex digits.
    pub fn hex(&self) -> String {
        self.0.iter().flat_map(|b| [b >> 4, b & 15]).map(|d| char::from(b"0123456789abcdef"[usize::from(d)])).collect()
    }

    /// Exactly 64 small hex digits, nothing else.
    pub fn from_hex(text: &str) -> Option<Key> {
        let t = text.as_bytes();
        if t.len() != 64 || !t.iter().all(|b| matches!(b, b'0'..=b'9' | b'a'..=b'f')) {
            return None;
        }
        let digit = |b: u8| if b < b'a' { b - b'0' } else { b - b'a' + 10 };
        Some(Key(core::array::from_fn(|i| digit(t[2 * i]) << 4 | digit(t[2 * i + 1]))))
    }

    /// The key that a device keeps, and the 4 digits that both screens show, from the two keys of the pairing session:
    /// HKDF (RFC 5869) with one block for each. Both sides work it out; it is never sent.
    pub fn of_device(hmac: Hmac, page_to_os: &[u8; 32], os_to_page: &[u8; 32]) -> (Key, String) {
        let prk = hmac(b"cyber-ecran aparat", &[page_to_os, os_to_page]);
        let four = hmac(&prk, &[b"cele patru cifre", &[1]]);
        let n = u32::from_be_bytes([four[0], four[1], four[2], four[3]]) % 10_000;
        (Key(hmac(&prk, &[b"cheia aparatului", &[1]])), alloc::format!("{n:04}"))
    }
}

impl fmt::Debug for Key {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        f.write_str("Key(..)")
    }
}

impl Drop for Key {
    fn drop(&mut self) {
        self.0 = [0; 32];
        core::hint::black_box(&self.0);
    }
}
