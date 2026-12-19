// "View transitions" (CSS View Transitions 1 and 2): a page asks for a smooth passage from one state to another. The changes of the page
// are made as it asks, in the order the standard says; the pictures of before and after are not drawn (the page engine has none), so the
// passage itself lasts only as long as the animations that the page puts on it by itself.

class ViewTransitionTypeSet {
  constructor() { illegal(); }
  get size() { return S(this).set.size; }
  add(value) { if (arguments.length < 1) few(1, arguments.length); S(this).set.add(str(value)); return this; }
  delete(value) { if (arguments.length < 1) few(1, arguments.length); return S(this).set.delete(str(value)); }
  clear() { S(this).set.clear(); }
  has(value) { if (arguments.length < 1) few(1, arguments.length); return S(this).set.has(str(value)); }
  keys() { return S(this).set.values(); } values() { return S(this).set.values(); } entries() { return S(this).set.entries(); }
  forEach(callback, self = undefined) { if (arguments.length < 1) few(1, arguments.length); for (const v of S(this).set) rApply(callback, self, [v, v, this]); }
}
oDefine(ViewTransitionTypeSet.prototype, Symbol.iterator, { value: ViewTransitionTypeSet.prototype.values, writable: true, configurable: true });
idl(ViewTransitionTypeSet);

const promisedBy = (o, k) => { try { return S(o)[k].promise; } catch (x) { return Promise.reject(x); } };
class ViewTransition {
  constructor() { illegal(); }
  get updateCallbackDone() { return promisedBy(this, 'updated'); }
  get ready() { return promisedBy(this, 'ready'); }
  get finished() { return promisedBy(this, 'finished'); }
  get types() { return S(this).types; }
  get transitionRoot() { return S(this).root; }
  skipTransition() { const t = S(this); if (t.phase !== 'done') skipView(t, newError('AbortError', 'The transition was skipped')); }
  waitUntil(promise) { if (arguments.length < 1) few(1, arguments.length); const t = S(this); if (t.phase === 'done') fail('InvalidStateError', 'The transition is over'); t.waits++; const end = () => { t.waits--; }; Promise.resolve(promise).then(end, end); }
}
idl(ViewTransition);
const newError = (name, text) => { try { fail(name, text); } catch (x) { return x; } };
const quietly = (p) => { p.catch(() => {}); };
/** "Skip the view transition": the page is still changed, only nothing is seen of the passage. */
function skipView(t, reason) {
  if (t.phase === 'done') return;
  if (!t.called) addTimer(() => updateView(t), 0, false, []);
  if (t.d.viewing === t) t.d.viewing = null;
  t.phase = 'done';
  t.ready.reject(reason);
  // The end is when the page has been changed.
  const end = ([bad, x]) => { if (bad) { quietly(t.finished.promise); t.finished.reject(x); } else t.finished.resolve(); };
  if (t.result) end(t.result); else t.after = end;
}
/** "Call the update callback". */
function updateView(t) {
  if (t.called) return;
  t.called = true;
  let done;
  if (t.update === null) done = Promise.resolve(); else { try { done = Promise.resolve(rApply(t.update, undefined, [])); } catch (x) { done = Promise.reject(x); } }
  // (A change that does not end in four seconds is not waited for.)
  const late = addTimer(() => { if (t.phase !== 'done') skipView(t, newError('TimeoutError', 'The page has not changed in four seconds')); }, 4000, false, []);
  done.then(() => {
    timers.delete(late);
    t.updated.resolve(); t.result = [false]; t.after?.(t.result);
    if (t.phase === 'done') return;
    activateView(t);
  }, (x) => {
    timers.delete(late);
    t.updated.reject(x); t.result = [true, x]; t.after?.(t.result);
    if (t.phase === 'done') return;
    quietly(t.ready.promise);
    skipView(t, x);
  });
}
function activateView(t) {
  if (t.phase === 'done') return;
  if (visibilityOf(t.d) === 'hidden') { skipView(t, newError('InvalidStateError', 'The page is not seen')); return; }
  t.phase = 'animating';
  t.ready.resolve();
  const look = () => {
    if (t.phase === 'done') return;
    if (S(win).dead) return;
    const busy = t.waits > 0 || t.d.self.getAnimations().some((a) => (a.playState === 'running' || a.playState === 'paused' || a.pending) && /^::view-transition/.test(a.effect?.pseudoElement ?? ''));
    if (busy) { addTimer(() => beforeFrame(look), 0, false, []); return; }
    t.phase = 'done';
    if (t.d.viewing === t) t.d.viewing = null;
    t.finished.resolve();
  };
  addTimer(() => beforeFrame(look), 0, false, []);
}
function startView(d, root, options) {
  let update = null, types = [];
  if (typeof options === 'function') update = options; else if (options !== undefined && options !== null) {
    if (typeof options !== 'object') throw new TypeError('not a function');
    const o = dict(options);
    if (o.update !== undefined && o.update !== null) { if (typeof o.update !== 'function') throw new TypeError('`update` is not a function'); update = o.update; }
    if (o.types !== undefined && o.types !== null) types = Array.from(o.types, str);
  }
  const t = { d, root, update, called: false, phase: 'waiting', waits: 0, updated: Promise.withResolvers(), ready: Promise.withResolvers(), finished: Promise.withResolvers(), types: brand(oCreate(ViewTransitionTypeSet.prototype), { set: new Set(types) }) };
  t.self = brand(oCreate(ViewTransition.prototype), t);
  if (!alive_(d) || visibilityOf(d) === 'hidden') { skipView(t, newError('InvalidStateError', 'The page is not seen')); return t.self; }
  if (d.viewing) skipView(d.viewing, newError('AbortError', 'Another transition has begun'));
  d.viewing = t;
  // (The picture of before is taken when the next frame is drawn; then the page changes.)
  beforeFrame(() => { if (t.phase === 'waiting') addTimer(() => updateView(t), 0, false, []); });
  return t.self;
}
/** The window has another size: the passage ends at once. */
S(win).api.viewResized = () => { const t = S(document).viewing; if (t) skipView(t, newError('InvalidStateError', 'The window has another size')); };
member(Document, {
  startViewTransition(callbackOptions = undefined) { const d = D(this); return startView(d, d.self.documentElement, callbackOptions); },
  get activeViewTransition() { return D(this).viewing?.self ?? null; },
});
eventClass('PageRevealEvent', Event, [['viewTransition', 'any', null]]);
eventClass('PageSwapEvent', Event, [['activation', 'any', null], ['viewTransition', 'any', null]]);
/** The page is drawn for the first time (or again, when the user comes back to it): `pagereveal`. */
S(win).api.revealed = () => { if (S(win).dead || S(win).worker || S(document).revealed === true) return; S(document).revealed = true; if (S(win).listeners?.length || win.onpagereveal) dispatch(S(win), win, makeEvent(win.PageRevealEvent, 'pagereveal', {})); };
