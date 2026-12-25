//! Stand-in: SHA-256 after FIPS 180-4, with the two traits' names used by the binding.
pub trait Digest: Sized {
    fn new() -> Self;
    fn update(&mut self, b: &[u8]);
    fn finish(self) -> [u8; 32];
    fn finish_into(self, out: &mut [u8]) { out.copy_from_slice(&self.finish()) }
}

pub mod sha2 {
    pub struct Sha256(Vec<u8>);

    fn primes() -> impl Iterator<Item = u64> {
        (2u64..).filter(|n| (2..*n).take_while(|d| d * d <= *n).all(|d| n % d != 0))
    }
    /// The first 32 bits of the fractional part of the `root`-th root of `n`, by whole numbers.
    fn frac(n: u64, root: u32) -> u32 {
        let (mut lo, mut hi) = (0u128, 1u128 << 40);
        let want = (n as u128) << (32 * root);
        while lo + 1 < hi {
            let mid = (lo + hi) / 2;
            if mid.checked_pow(root).is_some_and(|p| p <= want) { lo = mid } else { hi = mid }
        }
        lo as u32
    }

    impl super::Digest for Sha256 {
        fn new() -> Self { Sha256(Vec::new()) }
        fn update(&mut self, b: &[u8]) { self.0.extend_from_slice(b) }
        fn finish(mut self) -> [u8; 32] {
            let bits = self.0.len() as u64 * 8;
            self.0.push(0x80);
            while self.0.len() % 64 != 56 { self.0.push(0) }
            self.0.extend_from_slice(&bits.to_be_bytes());
            let k: Vec<u32> = primes().take(64).map(|p| frac(p, 3)).collect();
            let mut h: Vec<u32> = primes().take(8).map(|p| frac(p, 2)).collect();
            for block in self.0.chunks(64) {
                let mut w: Vec<u32> = block.chunks(4).map(|c| u32::from_be_bytes(c.try_into().unwrap())).collect();
                for i in 16..64 {
                    let (a, b) = (w[i - 15], w[i - 2]);
                    let s0 = a.rotate_right(7) ^ a.rotate_right(18) ^ (a >> 3);
                    let s1 = b.rotate_right(17) ^ b.rotate_right(19) ^ (b >> 10);
                    w.push(w[i - 16].wrapping_add(s0).wrapping_add(w[i - 7]).wrapping_add(s1));
                }
                let mut v = h.clone();
                for i in 0..64 {
                    let s1 = v[4].rotate_right(6) ^ v[4].rotate_right(11) ^ v[4].rotate_right(25);
                    let ch = (v[4] & v[5]) ^ (!v[4] & v[6]);
                    let t1 = v[7].wrapping_add(s1).wrapping_add(ch).wrapping_add(k[i]).wrapping_add(w[i]);
                    let s0 = v[0].rotate_right(2) ^ v[0].rotate_right(13) ^ v[0].rotate_right(22);
                    let maj = (v[0] & v[1]) ^ (v[0] & v[2]) ^ (v[1] & v[2]);
                    v.rotate_right(1);
                    v[4] = v[4].wrapping_add(t1);
                    v[0] = t1.wrapping_add(s0).wrapping_add(maj);
                }
                for i in 0..8 { h[i] = h[i].wrapping_add(v[i]) }
            }
            let mut out = [0; 32];
            for (i, x) in h.iter().enumerate() { out[i * 4..i * 4 + 4].copy_from_slice(&x.to_be_bytes()) }
            out
        }
    }
}
