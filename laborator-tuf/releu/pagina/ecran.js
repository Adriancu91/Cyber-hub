// The remote screen's client in the page (C-198 2.6): the CYBER-ECRAN protocol of the OS
// (kernel/src/net/telecomanda.rs, records from kernel/src/net/remote_crypto.rs), the same steps as
// tools/telecomanda-client.py, written again in JavaScript from those descriptions.
//
// 1. OS: `CYBER-ECRAN 1\n` + 48 bytes (X25519 public value + nonce), or `CYBER-ECRAN 1\nREFUZAT ...\n`.
// 2. Page: its own 48 bytes + the first record, `AUTH`.
// 3. Keys: prk = HKDF-Extract(SHA-256("cyber-ecran cheie\0" || key), X25519 shared);
//    th = SHA-256("CYBER-ECRAN 1" || os 48 || page 48); c2s / s2c = HKDF-Expand(prk, "c2s"/"s2c" || th, 32).
// 4. Records: 2 bytes big-endian length, ChaCha20-Poly1305 (nonce = 4 zero bytes || 64-bit big-endian counter, the 2
//    length bytes are the AAD), at most 4096 bytes of plaintext. A wrong key: the OS answers `GRESIT` in clear.
// 5. Inside the records, OS -> page: messages = 4 bytes little-endian length + body (`TXT `, `CEC1`/`CEC2` frames,
//    `HSH `, `CLP `, `FIS `/`FIB `); page -> OS: text lines ending in `\n`.
"use strict";

const Ecran = (() => {
  const C = Cripto;
  const GREETING = C.utf8("CYBER-ECRAN 1\n");
  const HELLO_LEN = 48;
  const MAX_PLAIN = 4096;
  const TILE = 64;
  const MAX_SIDE = 8192;
  const MSG_MAX = 64 * 1024 * 1024;

  function concat(a, b) {
    const out = new Uint8Array(a.length + b.length);
    out.set(a);
    out.set(b, a.length);
    return out;
  }

  function nonce(seq) {
    const n = new Uint8Array(12);
    const dv = new DataView(n.buffer);
    dv.setUint32(4, Math.floor(seq / 0x100000000));
    dv.setUint32(8, seq >>> 0);
    return n;
  }

  function derive(key, secret, osHello, pageHello) {
    const shared = C.x25519(secret, osHello.subarray(0, 32));
    if (shared.every((b) => b === 0)) return null;
    const prk = C.hkdfExtract(C.sha256(C.utf8("cyber-ecran cheie\0"), key), shared);
    const th = C.sha256(C.utf8("CYBER-ECRAN 1"), osHello, pageHello);
    return {
      send: C.hkdfExpand(prk, concat(C.utf8("c2s"), th), 32),
      recv: C.hkdfExpand(prk, concat(C.utf8("s2c"), th), 32),
    };
  }

  // The record layer of one connection, page side.
  class Canal {
    constructor(keys) {
      this.keys = keys;
      this.sendSeq = 0;
      this.recvSeq = 0;
    }

    seal(plain) {
      const out = [];
      for (let at = 0; at < plain.length || at === 0; at += MAX_PLAIN) {
        const piece = plain.subarray(at, Math.min(at + MAX_PLAIN, plain.length));
        const len = new Uint8Array([(piece.length + 16) >> 8, (piece.length + 16) & 0xff]);
        out.push(len, C.seal(this.keys.send, nonce(this.sendSeq++), len, piece));
        if (plain.length === 0) break;
      }
      let total = 0;
      for (const p of out) total += p.length;
      const all = new Uint8Array(total);
      let at = 0;
      for (const p of out) {
        all.set(p, at);
        at += p.length;
      }
      return all;
    }

    // Opens every complete record at the front of `buf`; returns [plaintexts, rest]. Throws on a bad record.
    openAll(buf) {
      const plains = [];
      let at = 0;
      while (buf.length - at >= 2) {
        const len = (buf[at] << 8) | buf[at + 1];
        if (len < 16 || len > MAX_PLAIN + 16) throw new Error("record cu lungime gresita");
        if (buf.length - at < 2 + len) break;
        const p = C.open(this.keys.recv, nonce(this.recvSeq), buf.subarray(at, at + 2), buf.subarray(at + 2, at + 2 + len));
        if (p === null) throw new Error("record stricat (cheie gresita sau octeti schimbati)");
        this.recvSeq++;
        plains.push(p);
        at += 2 + len;
      }
      return [plains, buf.slice(at)];
    }
  }

  // The copy of the OS's screen, drawn into an ImageData (pixels 0x00RRGGBB from the OS -> RGBA).
  class Copie {
    constructor() {
      this.w = 0;
      this.h = 0;
      this.px = new Uint32Array(0); // as the OS has them, for the hash
      this.rgba = null; // Uint8ClampedArray for the canvas
    }

    // Applies a CEC1 / CEC2 frame. Returns {number, tiles, resized}. Throws on a bad frame.
    apply(b) {
      const magic = String.fromCharCode(b[0], b[1], b[2], b[3]);
      if (magic !== "CEC1" && magic !== "CEC2") throw new Error("nu e un cadru");
      const packed = magic === "CEC2";
      const dv = new DataView(b.buffer, b.byteOffset, b.byteLength);
      if (b.length < 20) throw new Error("cadru scurt");
      const number = dv.getUint32(4, true), w = dv.getUint32(8, true), h = dv.getUint32(12, true);
      const n = dv.getUint32(16, true);
      if (!(w > 0 && w <= MAX_SIDE && h > 0 && h <= MAX_SIDE)) throw new Error("marime gresita");
      let resized = false;
      if (w !== this.w || h !== this.h) {
        this.w = w;
        this.h = h;
        this.px = new Uint32Array(w * h);
        this.rgba = new Uint8ClampedArray(w * h * 4);
        resized = true;
      }
      let at = 20;
      const need = (k) => {
        if (at + k > b.length) throw new Error("cadru taiat");
      };
      for (let t = 0; t < n; t++) {
        need(16);
        const x = dv.getUint32(at, true), y = dv.getUint32(at + 4, true);
        const tw = dv.getUint32(at + 8, true), th = dv.getUint32(at + 12, true);
        at += 16;
        if (!(tw > 0 && tw <= TILE && th > 0 && th <= TILE && x + tw <= w && y + th <= h)) {
          throw new Error("placa in afara ecranului");
        }
        let kind = 0;
        if (packed) {
          need(1);
          kind = b[at++];
        }
        const count = tw * th;
        const put = (i, p) => {
          const r = Math.floor(i / tw), c = i % tw;
          const o = (y + r) * w + x + c;
          this.px[o] = p;
          this.rgba[4 * o] = (p >>> 16) & 0xff;
          this.rgba[4 * o + 1] = (p >>> 8) & 0xff;
          this.rgba[4 * o + 2] = p & 0xff;
          this.rgba[4 * o + 3] = 255;
        };
        if (kind === 0) {
          need(4 * count);
          for (let i = 0; i < count; i++) put(i, dv.getUint32(at + 4 * i, true));
          at += 4 * count;
        } else if (kind === 1) {
          need(4);
          const runs = dv.getUint32(at, true);
          at += 4;
          let i = 0;
          for (let r = 0; r < runs; r++) {
            need(6);
            const k = dv.getUint16(at, true), p = dv.getUint32(at + 2, true);
            at += 6;
            if (i + k > count) throw new Error("serii gresite");
            for (let j = 0; j < k; j++) put(i++, p);
          }
          if (i !== count) throw new Error("serii gresite");
        } else {
          throw new Error("fel de placa necunoscut");
        }
      }
      if (at !== b.length) throw new Error("octeti in plus");
      return { number, tiles: n, resized };
    }

    // FNV-1a 64 over the size and every pixel's 4 bytes (the OS's cyber_ecran::screen_hash), in two 32-bit halves.
    // Returned as a 16-digit hex string.
    hash() {
      let hi = (0xcbf29ce4 ^ this.w) >>> 0;
      let lo = (0x84222325 ^ this.h) >>> 0;
      const bytes = new Uint8Array(this.px.buffer, this.px.byteOffset, this.px.byteLength);
      for (let i = 0; i < bytes.length; i++) {
        lo = (lo ^ bytes[i]) >>> 0;
        // (hi:lo) * 0x100000001b3 = (hi:lo) * 0x1b3 + (lo << 40), modulo 2^64.
        const m = lo * 0x1b3;
        const carry = Math.floor(m / 0x100000000);
        hi = (Math.imul(hi, 0x1b3) + carry + (lo << 8)) >>> 0;
        lo = m >>> 0;
      }
      return hi.toString(16).padStart(8, "0") + lo.toString(16).padStart(8, "0");
    }
  }

  // One session over a byte transport. `trimite(bytes)` sends raw bytes; the owner calls `primit(bytes)` with what
  // arrives and gets the events: text(t), cadru(info), verificat(ok, number), copiere(text), gata(why), eroare(why).
  class Sesiune {
    constructor(cheie, trimite, ev) {
      this.cheie = C.utf8(cheie.trim());
      this.trimite = trimite;
      this.ev = ev;
      this.stare = "salut"; // salut -> raspuns -> sesiune -> inchis
      this.buf = new Uint8Array(0);
      this.plain = new Uint8Array(0);
      this.copie = new Copie();
      this.canal = null;
      this.random = null; // for the test: fixed 48 bytes
    }

    static cheieBuna(cheie) {
      const k = cheie.trim();
      return k.length >= 16 && k.length <= 256 && /^[\x21-\x7e]+$/.test(k);
    }

    inchide(why) {
      if (this.stare !== "inchis") {
        this.stare = "inchis";
        this.ev.gata(why);
      }
    }

    primit(bytes) {
      if (this.stare === "inchis") return;
      this.buf = concat(this.buf, bytes);
      try {
        this.pas();
      } catch (e) {
        this.ev.eroare(e.message);
        this.inchide(e.message);
      }
    }

    pas() {
      if (this.stare === "salut") {
        const nl = this.buf.indexOf(10);
        if (nl < 0) {
          if (this.buf.length > 64) throw new Error("nu e telecomanda OS-ului");
          return;
        }
        for (let i = 0; i < GREETING.length; i++) {
          if (this.buf[i] !== GREETING[i]) throw new Error("nu e telecomanda OS-ului");
        }
        const rest = new TextDecoder().decode(this.buf.subarray(GREETING.length));
        if (rest.startsWith("REFUZAT")) {
          if (!rest.includes("\n")) return;
          throw new Error(rest.trim());
        }
        if (this.buf.length < GREETING.length + HELLO_LEN) return;
        const osHello = this.buf.slice(GREETING.length, GREETING.length + HELLO_LEN);
        this.buf = this.buf.slice(GREETING.length + HELLO_LEN);
        const r = this.random || C.random(48);
        const secret = r.slice(0, 32);
        const pageHello = concat(C.x25519Base(secret), r.subarray(32, 48));
        const keys = derive(this.cheie, secret, osHello, pageHello);
        secret.fill(0);
        if (!keys) throw new Error("raspuns ciudat de la OS");
        this.canal = new Canal(keys);
        this.trimite(concat(pageHello, this.canal.seal(C.utf8("AUTH"))));
        this.stare = "raspuns";
      }
      if (this.stare === "raspuns") {
        if (this.buf.length < 2) return;
        if (this.buf[0] === 0x47 && this.buf[1] === 0x52) throw new Error("cheie gresita (GRESIT)");
        this.stare = "sesiune";
      }
      if (this.stare === "sesiune") {
        const [plains, rest] = this.canal.openAll(this.buf);
        this.buf = rest;
        for (const p of plains) this.plain = concat(this.plain, p);
        this.mesaje();
      }
    }

    mesaje() {
      while (this.plain.length >= 4) {
        const dv = new DataView(this.plain.buffer, this.plain.byteOffset, this.plain.byteLength);
        const n = dv.getUint32(0, true);
        if (n > MSG_MAX) throw new Error("mesaj prea mare");
        if (this.plain.length < 4 + n) return;
        const body = this.plain.slice(4, 4 + n);
        this.plain = this.plain.slice(4 + n);
        this.mesaj(body);
      }
    }

    mesaj(b) {
      const tip = String.fromCharCode(...b.subarray(0, 4));
      if (tip === "TXT ") {
        const t = new TextDecoder().decode(b.subarray(4));
        this.ev.text(t);
        // P6-509: the OS waits for `gata` (at most 5 s) before it restarts; answering at once makes it restart now.
        if (/^REPORNESC/.test(t)) this.rand("gata");
      } else if (tip === "CEC1" || tip === "CEC2") {
        this.ev.cadru(this.copie.apply(b));
      } else if (tip === "HSH ") {
        const dv = new DataView(b.buffer, b.byteOffset, b.byteLength);
        const number = dv.getUint32(4, true);
        const theirs = dv.getUint32(12, true).toString(16).padStart(8, "0") +
          dv.getUint32(8, true).toString(16).padStart(8, "0");
        this.ev.verificat(theirs === this.copie.hash(), number);
      } else if (tip === "CLP ") {
        this.ev.copiere(new TextDecoder().decode(b.subarray(4)));
      } else if (tip === "FIS " || tip === "FIB ") {
        // Files from the OS are not taken by the page yet (they go with tools/telecomanda-client.py).
      } else {
        this.ev.text("(mesaj necunoscut: " + JSON.stringify(tip) + ")");
      }
    }

    // A command line to the OS (`verifica`, `control`, `atingere 10 20`, ...).
    rand(line) {
      if (this.stare !== "sesiune" || line.includes("\n")) return false;
      this.trimite(this.canal.seal(C.utf8(line + "\n")));
      return true;
    }
  }

  return { Sesiune, Copie, Canal, derive, nonce };
})();
