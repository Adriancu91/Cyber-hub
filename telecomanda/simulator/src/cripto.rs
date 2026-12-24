//! The OS's side of the CYBER-ECRAN records, only for this stand-in (the real one is in the OS and stays as it is).
//! Written from the standards: SHA-256 FIPS 180-4, HMAC RFC 2104, HKDF RFC 5869, X25519 RFC 7748, ChaCha20-Poly1305
//! RFC 8439. Checked below on the standards' own examples. Not constant-time: never use it outside the test.

const K: [u32; 64] = k256();

/// The round constants: the first 32 bits of the fractional parts of the cube roots of the first 64 primes, computed
/// here with whole numbers.
const fn k256() -> [u32; 64] {
    let (mut k, mut n, mut p) = ([0u32; 64], 0, 2u128);
    while n < 64 {
        let (mut d, mut prime) = (2, true);
        while d * d <= p {
            if p % d == 0 {
                prime = false;
            }
            d += 1;
        }
        if prime {
            // floor(cbrt(p) * 2^32) = floor(cbrt(p * 2^96)), bit by bit.
            let (mut r, mut bit) = (0u128, 1u128 << 35);
            while bit > 0 {
                let t = r | bit;
                if t * t * t <= p << 96 {
                    r = t;
                }
                bit >>= 1;
            }
            k[n] = r as u32;
            n += 1;
        }
        p += 1;
    }
    k
}

pub fn sha256(parts: &[&[u8]]) -> [u8; 32] {
    let mut m = parts.concat();
    let bits = m.len() as u64 * 8;
    m.push(0x80);
    while m.len() % 64 != 56 {
        m.push(0);
    }
    m.extend_from_slice(&bits.to_be_bytes());
    let mut h: [u32; 8] = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
    for b in m.chunks_exact(64) {
        let mut w = [0u32; 64];
        for (i, x) in b.chunks_exact(4).enumerate() {
            w[i] = u32::from_be_bytes(x.try_into().unwrap());
        }
        for i in 16..64 {
            let (a, c) = (w[i - 15], w[i - 2]);
            let s0 = a.rotate_right(7) ^ a.rotate_right(18) ^ a >> 3;
            let s1 = c.rotate_right(17) ^ c.rotate_right(19) ^ c >> 10;
            w[i] = w[i - 16].wrapping_add(s0).wrapping_add(w[i - 7]).wrapping_add(s1);
        }
        let mut v = h;
        for i in 0..64 {
            let s1 = v[4].rotate_right(6) ^ v[4].rotate_right(11) ^ v[4].rotate_right(25);
            let ch = v[4] & v[5] ^ !v[4] & v[6];
            let t1 = v[7].wrapping_add(s1).wrapping_add(ch).wrapping_add(K[i]).wrapping_add(w[i]);
            let s0 = v[0].rotate_right(2) ^ v[0].rotate_right(13) ^ v[0].rotate_right(22);
            let t2 = s0.wrapping_add(v[0] & v[1] ^ v[0] & v[2] ^ v[1] & v[2]);
            v = [t1.wrapping_add(t2), v[0], v[1], v[2], v[3].wrapping_add(t1), v[4], v[5], v[6]];
        }
        for (a, b) in h.iter_mut().zip(v) {
            *a = a.wrapping_add(b);
        }
    }
    let mut out = [0; 32];
    out.chunks_exact_mut(4).zip(h).for_each(|(o, x)| o.copy_from_slice(&x.to_be_bytes()));
    out
}

pub fn hmac(key: &[u8], parts: &[&[u8]]) -> [u8; 32] {
    let mut k = [0u8; 64];
    if key.len() > 64 { k[..32].copy_from_slice(&sha256(&[key])) } else { k[..key.len()].copy_from_slice(key) }
    let inner = sha256(&[&k.map(|b| b ^ 0x36), &parts.concat()]);
    sha256(&[&k.map(|b| b ^ 0x5c), &inner])
}

/// HKDF-Expand for exactly 32 bytes (one block).
fn expand32(prk: &[u8; 32], info: &[u8]) -> [u8; 32] {
    hmac(prk, &[info, &[1]])
}

/// Numbers modulo 2^255 - 19, five limbs of 51 bits.
type Fe = [u64; 5];
const LOW: u64 = (1 << 51) - 1;

fn carry(mut t: [u128; 5]) -> Fe {
    for _ in 0..2 {
        for i in 0..5 {
            let c = t[i] >> 51;
            t[i] &= u128::from(LOW);
            if i < 4 { t[i + 1] += c } else { t[0] += 19 * c }
        }
    }
    t.map(|x| x as u64)
}
fn mul(a: &Fe, b: &Fe) -> Fe {
    let mut t = [0u128; 5];
    for i in 0..5 {
        for j in 0..5 {
            let p = u128::from(a[i]) * u128::from(b[j]);
            if i + j < 5 { t[i + j] += p } else { t[i + j - 5] += 19 * p }
        }
    }
    carry(t)
}
fn add(a: &Fe, b: &Fe) -> Fe {
    carry(std::array::from_fn(|i| u128::from(a[i]) + u128::from(b[i])))
}
/// a - b, with 4 p added so no limb goes below zero.
fn sub(a: &Fe, b: &Fe) -> Fe {
    carry(std::array::from_fn(|i| u128::from(a[i]) + 4 * u128::from(if i == 0 { LOW - 18 } else { LOW }) - u128::from(b[i])))
}

pub fn x25519(secret: &[u8; 32], point: &[u8; 32]) -> [u8; 32] {
    let mut k = *secret;
    k[0] &= 248;
    k[31] = k[31] & 127 | 64;
    let bit = |b: &[u8; 32], i: usize| u64::from(b[i / 8] >> (i % 8) & 1);
    let x1: Fe = std::array::from_fn(|l| (0..51).map(|i| bit(point, 51 * l + i) << i).sum());
    let one: Fe = [1, 0, 0, 0, 0];
    let (mut x2, mut z2, mut x3, mut z3) = (one, [0; 5], x1, one);
    for t in (0..255).rev() {
        let on = bit(&k, t) == 1;
        if on {
            (x2, x3, z2, z3) = (x3, x2, z3, z2);
        }
        let (a, b, c, d) = (add(&x2, &z2), sub(&x2, &z2), add(&x3, &z3), sub(&x3, &z3));
        let (aa, bb, da, cb) = (mul(&a, &a), mul(&b, &b), mul(&d, &a), mul(&c, &b));
        let (e, s, f) = (sub(&aa, &bb), add(&da, &cb), sub(&da, &cb));
        x3 = mul(&s, &s);
        z3 = mul(&x1, &mul(&f, &f));
        x2 = mul(&aa, &bb);
        z2 = mul(&e, &add(&aa, &mul(&[121665, 0, 0, 0, 0], &e)));
        if on {
            (x2, x3, z2, z3) = (x3, x2, z3, z2);
        }
    }
    // z^(p - 2); p - 2 = 2^255 - 21: every bit is 1 except bits 2 and 4.
    let mut inv = one;
    for t in (0..255).rev() {
        inv = mul(&inv, &inv);
        if t != 2 && t != 4 {
            inv = mul(&inv, &z2);
        }
    }
    let mut x = mul(&x2, &inv);
    // One value below p.
    for _ in 0..2 {
        let mut y = x;
        y[0] += 19;
        for i in 0..4 {
            y[i + 1] += y[i] >> 51;
            y[i] &= LOW;
        }
        if y[4] >> 51 != 0 {
            y[4] &= LOW;
            x = y;
        }
    }
    let mut out = [0u8; 32];
    for i in 0..255 {
        out[i / 8] |= ((x[i / 51] >> (i % 51) & 1) as u8) << (i % 8);
    }
    out
}

fn chacha_block(key: &[u8; 32], counter: u32, nonce: &[u8; 12]) -> [u8; 64] {
    let word = |b: &[u8], i: usize| u32::from_le_bytes(b[4 * i..4 * i + 4].try_into().unwrap());
    let mut s = [0x61707865, 0x3320646e, 0x79622d32, 0x6b206574, 0, 0, 0, 0, 0, 0, 0, 0, counter, 0, 0, 0];
    (0..8).for_each(|i| s[4 + i] = word(key, i));
    (0..3).for_each(|i| s[13 + i] = word(nonce, i));
    let mut x = s;
    let mut quarter = |a: usize, b: usize, c: usize, d: usize| {
        for (i, j, k, r) in [(a, b, d, 16), (c, d, b, 12), (a, b, d, 8), (c, d, b, 7)] {
            x[i] = x[i].wrapping_add(x[j]);
            x[k] = (x[k] ^ x[i]).rotate_left(r);
        }
    };
    for _ in 0..10 {
        (0..4).for_each(|i| quarter(i, 4 + i, 8 + i, 12 + i));
        (0..4).for_each(|i| quarter(i, 4 + (i + 1) % 4, 8 + (i + 2) % 4, 12 + (i + 3) % 4));
    }
    let mut out = [0; 64];
    (0..16).for_each(|i| out[4 * i..4 * i + 4].copy_from_slice(&x[i].wrapping_add(s[i]).to_le_bytes()));
    out
}

fn chacha(key: &[u8; 32], nonce: &[u8; 12], data: &mut [u8]) {
    for (i, b) in data.chunks_mut(64).enumerate() {
        b.iter_mut().zip(chacha_block(key, 1 + i as u32, nonce)).for_each(|(a, k)| *a ^= k);
    }
}

/// Poly1305 with the number in limbs of 26 bits.
fn poly1305(key: &[u8], msg: &[u8]) -> [u8; 16] {
    let n = |b: &[u8]| u128::from_le_bytes(b.try_into().unwrap());
    let split = |x: u128, top: u64| -> [u64; 5] { std::array::from_fn(|i| (x >> (26 * i)) as u64 & 0x3FF_FFFF | if i == 4 { top << 24 } else { 0 }) };
    let r = split(n(&key[..16]) & 0x0ffffffc_0ffffffc_0ffffffc_0fffffff, 0);
    let mut a = [0u64; 5];
    for b in msg.chunks(16) {
        let mut full = [0u8; 17];
        full[..b.len()].copy_from_slice(b);
        full[b.len()] = 1;
        let m = split(n(&full[..16]), u64::from(full[16]));
        (0..5).for_each(|i| a[i] += m[i]);
        let mut t = [0u64; 5];
        for i in 0..5 {
            for j in 0..5 {
                t[(i + j) % 5] += a[i] * r[j] * if i + j < 5 { 1 } else { 5 };
            }
        }
        let mut c = 0;
        for x in &mut t {
            *x += c;
            c = *x >> 26;
            *x &= 0x3FF_FFFF;
        }
        t[0] += 5 * c;
        t[1] += t[0] >> 26;
        t[0] &= 0x3FF_FFFF;
        a = t;
    }
    // Whole carries, then once minus p if it is not below it.
    let mut c = 0;
    for _ in 0..2 {
        for x in &mut a {
            *x += c;
            c = *x >> 26;
            *x &= 0x3FF_FFFF;
        }
        c *= 5;
    }
    let mut g = a;
    c = 5;
    for x in &mut g {
        *x += c;
        c = *x >> 26;
        *x &= 0x3FF_FFFF;
    }
    if c != 0 {
        a = g;
    }
    let low = (0..5).fold(0u128, |s, i| s.wrapping_add(u128::from(a[i]) << (26 * i)));
    low.wrapping_add(n(&key[16..32])).to_le_bytes()
}

fn tag(key: &[u8; 32], nonce: &[u8; 12], aad: &[u8], cipher: &[u8]) -> [u8; 16] {
    let mut m = aad.to_vec();
    m.resize(m.len().next_multiple_of(16), 0);
    m.extend_from_slice(cipher);
    m.resize(m.len().next_multiple_of(16), 0);
    m.extend_from_slice(&(aad.len() as u64).to_le_bytes());
    m.extend_from_slice(&(cipher.len() as u64).to_le_bytes());
    poly1305(&chacha_block(key, 0, nonce)[..32], &m)
}

/// One direction of the session: its key and how many records passed.
pub struct Way {
    pub key: [u8; 32],
    seq: u64,
}

impl Way {
    fn nonce(&mut self) -> [u8; 12] {
        let mut n = [0; 12];
        n[4..].copy_from_slice(&self.seq.to_be_bytes());
        self.seq += 1;
        n
    }
    /// One record: 2 bytes of length + the closed text + 16 bytes of tag. At most 4096 bytes of `plain`.
    pub fn seal(&mut self, plain: &[u8]) -> Vec<u8> {
        let nonce = self.nonce();
        let mut out = ((plain.len() + 16) as u16).to_be_bytes().to_vec();
        out.extend_from_slice(plain);
        chacha(&self.key, &nonce, &mut out[2..]);
        let t = tag(&self.key, &nonce, &out[..2], &out[2..]);
        out.extend_from_slice(&t);
        out
    }
    pub fn open(&mut self, len: [u8; 2], sealed: &[u8]) -> Option<Vec<u8>> {
        let nonce = self.nonce();
        let (cipher, t) = sealed.split_at_checked(sealed.len().checked_sub(16)?)?;
        if tag(&self.key, &nonce, &len, cipher) != t {
            return None;
        }
        let mut plain = cipher.to_vec();
        chacha(&self.key, &nonce, &mut plain);
        Some(plain)
    }
}

/// The two ways of a session, from the OS's side: (what the page sends, what the OS sends).
pub fn session(key: &[u8], secret: &[u8; 32], os_hello: &[u8], page_hello: &[u8; 48]) -> (Way, Way) {
    let shared = x25519(secret, page_hello[..32].try_into().unwrap());
    let prk = hmac(&sha256(&[b"cyber-ecran cheie\0", key]), &[&shared]);
    let th = sha256(&[b"CYBER-ECRAN 1", os_hello, page_hello]);
    let way = |name: &[u8]| Way { key: expand32(&prk, &[name, &th].concat()), seq: 0 };
    (way(b"c2s"), way(b"s2c"))
}

pub const BASE: [u8; 32] = {
    let mut b = [0; 32];
    b[0] = 9;
    b
};

#[cfg(test)]
mod tests {
    use super::*;
    fn hex(b: &[u8]) -> String {
        b.iter().map(|x| format!("{x:02x}")).collect()
    }
    fn from(s: &str) -> Vec<u8> {
        (0..s.len() / 2).map(|i| u8::from_str_radix(&s[2 * i..2 * i + 2], 16).unwrap()).collect()
    }

    /// The standards' own examples (FIPS 180-4, RFC 8439 2.5.2).
    #[test]
    fn the_standards_examples() {
        assert_eq!(hex(&sha256(&[b"abc"])), "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
        let key = from("85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b");
        assert_eq!(hex(&poly1305(&key, b"Cryptographic Forum Research Group")), "a8061dc1305136c6c22b8baf0c0127a9");
    }

    /// The numbers the page and the OS's own client already share (`laborator-tuf/releu/pagina/proba.js`).
    #[test]
    fn the_same_as_the_page() {
        let rs: Vec<u8> = (1..=48).collect();
        let rp: Vec<u8> = (0x80..0x80 + 48).collect();
        let hello = |r: &[u8]| -> [u8; 48] { [&x25519(r[..32].try_into().unwrap(), &BASE)[..], &r[32..]].concat().try_into().unwrap() };
        let (os, page) = (hello(&rs), hello(&rp));
        assert_eq!(hex(&os), "07a37cbc142093c8b755dc1b10e86cb426374ad16aa853ed0bdfc0b2b86d1c7c2122232425262728292a2b2c2d2e2f30");
        let (mut from_page, _) = session(b"cheie-lunga-de-test-0123456789", rs[..32].try_into().unwrap(), &os, &page);
        let auth = from("0014de18ab73acd49e4089c380ac4281cffb14385746");
        assert_eq!(from_page.open([auth[0], auth[1]], &auth[2..]).unwrap(), b"AUTH");
    }
}
