// Orbital visual for the name "intrajectory".
// Outside view: the world at a focus, you and four others on Kepler ellipses ("in trajectory").
// Inside view: everything minus my position, so the world circles me ("intra-trajectory").
// Math: r_view = r_k - s * r_m, with s eased from 0 to 1 on hover or tap.
(() => {
  const root = document.getElementById('orbit');
  const canvas = document.getElementById('orbit-canvas');
  if (!root || !canvas) return;
  const ctx = canvas.getContext('2d');
  if (!ctx) return;
  const frameLabel = document.getElementById('frame-label');
  const handle = document.getElementById('handle');

  const TAU = Math.PI * 2;
  const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
  const C = { sand: css('--accent-sand'), green: css('--accent-green'), muted: css('--text-muted'),
              dim: css('--text-dim'), burn: css('--burn') || '#f0a868', border: css('--border') };

  // ---- Kepler -------------------------------------------------------------
  const T_YOU = 20, A_YOU = 4;
  const MU = Math.pow(TAU / T_YOU, 2) * Math.pow(A_YOU, 3);
  const BAND = [3, 5]; // my orbit stays between Fibonacci distances 3 and 5

  function solveE(M, e) {
    M = ((M % TAU) + TAU) % TAU;
    let E = M;
    for (let i = 0; i < 8; i++) E -= (E - e * Math.sin(E) - M) / (1 - e * Math.cos(E));
    return E;
  }
  function state(o, t) {
    const n = Math.sqrt(MU / (o.a ** 3));
    const E = solveE(o.M0 + n * (t - o.t0), o.e);
    const b = Math.sqrt(1 - o.e * o.e), cw = Math.cos(o.w), sw = Math.sin(o.w);
    const xp = o.a * (Math.cos(E) - o.e), yp = o.a * b * Math.sin(E);
    const r = o.a * (1 - o.e * Math.cos(E)), k = Math.sqrt(MU * o.a) / r;
    const vxp = -k * Math.sin(E), vyp = k * b * Math.cos(E);
    return { x: xp * cw - yp * sw, y: xp * sw + yp * cw, vx: vxp * cw - vyp * sw, vy: vxp * sw + vyp * cw };
  }
  function elementsFrom(x, y, vx, vy, t) {
    const r = Math.hypot(x, y), v2 = vx * vx + vy * vy, rv = x * vx + y * vy;
    const a = 1 / (2 / r - v2 / MU);
    const ex = ((v2 - MU / r) * x - rv * vx) / MU, ey = ((v2 - MU / r) * y - rv * vy) / MU;
    const e = Math.hypot(ex, ey), w = Math.atan2(ey, ex);
    const nu = Math.atan2(y, x) - w;
    const E = 2 * Math.atan(Math.sqrt((1 - e) / (1 + e)) * Math.tan(nu / 2));
    return { a, e, w, M0: E - e * Math.sin(E), t0: t };
  }

  const bodies = [
    { a: 1,  e: 0.12, w: 0.4, M0: 1.0, t0: 0, size: 1.8 },
    { a: 2,  e: 0.08, w: 2.1, M0: 3.6, t0: 0, size: 2.1 },
    { a: 4,  e: 0.10, w: 4.0, M0: 0.3, t0: 0, size: 3.2, you: true },
    { a: 8,  e: 0.07, w: 1.2, M0: 5.0, t0: 0, size: 2.4 },
    { a: 13, e: 0.06, w: 5.3, M0: 2.4, t0: 0, size: 2.1 },
  ];
  const you = bodies[2];

  // ---- burns --------------------------------------------------------------
  const burns = [];
  let nextBurn = 9;
  function tryBurn(t) {
    const s = state(you, t), sp = Math.hypot(s.vx, s.vy);
    const mag = (0.03 + Math.random() * 0.04) * sp;
    const dirs = Math.random() < 0.5 ? [1, -1] : [-1, 1];
    for (const d of dirs) {
      const dv = d * mag;
      const el = elementsFrom(s.x, s.y, s.vx + dv * s.vx / sp, s.vy + dv * s.vy / sp, t);
      if (el.e >= 0.05 && el.e <= 0.3 && el.a * (1 - el.e) >= BAND[0] && el.a * (1 + el.e) <= BAND[1]) {
        Object.assign(you, el);
        burns.push({ x: s.x, y: s.y, t });
        if (burns.length > 8) burns.shift();
        return;
      }
    }
  }

  // ---- trails -------------------------------------------------------------
  const DT = 1 / 30, HIST = Math.round(40 / DT);
  const trails = bodies.map(() => []);
  const youTrail = [];
  let simT = 0;
  function step() {
    simT += DT;
    if (simT >= nextBurn) { tryBurn(simT); nextBurn = simT + 7 + Math.random() * 7; }
    const ym = state(you, simT);
    youTrail.push(ym);
    bodies.forEach((b, i) => trails[i].push(b.you ? ym : state(b, simT)));
    if (youTrail.length > HIST) { youTrail.shift(); trails.forEach(tr => tr.shift()); }
  }
  for (let i = 0; i < HIST; i++) step();

  // ---- canvas -------------------------------------------------------------
  let W = 0, H = 0;
  function resize() {
    const r = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = r.width; H = r.height;
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  if ('ResizeObserver' in window) new ResizeObserver(resize).observe(canvas);
  else window.addEventListener('resize', resize);
  resize();

  const ease = x => x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2;

  function draw(s) {
    const e = ease(s);
    const scale = (Math.min(W, H) / 2 - 10) / (13.78 * (1 + 0.36 * e)); // outermost apoapsis; inside view reaches 13.78 + 5
    const cx = W / 2, cy = H / 2;
    const P = (x, y) => [cx + x * scale, cy - y * scale];
    ctx.clearRect(0, 0, W, H);
    const N = youTrail.length, ym = youTrail[N - 1];

    // current ellipses, outside view only
    if (e < 0.999) {
      ctx.globalAlpha = (1 - e) * 0.5;
      bodies.forEach(b => {
        ctx.strokeStyle = b.you ? C.green : C.dim; ctx.lineWidth = 1;
        ctx.setLineDash(b.you ? [2, 3] : []);
        ctx.beginPath();
        const bb = Math.sqrt(1 - b.e * b.e), cw = Math.cos(b.w), sw = Math.sin(b.w);
        for (let k = 0; k <= 120; k++) {
          const E = k / 120 * TAU, xp = b.a * (Math.cos(E) - b.e), yp = b.a * bb * Math.sin(E);
          const [px, py] = P(xp * cw - yp * sw - e * ym.x, xp * sw + yp * cw - e * ym.y);
          k ? ctx.lineTo(px, py) : ctx.moveTo(px, py);
        }
        ctx.stroke();
      });
      ctx.setLineDash([]); ctx.globalAlpha = 1;
    }

    const drawTrail = (getXY, color, width, maxAlpha) => {
      const SEG = 10;
      ctx.strokeStyle = color; ctx.lineWidth = width; ctx.lineCap = 'round';
      for (let i0 = 0; i0 < N - 1; i0 += SEG) {
        ctx.globalAlpha = maxAlpha * Math.pow((i0 + SEG) / N, 1.6);
        ctx.beginPath();
        for (let i = i0; i <= Math.min(i0 + SEG, N - 1); i++) {
          const [x, y] = getXY(i), [px, py] = P(x, y);
          i === i0 ? ctx.moveTo(px, py) : ctx.lineTo(px, py);
        }
        ctx.stroke();
      }
      ctx.globalAlpha = 1;
    };
    const trailAlpha = 0.18 + 0.6 * e;
    if (e > 0.001) drawTrail(i => [-e * youTrail[i].x, -e * youTrail[i].y], C.sand, 1, trailAlpha);
    bodies.forEach((b, j) => {
      if (b.you) {
        if (e < 0.999) drawTrail(i => [youTrail[i].x * (1 - e), youTrail[i].y * (1 - e)], C.green, 1.2, 0.6 * (1 - e));
        return;
      }
      drawTrail(i => [trails[j][i].x - e * youTrail[i].x, trails[j][i].y - e * youTrail[i].y], C.muted, 0.8, trailAlpha);
    });

    burns.forEach(bu => {
      const age = simT - bu.t; if (age > 30) return;
      const [px, py] = P(bu.x - e * ym.x, bu.y - e * ym.y);
      ctx.globalAlpha = Math.max(0, 1 - age / 30) * 0.9;
      ctx.strokeStyle = C.burn; ctx.lineWidth = 1;
      ctx.beginPath(); ctx.moveTo(px - 3, py - 3); ctx.lineTo(px + 3, py + 3); ctx.moveTo(px + 3, py - 3); ctx.lineTo(px - 3, py + 3); ctx.stroke();
      if (age < 1.2) { ctx.globalAlpha = 1 - age / 1.2; ctx.beginPath(); ctx.arc(px, py, 3 + age * 14, 0, TAU); ctx.stroke(); }
      ctx.globalAlpha = 1;
    });

    const dot = (x, y, r, color, glow) => {
      const [px, py] = P(x, y);
      if (glow) { ctx.fillStyle = color; ctx.globalAlpha = 0.15; ctx.beginPath(); ctx.arc(px, py, r * 3, 0, TAU); ctx.fill(); ctx.globalAlpha = 1; }
      ctx.fillStyle = color; ctx.beginPath(); ctx.arc(px, py, r, 0, TAU); ctx.fill();
      return [px, py];
    };
    dot(-e * ym.x, -e * ym.y, 5, C.sand, true);
    bodies.forEach((b, j) => {
      if (b.you) return;
      const p = trails[j][N - 1]; dot(p.x - e * ym.x, p.y - e * ym.y, b.size, C.muted, false);
    });
    dot(ym.x * (1 - e), ym.y * (1 - e), you.size, C.green, true);

  }

  // ---- interaction ----------------------------------------------------------
  const reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  let s = 0, hovering = false, pinned = null, shown = null;
  const goal = () => (pinned !== null ? pinned : (hovering ? 1 : 0));
  function setLabels() {
    const inside = goal() === 1;
    if (inside === shown) return; shown = inside;
    root.setAttribute('aria-pressed', String(inside));
    if (frameLabel) frameLabel.textContent = inside ? 'Observer view' : 'Outside view';
    if (handle) handle.classList.toggle('inside', inside);
  }
  if (window.matchMedia && matchMedia('(hover: hover)').matches) {
    root.addEventListener('mouseenter', () => { hovering = true; setLabels(); });
    root.addEventListener('mouseleave', () => { hovering = false; if (pinned === 0) pinned = null; setLabels(); });
  }
  // A click while hovering locks the inside view; otherwise it flips the view.
  const toggle = () => { pinned = (hovering && pinned === null) ? 1 : (goal() ? 0 : 1); setLabels(); };
  root.addEventListener('click', toggle);
  if (root.tagName !== 'BUTTON') root.addEventListener('keydown', ev => { if (ev.key === 'Enter' || ev.key === ' ') { ev.preventDefault(); toggle(); } });
  setLabels();

  // pause the simulation while the header is off screen
  let visible = true;
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(es => { visible = es[0].isIntersecting; }).observe(canvas);
  }

  let last = performance.now(), acc = 0;
  function frame(now) {
    const dt = Math.min(0.1, (now - last) / 1000); last = now;
    if (visible) {
      if (!reduce) { acc += dt; while (acc >= DT) { step(); acc -= DT; } }
      const g = goal();
      s = reduce ? g : s + Math.sign(g - s) * Math.min(Math.abs(g - s), dt / 1.4);
      draw(s);
    }
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();

