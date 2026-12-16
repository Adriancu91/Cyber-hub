// The phone page's cryptography (C-198 2.6, lab side). Written from scratch, from the standards only:
//   SHA-256      FIPS 180-4
//   HMAC / HKDF  RFC 2104 / RFC 5869
//   X25519       RFC 7748
//   ChaCha20, Poly1305 and the AEAD  RFC 8439
// No libraries and no WebCrypto: the page must also work on a plain http:// address inside the tailnet, where browsers
// hide crypto.subtle. Only crypto.getRandomValues is taken from the browser (it is there in every context).
// Checked on the official vectors of each RFC by proba.html (and by proba-pagina.py, headless).
"use strict";

const Cripto = (() => {
  // ---------- SHA-256 (FIPS 180-4) ----------
  const K = new Uint32Array([
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2,
  ]);

  function sha256(...parts) {
    let total = 0;
    for (const p of parts) total += p.length;
    // Message + 0x80 + zeros + 8-byte bit length, padded to 64 bytes.
    const padded = new Uint8Array(((total + 9 + 63) >> 6) << 6);
    let at = 0;
    for (const p of parts) {
      padded.set(p, at);
      at += p.length;
    }
    padded[total] = 0x80;
    const bits = total * 8;
    const dv = new DataView(padded.buffer);
    dv.setUint32(padded.length - 8, Math.floor(bits / 0x100000000));
    dv.setUint32(padded.length - 4, bits >>> 0);
    const H = new Uint32Array([
      0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19,
    ]);
    const W = new Uint32Array(64);
    const rotr = (x, n) => (x >>> n) | (x << (32 - n));
    for (let off = 0; off < padded.length; off += 64) {
      for (let t = 0; t < 16; t++) W[t] = dv.getUint32(off + 4 * t);
      for (let t = 16; t < 64; t++) {
        const s0 = rotr(W[t - 15], 7) ^ rotr(W[t - 15], 18) ^ (W[t - 15] >>> 3);
        const s1 = rotr(W[t - 2], 17) ^ rotr(W[t - 2], 19) ^ (W[t - 2] >>> 10);
        W[t] = (W[t - 16] + s0 + W[t - 7] + s1) >>> 0;
      }
      let [a, b, c, d, e, f, g, h] = H;
      for (let t = 0; t < 64; t++) {
        const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25);
        const ch = (e & f) ^ (~e & g);
        const t1 = (h + S1 + ch + K[t] + W[t]) >>> 0;
        const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22);
        const maj = (a & b) ^ (a & c) ^ (b & c);
        const t2 = (S0 + maj) >>> 0;
        h = g;
        g = f;
        f = e;
        e = (d + t1) >>> 0;
        d = c;
        c = b;
        b = a;
        a = (t1 + t2) >>> 0;
      }
      H[0] += a; H[1] += b; H[2] += c; H[3] += d;
      H[4] += e; H[5] += f; H[6] += g; H[7] += h;
    }
    const out = new Uint8Array(32);
    const odv = new DataView(out.buffer);
    for (let i = 0; i < 8; i++) odv.setUint32(4 * i, H[i]);
    return out;
  }

  // ---------- HMAC-SHA256 (RFC 2104) and HKDF (RFC 5869) ----------
  function hmac(key, ...parts) {
    if (key.length > 64) key = sha256(key);
    const ipad = new Uint8Array(64).fill(0x36);
    const opad = new Uint8Array(64).fill(0x5c);
    for (let i = 0; i < key.length; i++) {
      ipad[i] ^= key[i];
      opad[i] ^= key[i];
    }
    return sha256(opad, sha256(ipad, ...parts));
  }

  const hkdfExtract = (salt, ikm) => hmac(salt, ikm);

  function hkdfExpand(prk, info, len) {
    const out = new Uint8Array(len);
    let t = new Uint8Array(0);
    for (let i = 1, at = 0; at < len; i++) {
      t = hmac(prk, t, info, new Uint8Array([i]));
      out.set(t.subarray(0, Math.min(32, len - at)), at);
      at += 32;
    }
    return out;
  }

  // ---------- X25519 (RFC 7748 §5), on BigInt: one exchange per connection, so speed does not matter ----------
  const P = (1n << 255n) - 19n;
  const A24 = 121665n;
  const mod = (x) => ((x % P) + P) % P;

  function powMod(b, e) {
    let r = 1n;
    b = mod(b);
    while (e > 0n) {
      if (e & 1n) r = (r * b) % P;
      b = (b * b) % P;
      e >>= 1n;
    }
    return r;
  }

  function leToBig(bytes) {
    let x = 0n;
    for (let i = bytes.length - 1; i >= 0; i--) x = (x << 8n) | BigInt(bytes[i]);
    return x;
  }

  function bigToLe(x, n) {
    const out = new Uint8Array(n);
    for (let i = 0; i < n; i++) {
      out[i] = Number(x & 0xffn);
      x >>= 8n;
    }
    return out;
  }

  function x25519(scalar, u) {
    const k = Uint8Array.from(scalar);
    k[0] &= 248;
    k[31] &= 127;
    k[31] |= 64;
    const kn = leToBig(k);
    const uu = Uint8Array.from(u);
    uu[31] &= 127; // the top bit of u is ignored (§5)
    const x1 = mod(leToBig(uu));
    let x2 = 1n, z2 = 0n, x3 = x1, z3 = 1n, swap = 0n;
    for (let t = 254n; t >= 0n; t--) {
      const kt = (kn >> t) & 1n;
      swap ^= kt;
      if (swap) [x2, x3, z2, z3] = [x3, x2, z3, z2];
      swap = kt;
      const A = mod(x2 + z2), AA = (A * A) % P;
      const B = mod(x2 - z2), BB = (B * B) % P;
      const E = mod(AA - BB);
      const C = mod(x3 + z3), D = mod(x3 - z3);
      const DA = (D * A) % P, CB = (C * B) % P;
      x3 = ((DA + CB) * (DA + CB)) % P;
      z3 = (x1 * mod((DA - CB) * (DA - CB))) % P;
      x2 = (AA * BB) % P;
      z2 = (E * ((AA + A24 * E) % P)) % P;
    }
    if (swap) [x2, x3, z2, z3] = [x3, x2, z3, z2];
    return bigToLe((x2 * powMod(z2, P - 2n)) % P, 32);
  }

  const BASE = new Uint8Array(32);
  BASE[0] = 9;
  const x25519Base = (scalar) => x25519(scalar, BASE);

  // ---------- ChaCha20 (RFC 8439 §2.3, §2.4) ----------
  function chachaBlock(key32, counter, nonce32, out) {
    const s = new Uint32Array(16);
    s[0] = 0x61707865; s[1] = 0x3320646e; s[2] = 0x79622d32; s[3] = 0x6b206574;
    s.set(key32, 4);
    s[12] = counter >>> 0;
    s.set(nonce32, 13);
    const x = Uint32Array.from(s);
    const qr = (a, b, c, d) => {
      x[a] += x[b]; x[d] ^= x[a]; x[d] = (x[d] << 16) | (x[d] >>> 16);
      x[c] += x[d]; x[b] ^= x[c]; x[b] = (x[b] << 12) | (x[b] >>> 20);
      x[a] += x[b]; x[d] ^= x[a]; x[d] = (x[d] << 8) | (x[d] >>> 24);
      x[c] += x[d]; x[b] ^= x[c]; x[b] = (x[b] << 7) | (x[b] >>> 25);
    };
    for (let i = 0; i < 10; i++) {
      qr(0, 4, 8, 12); qr(1, 5, 9, 13); qr(2, 6, 10, 14); qr(3, 7, 11, 15);
      qr(0, 5, 10, 15); qr(1, 6, 11, 12); qr(2, 7, 8, 13); qr(3, 4, 9, 14);
    }
    for (let i = 0; i < 16; i++) out[i] = (x[i] + s[i]) >>> 0;
  }

  function words(bytes) {
    const w = new Uint32Array(bytes.length / 4);
    const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength);
    for (let i = 0; i < w.length; i++) w[i] = dv.getUint32(4 * i, true);
    return w;
  }

  // XORs `data` with the key stream from block `counter` on; returns a new array.
  function chacha20(key, counter, nonce, data) {
    const k = words(key), n = words(nonce);
    const out = new Uint8Array(data.length);
    const block = new Uint32Array(16);
    const bytes = new Uint8Array(block.buffer); // little-endian on every phone and computer we target
    for (let at = 0; at < data.length; at += 64, counter++) {
      chachaBlock(k, counter, n, block);
      const end = Math.min(64, data.length - at);
      for (let i = 0; i < end; i++) out[at + i] = data[at + i] ^ bytes[i];
    }
    return out;
  }

  // ---------- Poly1305 (RFC 8439 §2.5), on BigInt (fast enough for what TUF's uplink can carry) ----------
  const P130 = (1n << 130n) - 5n;

  // `parts` are one message, cut anywhere (the blocks run over the joins).
  function poly1305(key, ...parts) {
    const r = leToBig(key.subarray(0, 16)) & 0x0ffffffc0ffffffc0ffffffc0fffffffn;
    const s = leToBig(key.subarray(16, 32));
    let total = 0;
    for (const p of parts) total += p.length;
    const msg = new Uint8Array(total);
    for (let i = 0, at = 0; i < parts.length; at += parts[i].length, i++) msg.set(parts[i], at);
    let acc = 0n;
    for (let at = 0; at < msg.length; at += 16) {
      const end = Math.min(at + 16, msg.length);
      let n = 1n;
      for (let i = end - 1; i >= at; i--) n = (n << 8n) | BigInt(msg[i]);
      acc = ((acc + n) * r) % P130;
    }
    return bigToLe((acc + s) & ((1n << 128n) - 1n), 16);
  }

  // ---------- AEAD_CHACHA20_POLY1305 (RFC 8439 §2.8) ----------
  const pad16 = (n) => new Uint8Array((16 - (n % 16)) % 16);

  function lengths(aadLen, textLen) {
    const out = new Uint8Array(16);
    const dv = new DataView(out.buffer);
    dv.setUint32(0, aadLen >>> 0, true);
    dv.setUint32(4, Math.floor(aadLen / 0x100000000), true);
    dv.setUint32(8, textLen >>> 0, true);
    dv.setUint32(12, Math.floor(textLen / 0x100000000), true);
    return out;
  }

  function tagOf(key, nonce, aad, cipher) {
    const otk = chacha20(key, 0, nonce, new Uint8Array(32));
    return poly1305(otk, aad, pad16(aad.length), cipher, pad16(cipher.length), lengths(aad.length, cipher.length));
  }

  // Returns ciphertext || 16-byte tag.
  function seal(key, nonce, aad, plain) {
    const cipher = chacha20(key, 1, nonce, plain);
    const out = new Uint8Array(cipher.length + 16);
    out.set(cipher);
    out.set(tagOf(key, nonce, aad, cipher), cipher.length);
    return out;
  }

  // Returns the plaintext, or null when the tag does not match (wrong key or changed bytes).
  function open(key, nonce, aad, sealed) {
    if (sealed.length < 16) return null;
    const cipher = sealed.subarray(0, sealed.length - 16);
    const tag = tagOf(key, nonce, aad, cipher);
    let diff = 0;
    for (let i = 0; i < 16; i++) diff |= tag[i] ^ sealed[cipher.length + i];
    return diff === 0 ? chacha20(key, 1, nonce, cipher) : null;
  }

  // ---------- small helpers ----------
  const hex = (b) => Array.from(b, (x) => x.toString(16).padStart(2, "0")).join("");
  const fromHex = (s) => Uint8Array.from(s.match(/../g) || [], (h) => parseInt(h, 16));
  const utf8 = (s) => new TextEncoder().encode(s);
  const random = (n) => crypto.getRandomValues(new Uint8Array(n));

  return { sha256, hmac, hkdfExtract, hkdfExpand, x25519, x25519Base, chacha20, poly1305, seal, open,
           hex, fromHex, utf8, random };
})();
