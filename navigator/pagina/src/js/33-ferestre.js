// What opens over the page: popovers (HTML 6.12), dialogs (4.11.4), the buttons that command them (`popovertarget`, `commandfor`),
// the "top layer" (Fullscreen 2), the `inert` attribute.

/** The top layer of the document of `s`: elements shown over everything else, the last one on top. The page engine is told. */
function topLayer(s, add) {
  const d = docState(s), l = (d.topLayer ??= []), i = l.indexOf(s);
  if (i >= 0) l.splice(i, 1);
  if (add) l.push(s);
  hTopLayer(d.id, ...l.map((x) => x.id));
}
/** What selectors ask about an element that may be open (`:popover-open`, `:modal`). */
function tellOpen(s) { if (s.custom) markCustom(s); else hMarks(s.id, openWords(s).join(' ')); }
const openWords = (s) => { const out = []; if (s.pop) out.push('popover-open'); if (s.modal) out.push('modal'); return out; };
/** The parent in the tree as it is shown: slots and shadow hosts count. */
const shownParent = (s) => { if (s.host) return S(s.host); const slot = X.shadowsUsed ? assignedSlot(s) : null; if (slot) return S(slot); const p = hParent(s.id); return p === null ? null : S(wrap(p)); };
const alive_ = (d) => d.view !== null && d.view !== undefined && !S(d.view).dead;

// ---- attributes that name an element (HTML 2.6.1, "reflecting … element")

/** The element that the attribute `attr` of `s` names, or null. */
function elementRef(s, attr) {
  const given = s.refs?.get(attr);
  if (given !== undefined) {
    // Set by a script: it counts as long as it can be reached from here without looking into shadow trees.
    const g = S(given), root = rootState(g);
    for (let r = rootState(s); ; r = rootState(S(r.host))) { if (r === root) return given; if (!r.host) return null; }
  }
  const id = hAttr(s.id, attr);
  return id ? firstById(rootState(s), id) : null;
}
function setElementRef(s, attr, v) {
  if (v === null || v === undefined) { s.refs?.delete(attr); dropAttr(s, null, attr); return; }
  if (!branded(v) || S(v).k !== ELEMENT) throw new TypeError('not an Element');
  changeAttr(s, null, null, attr, '');
  (s.refs ??= new Map()).set(attr, v);
}

// ---- the `toggle` event: one for several changes

function queueToggle(s, before, now, source) {
  if (s.toggling) { before = s.toggling.before; timers.delete(s.toggling.timer); }
  s.toggling = { before, timer: addTimer(() => { s.toggling = null; dispatch(s, s.self, makeEvent(win.ToggleEvent, 'toggle', { oldState: before, newState: now, source })); }, 0, false, []) };
}
/** False = the page does not want it. */
const beforeToggle = (s, before, now, source) => dispatch(s, s.self, makeEvent(win.ToggleEvent, 'beforetoggle', { cancelable: now === 'open', oldState: before, newState: now, source }));

// ---- popovers. `s.pop` = { mode, invoker, focus } while it is shown

const popoverType = (s) => { const v = s.ns === HTML ? hAttr(s.id, 'popover') : null; if (v === null) return null; const t = lower(v); return t === '' || t === 'auto' ? 'auto' : t === 'hint' ? 'hint' : 'manual'; };
/** The popovers that close by themselves, in the order in which they were opened. */
const openPopovers = (d, mode) => (mode === 'hint' ? d.hintPopovers ??= [] : d.autoPopovers ??= []);
/** "Check popover validity". */
function popoverReady(s, shown, loud, doc = null, anywhere = false) {
  const no = (name, text) => { if (loud) fail(name, text); return false; };
  if (popoverType(s) === null) return no('NotSupportedError', 'The element is not a popover');
  if (!!s.pop !== shown) return false;
  const d = docState(s);
  if (!anywhere && (!connected(s) || (!shown && !alive_(d)) || (doc !== null && d !== doc) || s.modal)) return no('InvalidStateError', 'The popover cannot change now');
  return true;
}
function showPopover(s, loud, source) {
  if (!popoverReady(s, false, loud)) return;
  const d = docState(s), nested = !!s.popBusy;
  s.popBusy = true;
  try {
    if (!beforeToggle(s, 'closed', 'open', source)) return;
    if (!popoverReady(s, false, loud, d)) return;
    const type = popoverType(s);
    let restore = false;
    if (type !== 'manual') {
      const events = !nested, auto = popoverAncestor(s, openPopovers(d, 'auto'), source), hint = popoverAncestor(s, openPopovers(d, 'hint'), source);
      let into = type;
      if (type === 'auto') { closePopovers(openPopovers(d, 'hint'), false, events); hidePopoversUntil(auto ?? d, false, events); } else if (hint) hidePopoversUntil(hint, false, events);
      else { closePopovers(openPopovers(d, 'hint'), false, events); if (auto) { hidePopoversUntil(auto, false, events); into = 'auto'; } }
      if (popoverType(s) !== type) { if (loud) fail('InvalidStateError', 'The type of the popover has changed'); return; }
      if (!popoverReady(s, false, loud, d)) return;
      restore = openPopovers(d, 'auto').length + openPopovers(d, 'hint').length === 0;
      openPopovers(d, into).push(s);
      s.popList = into;
    }
    const before = d.active ?? null;
    s.pop = { mode: type, invoker: source ? S(source) : null, focus: null };
    topLayer(s, true);
    tellOpen(s);
    focusInto(s);
    if (restore && s.pop && popoverType(s) !== null) s.pop.focus = before;
    queueToggle(s, 'closed', 'open', source);
  } finally { if (!nested) s.popBusy = false; }
}
function hidePopover(s, refocus, events, loud = false, anywhere = false, source = null) {
  if (!popoverReady(s, true, loud, null, anywhere)) return;
  const d = s.popDoc ?? docState(s), nested = !!s.popBusy;
  s.popBusy = true;
  if (nested) events = false;
  try {
    const own = s.pop, list = own.mode === 'manual' ? null : openPopovers(d, s.popList);
    if (list) { hidePopoversUntil(s, refocus, events); if (!popoverReady(s, true, loud, null, anywhere)) return; }
    if (events) {
      const last = list !== null && list[list.length - 1] === s;
      beforeToggle(s, 'open', 'closed', source);
      if (last && list[list.length - 1] !== s) hidePopoversUntil(s, refocus, false);
      if (!popoverReady(s, true, loud, null, anywhere)) return;
    }
    if (list) { const i = list.indexOf(s); if (i >= 0) list.splice(i, 1); }
    s.pop = null;
    topLayer(s, false);
    tellOpen(s);
    if (events) queueToggle(s, 'open', 'closed', source);
    if (own.focus && refocus) { const a = d.active; if (a && includesShadow(s, a)) focusElement(own.focus); }
  } finally { if (!nested) s.popBusy = false; }
}
function closePopovers(list, refocus, events) { for (let n = list.length; n > 0 && list.length > 0; n--) hidePopover(list[list.length - 1], refocus, events); }
/** "Hide all popovers until": `end` = a popover that stays open with those below it, or a document (state). */
function hidePopoversUntil(end, refocus, events) {
  const d = end.k === DOCUMENT ? end : docState(end), hints = openPopovers(d, 'hint'), autos = openPopovers(d, 'auto');
  if (end.k === DOCUMENT) { closePopovers(hints, refocus, events); closePopovers(autos, refocus, events); return; }
  const above = (list) => {
    for (let round = 0; round < 100; round++) {
      const i = list.indexOf(end);
      if (i < 0 || i === list.length - 1) return;
      const next = list[i + 1];
      for (let n = list.length; next.pop && n > 0 && list.length > 0; n--) hidePopover(list[list.length - 1], refocus, events);
      // Opened again meanwhile by a listener: the next round is without events.
      events = false;
    }
  };
  if (hints.includes(end)) { above(hints); return; }
  closePopovers(hints, refocus, events);
  above(autos);
}
/** The open popover of `list` that `s` is (or will be) inside of, by the tree or by the button that opens it. */
function popoverAncestor(s, list, source, popover = true) {
  let best = -1;
  const look = (from) => {
    for (let c = from; c; c = shownParent(c)) {
      c = nearestPopover(c);
      if (!c) return;
      const i = list.indexOf(c);
      // An `auto` popover does not live inside a `hint` one.
      if (i >= 0 && (!popover || popoverType(s) !== 'auto' || c.pop.mode === 'auto')) { best = Math.max(best, i); return; }
    }
  };
  look(shownParent(s));
  if (source) look(S(source));
  return best < 0 ? null : list[best];
}
/** The nearest open popover around (or at) `s` that closes by itself. */
function nearestPopover(s) { for (let x = s; x; x = shownParent(x)) if (x.pop && x.pop.mode !== 'manual') return x; return null; }
/** The popover that a press on `s` belongs to: around it, or the one of the button around it. */
function pressedPopover(s) {
  const d = docState(s), all = [...openPopovers(d, 'auto'), ...openPopovers(d, 'hint')];
  let of = null;
  for (let x = s; x && !of; x = shownParent(x)) {
    if (x.k !== ELEMENT) continue;
    const t = commandTarget(x) ?? popoverTarget(x);
    if (t && S(t).pop && S(t).pop.mode !== 'manual') of = S(t);
  }
  const around = nearestPopover(s);
  return all[Math.max(all.indexOf(around), all.indexOf(of))] ?? null;
}
/** A press and a release outside close what closes by itself ("light dismiss"). `s` = the element pressed (state). */
function lightDismiss(type, s) {
  const d = docState(s);
  if (type === 'down') {
    d.pressedDialog = pressedDialog(s);
    if (openPopovers(d, 'auto').length + openPopovers(d, 'hint').length > 0) d.pressedPopover = pressedPopover(s); else d.pressedPopover = undefined;
    return;
  }
  if (d.pressedPopover !== undefined) {
    const p = pressedPopover(s), same = p === d.pressedPopover;
    d.pressedPopover = undefined;
    if (same) hidePopoversUntil(p ?? d, false, true);
  }
  const top = openDialogs(d).at(-1), was = d.pressedDialog;
  d.pressedDialog = undefined;
  if (top && was !== undefined && closedBy(top) === 'any' && was !== top && pressedDialog(s) !== top) requestClose(top, undefined, null);
}

// ---- dialogs

const openDialogs = (d) => (d.dialogs ??= []).filter((x) => hAttr(x.id, 'open') !== null && connected(x));
function pressedDialog(s) { for (let x = s; x; x = shownParent(x)) if (x.local === 'dialog' && x.ns === HTML && hAttr(x.id, 'open') !== null) return x; return null; }
/** The computed `closedby`: "any", "closerequest" or "none". */
const closedBy = (s) => { const v = lower(hAttr(s.id, 'closedby') ?? ''); return ['any', 'closerequest', 'none'].includes(v) ? v : s.modal ? 'closerequest' : 'none'; };
function openDialog(s, modal, source) {
  const open = hAttr(s.id, 'open') !== null, d = docState(s);
  if (open && !!s.modal === modal) return;
  if (open) fail('InvalidStateError', 'The dialog is already open');
  if (modal) {
    if (!alive_(d)) fail('InvalidStateError', 'The document is not shown');
    if (!connected(s)) fail('InvalidStateError', 'The dialog is not in the page');
    if (s.pop) fail('InvalidStateError', 'The dialog is open as a popover');
  }
  if (!beforeToggle(s, 'closed', 'open', source)) return;
  if (hAttr(s.id, 'open') !== null || (modal && (!connected(s) || s.pop))) return;
  queueToggle(s, 'closed', 'open', source);
  s.byMethod = true;
  changeAttr(s, null, null, 'open', '');
  s.byMethod = false;
  (docState(s).dialogs ??= []).push(s);
  if (modal) { s.modal = true; topLayer(s, true); tellOpen(s); }
  s.focusBefore = d.active ?? null;
  const auto = popoverAncestor(s, openPopovers(d, 'auto'), source, false), hint = popoverAncestor(s, openPopovers(d, 'hint'), source, false);
  hidePopoversUntil(hint ?? auto ?? d, false, true);
  focusInto(s);
}
function closeDialog(s, result, source) {
  if (hAttr(s.id, 'open') === null) return;
  beforeToggle(s, 'open', 'closed', source);
  if (hAttr(s.id, 'open') === null) return;
  queueToggle(s, 'open', 'closed', source);
  s.byMethod = true;
  dropAttr(s, null, 'open');
  s.byMethod = false;
  const modal = s.modal, d = docState(s);
  dialogGone(s);
  if (result !== undefined && result !== null) s.returnValue = result;
  const back = s.focusBefore;
  s.focusBefore = null;
  if (back) { const a = d.active; if (modal || (a && includesShadow(s, a))) focusElement(back, d); }
  addTimer(() => dispatch(s, s.self, makeEvent(Event, 'close')), 0, false, []);
}
/** It is not open any more, however that came. */
function dialogGone(s) {
  const l = docState(s).dialogs, i = l ? l.indexOf(s) : -1;
  if (i >= 0) l.splice(i, 1);
  if (s.modal) { s.modal = false; topLayer(s, false); tellOpen(s); }
}
/** The Esc key, `requestClose()`, a click outside: the page may say no. */
function requestClose(s, result, source) {
  if (hAttr(s.id, 'open') === null || s.asking) return;
  s.asking = true;
  try { if (dispatch(s, s.self, makeEvent(Event, 'cancel', { cancelable: true })) && hAttr(s.id, 'open') !== null) closeDialog(s, result, source); } finally { s.asking = false; }
}
/** The Esc key closes what was opened last; false = there is nothing to close. */
function closeTop(d) {
  const all = d.topLayer ?? [], dialogs = openDialogs(d).filter((x) => closedBy(x) !== 'none');
  const top = [...all].reverse().find((x) => (x.pop ? x.pop.mode !== 'manual' : dialogs.includes(x))) ?? dialogs.at(-1);
  if (!top) return false;
  if (top.pop) hidePopover(top, true, true); else requestClose(top, undefined, null);
  return true;
}
/** The focusing steps of popovers and dialogs. */
function focusInto(s) {
  const d = docState(s), dialog = s.local === 'dialog';
  let to = null;
  if (hAttr(s.id, 'autofocus') !== null) to = s; else {
    const look = (id, all) => {
      for (const c of hChildren(id)) {
        if (hKind(c) !== ELEMENT) continue;
        const x = S(wrap(c));
        // What is inside a closed window, or inert, is not there.
        if (hAttr(c, 'inert') !== null || (popoverType(x) !== null && !x.pop) || (x.local === 'dialog' && x.ns === HTML && hAttr(c, 'open') === null)) continue;
        if ((all || hAttr(c, 'autofocus') !== null) && canFocus(x) && !(parseInt(hAttr(c, 'tabindex'), 10) < 0 && all && hAttr(c, 'autofocus') === null)) return x;
        const r = (x.shadow ? look(S(x.shadow).id, all) : null) ?? look(c, all);
        if (r) return r;
      }
      return null;
    };
    to = look(s.id, false) ?? (s.shadow ? look(S(s.shadow).id, false) : null);
    if (to === null && dialog) to = look(s.id, true) ?? s;
  }
  if (to === null) return;
  if (to === s) s.focusHere = true;
  focusElement(to);
  if (dialog && d.active !== to) focusElement(null, d);
}

/** Is it behind a modal dialog, or inside something `inert`? Then it gets no focus and no clicks. */
function isInert(s) {
  const d = docState(s), modal = d.topLayer?.length ? d.topLayer.findLast((x) => x.modal) : undefined;
  let inside = modal === undefined;
  for (let x = s; x; x = shownParent(x)) {
    if (x === modal) return false;
    // A popover opened over a modal dialog works.
    if (!inside && x.pop && d.topLayer.indexOf(x) > d.topLayer.indexOf(modal)) inside = true;
    if (x.k === ELEMENT && x.ns === HTML && hAttr(x.id, 'inert') !== null) return true;
  }
  return !inside;
}
const maybeInert = (s) => (docState(s).topLayer?.length > 0 || X.inertUsed) && isInert(s);

/** A popover or a dialog left the page (with everything around it). */
function openRemoved(id, doc) {
  const d = S(wrap(doc));
  if (!d.topLayer?.length && !d.dialogs?.length) return;
  const gone = (x) => !connected(x) || docState(x) !== d;
  for (const x of [...(d.topLayer ?? [])]) if (x.pop && gone(x)) { x.popDoc = d; hidePopover(x, false, false, false, true); x.popDoc = undefined; const i = d.topLayer.indexOf(x); if (i >= 0) d.topLayer.splice(i, 1); }
  for (const x of [...(d.dialogs ?? [])]) if (gone(x)) { d.dialogs = d.dialogs.filter((y) => y !== x); if (x.modal) { x.modal = false; const i = d.topLayer.indexOf(x); if (i >= 0) d.topLayer.splice(i, 1); tellOpen(x); } x.focusBefore = null; }
  hTopLayer(d.id, ...(d.topLayer ?? []).map((x) => x.id));
}
/** Attributes that matter here (called from `formAttribute`). */
function windowAttribute(el, local, old, value) {
  if (local === 'popover') {
    const type = (v) => (v === null ? null : ['', 'auto'].includes(lower(v)) ? 'auto' : lower(v) === 'hint' ? 'hint' : 'manual');
    if (el.pop && type(old) !== type(value)) {
      // (It has to count as a popover while it closes.)
      if (value === null) { el.popBusyType = true; forcedHide(el); } else hidePopover(el, true, true);
    }
  } else if (local === 'popovertarget' || local === 'commandfor') el.refs?.delete(local);
  else if (local === 'inert') X.inertUsed = true;
  else if (local === 'open' && value === null && !el.byMethod && el.local === 'dialog') dialogGone(el);
}
/** The attribute is gone: the popover closes, its events included. */
function forcedHide(s) {
  const d = docState(s), own = s.pop;
  if (own.mode !== 'manual') { hidePopoversUntil(s, true, true); const l = openPopovers(d, s.popList), i = l.indexOf(s); if (i >= 0) l.splice(i, 1); }
  if (!s.pop) return;
  beforeToggle(s, 'open', 'closed', null);
  if (!s.pop) return;
  s.pop = null;
  topLayer(s, false);
  tellOpen(s);
  queueToggle(s, 'open', 'closed', null);
  if (own.focus) { const a = d.active; if (a && includesShadow(s, a)) focusElement(own.focus); }
}

// ---- buttons that open and close

/** Can this element be such a button now? */
function commander(s, commands) {
  if (s.ns !== HTML || isDisabled(s)) return false;
  if (s.local === 'button') return !formOf(s) || (commands ? lower(hAttr(s.id, 'type') ?? '') === 'button' : s.self.type !== 'submit');
  return !commands && s.local === 'input' && ['button', 'submit', 'image', 'reset'].includes(inputType(s)) && !(formOf(s) && ['submit', 'image'].includes(inputType(s)));
}
/** The popover that a button opens (`popovertarget`), or null. */
function popoverTarget(s) {
  if (s.ns !== HTML || (s.local !== 'button' && s.local !== 'input') || (hAttr(s.id, 'popovertarget') === null) || !commander(s, false)) return null;
  const t = elementRef(s, 'popovertarget');
  return t && popoverType(S(t)) !== null ? t : null;
}
const COMMANDS = ['toggle-popover', 'show-popover', 'hide-popover', 'close', 'request-close', 'show-modal'];
const commandOf = (s) => { const v = hAttr(s.id, 'command') ?? ''; if (v.startsWith('--')) return v; const t = lower(v); return COMMANDS.includes(t) ? t : ''; };
/** The element that a button commands (`commandfor`), or null. */
function commandTarget(s) { return s.ns === HTML && s.local === 'button' && hAttr(s.id, 'commandfor') !== null && commander(s, true) ? elementRef(s, 'commandfor') : null; }
/** The activation behavior of buttons for these attributes; true = there was something to do. `target` = what was clicked. */
function runCommand(s, target) {
  if (s.local === 'button' && hAttr(s.id, 'commandfor') !== null) {
    if (!commander(s, true)) return false;
    const t = commandTarget(s), command = commandOf(s);
    if (!t) return hAttr(s.id, 'popovertarget') === null ? false : runPopoverTarget(s, target);
    const own = command.startsWith('--'), x = S(t), dialog = x.ns === HTML && x.local === 'dialog';
    if (command === '' || x.ns !== HTML) return true;
    if (!own && !command.endsWith('popover') && !dialog) return true;
    const go = dispatch(x, t, makeEvent(win.CommandEvent, 'command', { cancelable: true, composed: true, command, source: s.self }));
    if (!go || !connected(x) || own) return true;
    const value = hAttr(s.id, 'value') ?? undefined;
    if (command === 'hide-popover' || (command === 'toggle-popover' && x.pop)) { if (popoverReady(x, true, false)) hidePopover(x, true, true, false, false, s.self); } else if (command === 'show-popover' || command === 'toggle-popover') { if (popoverReady(x, false, false)) showPopover(x, false, s.self); } else if (dialog) {
      if (command === 'show-modal') { if (hAttr(x.id, 'open') === null && !x.pop) openDialog(x, true, s.self); } else if (hAttr(x.id, 'open') !== null) { if (command === 'close') closeDialog(x, value, s.self); else requestClose(x, value, s.self); }
    }
    return true;
  }
  return runPopoverTarget(s, target);
}
function runPopoverTarget(s, target) {
  const t = popoverTarget(s);
  if (!t) return false;
  const x = S(t), action = targetAction(s);
  // A click inside a popover that is itself inside the button.
  if (target && target !== s.self && includesShadow(x, S(target)) && includesShadow(s, x)) return true;
  if (x.pop) { if (action !== 'show') hidePopover(x, true, true, false, false, s.self); } else if (action !== 'hide' && popoverReady(x, false, false)) showPopover(x, false, s.self);
  return true;
}
const targetAction = (s) => { const v = lower(hAttr(s.id, 'popovertargetaction') ?? ''); return v === 'show' || v === 'hide' ? v : 'toggle'; };

// ---- what scripts see

eventSpecs.get(eventClass('CommandEvent', Event, [['command', 'str', ''], ['source', 'target', null]]));
for (const C of [win.CommandEvent, win.ToggleEvent]) {
  oDefine(C.prototype, 'source', { get: oGetDesc({ get source() { const s = S(this); return s.source ? retarget(s.source, s.current ?? s.target ?? null) : null; } }, 'source').get, enumerable: true, configurable: true });
}
const sourceArg = (o) => { const v = dict(o).source; if (v === undefined) return null; if (!branded(v) || S(v).k !== ELEMENT || S(v).ns !== HTML) throw new TypeError('`source` is not an HTMLElement'); return v; };
member(HTMLElement, {
  get popover() { return popoverType(E(this)); },
  set popover(v) { const s = E(this); if (v === null || v === undefined) dropAttr(s, null, 'popover'); else changeAttr(s, null, null, 'popover', str(v)); },
  showPopover(options = undefined) { showPopover(E(this), true, sourceArg(options)); },
  hidePopover() { hidePopover(E(this), true, true, true); },
  togglePopover(options = undefined) {
    const s = E(this), given = typeof options === 'object' && options !== null, d = given ? options : {}, force = given ? d.force : options, source = given ? sourceArg(d) : null;
    if (s.pop && (force === undefined || !force)) hidePopover(s, true, true, true);
    else if (!s.pop && (force === undefined || force)) showPopover(s, true, source);
    else popoverReady(s, !!s.pop, true);
    return !!s.pop;
  },
});
for (const C of [G.HTMLButtonElement, G.HTMLInputElement]) member(C, {
  get popoverTargetElement() { return elementRef(E(this), 'popovertarget'); }, set popoverTargetElement(v) { setElementRef(E(this), 'popovertarget', v); },
  get popoverTargetAction() { return targetAction(E(this)); }, set popoverTargetAction(v) { changeAttr(E(this), null, null, 'popovertargetaction', str(v)); },
});
member(G.HTMLButtonElement, {
  get command() { return commandOf(E(this)); }, set command(v) { changeAttr(E(this), null, null, 'command', str(v)); },
  get commandForElement() { return elementRef(E(this), 'commandfor'); }, set commandForElement(v) { setElementRef(E(this), 'commandfor', v); },
});
member(G.HTMLDialogElement, {
  get returnValue() { return E(this).returnValue ?? ''; }, set returnValue(v) { E(this).returnValue = str(v); },
  get closedBy() { return closedBy(E(this)); }, set closedBy(v) { changeAttr(E(this), null, null, 'closedby', str(v)); },
  show() { openDialog(E(this), false, null); },
  showModal() { openDialog(E(this), true, null); },
  close(v = undefined) { closeDialog(E(this), v === undefined ? undefined : str(v), null); },
  requestClose(v = undefined) { requestClose(E(this), v === undefined ? undefined : str(v), null); },
});
