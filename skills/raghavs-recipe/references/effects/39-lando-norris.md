# Lando Norris: eight effects rebuilt

Eight effects from https://landonorris.com worth learning, captured in December 2026.

**About the code.** Every example is written from scratch with plain HTML, CSS and JavaScript. No library is needed. Shapes, colours and words are placeholders; nothing comes from the site. Copy one into an `.html` file and open it.

**Tested.** All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

**Key numbers** are the site's own, read from its script, unless the text says they belong to the example. GSAP curve names have close CSS matches:

| GSAP name | CSS |
|---|---|
| `power2.out` | `cubic-bezier(.215,.61,.355,1)` |
| `power2.inOut` | `cubic-bezier(.645,.045,.355,1)` |
| `power3.out` | `cubic-bezier(.165,.84,.44,1)` |
| `power3.in` (the same curve played backwards) | `cubic-bezier(.895,.03,.685,.22)` |

**Reduced motion** is a system setting for people who get dizzy or sick from movement. The site ignores it. Every example here respects it. The scripts read it once, when the page loads.

| # | Effect | Difficulty | Runs on phones |
|---|---|---|---|
| 1 | Block reveal for text | easy | yes |
| 2 | Paint to reveal | medium | by button |
| 3 | Hero that shrinks | easy | yes |
| 4 | Sideways gallery | medium | becomes a column |
| 5 | Travelling object | medium | yes |
| 6 | Rolling letters | easy | plain link |
| 7 | Card fan | medium | tighter |
| 8 | Curved menu | easy | yes |

## 1. Block reveal for text

**What it does.** A solid block draws across a line of text, then leaves and uncovers the words. On the site this handles statements, labels and links.

**How it works**
1. Split the text into the lines the browser made.
2. Hide each line and lay a solid block over it.
3. Open both from left to right.
4. Halfway through, shrink the block towards the right.
5. Start each line slightly after the one before. Run once.
6. Put the plain text back at the end, so it can wrap again when the window changes.

**Key numbers.** 0.6 s to open, `power2.out`. The block leaves after 0.3 s, 0.6 s, `power2.inOut`. Lines 0.15 s apart. Starts when the text is 90% of the way down the window. Tables use 0.05 s between cells.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Block reveal</title>
<style>
  body { margin: 0; padding: 60vh 8vw 80vh; background: #1d2430; color: #f2efe8; font: 600 clamp(32px, 6vw, 84px)/1.05 system-ui; }
  h2 { font: inherit; margin: 0; max-width: 12em; }
  .line { display: block; position: relative; width: fit-content; }
  .line > span { display: block; white-space: nowrap; }
  .line::after { content: ""; position: absolute; inset: 0; background: #ff7a59; transform-origin: right; }
  .line > span { clip-path: inset(0 100% -.2em 0); }
  .line::after { clip-path: inset(0 100% -.2em 0); }
  .play .line > span { animation: open .6s cubic-bezier(.215,.61,.355,1) calc(var(--i) * .15s) forwards; }
  .play .line::after {
    animation:
      open  .6s cubic-bezier(.215,.61,.355,1) calc(var(--i) * .15s) forwards,
      leave .6s cubic-bezier(.645,.045,.355,1) calc(var(--i) * .15s + .3s) forwards;
  }
  @keyframes open  { to { clip-path: inset(0 0 -.2em 0); } }   /* -.2em leaves room for g and y */
  @keyframes leave { to { transform: scaleX(0); } }
</style>
<h2 data-reveal>Placeholder words that break over a few lines and arrive one line at a time</h2>
<script>
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function splitLines(el) {
    const words = el.textContent.trim().split(/\s+/);
    el.innerHTML = words.map(w => `<i style="font-style:normal">${w}</i>`).join(' ');
    const rows = new Map();
    for (const w of el.children) {
      if (!rows.has(w.offsetTop)) rows.set(w.offsetTop, []);
      rows.get(w.offsetTop).push(w.textContent);
    }
    el.replaceChildren(...[...rows.values()].map((row, i) => {
      const line = document.createElement('span');
      const text = document.createElement('span');
      line.className = 'line';
      line.style.setProperty('--i', i);
      text.textContent = row.join(' ') + ' ';
      line.append(text);
      return line;
    }));
  }

  if (!calm) document.fonts.ready.then(() => {
    const seen = new IntersectionObserver(entries => {
      for (const e of entries) if (e.isIntersecting) {
        e.target.classList.add('play');
        seen.unobserve(e.target);
        // Put the plain text back when done, so it can wrap again on resize
        const plain = e.target.dataset.plain;
        const wait = 900 + e.target.children.length * 150 + 200;
        setTimeout(() => { e.target.textContent = plain; }, wait);
      }
    }, { rootMargin: '0px 0px -10% 0px' });

    document.querySelectorAll('[data-reveal]').forEach(el => {
      el.dataset.plain = el.textContent;
      splitLines(el);
      seen.observe(el);
    });
  });
</script>
</html>
```

**Reduced motion.** The text is never split or hidden. It is simply there.

**When not to use it.** Long paragraphs, text people need at once such as prices or errors, or every heading on a page. One line takes 0.9 s, and seven lines take 1.8 s.

## 2. Paint to reveal a second picture

**What it does.** Moving the pointer uncovers a second picture that lines up exactly with the first. On the site a helmet appears over a face.

**How it works**
1. Stack two pictures that line up exactly.
2. Drop round dabs along the pointer's path and fill the gaps.
3. Shrink each dab until it is gone.
4. Draw the second picture only where the dabs are.

**Key numbers.** The site runs a fluid simulation on a 144 × 90 grid with a hard cut at 0.1. The site also has a second way in: pointing at the small race card wipes the whole helmet on in 1.5 s and off in 1 s. This version is simpler: overlapping circles in place of fluid, so the edge does not swirl. Its own settings are 700 ms of life and a radius of 9% of the width.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Paint to reveal</title>
<style>
  body { margin: 0; background: #ece9e2; }
  .stage { position: relative; height: 100vh; overflow: hidden; }
  .stage canvas { position: absolute; inset: 0; width: 100%; height: 100%; }
  button { position: absolute; left: 24px; bottom: 24px; padding: 12px 18px; font: 600 16px system-ui; }
</style>
<div class="stage">
  <canvas id="base" role="img" aria-label="A plain sphere"></canvas>
  <canvas id="paint" aria-hidden="true"></canvas>
  <button id="swap" aria-pressed="false">Show the other version</button>
</div>
<script>
  const LIFE = 700;      // ms a dab of paint lives
  const SIZE = 0.09;     // dab radius as a share of the stage width
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const stage = document.querySelector('.stage');
  const base = document.getElementById('base'), paint = document.getElementById('paint');
  const ctx = paint.getContext('2d');
  const hidden = document.createElement('canvas');
  let dabs = [], last = null, showAll = false, running = false;

  // Two placeholder pictures that line up exactly. Swap in two photos here.
  function picture(canvas, inner, outer, stripes) {
    const c = canvas.getContext('2d'), w = canvas.width, h = canvas.height;
    const r = Math.min(w, h) * .34, g = c.createRadialGradient(w/2 - r/3, h/2 - r/3, r/8, w/2, h/2, r);
    g.addColorStop(0, inner); g.addColorStop(1, outer);
    c.fillStyle = g; c.beginPath(); c.arc(w/2, h/2, r, 0, 7); c.fill();
    if (stripes) {
      c.save(); c.clip(); c.strokeStyle = '#13213c'; c.lineWidth = r / 8;
      for (let y = -r; y < r * 2; y += r / 3) {
        c.beginPath(); c.moveTo(w/2 - r, h/2 + y); c.lineTo(w/2 + r, h/2 + y - r/2); c.stroke();
      }
      c.restore();
    }
  }

  function resize() {
    const d = Math.min(devicePixelRatio, 1.5);
    for (const c of [base, paint, hidden]) {
      c.width = stage.clientWidth * d; c.height = stage.clientHeight * d;
    }
    picture(base, '#ffffff', '#b9b3a6', false);
    picture(hidden, '#ffd27a', '#e0562f', true);
    draw();
  }

  function draw(now = performance.now()) {
    ctx.globalCompositeOperation = 'source-over';
    ctx.clearRect(0, 0, paint.width, paint.height);
    if (showAll) { ctx.drawImage(hidden, 0, 0); return; }
    dabs = dabs.filter(p => now - p.t < LIFE);
    if (!dabs.length) return;
    // 1. Draw the shape of the trail
    ctx.beginPath();
    for (const p of dabs) {
      const left = 1 - (now - p.t) / LIFE;
      const r = paint.width * SIZE * Math.sin(left * Math.PI / 2);
      ctx.moveTo(p.x + r, p.y); ctx.arc(p.x, p.y, r, 0, Math.PI * 2);
    }
    ctx.fill();
    // 2. Keep the second picture only where the shape is
    ctx.globalCompositeOperation = 'source-in';
    ctx.drawImage(hidden, 0, 0);
  }

  function loop(now) {
    draw(now);
    if (dabs.length) requestAnimationFrame(loop); else running = false;
  }

  if (!calm) stage.addEventListener('pointermove', e => {
    const box = stage.getBoundingClientRect(), k = paint.width / box.width;
    const p = { x: (e.clientX - box.left) * k, y: (e.clientY - box.top) * k };
    const from = last && performance.now() - last.t < 100 ? last : p;
    const steps = Math.max(1, Math.ceil(Math.hypot(p.x - from.x, p.y - from.y) / 12));
    const t = performance.now();
    for (let i = 1; i <= steps; i++) // fill the gap so fast moves stay joined
      dabs.push({ x: from.x + (p.x - from.x) * i / steps, y: from.y + (p.y - from.y) * i / steps, t });
    last = { ...p, t };
    if (!running) { running = true; requestAnimationFrame(loop); }
  });

  document.getElementById('swap').addEventListener('click', e => {
    showAll = !showAll;
    e.currentTarget.setAttribute('aria-pressed', showAll);
    draw();
  });
  addEventListener('resize', resize);
  resize();
</script>
</html>
```

**Reduced motion.** No painting. The button swaps the two pictures at once. It also serves keyboard users.

**When not to use it.** When the hidden picture carries needed information, when the pictures do not line up, or on phones without a plan for scrolling. The site needed a "Tap to lock" button for that. In this example a finger drag mostly scrolls, so the button does the work.

## 3. Hero that shrinks into the page

**What it does.** The full-screen picture becomes a small framed picture while large text runs behind it.

**How it works**
1. Make a section two screens tall.
2. Hold a one-screen panel inside it with `position: sticky`.
3. Turn the scroll position into a number from 0 to 1.
4. Use it to crop the picture, drain its colour and move the text.

**Key numbers.** One screen of scrolling, `power1.inOut` (gently slow at both ends, the same as `ease` in the code), colour drained at the same time. The site scales the whole picture inside its 3D canvas. This version crops it with `clip-path`, which is lighter.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Shrinking hero</title>
<style>
  body { margin: 0; background: #20302b; color: #f3f0e6; font-family: system-ui; }
  .scene { height: 200vh; }
  .hold { position: sticky; top: 0; height: 100vh; overflow: hidden; display: grid; place-items: center; }
  .band { position: absolute; white-space: nowrap; font: 800 13vw/1 system-ui; }
  .band.a { top: 22vh; color: #e7a15a; } .band.b { bottom: 22vh; }
  .photo {
    --p: 0;
    position: absolute; inset: 0; display: grid; place-items: center;
    background: radial-gradient(circle at 50% 45%, #f7d9b8 0 16vh, #7fa6b8 16.2vh);
    clip-path: inset(calc(var(--p) * 33%) calc(var(--p) * 33%));
    filter: grayscale(var(--p));
  }
  .next { min-height: 100vh; padding: 10vw; font-size: 28px; }
  @media (prefers-reduced-motion: reduce) {
    .scene { height: auto; }
    .hold { position: relative; }
  }
</style>
<section class="scene">
  <div class="hold">
    <div class="band a" aria-hidden="true">FIRST LINE FIRST LINE FIRST LINE</div>
    <div class="band b" aria-hidden="true">SECOND LINE SECOND LINE SECOND LINE</div>
    <div class="photo" role="img" aria-label="Placeholder portrait"></div>
  </div>
</section>
<section class="next">The page carries on here.</section>
<script>
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    const scene = document.querySelector('.scene');
    const photo = document.querySelector('.photo');
    const [a, b] = document.querySelectorAll('.band');
    const ease = t => t < .5 ? 2 * t * t : 1 - (-2 * t + 2) ** 2 / 2;
    let queued = false;

    function update() {
      queued = false;
      const box = scene.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, -box.top / (box.height - innerHeight)));
      photo.style.setProperty('--p', ease(p));
      a.style.transform = `translateX(${20 - p * 30}vw)`;
      b.style.transform = `translateX(${-30 + p * 30}vw)`;
    }
    const ask = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
    addEventListener('scroll', ask, { passive: true });
    addEventListener('resize', ask);
    update();
  }
</script>
</html>
```

**Reduced motion.** The section returns to one screen, the picture stays full size and the text bands stay hidden behind it.

**When not to use it.** When the picture has text or a button in it that would be cropped, or when visitors come for something just below the hero. On a phone the crop leaves a narrow slice (seen at 390 px), so keep the subject in the middle third or use a smaller side crop there.

## 4. Sideways gallery with a page colour change

**What it does.** Scrolling down moves pictures sideways, and the page goes from dark to light on the way.

**How it works**
1. Measure how much wider the row is than the window.
2. Make the section that much taller, so distances match.
3. Hold the row with `position: sticky` and move it left.
4. Shift each picture slightly inside its frame.
5. Blend the background in the middle of the trip.

**Key numbers.** Only at 992 px and wider. About 1 s of catch-up. Pictures shift up to 4 rem in their frames. The colour goes from `#282C20` to `#F4F4ED`. The example uses its own colours and a 40 px shift each way.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Sideways gallery</title>
<style>
  body { margin: 0; background: #23312c; color: #f3f0e6; font-family: system-ui; }
  .pad { min-height: 70vh; padding: 10vw; font-size: 28px; }
  .track { display: grid; gap: 40px; padding: 8vw; max-width: 560px; margin: 0 auto; }
  figure { margin: 0; }
  .frame { overflow: hidden; aspect-ratio: 4/5; }
  .frame i { display: block; height: 100%; background: repeating-linear-gradient(60deg, var(--c) 0 40px, #0002 40px 80px), var(--c); }
  figcaption { margin-top: 10px; font-size: 16px; }

  .wide .hold { position: sticky; top: 0; height: 100vh; overflow: hidden; display: flex; align-items: center; }
  .wide .track { display: flex; gap: 10vw; padding: 0 12vw; width: max-content; max-width: none; margin: 0; will-change: transform; }
  .wide figure { width: 26vw; }
  .wide figure:nth-child(even) { width: 18vw; margin-top: 26vh; }
  .wide .frame i { width: calc(100% + 80px); margin-left: -40px; }
</style>
<div class="pad">Before the gallery</div>
<section class="gallery"><div class="hold"><div class="track">
  <figure><div class="frame"><i style="--c:#d98e5f"></i></div><figcaption>Picture one</figcaption></figure>
  <figure><div class="frame"><i style="--c:#7ba7a0"></i></div><figcaption>Picture two</figcaption></figure>
  <figure><div class="frame"><i style="--c:#c9b45a"></i></div><figcaption>Picture three</figcaption></figure>
  <figure><div class="frame"><i style="--c:#a77b9c"></i></div><figcaption>Picture four</figcaption></figure>
  <figure><div class="frame"><i style="--c:#6d8fc4"></i></div><figcaption>Picture five</figcaption></figure>
</div></div></section>
<div class="pad">After the gallery</div>
<script>
  const gallery = document.querySelector('.gallery'), track = document.querySelector('.track');
  const photos = [...document.querySelectorAll('.frame i')];
  const wide = matchMedia('(min-width: 992px) and (prefers-reduced-motion: no-preference)');
  const FROM = [35, 49, 44], TO = [243, 240, 230];   // page colour, start and end
  const INK_FROM = '#f3f0e6', INK_TO = '#23312c';
  let distance = 0, shown = 0, goal = 0, ticking = false;

  function measure() {
    gallery.classList.toggle('wide', wide.matches);
    if (!wide.matches) {
      gallery.style.height = track.style.transform = '';
      document.body.style.background = document.body.style.color = '';
      photos.forEach(p => p.style.transform = '');
      return;
    }
    distance = track.scrollWidth - innerWidth;
    gallery.style.height = `${distance + innerHeight}px`;
    shown = goal = progress();
    paint();
  }
  const progress = () => Math.min(1, Math.max(0, -gallery.getBoundingClientRect().top / distance));

  function paint() {
    track.style.transform = `translate3d(${-shown * distance}px,0,0)`;
    for (const p of photos) {
      const box = p.parentElement.getBoundingClientRect();
      const across = Math.min(1, Math.max(0, (box.left + box.width) / (innerWidth + box.width)));
      p.style.transform = `translateX(${(0.5 - across) * 80}px)`;
    }
    const k = Math.min(1, Math.max(0, (shown - .35) / .3));   // change in the middle third
    document.body.style.background = `rgb(${FROM.map((v, i) => Math.round(v + (TO[i] - v) * k))})`;
    document.body.style.color = k > .5 ? INK_TO : INK_FROM;
  }
  function tick() {
    shown += (goal - shown) * .12;                            // soft catch-up
    if (Math.abs(goal - shown) < .0004) { shown = goal; ticking = false; }
    paint();
    if (ticking) requestAnimationFrame(tick);
  }
  addEventListener('scroll', () => {
    if (!wide.matches) return;
    goal = progress();
    if (!ticking) { ticking = true; requestAnimationFrame(tick); }
  }, { passive: true });
  addEventListener('resize', measure);
  wide.addEventListener('change', measure);
  measure();
</script>
</html>
```

**Reduced motion.** The pictures become an ordinary column and the colour stays put. Phones get the same version.

**When not to use it.** Content people compare or search, since they cannot skip ahead. Keep text off the background halfway through the blend: contrast is poor there, and the small captions in this example suffer from it for a moment.

## 5. Object that travels between sections

**What it does.** One object leaves the hero, turns, crosses the text and lands as a small icon.

**How it works**
1. Put three empty boxes in the layout where the object should be.
2. Measure their centres and sizes.
3. Join them with a smooth curve.
4. Use scroll progress to place, size and turn one object along it.
5. Measure again whenever the layout changes.

**Key numbers.** Three stops. The model turns from about 82° to 720°. The trip follows the scroll with no extra delay. The site uses a 3D helmet on one page and a photograph on another. The curve here is a simplified one.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Travelling object</title>
<style>
  body { margin: 0; background: #14161c; color: #eceae4; font-family: system-ui; }
  .journey { position: relative; }
  .journey section { min-height: 100vh; display: flex; align-items: center; padding: 0 8vw; gap: 6vw; box-sizing: border-box; }
  .journey h2 { font-size: clamp(32px, 6vw, 88px); margin: 0; }
  .mid { justify-content: center; } .end { justify-content: flex-end; }
  .stop { flex: none; aspect-ratio: 1; }
  .s1 { width: 38vw; } .s2 { width: 20vw; } .s3 { width: 64px; }
  .mover { position: absolute; left: 0; top: 0; width: 100px; height: 100px; pointer-events: none; will-change: transform; }
  .mover svg { width: 100%; height: 100%; display: block; }
</style>
<main class="journey">
  <section><div class="stop s1"></div><h2>It starts large</h2></section>
  <section class="mid"><h2>crosses</h2><div class="stop s2"></div><h2>the text</h2></section>
  <section class="end"><h2>and lands small</h2><div class="stop s3"></div></section>
  <div class="mover" aria-hidden="true">
    <svg viewBox="0 0 100 100"><circle cx="50" cy="50" r="48" fill="#f0a04b"/><path d="M8 40h84v20H8z" fill="#14161c"/><circle cx="50" cy="26" r="9" fill="#fff"/></svg>
  </div>
</main>
<script>
  const root = document.querySelector('.journey'), mover = document.querySelector('.mover');
  const stops = [...document.querySelectorAll('.stop')];
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let pts = [], queued = false;

  function measure() {                       // where are the three placeholders?
    const o = root.getBoundingClientRect();
    pts = stops.map(s => {
      const b = s.getBoundingClientRect();
      return { x: b.left - o.left + b.width / 2, y: b.top - o.top + b.height / 2, size: b.width };
    });
    update();
  }
  const mix = (a, b, t) => a + (b - a) * t;
  const curve = (a, b, c, d, t) => {         // cubic Bezier for one number
    const u = 1 - t;
    return u*u*u*a + 3*u*u*t*b + 3*u*t*t*c + t*t*t*d;
  };
  function update() {
    queued = false;
    const top = -root.getBoundingClientRect().top;
    const p = calm ? 0 : Math.min(1, Math.max(0, top / (root.offsetHeight - innerHeight)));
    const leg = p < .5 ? 0 : 1, t = p < .5 ? p * 2 : p * 2 - 1;
    const a = pts[leg], b = pts[leg + 1], dy = b.y - a.y;
    // Handles straight below and above each stop give a smooth S shape
    const x = curve(a.x, a.x, b.x, b.x, t);
    const y = curve(a.y, a.y + dy * .4, b.y - dy * .4, b.y, t);
    const s = mix(a.size, b.size, t) / 100;
    mover.style.transform = `translate(${x - 50}px,${y - 50}px) rotate(${p * 640}deg) scale(${s})`;
  }
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener('scroll', ask, { passive: true });
  new ResizeObserver(measure).observe(root); // measure again when the layout changes
</script>
</html>
```

**Reduced motion.** The object stays in its first place. The other two boxes stay empty, so check that the layout still looks right, or put a still copy in each.

**When not to use it.** Pages with dense text, since the object covers it, or when the sections change height often.

## 6. Rolling letters on hover

**What it does.** Each letter of a link slides up and an identical one follows from below.

**How it works**
1. Wrap each letter in its own element.
2. Add a copy one line below. Here a text shadow does it, so no second set of letters is needed.
3. Hide what falls outside the line.
4. Move every letter up by one line, each slightly later than the last.

**Key numbers.** 0.6 s, `power3.out`, letters 0.02 s apart, and the same on the way back.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Rolling letters</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-content: center; gap: 32px; background: #f1eee6; font: 700 40px/1.2 system-ui; }
  a { color: #1c2a3a; text-decoration: none; }
  a:focus-visible { outline: 3px solid #1c2a3a; outline-offset: 6px; }
  .roll { display: inline-flex; overflow: hidden; white-space: pre; }
  .roll b {
    font: inherit; display: block; text-shadow: 0 1.2em 0 currentColor;
    transition: transform .6s cubic-bezier(.165,.84,.44,1) calc(var(--i) * 20ms);
  }
  @media (hover: hover) { a:hover .roll b { transform: translateY(-1.2em); } }
  a:focus-visible .roll b { transform: translateY(-1.2em); }
  @media (prefers-reduced-motion: reduce) {
    .roll b { transition: none; }
    a:hover .roll b, a:focus-visible .roll b { transform: none; }
    a:hover { box-shadow: 0 3px 0 currentColor; }
  }
</style>
<a href="#one" data-roll>Sample link</a>
<a href="#two" data-roll>Another sample</a>
<script>
  document.querySelectorAll('[data-roll]').forEach(link => {
    const text = link.textContent;
    const box = document.createElement('span');
    box.className = 'roll';
    box.setAttribute('aria-hidden', 'true');
    [...text].forEach((ch, i) => {
      const b = document.createElement('b');
      b.textContent = ch;
      b.style.setProperty('--i', i);
      box.append(b);
    });
    link.setAttribute('aria-label', text);   // read as one phrase
    link.replaceChildren(box);
  });
</script>
</html>
```

**Reduced motion.** No movement. An underline appears on hover.

**When not to use it.** Links inside paragraphs, long labels, or scripts with joined letters such as Arabic or Devanagari, where splitting breaks the word. Colour does not change, so it is not a sign on its own that something is a link.

## 7. Card fan that makes room

**What it does.** A stack of cards springs open like a hand of cards. Pointing at one lifts it and its neighbours move aside.

**How it works**
1. Place all cards on the same spot.
2. Give each one a position, turn and size based on its distance from the middle.
3. When the fan comes into view, change from stack to fan with a springy curve.
4. On hover, lift one card and push the others by an amount that falls with distance.

**Key numbers.** Seven cards turned −21° to 21° in steps of 7°. The stack first rises 10 rem in 0.8 s (`power2.out`), a step this example leaves out. 1.2 s to open and 0.5 s on hover, both `elastic.out(1, 0.75)`. The hovered card lifts 2.5 rem and grows 8%. The site halves the sideways spread below 992 px; the example uses 40%.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Card fan</title>
<style>
  body { margin: 0; padding: 110vh 0 40vh; background: #ece8df; font-family: system-ui; }
  .fan { position: relative; height: 420px; margin: 0; padding: 0; list-style: none; overflow-x: clip; }
  .fan li { position: absolute; left: 50%; top: 0; margin-left: -100px; z-index: var(--z); }
  .fan a {
    display: grid; place-items: end start; box-sizing: border-box; width: 200px; height: 300px; padding: 18px;
    border-radius: 24px; background: var(--c); color: #14161c; font-weight: 700; text-decoration: none;
    transform: translate(var(--x, 0px), var(--y, 0px)) rotate(var(--r, 0deg)) scale(var(--s, .8));
    transition: transform var(--time, 1.2s) var(--spring, ease-out) var(--wait, 0s);
  }
  .fan a:focus-visible { outline: 3px solid #14161c; outline-offset: 4px; }
  @media (prefers-reduced-motion: reduce) { .fan a { transition: none; } }
</style>
<ul class="fan"></ul>
<script>
  // Placeholder cards
  const fan = document.querySelector('.fan'), N = 7, MID = (N - 1) / 2;
  const colours = ['#e59a6b', '#88b3a8', '#d9c268', '#8fa9d6', '#c596b7', '#a7c07a', '#e0b4a0'];
  fan.innerHTML = colours.map((c, i) =>
    `<li style="--z:${10 - Math.abs(i - MID)}"><a href="#card${i + 1}" style="--c:${c}">Card ${i + 1}</a></li>`).join('');
  const cards = [...fan.querySelectorAll('a')];

  // A spring as a CSS linear() curve: goes past the end, comes back, settles
  const spring = Array.from({ length: 41 }, (_, i) => {
    const t = i / 40;
    return i === 40 ? 1 : +(1 - 2 ** (-10 * t) * Math.cos(t * 2 * Math.PI / .75)).toFixed(4);
  });
  if (CSS.supports('transition-timing-function', 'linear(0, 1)'))
    fan.style.setProperty('--spring', `linear(${spring})`);

  let open = false, active = -1;
  function layout() {
    const spread = innerWidth < 992 ? .4 : 1;
    cards.forEach((card, i) => {
      const d = i - MID, away = Math.abs(d);
      let x = d * 125 * spread, y = away ** 2 * 11, r = d * 7, s = 1 - away * .07;
      if (!open) { x = 0; y = 130; r = d; s = .85; }
      if (active >= 0) {
        const gap = i - active;
        if (gap === 0) { y -= 34; s *= 1.08; }
        else { x += Math.sign(gap) * 60 * spread / Math.abs(gap); r += Math.sign(gap) * 2 / Math.abs(gap); }
      }
      const set = (k, v) => card.style.setProperty(k, v);
      set('--x', x + 'px'); set('--y', y + 'px'); set('--r', r + 'deg'); set('--s', s);
      set('--time', active >= 0 || settled ? '.5s' : '1.2s');
      set('--wait', (active >= 0 ? Math.abs(i - active) * .02 : settled ? 0 : away * .07) + 's');
    });
  }
  let settled = false;
  cards.forEach((card, i) => {
    const on = () => { if (open) { settled = true; active = i; layout(); } };
    const off = () => { active = -1; layout(); };
    card.parentElement.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse') on(); });
    card.parentElement.addEventListener('pointerleave', off);
    card.addEventListener('focus', () => { if (card.matches(':focus-visible')) on(); });
    card.addEventListener('blur', off);
  });
  new IntersectionObserver(([e], o) => {
    if (e.isIntersecting) { open = true; layout(); o.disconnect(); }
  }, { threshold: .35 }).observe(fan);
  addEventListener('resize', layout);
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) open = true;
  layout();
</script>
</html>
```

**Reduced motion.** The fan is already open, and hover changes happen at once.

**When not to use it.** More than about nine cards, cards with text people must read, or content that only exists on hover. On phones the outer cards are cut off, so they need another way in.

## 8. Menu with a curved edge

**What it does.** A full-screen menu drops down with a rounded lower edge, and the links follow with a small bounce.

**How it works**
1. Cover the screen with the menu and clip it to a flat ellipse at the top, so it cannot be seen.
2. On open, grow the ellipse until it covers the screen.
3. Bring the links up one after another.
4. Close faster than you open.
5. Lock the page behind it and let Escape close it.

**Key numbers.** 0.8 s, `power3.out`, from `ellipse(120% 0% at 50% 0%)` to `ellipse(120% 100% at 50% 20%)`. Links start at 0.35 s, 0.08 s apart, 0.6 s each. Closing plays the same movement backwards, 1.5 times faster, so 0.53 s. Escape and the page lock for keyboards are additions: on the site itself Escape does not close the menu.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Curved menu</title>
<style>
  body { margin: 0; background: #f1eee6; color: #1d2b26; font-family: system-ui; }
  header { position: fixed; inset: 0 0 auto; z-index: 2; display: flex; justify-content: flex-end; padding: 20px; }
  header button { padding: 12px 20px; font: 600 16px system-ui; border: 2px solid; border-radius: 8px; background: #f1eee6; color: #1d2b26; }
  :focus-visible { outline: 3px solid #e58a4e; outline-offset: 4px; }
  main { padding: 20vh 8vw; font-size: 28px; min-height: 120vh; }
  nav {
    position: fixed; inset: 0; z-index: 1; display: grid; place-content: center; gap: 12px;
    background: #1d2b26; visibility: hidden;
    clip-path: ellipse(120% 0% at 50% 0%);
    transition: clip-path .53s cubic-bezier(.895,.03,.685,.22), visibility 0s .53s;
  }
  nav a {
    color: #f1eee6; font: 700 clamp(40px, 8vw, 96px)/1.05 system-ui; text-align: center; text-decoration: none;
    opacity: 0; transform: translateY(20px); transition: opacity .2s, transform .2s;
  }
  .open nav {
    visibility: visible; clip-path: ellipse(120% 100% at 50% 20%);
    transition: clip-path .8s cubic-bezier(.165,.84,.44,1), visibility 0s;
  }
  .open nav a {
    opacity: 1; transform: none;
    transition: opacity .3s calc(.35s + var(--i) * .08s), transform .6s cubic-bezier(.34,1.3,.64,1) calc(.35s + var(--i) * .08s);
  }
  .open { overflow: hidden; }
  @media (prefers-reduced-motion: reduce) {
    nav, .open nav, nav a, .open nav a { transition: none; }
  }
</style>
<header><button aria-expanded="false" aria-controls="menu">Menu</button></header>
<nav id="menu" aria-label="Main">
  <a href="#a" style="--i:0">First</a><a href="#b" style="--i:1">Second</a>
  <a href="#c" style="--i:2">Third</a><a href="#d" style="--i:3">Fourth</a>
</nav>
<main>Placeholder page text sits here.</main>
<script>
  const button = document.querySelector('header button'), nav = document.getElementById('menu');
  const page = document.querySelector('main');
  function set(open) {
    document.documentElement.classList.toggle('open', open);
    button.setAttribute('aria-expanded', open);
    button.textContent = open ? 'Close' : 'Menu';
    page.inert = open;                       // keyboard cannot wander behind the menu
  }
  const isOpen = () => button.getAttribute('aria-expanded') === 'true';
  button.addEventListener('click', () => set(!isOpen()));   // a real button also answers Enter and Space
  nav.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && isOpen()) { set(false); button.focus(); } });
</script>
</html>
```

**Reduced motion.** The menu appears and disappears at once.

**When not to use it.** Desktop sites with four or five links and room to show them, or tools where people open the menu many times a day.

## Using them together

- Pick one large effect per page (2, 3, 4 or 5) and one small one (1, 6 or 7). The site uses nearly all of them at once, and that needs a strong subject to hold it.
- Repeat the same reveal everywhere. That is what makes the site's pages feel related.
- Build the still version first. If the page works without motion, the effect is safe to add.
