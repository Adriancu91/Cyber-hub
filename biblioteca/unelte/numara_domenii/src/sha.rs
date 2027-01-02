//! SHA-256 (FIPS 180-4), copiat din `biblioteca/unelte/compara_chat` (scris tot de noi), ca unealta să rămână fără dependențe.
use alloc::string::String;
use alloc::vec::Vec;
use core::fmt::Write;
fn prime(n: usize) -> Vec<u128> {
    let mut p: Vec<u128> = Vec::new();
    let mut k: u128 = 2;
    while p.len() < n {
        if p.iter().all(|q| k % q != 0) {
            p.push(k);
        }
        k += 1;
    }
    p
}

/// Cel mai mare x cu x^putere ≤ n (putere = 2 sau 3), prin înjumătățire.
fn radacina(n: u128, putere: u32) -> u128 {
    let (mut jos, mut sus): (u128, u128) = (0, 1u128 << 40);
    while jos + 1 < sus {
        let m = (jos + sus) / 2;
        let p = if putere == 2 { m * m } else { m * m * m };
        if p <= n {
            jos = m;
        } else {
            sus = m;
        }
    }
    jos
}

fn constante() -> ([u32; 8], [u32; 64]) {
    let p = prime(64);
    let mut h = [0u32; 8];
    let mut k = [0u32; 64];
    for i in 0..8 {
        h[i] = radacina(p[i] << 64, 2) as u32; // ⌊√p · 2^32⌋, ultimii 32 de biți
    }
    for i in 0..64 {
        k[i] = radacina(p[i] << 96, 3) as u32; // ⌊∛p · 2^32⌋, ultimii 32 de biți
    }
    (h, k)
}

/// SHA-256 al unui șir de octeți, scris cu 64 de cifre hex.
pub fn sha256_hex(date: &[u8]) -> String {
    let (mut h, k) = constante();
    let mut m: Vec<u8> = Vec::with_capacity(date.len() + 72);
    m.extend_from_slice(date);
    m.push(0x80);
    while m.len() % 64 != 56 {
        m.push(0);
    }
    m.extend_from_slice(&((date.len() as u64) * 8).to_be_bytes());
    for bloc in m.chunks(64) {
        let mut w = [0u32; 64];
        for i in 0..16 {
            w[i] = u32::from_be_bytes([bloc[4 * i], bloc[4 * i + 1], bloc[4 * i + 2], bloc[4 * i + 3]]);
        }
        for i in 16..64 {
            let s0 = w[i - 15].rotate_right(7) ^ w[i - 15].rotate_right(18) ^ (w[i - 15] >> 3);
            let s1 = w[i - 2].rotate_right(17) ^ w[i - 2].rotate_right(19) ^ (w[i - 2] >> 10);
            w[i] = w[i - 16].wrapping_add(s0).wrapping_add(w[i - 7]).wrapping_add(s1);
        }
        let mut v = h;
        for i in 0..64 {
            let s1 = v[4].rotate_right(6) ^ v[4].rotate_right(11) ^ v[4].rotate_right(25);
            let ch = (v[4] & v[5]) ^ (!v[4] & v[6]);
            let t1 = v[7].wrapping_add(s1).wrapping_add(ch).wrapping_add(k[i]).wrapping_add(w[i]);
            let s0 = v[0].rotate_right(2) ^ v[0].rotate_right(13) ^ v[0].rotate_right(22);
            let maj = (v[0] & v[1]) ^ (v[0] & v[2]) ^ (v[1] & v[2]);
            let t2 = s0.wrapping_add(maj);
            v[7] = v[6];
            v[6] = v[5];
            v[5] = v[4];
            v[4] = v[3].wrapping_add(t1);
            v[3] = v[2];
            v[2] = v[1];
            v[1] = v[0];
            v[0] = t1.wrapping_add(t2);
        }
        for i in 0..8 {
            h[i] = h[i].wrapping_add(v[i]);
        }
    }
    let mut o = String::with_capacity(64);
    for x in h {
        let _ = write!(o, "{:08x}", x);
    }
    o
}
