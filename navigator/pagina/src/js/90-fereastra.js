// The window: timers, location, navigator, console, the hooks called by bridge.rs.

const startTime = hNow();
function performanceNow() { return hNow() - startTime; }

class DOMRectReadOnly {
  constructor(x = 0, y = 0, width = 0, height = 0) { brand(this, { x: +x, y: +y, w: +width, h: +height }); }
  static fromRect(r) { const d = dict(r); return new this(d.x, d.y, d.width, d.height); }
  get x() { return S(this).x; } get y() { return S(this).y; } get width() { return S(this).w; } get height() { return S(this).h; }
  get top() { const s = S(this); return Math.min(s.y, s.y + s.h); } get bottom() { const s = S(this); return Math.max(s.y, s.y + s.h); }
  get left() { const s = S(this); return Math.min(s.x, s.x + s.w); } get right() { const s = S(this); return Math.max(s.x, s.x + s.w); }
  toJSON() { const { x, y, width, height, top, right, bottom, left } = this; return { x, y, width, height, top, right, bottom, left }; }
}
idl(DOMRectReadOnly);
class DOMRect extends DOMRectReadOnly {
  get x() { return S(this).x; } set x(v) { S(this).x = +v; } get y() { return S(this).y; } set y(v) { S(this).y = +v; }
  get width() { return S(this).w; } set width(v) { S(this).w = +v; } get height() { return S(this).h; } set height(v) { S(this).h = +v; }
}
idl(DOMRect);

// ---- timers

const timers = new Map();
let timerId = 0;
function addTimer(f, delay, repeat, args, nested = 0) {
  const id = ++timerId;
  let ms = +delay;
  if (!(ms > 0)) ms = 0;
  if (nested > 5 && ms < 4) ms = 4;
  timers.set(id, { id, f, ms, repeat, args, at: hNow() + ms, nested });
  return id;
}
let nesting = 0;
const handlerArg = (f) => (typeof f === 'function' ? f : str(f));
function nextTimer() {
  let best = null;
  for (const t of timers.values()) if (best === null || t.at < best.at || (t.at === best.at && t.id < best.id)) best = t;
  return best;
}
function runTimer() {
  const t = nextTimer(), now = hNow();
  if (t === null || t.at > now) return false;
  if (t.repeat) { t.nested++; t.at = now + Math.max(t.ms, t.nested > 5 ? 4 : 0); } else timers.delete(t.id);
  nesting = t.nested + 1;
  try {
    if (typeof t.f === 'function') rApply(t.f, globalThis, t.frame ? [performanceNow()] : t.args);
    else (0, eval)(t.f);
  } catch (x) { reportException(x); } finally { nesting = 0; }
  return true;
}

// ---- storage for one page: kept in memory until the network lot (B5)

class Storage {
  constructor() { illegal(); }
  get length() { return S(this).map.size; }
  key(i) { need(arguments, 1); return [...S(this).map.keys()][i >>> 0] ?? null; }
  getItem(k) { need(arguments, 1); return S(this).map.get(str(k)) ?? null; }
  setItem(k, v) { need(arguments, 2); S(this).map.set(str(k), str(v)); }
  removeItem(k) { need(arguments, 1); S(this).map.delete(str(k)); }
  clear() { S(this).map.clear(); }
}
idl(Storage);
const storageHandler = listHandler({
  items: () => [], named: (s, k) => s.map.get(k), names: (s) => [...s.map.keys()], setNamed: (s, k, v) => s.map.set(k, str(v)), deleteNamed: (s, k) => s.map.delete(k),
});
storageHandler.get = (t, k, r) => (typeof k !== 'string' || k in t ? rGet(t, k, r) : S(t).map.get(k));
storageHandler.set = (t, k, v, r) => { if (typeof k !== 'string') return rSet(t, k, v); S(t).map.set(k, str(v)); return true; };
const newStorage = () => makeList(Storage.prototype, storageHandler, { map: new Map() });
const localStore = newStorage(), sessionStore = newStorage();
const cookies = new Map();
const cookieText = () => [...cookies].map(([k, v]) => (k ? `${k}=${v}` : v)).join('; ');
function setCookie(text) {
  const [pair, ...attrs] = text.split(';'), i = pair.indexOf('=');
  const k = i < 0 ? '' : pair.slice(0, i).trim(), v = (i < 0 ? pair : pair.slice(i + 1)).trim();
  let gone = false;
  for (const a of attrs) {
    const [n, x = ''] = a.split('=').map((t) => t.trim());
    if (lower(n) === 'max-age' && parseInt(x, 10) <= 0) gone = true;
    if (lower(n) === 'expires' && Date.parse(x) <= hNow()) gone = true;
  }
  if (gone) cookies.delete(k); else cookies.set(k, v);
}

// ---- location, history, navigator, screen

const urlParts = () => /^([a-z][a-z0-9+.-]*:)(?:\/\/([^/?#]*))?([^?#]*)(\?[^#]*)?(#.*)?$/i.exec(S(document).url) ?? ['', '', '', '', '', ''];
class Location {
  constructor() { illegal(); }
  get href() { S(this); return S(document).url; }
  set href(v) { S(this); navigate(str(v)); }
  get origin() { const m = urlParts(); return m[2] === undefined ? 'null' : `${m[1]}//${m[2]}`; }
  get protocol() { return urlParts()[1]; } get host() { return urlParts()[2] ?? ''; } get hostname() { return (urlParts()[2] ?? '').replace(/:\d+$/, ''); }
  get port() { return /:(\d+)$/.exec(urlParts()[2] ?? '')?.[1] ?? ''; } get pathname() { return urlParts()[3]; }
  get search() { const x = urlParts()[4] ?? ''; return x === '?' ? '' : x; }
  get hash() { const x = urlParts()[5] ?? ''; return x === '#' ? '' : x; }
  set hash(v) { const t = str(v); navigate(t.startsWith('#') ? t : `#${t}`); }
  assign(u) { need(arguments, 1); navigate(str(u)); }
  replace(u) { need(arguments, 1); navigate(str(u)); }
  reload() { S(this); }
  toString() { return this.href; }
}
idl(Location);
const location = brand(oCreate(Location.prototype), {});
/** Only moves inside the page work until the network lot (B4 / B5). */
function navigate(v) {
  const doc = S(document), old = doc.url, u = hResolve(v, baseUrl(doc));
  if (u === null) fail('SyntaxError', `'${v}' is not a valid address`);
  if (u.split('#')[0] !== old.split('#')[0] || !u.includes('#')) return;
  if (u === old) return;
  doc.url = u;
  addTimer(() => dispatch(S(globalThis), globalThis, makeEvent(HashChangeEvent, 'hashchange', { oldURL: old, newURL: u })), 0, false, []);
}
function followLink(a) { if (a.href !== '') navigate(a.href); }
class History {
  constructor() { illegal(); }
  get length() { S(this); return 1; }
  get state() { return S(this).state; }
  get scrollRestoration() { return S(this).restoration; } set scrollRestoration(v) { S(this).restoration = str(v); }
  pushState(state, unused, url) { need(arguments, 2); S(this).state = state; changeUrl(url); }
  replaceState(state, unused, url) { need(arguments, 2); S(this).state = state; changeUrl(url); }
  back() { S(this); } forward() { S(this); } go() { S(this); }
}
idl(History);
function changeUrl(url) {
  if (url === undefined || url === null) return;
  const doc = S(document), u = hResolve(str(url), baseUrl(doc));
  if (u === null || /^[^/]*\/\/[^/]*/.exec(u)?.[0] !== /^[^/]*\/\/[^/]*/.exec(doc.url)?.[0]) fail('SecurityError', 'The address belongs to another site');
  doc.url = u;
}
class Navigator {
  constructor() { illegal(); }
  get userAgent() { return 'Mozilla/5.0 (CyberUniverse; x86_64) CyberWeb/1.0'; }
  get appVersion() { return '5.0 (CyberUniverse; x86_64) CyberWeb/1.0'; }
  get appName() { return 'Netscape'; } get appCodeName() { return 'Mozilla'; } get product() { return 'Gecko'; } get productSub() { return '20030107'; }
  get platform() { return 'CyberUniverse x86_64'; } get vendor() { return ''; } get vendorSub() { return ''; }
  get language() { return 'ro-RO'; } get languages() { return S(this).languages; }
  get onLine() { return true; } get cookieEnabled() { return true; } get hardwareConcurrency() { return 4; } get maxTouchPoints() { return 0; } get webdriver() { return false; }
  get pdfViewerEnabled() { return false; } get doNotTrack() { return null; }
  javaEnabled() { return false; } sendBeacon() { return false; }
}
idl(Navigator);

// ---- console

const inspect = (v, depth = 0) => {
  if (typeof v === 'string') return depth ? JSON.stringify(v) : v;
  if (typeof v === 'function') return `[function ${v.name}]`;
  if (typeof v !== 'object' || v === null) return String(v);
  try {
    if (branded(v)) { const s = S(v); if (s.exception) return `${s.name}: ${s.message}`; return s.k === ELEMENT ? `<${s.local}>` : Object.prototype.toString.call(v); }
    if (v instanceof Error) return `${v.name}: ${v.message}`;
    if (depth > 2) return Array.isArray(v) ? '[…]' : '{…}';
    if (Array.isArray(v)) return `[${v.slice(0, 100).map((x) => inspect(x, depth + 1)).join(', ')}]`;
    return `{${Object.keys(v).slice(0, 50).map((k) => `${k}: ${inspect(v[k], depth + 1)}`).join(', ')}}`;
  } catch { return '[object]'; }
};
const counts = new Map(), clocks = new Map();
const print = (...a) => hLog(a.map((x) => inspect(x)).join(' '));
const console = {
  log: print, info: print, warn: print, error: print, debug: print, trace: print, dir: print, dirxml: print, table: print, group: print, groupCollapsed: print, groupEnd() {}, clear() {},
  assert(ok, ...a) { if (!ok) print('Assertion failed:', ...a); },
  count(k = 'default') { const n = (counts.get(str(k)) ?? 0) + 1; counts.set(str(k), n); print(`${str(k)}: ${n}`); }, countReset(k = 'default') { counts.delete(str(k)); },
  time(k = 'default') { clocks.set(str(k), hNow()); }, timeLog(k = 'default') { print(`${str(k)}: ${hNow() - clocks.get(str(k))} ms`); }, timeEnd(k = 'default') { this.timeLog(k); clocks.delete(str(k)); },
};
oDefine(console, Symbol.toStringTag, { value: 'console', configurable: true });

// ---- the global object

const document = wrap(0);
{
  const s = S(document);
  s.url = hUrl();
  s.view = globalThis;
  s.readyState = 'loading';
  if (!hIsHtml(0)) { oSetProto(document, XMLDocument.prototype); s.contentType = 'application/xhtml+xml'; }
}
class Window extends EventTarget { constructor() { illegal(); } }
idl(Window);
{
  // The named properties object stands between Window.prototype and EventTarget.prototype (HTML 7.2.2.3).
  const named = new Proxy(oCreate(EventTarget.prototype), {
    get(t, k, r) { if (typeof k === 'string' && !(k in t)) { const v = namedOnWindow(k); if (v !== undefined) return v; } return rGet(t, k, r); },
    has(t, k) { return k in t || (typeof k === 'string' && namedOnWindow(k) !== undefined); },
    getOwnPropertyDescriptor(t, k) {
      const d = oGetDesc(t, k);
      if (d || typeof k !== 'string' || k in t) return d;
      const v = namedOnWindow(k);
      return v === undefined ? undefined : { value: v, writable: true, enumerable: false, configurable: true };
    },
    defineProperty() { return false; }, deleteProperty() { return false; }, preventExtensions() { return false; },
  });
  oSetProto(Window.prototype, named);
}
const NAMED_TAGS = new Set(['embed', 'form', 'frameset', 'img', 'object']);
function namedOnWindow(k) {
  if (k === '') return undefined;
  const d = S(document).id, l = hByAttr(d, 'id', k, true), m = hByAttr(d, 'name', k, true).filter((id) => NAMED_TAGS.has(hName(id)[2]) && !l.includes(id));
  if (l.length + m.length === 0) return undefined;
  return l.length + m.length === 1 ? wrap(l[0] ?? m[0]) : collection(() => [...l, ...m]);
}
oSetProto(globalThis, Window.prototype);
brand(globalThis, { listeners: null });
{
  const media = (q) => { const m = brand(oCreate(EventTarget.prototype), { listeners: null }); Object.assign(m, { media: str(q), matches: matchMedia(str(q)), addListener() {}, removeListener() {}, onchange: null }); return m; };
  const matchMedia = (q) => {
    const [w, h] = hViewport();
    return q.split(',').some((part) => lower(part).split(/\band\b/).every((c) => {
      c = c.trim();
      let m;
      if (c === '' || c === 'all' || c === 'screen' || c === 'only screen') return true;
      if ((m = /^\((min|max)-(width|height):\s*([\d.]+)(px|em|rem)\)$/.exec(c))) { const v = m[3] * (m[4] === 'px' ? 1 : 16), x = m[2] === 'width' ? w : h; return m[1] === 'min' ? x >= v : x <= v; }
      if (c === '(orientation: landscape)') return w >= h;
      if (c === '(orientation: portrait)') return w < h;
      return c === '(prefers-color-scheme: light)' || c === '(hover: hover)' || c === '(pointer: fine)';
    }));
  };
  const performance = brand(oCreate(EventTarget.prototype), { listeners: null });
  Object.assign(performance, { now: performanceNow, timeOrigin: startTime, mark() {}, measure() {}, clearMarks() {}, clearMeasures() {}, getEntries: () => [], getEntriesByName: () => [], getEntriesByType: () => [], toJSON: () => ({ timeOrigin: startTime }) });
  const history = brand(oCreate(History.prototype), { state: null, restoration: 'auto' });
  const navigator = brand(oCreate(Navigator.prototype), { languages: Object.freeze(['ro-RO', 'ro', 'en']) });
  const screen = { get width() { return hViewport()[0]; }, get height() { return hViewport()[1]; }, get availWidth() { return hViewport()[0]; }, get availHeight() { return hViewport()[1]; }, colorDepth: 24, pixelDepth: 24, availLeft: 0, availTop: 0 };
  const computed = new Map();
  const bar = { visible: true };
  const functions = {
    setTimeout(f, ms = 0, ...args) { need(arguments, 1); return addTimer(handlerArg(f), ms, false, args, nesting); },
    setInterval(f, ms = 0, ...args) { need(arguments, 1); return addTimer(handlerArg(f), ms, true, args, nesting); },
    clearTimeout(id = 0) { timers.delete(id | 0); },
    clearInterval(id = 0) { timers.delete(id | 0); },
    requestAnimationFrame(f) { need(arguments, 1); if (typeof f !== 'function') throw new TypeError('not a function'); const id = addTimer(f, 16, false, []); timers.get(id).frame = true; return id; },
    cancelAnimationFrame(id) { timers.delete(id | 0); },
    requestIdleCallback(f) { need(arguments, 1); return addTimer(() => f({ didTimeout: false, timeRemaining: () => 10 }), 1, false, []); },
    cancelIdleCallback(id) { timers.delete(id | 0); },
    queueMicrotask(f) { need(arguments, 1); if (typeof f !== 'function') throw new TypeError('not a function'); microtask(() => { try { f(); } catch (x) { reportException(x); } }); },
    reportError(e) { need(arguments, 1); reportException(e); },
    getComputedStyle(el) { need(arguments, 1); const s = E(el); if (!computed.has(s)) computed.set(s, styleObject({ computed: s })); return computed.get(s); },
    getSelection() { return selection; },
    matchMedia(q) { need(arguments, 1); return media(q); },
    alert(t) { hLog(`[alert] ${t === undefined ? '' : str(t)}`); }, confirm() { return false; }, prompt() { return null; },
    scroll(x, y) { scrollPage(x, y, false); }, scrollTo(x, y) { scrollPage(x, y, false); }, scrollBy(x, y) { scrollPage(x, y, true); },
    focus() {}, blur() {}, close() {}, stop() {}, print() {}, open() { return null; },
    postMessage(message, target) { need(arguments, 1); addTimer(() => dispatch(S(globalThis), globalThis, makeEvent(MessageEvent, 'message', { data: message, origin: location.origin, source: globalThis })), 0, false, []); },
    btoa(text) { need(arguments, 1); const t = str(text); for (let i = 0; i < t.length; i++) if (t.charCodeAt(i) > 255) fail('InvalidCharacterError', 'Only Latin-1 text'); return Uint8Array.from(t, (c) => c.charCodeAt(0)).toBase64(); },
    atob(text) {
      need(arguments, 1);
      let t = str(text).replace(/[\t\n\f\r ]+/g, '');
      if (t.length % 4 === 0) t = t.replace(/==?$/, '');
      if (t.length % 4 === 1 || /[^A-Za-z0-9+/]/.test(t)) fail('InvalidCharacterError', 'Not base64');
      let out = '';
      for (const b of Uint8Array.fromBase64(t)) out += String.fromCharCode(b);
      return out;
    },
  };
  const scrollPage = (x, y, by) => {
    const [a, b] = hScroll(null);
    let [l, t] = typeof x === 'object' && x !== null ? [x.left, x.top] : [x, y];
    l = l === undefined ? (by ? 0 : a) : +l || 0; t = t === undefined ? (by ? 0 : b) : +t || 0;
    hSetScroll(null, by ? a + l : l, by ? b + t : t);
  };
  for (const k in functions) oDefine(globalThis, k, { value: functions[k], writable: true, enumerable: true, configurable: true });
  const fixed = { window: globalThis, document, location, top: globalThis };
  for (const k in fixed) oDefine(globalThis, k, { get: () => fixed[k], set: k === 'location' ? (v) => { location.href = v; } : undefined, enumerable: true, configurable: false });
  const replaceable = {
    self: () => globalThis, parent: () => globalThis, frames: () => globalThis, length: () => 0, event: () => currentEvent, performance: () => performance, screen: () => screen,
    innerWidth: () => hViewport()[0], innerHeight: () => hViewport()[1], outerWidth: () => hViewport()[0], outerHeight: () => hViewport()[1], devicePixelRatio: () => 1,
    scrollX: () => hScroll(null)[0], scrollY: () => hScroll(null)[1], pageXOffset: () => hScroll(null)[0], pageYOffset: () => hScroll(null)[1], screenX: () => 0, screenY: () => 0,
    screenLeft: () => 0, screenTop: () => 0, locationbar: () => bar, menubar: () => bar, personalbar: () => bar, scrollbars: () => bar, statusbar: () => bar, toolbar: () => bar, origin: () => location.origin,
  };
  for (const k in replaceable) {
    oDefine(globalThis, k, { get: replaceable[k], set(v) { oDefine(globalThis, k, { value: v, writable: true, enumerable: true, configurable: true }); }, enumerable: true, configurable: true });
  }
  let opener = null, windowName = '', status = '';
  const plain = {
    history: [() => history], navigator: [() => navigator], clientInformation: [() => navigator], customElements: [() => registry], localStorage: [() => localStore], sessionStorage: [() => sessionStore],
    frameElement: [() => null], closed: [() => false], isSecureContext: [() => /^(https|file):/.test(S(document).url)], opener: [() => opener, (v) => { opener = v; }], name: [() => windowName, (v) => { windowName = str(v); }],
    status: [() => status, (v) => { status = str(v); }], crossOriginIsolated: [() => false],
  };
  for (const k in plain) oDefine(globalThis, k, { get: plain[k][0], set: plain[k][1], enumerable: true, configurable: true });
  const registry = brand(oCreate(CustomElementRegistry.prototype), {});
  oDefine(globalThis, 'console', { value: console, writable: true, configurable: true });
}
handlerAccessors(globalThis, [...GLOBAL_HANDLERS, ...WINDOW_HANDLERS]);

const constructorFor = (name, X, tag) => {
  const f = { [name](...args) { if (!new.target) throw new TypeError(`${name} needs 'new'`); return X(args); } }[name];
  const ctor = new Proxy(function () {}, { construct: (_, args) => X(args), get: (t, k) => (k === 'name' ? name : k === 'prototype' ? htmlClasses[tag].prototype : rGet(t, k)) });
  oDefine(globalThis, name, { value: ctor, writable: true, configurable: true });
  return f;
};
constructorFor('Image', ([w, h]) => { const e = document.createElement('img'); if (w !== undefined) e.width = w; if (h !== undefined) e.height = h; return e; }, 'img');
constructorFor('Audio', ([src]) => { const e = document.createElement('audio'); e.setAttribute('preload', 'auto'); if (src !== undefined) e.src = src; return e; }, 'audio');
constructorFor('Option', ([text = '', value, defaultSelected = false, selected = false]) => {
  const e = document.createElement('option');
  if (text !== '') e.appendChild(document.createTextNode(text));
  if (value !== undefined) e.setAttribute('value', value);
  if (defaultSelected) e.setAttribute('selected', '');
  e.selected = selected;
  return e;
}, 'option');

// ---- hooks

const fireOn = (target, type, init) => dispatch(S(target), target, makeEvent(Event, type, init));
hOn('prepare', (id) => { version++; return prepareScript(S(wrap(id))); });
hOn('scriptStart', (id) => { version++; S(document).currentScript = id === null ? null : wrap(id); S(document).writePoint = null; });
hOn('scriptEnd', (id, ok, external) => { S(document).currentScript = null; if (external) fireOn(wrap(id), ok ? 'load' : 'error'); });
hOn('nextScript', () => waitingScripts.shift());
hOn('error', (message, value, known) => reportException(known ? value : new SyntaxError(message.replace(/^SyntaxError: /, ''))));
hOn('runTimer', runTimer);
hOn('nextTimer', () => { const t = nextTimer(); return t === null ? null : Math.max(0, t.at - hNow()); });
hOn('state', (state) => {
  const d = S(document);
  version++;
  if (state === 'interactive') {
    // Handlers and other attributes written in the page.
    for (const id of hElements(d.id)) { const a = hAttrs(id); for (let i = 0; i < a.length; i += 4) if (a[i] === null && a[i + 2].startsWith('on')) { parsedAttributes(S(wrap(id))); break; } }
    d.readyState = 'interactive';
    fireOn(document, 'readystatechange');
  } else if (state === 'loaded') fireOn(document, 'DOMContentLoaded', { bubbles: true });
  else {
    d.readyState = 'complete';
    fireOn(document, 'readystatechange');
    const e = makeEvent(Event, 'load');
    dispatch(S(globalThis), globalThis, e, document);
    fireOn(globalThis, 'pageshow');
  }
});
