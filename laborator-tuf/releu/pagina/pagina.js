// The phone page (C-198 2.6): the key, the WebSocket to the relay (/telefon on the same address), the screen on a
// canvas, a touch = a click at that place, text and keys, and the buttons. Everything the OS refuses comes back as
// a `TXT` line and is shown under the screen.
"use strict";

(() => {
  const $ = (id) => document.getElementById(id);
  const STORE = "telecomanda.cheie";
  let ses = null, ws = null, ctx = null, desenat = false;

  function stare(text, fel) {
    $("stare").textContent = text;
    $("stare").className = fel || "";
  }

  function mesaj(text) {
    const m = $("mesaje");
    const ora = new Date().toLocaleTimeString("ro-RO", { hour: "2-digit", minute: "2-digit", second: "2-digit" });
    m.textContent = (ora + "  " + text + "\n" + m.textContent).slice(0, 4000);
  }

  function trimite(line) {
    if (!ses || !ses.rand(line)) mesaj("nu sunt conectat");
  }

  // A confirmation code before anything that changes what the workstation does.
  function confirma(ce) {
    const cod = String(1000 + (crypto.getRandomValues(new Uint16Array(1))[0] % 9000));
    const raspuns = window.prompt(`${ce}\nScrie ${cod} ca să confirmi:`);
    return raspuns !== null && raspuns.trim() === cod;
  }

  function deseneaza() {
    desenat = false;
    const c = ses && ses.copie;
    if (!c || !c.w) return;
    const p = $("panza");
    if (p.width !== c.w || p.height !== c.h) {
      p.width = c.w;
      p.height = c.h;
    }
    ctx.putImageData(new ImageData(c.rgba, c.w, c.h), 0, 0);
  }

  function conecteaza() {
    const cheie = $("cheie").value;
    if (!Ecran.Sesiune.cheieBuna(cheie)) {
      stare("cheia trebuie să aibă 16–256 caractere vizibile, fără spații", "rau");
      return;
    }
    if ($("tine").checked) localStorage.setItem(STORE, cheie.trim());
    else localStorage.removeItem(STORE);
    const url = (location.protocol === "https:" ? "wss://" : "ws://") + location.host + "/telefon";
    stare("mă conectez…");
    ws = new WebSocket(url);
    ws.binaryType = "arraybuffer";
    ses = new Ecran.Sesiune(cheie, (b) => ws.readyState === 1 && ws.send(b), {
      text: (t) => {
        // The OS's answers (kernel/src/net/telecomanda.rs), without the `TXT ` in front.
        mesaj(t);
        if (/^OK:/.test(t)) stare("conectat (doar vedere)", "bine");
        if (/^CONTROL OK/.test(t)) stare("conectat, cu control", "bine");
        if (/^VEDERE|^CONTROL OPRIT/.test(t)) stare("conectat (doar vedere)", "bine");
        if (/^CONTROL:/.test(t)) $("r-parola").hidden = false;
        // ecran.js has already answered `gata`: the OS restarts at once.
        if (/^REPORNESC/.test(t)) stare("OS-ul repornește; conectează-te din nou peste un minut", "bine");
      },
      cadru: () => {
        if (!desenat) {
          desenat = true;
          requestAnimationFrame(deseneaza);
        }
      },
      verificat: (ok, n) => mesaj(ok ? `cadrul ${n}: copia e identică cu ecranul OS-ului` : `cadrul ${n}: copia DIFERĂ`),
      copiere: (t) => mesaj("memoria de copiere a OS-ului: " + t),
      eroare: (e) => mesaj("eroare: " + e),
      gata: (why) => {
        stare("deconectat: " + why, "rau");
        try { ws.close(); } catch (e) { /* already closed */ }
      },
    });
    ws.onopen = () => {
      $("intrare").style.display = "none";
      $("ecran").style.display = "block";
      stare("legat la releu, aștept OS-ul…");
    };
    ws.onmessage = (e) => ses.primit(new Uint8Array(e.data));
    ws.onerror = () => stare("releul nu răspunde (OS-ul nu e legat sau altă sesiune merge)", "rau");
    ws.onclose = () => {
      ses.inchide("legătura s-a închis");
      $("intrare").style.display = "";
      $("ecran").style.display = "none";
    };
  }

  // A touch or click on the canvas -> `atingere x y` in the OS's pixels.
  function atingere(ev) {
    const c = ses && ses.copie;
    if (!c || !c.w) return;
    const r = $("panza").getBoundingClientRect();
    const x = Math.max(0, Math.min(c.w - 1, Math.round(((ev.clientX - r.left) / r.width) * c.w)));
    const y = Math.max(0, Math.min(c.h - 1, Math.round(((ev.clientY - r.top) / r.height) * c.h)));
    trimite(`atingere ${x} ${y}`);
  }

  // Keys the OS knows by name (kernel/src/net/telecomanda.rs, key_named).
  const TASTE = [["Enter", "↵"], ["Backspace", "⌫"], ["Tab", "⇥"], ["Esc", "Esc"], ["Stanga", "←"], ["Sus", "↑"],
                 ["Jos", "↓"], ["Dreapta", "→"], ["Home", "⇤"], ["End", "⇥|"], ["Delete", "Del"], ["F1", "F1"]];
  const DIN_TASTATURA = { Enter: "Enter", Backspace: "Backspace", Tab: "Tab", Escape: "Esc", ArrowLeft: "Stanga",
                          ArrowRight: "Dreapta", ArrowUp: "Sus", ArrowDown: "Jos", Home: "Home", End: "End",
                          Delete: "Delete", F1: "F1", " ": "Spatiu" };

  function tastaFizica(ev) {
    if (!ses || ev.target.tagName === "INPUT") return;
    let nume = DIN_TASTATURA[ev.key];
    if (!nume && ev.ctrlKey && /^[a-z]$/.test(ev.key)) nume = "Ctrl-" + ev.key;
    else if (!nume && ev.key.length === 1 && !ev.ctrlKey && !ev.metaKey) nume = ev.key;
    if (!nume) return;
    ev.preventDefault();
    trimite("tasta " + nume);
  }

  function scrie() {
    const t = $("text").value.replace(/[\r\n\t]/g, " ");
    // The OS takes at most 200 characters a message.
    for (let i = 0; i < t.length; i += 200) trimite("text " + t.slice(i, i + 200));
    $("text").value = "";
  }

  window.addEventListener("DOMContentLoaded", () => {
    ctx = $("panza").getContext("2d");
    const tinuta = localStorage.getItem(STORE);
    if (tinuta) {
      $("cheie").value = tinuta;
      $("tine").checked = true;
    }
    $("conecteaza").onclick = conecteaza;
    $("cheie").onkeydown = (e) => e.key === "Enter" && conecteaza();
    $("panza").addEventListener("click", atingere);
    $("b-control").onclick = () => trimite("control");
    $("b-parola").onclick = () => {
      trimite("parola " + $("parola").value.trim());
      $("parola").value = "";
      $("r-parola").hidden = true;
    };
    $("b-vedere").onclick = () => trimite("vedere");
    $("b-verifica").onclick = () => trimite("verifica");
    $("b-gata").onclick = () => trimite("gata");
    $("b-text").onclick = scrie;
    $("text").onkeydown = (e) => {
      if (e.key === "Enter") {
        e.preventDefault();
        if ($("text").value) scrie();
        else trimite("tasta Enter");
      }
    };
    $("b-stare").onclick = () => trimite("stare");
    $("b-reporneste").onclick = () => {
      if (confirma("Repornești calculatorul OS-ului? (doar cu control și placa liberă)")) trimite("reporneste");
      else mesaj("NU repornesc (codul nu s-a potrivit)");
    };
    $("b-antrenare").onclick = () => {
      if (confirma("Oprești antrenarea de pe placă (ca Esc)?")) trimite("opreste-antrenarea");
      else mesaj("antrenarea NU a fost oprită (codul nu s-a potrivit)");
    };
    for (const [nume, semn] of TASTE) {
      const b = document.createElement("button");
      b.textContent = semn;
      b.title = nume;
      b.onclick = () => trimite("tasta " + nume);
      $("taste").appendChild(b);
    }
    document.addEventListener("keydown", tastaFizica);
  });
})();
