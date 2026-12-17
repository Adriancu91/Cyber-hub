// The page's own test (C-198 2.6). Opened as proba.html:
//   #vectori                       the official vectors (FIPS 180-4, RFC 5869, RFC 7748, RFC 8439) and the vectors
//                                  shared with tools/telecomanda-client.py (record AUTH, screen hash)
//   #sesiune&cheie=...&asteapta=.. also a whole session through the relay's /telefon, as the phone page does it
// Every line goes to the console and to the page, starting with `proba-pagina:`; the last one is `proba-pagina: OK`
// or `proba-pagina: GRESIT`. proba-pagina.py reads them from Firefox's console (headless).
"use strict";

(() => {
  const C = Cripto;
  const h = C.fromHex;
  let ok = true;
  const out = [];

  function scrie(line) {
    console.log(line);
    out.push(line);
    const el = document.getElementById("rezultat");
    if (el) el.textContent = out.join("\n");
  }

  function check(ce, cond, detaliu) {
    scrie(`proba-pagina: ${ce} ${cond ? "da" : "GRESIT"}${!cond && detaliu ? " (" + detaliu + ")" : ""}`);
    ok = ok && !!cond;
  }

  function vectori() {
    const eq = (a, hexs) => C.hex(a) === hexs;
    // SHA-256 (FIPS 180-4 examples).
    check("SHA-256 abc", eq(C.sha256(C.utf8("abc")),
      "ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"));
    check("SHA-256 gol", eq(C.sha256(new Uint8Array(0)),
      "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"));
    check("SHA-256 doua blocuri", eq(C.sha256(C.utf8("abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq")),
      "248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1"));
    // HKDF (RFC 5869 A.1).
    const prk = C.hkdfExtract(h("000102030405060708090a0b0c"), new Uint8Array(22).fill(0x0b));
    check("HKDF extract (RFC 5869 A.1)", eq(prk, "077709362c2e32df0ddc3f0dc47bba6390b6c73bb50f9c3122ec844ad7c2b3e5"));
    check("HKDF expand (RFC 5869 A.1)", eq(C.hkdfExpand(prk, h("f0f1f2f3f4f5f6f7f8f9"), 42),
      "3cb25f25faacd57a90434f64d0362f2a2d2d0a90cf1a5a4c5db02d56ecc4c5bf34007208d5b887185865"));
    // X25519 (RFC 7748 5.2 and 6.1).
    check("X25519 (RFC 7748 5.2)", eq(C.x25519(h("a546e36bf0527c9d3b16154b82465edd62144c0ac1fc5a18506a2244ba449ac4"),
      h("e6db6867583030db3594c1a424b15f7c726624ec26b3353b10a903a6d0ab1c4c")),
      "c3da55379de9c6908e94ea4df28d084f32eccf03491c71f754b4075577a28552"));
    const alice = h("77076d0a7318a57d3c16c17251b26645df4c2f87ebc0992ab177fba51db92c2a");
    const bob = h("5dab087e624a8a4b79e17f8b83800ee66f3bb1292618b6fd1c2f8b27ff88e0eb");
    check("X25519 cheia publica Alice (RFC 7748 6.1)", eq(C.x25519Base(alice),
      "8520f0098930a754748b7ddcb43ef75a0dbf3a0d26381af4eba4a98eaa9b4e6a"));
    check("X25519 cheia publica Bob (RFC 7748 6.1)", eq(C.x25519Base(bob),
      "de9edb7d7b7dc1b4d35b61c2ece435373f8343c85b78674dadfc7e146f882b4f"));
    check("X25519 secretul comun (RFC 7748 6.1)", eq(C.x25519(alice, C.x25519Base(bob)),
      "4a5d9d5ba4ce2de1728e3bf480350f25e07e21c947d19e3376f09b3c1e161742"));
    // ChaCha20, Poly1305, AEAD (RFC 8439 2.4.2, 2.5.2, 2.8.2).
    const text = C.utf8("Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, " +
      "sunscreen would be it.");
    const key32 = Uint8Array.from({ length: 32 }, (_, i) => i);
    check("ChaCha20 (RFC 8439 2.4.2)", eq(C.chacha20(key32, 1, h("000000000000004a00000000"), text),
      "6e2e359a2568f98041ba0728dd0d6981e97e7aec1d4360c20a27afccfd9fae0bf91b65c5524733ab8f593dabcd62b3571639d624e65152" +
      "ab8f530c359f0861d807ca0dbf500d6a6156a38e088a22b65e52bc514d16ccf806818ce91ab77937365af90bbf74a35be6b40b8eedf2785e" +
      "42874d"));
    check("Poly1305 (RFC 8439 2.5.2)", eq(C.poly1305(h("85d6be7857556d337f4452fe42d506a80103808afb0db2fd4abff6af4149f51b"),
      C.utf8("Cryptographic Forum Research Group")), "a8061dc1305136c6c22b8baf0c0127a9"));
    const akey = h("808182838485868788898a8b8c8d8e8f909192939495969798999a9b9c9d9e9f");
    const anonce = h("070000004041424344454647"), aad = h("50515253c0c1c2c3c4c5c6c7");
    const sealed = C.seal(akey, anonce, aad, text);
    check("AEAD sigilare (RFC 8439 2.8.2)", eq(sealed,
      "d31a8d34648e60db7b86afbc53ef7ec2a4aded51296e08fea9e2b5a736ee62d63dbea45e8ca9671282fafb69da92728b1a71de0a9e060b29" +
      "05d6a5b67ecd3b3692ddbd7f2d778b8c9803aee328091b58fab324e4fad675945585808b4831d7bc3ff4def08e4b7a9de576d26586cec64b" +
      "61161ae10b594f09e26a7e902ecbd0600691"));
    const back = C.open(akey, anonce, aad, sealed);
    check("AEAD deschidere", back !== null && C.hex(back) === C.hex(text));
    const bad = Uint8Array.from(sealed);
    bad[bad.length - 1] ^= 1;
    check("AEAD refuza un octet schimbat", C.open(akey, anonce, aad, bad) === null);
    bad[bad.length - 1] ^= 1;
    bad[3] ^= 0x80;
    check("AEAD refuza textul schimbat", C.open(akey, anonce, aad, bad) === null);
    // Longer inputs, against tools/remote-client.py (many blocks, a partial last block).
    const long = Uint8Array.from({ length: 1000 }, (_, i) => (i * 7 + 3) & 255);
    check("Poly1305 1000 de octeti (= Python)", eq(C.poly1305(Uint8Array.from({ length: 32 }, (_, i) => 100 + i), long),
      "7a1a9cf93b810aab6c94367b2f2e8035"));
    check("AEAD 1000 de octeti (= Python)", eq(C.sha256(C.seal(key32, new Uint8Array(12), C.utf8("ad"), long)),
      "6ee4cd60f68afe0db5a9ceae43f9d7f78dd8e6e57f84222b3e6491dc48f3a786"));
    // The CYBER-ECRAN vector shared with tools/telecomanda-client.py: fixed scalars and nonces, the record AUTH.
    const rs = Uint8Array.from({ length: 48 }, (_, i) => i + 1);
    const rp = Uint8Array.from({ length: 48 }, (_, i) => 0x80 + i);
    const osHello = new Uint8Array(48);
    osHello.set(C.x25519Base(rs.subarray(0, 32)));
    osHello.set(rs.subarray(32), 32);
    check("salutul OS-ului (= Python)", eq(osHello,
      "07a37cbc142093c8b755dc1b10e86cb426374ad16aa853ed0bdfc0b2b86d1c7c2122232425262728292a2b2c2d2e2f30"));
    const pageHello = new Uint8Array(48);
    pageHello.set(C.x25519Base(rp.subarray(0, 32)));
    pageHello.set(rp.subarray(32), 32);
    const keys = Ecran.derive(C.utf8("cheie-lunga-de-test-0123456789"), rp.subarray(0, 32), osHello, pageHello);
    const canal = new Ecran.Canal(keys);
    const auth = canal.seal(C.utf8("AUTH"));
    check("recordul AUTH (= tools/telecomanda-client.py)", eq(auth, "0014de18ab73acd49e4089c380ac4281cffb14385746"));
    // The other side opens it (the OS's keys are the same two, swapped), then the next records in order.
    const osCanal = new Ecran.Canal({ send: keys.recv, recv: keys.send });
    const [first] = osCanal.openAll(auth);
    check("OS-ul deschide AUTH", first.length === 1 && new TextDecoder().decode(first[0]) === "AUTH");
    const two = canal.seal(new Uint8Array(5000).fill(65));
    const [plains, rest] = osCanal.openAll(two);
    check("recorduri peste 4096 de octeti, deschise in ordine", plains.length === 2 && plains[0].length === 4096 &&
      plains[1].length === 904 && rest.length === 0);
    let refused = false;
    try {
      osCanal.openAll(canal.seal(C.utf8("x")).map((b, i) => (i === 5 ? b ^ 1 : b)));
    } catch (e) {
      refused = true;
    }
    check("record schimbat -> refuzat", refused);
    // The screen hash (= tools/telecomanda-client.py Screen.hash on the same 3x2 screen).
    const copie = new Ecran.Copie();
    copie.w = 3;
    copie.h = 2;
    copie.px = Uint32Array.from([0x00112233, 0xffffff, 0, 1, 0x00abcdef, 0x7f7f7f]);
    check("hash-ul ecranului (= Python)", copie.hash() === "612f0fb2451b2495", copie.hash());
    // Speed: what a full 1280x800 first frame costs to open (~250 KiB of records).
    const fast = new Ecran.Canal(keys), fastOs = new Ecran.Canal({ send: keys.recv, recv: keys.send });
    const t0 = performance.now();
    const big = fast.seal(new Uint8Array(256 * 1024));
    const t1 = performance.now();
    fastOs.openAll(big);
    const t2 = performance.now();
    scrie(`proba-pagina: 256 KiB: sigilat in ${Math.round(t1 - t0)} ms, deschis in ${Math.round(t2 - t1)} ms`);
  }

  function sesiune(param) {
    return new Promise((resolve) => {
      const url = (location.protocol === "https:" ? "wss://" : "ws://") + location.host + "/telefon";
      const ws = new WebSocket(url);
      ws.binaryType = "arraybuffer";
      let cadre = 0, verificat = null, texte = [], terminat = false;
      const gata = (why) => {
        if (terminat) return;
        terminat = true;
        clearTimeout(ceas);
        const asteptat = param.get("asteapta") || "verificat";
        if (asteptat === "gresit") {
          check("cheia gresita e refuzata", /GRESIT/.test(why), why);
        } else if (asteptat === "repornire") {
          // ecran.js answers `gata` itself to TXT REPORNESC; the stand-in OS then closes the link.
          check("OS-ul spune REPORNESC", texte.some((t) => t.startsWith("REPORNESC")), texte.join(" | "));
        } else {
          check("salutul OS-ului (TXT OK)", texte.some((t) => t.startsWith("OK")), texte.join(" | "));
          check("cel putin un cadru", cadre > 0, String(cadre));
          check("copia ecranului = ecranul OS-ului (verifica)", verificat === true, String(verificat));
          if (param.get("raspuns")) {
            check("raspunsul OS-ului la randurile paginii", texte.some((t) => t.includes(param.get("raspuns"))),
              texte.join(" | "));
          }
          scrie(`proba-pagina: ecranul ${ses.copie.w}x${ses.copie.h}, ${cadre} cadre, hash ${ses.copie.hash()}`);
        }
        try { ws.close(); } catch (e) { /* closed */ }
        resolve();
      };
      const ceas = setTimeout(() => gata("timpul a expirat"), Number(param.get("secunde") || 60) * 1000);
      const ses = new Ecran.Sesiune(param.get("cheie") || "", (b) => ws.send(b), {
        text: (t) => {
          texte.push(t);
          scrie("proba-pagina: OS: " + t);
        },
        cadru: () => {
          cadre++;
          if (cadre === 1) {
            for (const r of (param.get("randuri") || "").split("|").filter(Boolean)) ses.rand(r);
            if (param.get("asteapta") !== "repornire") ses.rand("verifica");
          }
        },
        verificat: (bun, n) => {
          verificat = bun;
          scrie(`proba-pagina: verificat cadrul ${n}: ${bun ? "identic" : "DIFERIT"}`);
          setTimeout(() => {
            ses.rand("gata");
            setTimeout(() => gata("gata"), 300);
          }, 500);
        },
        copiere: () => {},
        eroare: (e) => scrie("proba-pagina: eroare: " + e),
        gata: (why) => gata(why),
      });
      ws.onmessage = (e) => ses.primit(new Uint8Array(e.data));
      ws.onclose = () => ses.inchide("legatura s-a inchis");
      ws.onerror = () => scrie("proba-pagina: WebSocket: eroare");
    });
  }

  window.addEventListener("DOMContentLoaded", async () => {
    const param = new URLSearchParams(location.hash.slice(1));
    try {
      vectori();
      if (param.has("sesiune")) await sesiune(param);
    } catch (e) {
      check("fara exceptii", false, e && e.stack ? e.stack.split("\n")[0] : String(e));
    }
    scrie("proba-pagina: " + (ok ? "OK" : "GRESIT"));
    // For the headless run: Firefox quits once its only window closes.
    if (param.has("inchide")) setTimeout(() => window.close(), 300);
  });
})();
