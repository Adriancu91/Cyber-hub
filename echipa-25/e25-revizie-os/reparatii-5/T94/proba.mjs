// Trecerea 94: formele vechi și noi din preludiul cyber_pagina (P6-766) dau aceleași descrieri?
// `put` de mai jos e citirea mea a lui `vm::put` (js/src/vm.rs, P6-766): câmpurile `undefined` lipsesc din descriere.
const gd = Object.getOwnPropertyDescriptor, def = Object.defineProperty;
function put(o, k, v, w, e, c) {
  if (typeof o !== 'object' && typeof o !== 'function' || o === null) throw new TypeError('non-object');
  const d = { value: v };
  if (w !== undefined) d.writable = !!w;
  if (e !== undefined) d.enumerable = !!e;
  if (c !== undefined) d.configurable = !!c;
  return def(o, k, d);
}
const show = (o, k) => { const d = gd(o, k); return d ? JSON.stringify({ ...d, get: typeof d.get, set: typeof d.set }) : 'lipsă'; };
const starts = {
  gol: () => ({}),
  accesorVechi: () => def({}, 'k', { get() { return 1; }, enumerable: false, configurable: true }),
  valoareVeche: () => def({}, 'k', { value: 0, writable: true, enumerable: false, configurable: true }),
  neconfigurabil: () => def({}, 'k', { value: 0, writable: false, enumerable: false, configurable: false }),
};
const run = (f, start) => { const o = start(); try { f(o); return show(o, 'k'); } catch (e) { return 'arunca ' + e.constructor.name; } };
const pairs = {
  'F1 getter':        [o => def(o, 'k', { ...gd({ get k() { return 1; } }, 'k'), enumerable: true, configurable: true }), o => def(o, 'k', gd({ get k() { return 1; } }, 'k'))],
  'F1 getter+setter': [o => def(o, 'k', { ...gd({ get k() { return 1; }, set k(v) {} }, 'k'), enumerable: true, configurable: true }), o => def(o, 'k', gd({ get k() { return 1; }, set k(v) {} }, 'k'))],
  'F1 doar enumerable': [o => def(o, 'k', { ...gd({ get k() { return 1; } }, 'k'), enumerable: true }), o => def(o, 'k', gd({ get k() { return 1; } }, 'k'))],
  'F2 constanta':     [o => def(o, 'k', { value: 7, enumerable: true }), o => put(o, 'k', 7, undefined, true, undefined)],
  'F2 toStringTag':   [o => def(o, 'k', { value: 'N', configurable: true }), o => put(o, 'k', 'N', undefined, undefined, true)],
  'F2 expose':        [o => def(o, 'k', { value: 'C', writable: true, configurable: true }), o => put(o, 'k', 'C', true, undefined, true)],
};
let n = 0, bad = 0;
for (const [name, [vechi, nou]] of Object.entries(pairs)) for (const [s, start] of Object.entries(starts)) {
  const a = run(vechi, start), b = run(nou, start); n++;
  const ok = a === b; if (!ok) bad++;
  console.log(`${ok ? 'la fel ' : 'DIFERIT'} · ${name} · pornire ${s} · ${a}${ok ? '' : ' ≠ ' + b}`);
}
console.log(`cazuri ${n}, diferite ${bad}`);
