// What is at a point of an SVG drawing (SVG 2, 15.4–15.7). The page engine knows boxes; here the shapes themselves are asked: what
// they fill, their line, their letters, what cuts them, what `pointer-events` says.

/** The outermost `<svg>` that draws this SVG element, not looking past `limit` (a `<foreignObject>`). */
function outerSvg(id, limit = null) {
  let top = null;
  for (let n = id; n !== null && n !== limit && hKind(n) === ELEMENT; n = hParent(n)) { const [ns, , local] = hName(n); if (ns === SVG && local === 'svg') top = n; }
  return top;
}
/** The elements that the page engine finds at a point, with the shapes of the drawings among them. */
function drawnHits(ids, x, y, limit = null) {
  if (!ids.some((id) => hName(id)?.[0] === SVG)) return ids;
  const out = [], groups = new Map(), of = ids.map((id) => outerSvg(id, limit));
  ids.forEach((id, i) => { const top = of[i]; if (top !== null) { if (groups.has(top)) groups.get(top).push(id); else groups.set(top, [id]); } });
  ids.forEach((id, i) => {
    const top = of[i], inside = top === null ? null : groups.get(top);
    if (inside === null) { out.push(id); return; }
    if (inside === undefined) return;
    groups.delete(top);
    const html = inside.filter((n) => hName(n)[0] !== SVG || outerSvg(n) !== outerSvg(n, foreignAround(n))), shapes = shapesAt(S(wrap(top)), x, y, html);
    // (What is written in a `<foreignObject>` that we do not find there is where the page engine has seen it.)
    out.push(...html.filter((n) => !shapes.includes(n)), ...shapes);
    if (inside.includes(top)) out.push(top);
  });
  return out;
}
const foreignAround = (id) => { for (let n = hParent(id); n !== null && hKind(n) === ELEMENT; n = hParent(n)) { const [ns, , local] = hName(n); if (ns === SVG && local === 'foreignObject') return n; } return null; };
const holdsPoint = (b, [x, y], more = 0) => b !== null && x >= b[0] - more && x <= b[2] + more && y >= b[1] - more && y <= b[3] + more;
const IN_TEXT = new Set(['text', 'tspan', 'textPath']), SHAPED = new Set(['path', 'line', 'polyline', 'polygon', 'rect', 'circle', 'ellipse']);

/** The elements of the drawing `top` at this point of the window, the topmost first. */
function shapesAt(top, x, y, html) {
  const out = [];
  let steps = 0;
  const children = (e, p, m, as, depth) => {
    const list = hChildren(e.id);
    if (e.local === 'switch') { const first = list.find((id) => hKind(id) === ELEMENT && hName(id)[0] === SVG && DRAWN.has(hName(id)[2])); if (first !== undefined) visit(first, p, m, as, depth); return; }
    for (let i = list.length - 1; i >= 0; i--) if (hKind(list[i]) === ELEMENT) visit(list[i], p, m, as, depth);
  };
  const found = (e, as) => { const id = (as ?? e).id; if (!out.includes(id)) out.push(id); };
  /** In an `<svg>` (or a `<symbol>` drawn by `<use>`) that is so large. */
  const viewport = (e, size, p, m, as, depth) => {
    if (!(size[0] > 0 && size[1] > 0)) return;
    if (!/^(?:visible|auto)$/.test(paintOwn(e, 'overflow') ?? '') && !(p[0] >= 0 && p[1] >= 0 && p[0] <= size[0] && p[1] <= size[1])) return;
    const box = viewBoxMatrix(e, size), back = flipMatrix(box);
    if (back !== null) children(e, throughFlat(back, ...p), mulMatrix(m, box), as, depth + 1);
  };
  const visit = (id, p, m, as, depth) => {
    const [ns, , local] = hName(id);
    if (ns !== SVG || !DRAWN.has(local) || depth > 200 || ++steps > 200000) return;
    const e = S(wrap(id));
    if (svgDisplay(e)) return;
    const t = transformOf(e);
    if (t !== SAME_MATRIX) { const back = flipMatrix(t); if (back === null) return; p = throughFlat(back, ...p); m = mulMatrix(m, t); }
    if (cutAway(e, p)) return;
    if (local === 'svg') { viewport(e, svgSize(e), [p[0] - lengthAt(e, 'x'), p[1] - lengthAt(e, 'y')], mulMatrix(m, [1, 0, 0, 1, lengthAt(e, 'x'), lengthAt(e, 'y')]), as, depth); return; }
    if (local === 'use') {
      const u = useTarget(e), at = u === null ? null : [lengthAt(e, 'x'), lengthAt(e, 'y')], how = paintOf(e, 'pointer-events', 'auto');
      if (u === null || how === 'none') return;
      const q = [p[0] - at[0], p[1] - at[1]], n = mulMatrix(m, [1, 0, 0, 1, ...at]), size = (k, i) => (hAttr(e.id, k) === null ? viewportOf(e)[i] : lengthAt(e, k));
      if (u.local === 'symbol' || u.local === 'svg') viewport(u, [size('width', 0), size('height', 1)], q, n, as ?? e, depth); else visit(u.id, q, n, as ?? e, depth + 1);
      return;
    }
    if (local === 'text') { lettersAt(e, p, (x_) => found(x_, as)); return; }
    if (local === 'foreignObject') {
      const w = lengthAt(e, 'width'), h = lengthAt(e, 'height'), a = p[0] - lengthAt(e, 'x'), b = p[1] - lengthAt(e, 'y');
      if (!(a >= 0 && b >= 0 && a <= w && b <= h)) return;
      const inner = html.filter((n) => foreignAround(n) === id);
      if (as === null) out.push(...drawnHits(inner, x, y, id));
      if (paintOf(e, 'pointer-events', 'auto') !== 'none' && seenOf(e)) found(e, as);
      return;
    }
    if (SHAPED.has(local) || local === 'image') { if (shapeHit(e, p, m)) found(e, as); return; }
    children(e, p, m, as, depth + 1);
    if (paintOf(e, 'pointer-events', 'auto') === 'bounding-box' && holdsPoint(svgBoxOf(e, SAME_MATRIX, FILL_BOX, 1), p)) found(e, as);
  };
  const place = outerPlace(top), box = viewBoxMatrix(top, svgSize(top)), own = transformOf(top), m = mulMatrix(place, box), back = flipMatrix(m);
  if (back === null || own === null) return out;
  children(top, throughFlat(back, x, y), m, null, 0);
  return out;
}
/** What is said about this element only. */
const paintOwn = (e, name) => { const v = hStyle(e.id, name) || hAttr(e.id, name); return v ? lower(asciiTrim(v)) : null; };
const seenOf = (e) => paintOf(e, 'visibility', 'visible') === 'visible';
/** Which parts of an element take the pointer: [what it fills, its line]; `true` = its box. */
function touchable(e) {
  const how = paintOf(e, 'pointer-events', 'auto');
  if (how === 'none') return [false, false];
  if (how === 'bounding-box') return true;
  if ((how === 'auto' || how.startsWith('visible')) && !seenOf(e)) return [false, false];
  const kind = how.replace('visible', ''), painted = kind === 'painted' || kind === 'auto';
  return [painted ? paintOf(e, 'fill', 'black') !== 'none' : kind !== 'stroke', painted ? paintOf(e, 'stroke', 'none') !== 'none' : kind !== 'fill'];
}
function shapeHit(e, p, m) {
  const can = touchable(e);
  if (can === true) return holdsPoint(svgBoxOf(e, SAME_MATRIX, FILL_BOX, 1), p);
  if (!can[0] && !can[1]) return false;
  if (e.local === 'image') { const x = lengthAt(e, 'x'), y = lengthAt(e, 'y'), [w, h] = imageSize(e); return w > 0 && h > 0 && holdsPoint([x, y, x + w, y + h], p); }
  const d = shapePath(e);
  if (d === '') return false;
  // (The box is asked first: most shapes are somewhere else.)
  if (e.hitPath !== d) { e.hitPath = d; e.hitBox = hTrace(d, 2, ...SAME_MATRIX); }
  if (can[0] && holdsPoint(e.hitBox, p) && fillHas(d, p, paintOf(e, 'fill-rule', 'nonzero'))) return true;
  if (!can[1]) return false;
  const still = paintOf(e, 'vector-effect', 'none') === 'non-scaling-stroke';
  return (still || holdsPoint(e.hitBox, p, widthOfStroke(e) / 2 * Math.max(1.5, +paintOf(e, 'stroke-miterlimit', '4') || 4))) && strokeHas(e, d, p, still ? m : null);
}
/** (The edge is a part of the shape.) */
const fillHas = (d, p, rule) => hTrace(d, 3, ...p, rule === 'evenodd') || hTrace(d, 4, 2e-4, 0, 0, 4, 0, 0, ...p);
/** Is the point on the line of the path `d`? `screen` = the line is as wide as on the screen, where this matrix leads. */
function strokeHas(e, d, p, screen) {
  const pen = strokeOf(e);
  if (!(pen[0] > 0)) return false;
  if (screen !== null) {
    const far = ({ type, values: v }) => ({ type, values: v.flatMap((_, i) => (i % 2 ? [] : throughFlat(screen, v[i], v[i + 1]))) });
    p = throughFlat(screen, ...p); d = pathText(plainSteps(pathSteps(d)).map(far));
  }
  return hTrace(d, 4, ...pen, ...p);
}
/** The letters of a `<text>` at a point: each is as large as its cell. */
function lettersAt(e, p, found) {
  const l = textLayout(e);
  for (let i = l.chars.length - 1; i >= 0; i--) {
    const c = l.chars[i];
    if (c.gone || c.low || !letterHolds(c, p)) continue;
    const can = touchable(c.e);
    if (can === true || can[0] || can[1]) found(c.e);
  }
  for (let i = l.elements.length - 1; i >= 0; i--) { const x = l.elements[i].e; if (paintOf(x, 'pointer-events', 'auto') === 'bounding-box' && holdsPoint(textBox(x, SAME_MATRIX), p)) found(x); }
}
function letterHolds(c, p) {
  const back = flipMatrix(mulMatrix([1, 0, 0, 1, c.x, c.y], turnMatrix(c.turn)));
  if (back === null) return false;
  const [u, v] = throughFlat(back, ...p);
  return u >= 0 && u <= c.adv && v >= -c.up && v <= c.down;
}
/** Is this point of an element cut away by its `clip-path`? */
function cutAway(e, p, depth = 0) {
  const c = urlTarget(e, urlOf(e, 'clip-path'));
  if (c === null || c.local !== 'clipPath' || depth > 20) return false;
  const back = flipMatrix(transformOf(c));
  if (back === null) return true;
  let q = throughFlat(back, ...p);
  if (simpleValue(c, specOf(c, 'clipPathUnits'), true) === 2) { const b = svgBoxOf(e, SAME_MATRIX, FILL_BOX, 1); if (b === null || !(b[2] > b[0] && b[3] > b[1])) return true; q = [(q[0] - b[0]) / (b[2] - b[0]), (q[1] - b[1]) / (b[3] - b[1])]; }
  return cutAway(c, p, depth + 1) || !hChildren(c.id).some((id) => hKind(id) === ELEMENT && clipHolds(S(wrap(id)), q, depth + 1));
}
function clipHolds(e, p, depth) {
  if (e.ns !== SVG || svgDisplay(e) || !seenOf(e) || depth > 20) return false;
  const back = flipMatrix(transformOf(e));
  if (back === null) return false;
  p = throughFlat(back, ...p);
  if (cutAway(e, p, depth + 1)) return false;
  if (e.local === 'use') { const u = useTarget(e); return u !== null && clipHolds(u, [p[0] - lengthAt(e, 'x'), p[1] - lengthAt(e, 'y')], depth + 1); }
  if (e.local === 'text') return textLayout(e).chars.some((c) => !c.gone && !c.low && letterHolds(c, p));
  const d = SHAPED.has(e.local) ? shapePath(e) : '';
  return d !== '' && fillHas(d, p, paintOf(e, 'clip-rule', 'nonzero'));
}
