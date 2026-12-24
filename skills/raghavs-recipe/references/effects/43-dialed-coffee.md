# Dialed Coffee: eight effects rebuilt

Eight effects worth learning from this site, each with a small example to paste into an empty `.html` file. All code, shapes, colours and words are my own. Nothing is copied from the site.

**About the examples**

- All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.
- Only effect 4 loads a library: Three.js, from cdn.jsdelivr.net. The rest is plain HTML, CSS and JavaScript.
- "On the site" lists numbers from the site's own script. "In the example" explains where mine differ.
- *Reduced motion* is a system setting for people who get dizzy or distracted by movement. Every example respects it.

| # | Effect | Difficulty | Best for |
|---|---|---|---|
| 1 | Loader that lifts like a curtain | Easy | Pages with heavy 3D or video |
| 2 | Letters arriving from alternate sides | Easy | One or two large titles |
| 3 | Full-screen panels that wipe over each other | Medium | A few products or chapters |
| 4 | 3D object in front of the text, more objects behind | Hard | One main product |
| 5 | Drag to change the product | Medium | Two to five variants |
| 6 | Sheets pushed by the pointer | Medium | A calm hero section |
| 7 | Liquid drops that leave a trail | Hard | A small surprise, such as a footer |
| 8 | Page that rises over the old one | Easy | Moving between pages |

## 1. Loader that lifts like a curtain

**What it does.** A percentage counts up with two short pauses. The coloured layer is then cut away from the bottom upwards and shows the page.

**How it works**

1. Cover the page with a fixed layer.
2. Move the number along a prepared path. A flat piece in the path is a pause.
3. Wait for two things: the count has finished and the real files are ready.
4. Animate `clip-path`, which sets the visible part of the layer. This moves no other element.
5. Set an upper time limit, so a failed file cannot trap the visitor.

**Key numbers**

- On the site: at least 2.2 s; pauses at 44 to 54% (70 to 120 ms) and 80 to 88% (50 to 90 ms); exit 0.9 s with `cubic-bezier(0.569, 0.006, 0.072, 0.993)`.
- In the example: the same minimum and exit time, fixed pauses, and a limit of 6 s.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Curtain loader</title>
<style>
  body { margin: 0; font: 18px/1.4 system-ui, sans-serif; background: #eef1ea; color: #1d2a24; }
  main { min-height: 100vh; display: grid; place-items: center; }
  h1 { font-size: clamp(3rem, 12vw, 9rem); margin: 0; }
  .loader { position: fixed; inset: 0; z-index: 10; background: #1d3a30; color: #eef1ea;
            padding: 2rem; clip-path: inset(0); }
  .loader.is-done { clip-path: inset(0 0 100% 0); visibility: hidden;
    transition: clip-path .9s cubic-bezier(.57, 0, .07, 1), visibility 0s .9s; }
  .count { font-size: clamp(3rem, 10vw, 7rem); font-variant-numeric: tabular-nums; }
  .bar { position: absolute; left: 0; bottom: 0; width: 100%; height: 4px;
         background: currentColor; transform: scaleX(0); transform-origin: left; }
</style>

<div class="loader" role="status">
  <span class="count" aria-hidden="true">0%</span>
  <span class="bar"></span>
  <span style="position:absolute;opacity:0">Loading</span>
</div>
<main><h1>Your page</h1></main>
<noscript><style>.loader { display: none }</style></noscript>

<script>
  const loader = document.querySelector('.loader');
  const count = loader.querySelector('.count');
  const bar = loader.querySelector('.bar');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;

  if (reduced) count.textContent = 'Loading';

  // The real work. Add your own promises (images, 3D files) to this list.
  const work = Promise.all([document.fonts.ready]);
  // Never hold a visitor for longer than this, even if a file fails.
  const limit = new Promise(done => setTimeout(done, 6000));
  const ready = Promise.race([work.catch(() => {}), limit]);

  // Points of [time, progress], both from 0 to 1. Equal progress is a pause.
  const steps = [[0, 0], [.4, .48], [.45, .48], [.78, .84], [.82, .84], [1, 1]];
  const smooth = t => t * t * (3 - 2 * t);
  function staged(t) {
    const i = Math.max(1, steps.findIndex(s => s[0] >= t));
    const [t0, p0] = steps[i - 1], [t1, p1] = steps[i];
    return p0 + (p1 - p0) * smooth((t - t0) / (t1 - t0));
  }

  function play(ms) {
    return new Promise(done => {
      const start = performance.now();
      requestAnimationFrame(function frame(now) {
        const t = Math.min(1, Math.max(0, (now - start) / ms));
        const p = staged(t);
        count.textContent = Math.round(p * 100) + '%';
        bar.style.transform = `scaleX(${p})`;
        t < 1 ? requestAnimationFrame(frame) : done();
      });
    });
  }

  Promise.all([ready, reduced ? null : play(2200)]).then(() => {
    if (reduced) loader.remove();
    else loader.classList.add('is-done');
  });
</script>
</html>
```

**Reduced motion.** The count is skipped and the layer disappears as soon as the files are ready.

**When not to use it.** Skip it when the page is ready in under a second: you would only add waiting time. Show it on the first visit, not on every page.

## 2. Letters arriving from alternate sides

**What it does.** Each letter slides out of its own slot. The first line comes from below, the second from above.

**How it works**

1. Split the title into lines and letters.
2. Put each letter in a box that hides what is outside it.
3. Push the letter out of the box: down for odd lines, up for even ones.
4. When 20% of the title is visible, slide everything back with small delays. (The site's code asks for 20% too, but another part of it cancels that, so its titles start at the very edge of the screen.)
5. Keep one unsplit copy for screen readers (software that reads the page aloud) and hide the split letters from them.

**Key numbers**

- On the site: 1.2 s, `cubic-bezier(0.616, 0.007, 0.132, 1.002)`, 0.02 s between letters, 0.12 s between lines, 0.15 s delay, once.
- In the example: the same times and a rounded curve. The `|` sign marks the line break.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Letters from alternate sides</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui, sans-serif; background: #f4efe6; color: #22304a; }
  section { min-height: 100vh; display: grid; align-content: center; padding: 5vw; }
  h2 { font-size: clamp(3rem, 12vw, 10rem); line-height: 1; margin: 0; font-weight: 500; }
  .line { display: block; white-space: nowrap; }
  .mask { display: inline-block; overflow: hidden; white-space: pre; padding-bottom: .12em; margin-bottom: -.12em; }
  .mask > span { display: inline-block; transform: translateY(calc(var(--from) * 115%)); }
  .is-in .mask > span { transform: none;
    transition: transform 1.2s cubic-bezier(.62, 0, .13, 1) var(--delay); }
  .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }
  @media (prefers-reduced-motion: reduce) {
    .mask > span { transform: none; transition: none !important; }
  }
</style>

<section><p>Scroll down.</p></section>
<section><h2 data-rise>Open the|window wide</h2></section>
<section><h2 data-rise>Let the|morning in</h2></section>

<script>
  const watcher = new IntersectionObserver(entries => {
    for (const e of entries) if (e.isIntersecting) {
      e.target.classList.add('is-in');
      watcher.unobserve(e.target);          // play once
    }
  }, { threshold: .2 });

  document.querySelectorAll('[data-rise]').forEach(title => {
    const lines = title.textContent.split('|');
    // An unbroken copy for screen readers.
    const copy = Object.assign(document.createElement('span'),
      { className: 'sr', textContent: lines.join(' ') });
    title.replaceChildren(copy);

    lines.forEach((text, row) => {
      const line = document.createElement('span');
      line.className = 'line';
      line.setAttribute('aria-hidden', 'true');
      line.style.setProperty('--from', row % 2 ? -1 : 1);     // below, above, below...
      [...text].forEach((letter, i) => {
        const mask = document.createElement('span');
        const inner = document.createElement('span');
        mask.className = 'mask';
        inner.textContent = letter;
        inner.style.setProperty('--delay', `${.15 + row * .12 + i * .02}s`);
        mask.append(inner);
        line.append(mask);
      });
      title.append(line);
    });
    watcher.observe(title);
  });
</script>
</html>
```

**Reduced motion.** The letters stand in place from the start.

**When not to use it.** Not for body text, buttons or every heading on the page. Avoid it for scripts with joined letters, such as Arabic, because splitting breaks the joins. Choose line breaks that also fit a phone.

## 3. Full-screen panels that wipe over each other

**What it does.** The screen stays still while the next panel is uncovered from its bottom edge upwards.

**How it works**

1. Make a tall box: one screen of height for each panel.
2. Inside it, hold one screen in place with `position: sticky`.
3. Lay all panels on top of each other in that screen.
4. Turn the scroll position into a number: 0 is panel one, 1 is panel two.
5. Use it to set how much of each panel is uncovered, and move the background slightly the other way.

**Key numbers**

- On the site: one screen per section, picture shift 6%, the active product changes at 50%. After 140 ms of stillness or at 80%, the page finishes the step in 0.8 s.
- In the example: shift 5% and no automatic finishing, so the visitor keeps control of the scroll.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stacked panels</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui, sans-serif; }
  .intro { min-height: 60vh; display: grid; place-items: center; }
  .panel { min-height: 100vh; position: relative; overflow: hidden; display: grid; place-items: center; color: #fff; }
  .panel h2 { position: relative; font-size: clamp(3rem, 12vw, 9rem); margin: 0; }
  .art { position: absolute; inset: -6% 0; }
  .a .art { background: radial-gradient(circle at 70% 60%, #ffb35c 0 18%, #b8461f 19%); }
  .b .art { background: radial-gradient(circle at 30% 40%, #bfe6d2 0 22%, #1f6b5a 23%); }
  .c .art { background: radial-gradient(circle at 60% 70%, #d9c8ff 0 14%, #41307a 15%); }

  /* The stacked version. Without it the panels simply follow each other. */
  @media (prefers-reduced-motion: no-preference) {
    .stack { height: calc(var(--n) * 100vh); position: relative; }
    .hold { position: sticky; top: 0; height: 100vh; overflow: hidden; }
    .panel { position: absolute; inset: 0; }
  }
</style>

<div class="intro"><p>Scroll down.</p></div>
<div class="stack" style="--n:3">
  <div class="hold">
    <section class="panel a"><div class="art"></div><h2>Ember</h2></section>
    <section class="panel b"><div class="art"></div><h2>Moss</h2></section>
    <section class="panel c"><div class="art"></div><h2>Dusk</h2></section>
  </div>
</div>
<div class="intro"><p>The page goes on.</p></div>

<script>
  const stack = document.querySelector('.stack');
  const panels = [...stack.querySelectorAll('.panel')];
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));

  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    let queued = false;
    const draw = () => {
      queued = false;
      // 0 at the first panel, 1 at the second, 2 at the third
      const pos = clamp(-stack.getBoundingClientRect().top / innerHeight, 0, panels.length - 1);
      panels.forEach((panel, i) => {
        const shown = i === 0 ? 1 : clamp(pos - i + 1, 0, 1);       // how much is uncovered
        const leaving = clamp(pos - i, 0, 1);
        panel.style.clipPath = `inset(${(1 - shown) * 100}% 0 0 0)`;
        panel.style.visibility = shown === 0 || leaving === 1 ? 'hidden' : 'visible';
        panel.firstElementChild.style.transform = `translateY(${((1 - shown) - leaving) * 5}%)`;
      });
    };
    const ask = () => { if (!queued) { queued = true; requestAnimationFrame(draw); } };
    addEventListener('scroll', ask, { passive: true });
    addEventListener('resize', ask);
    draw();
  }
</script>
</html>
```

**Reduced motion.** The sticky layout is never switched on. The panels follow each other like normal sections.

**When not to use it.** Avoid it when a panel holds more content than fits on one screen, because the rest would be cut off. More than about five panels becomes tiring. For links or form fields inside panels, test with the Tab key.

## 4. 3D object in front of the text, more objects behind

**What it does.** A vase stands in front of the title while tiles float behind it. Scrolling turns the vase and carries it into the next section.

**How it works**

1. Place two see-through canvases over the page, one below the text and one above it.
2. Draw with a single hidden renderer (the part of Three.js that makes the picture).
3. Give objects a layer number: 0 for behind, 1 for in front.
4. In each frame, draw layer 0 and copy it to the back canvas, then do the same with layer 1 and the front canvas.
5. Link rotation and position to scroll, and let the turn catch up softly.
6. Stop drawing when nothing moves.

**Key numbers**

- On the site: about one full turn in the first screen and 1.5 turns after two; size 1 to 0.9 (0.6 on phones); sharpness limited to 1.5.
- In the example: 0.75 turns per screen, 12% catch-up per frame, the same sharpness limit.
- Both canvases need `pointer-events: none`, or they block every click.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Object between the text</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui, sans-serif; background: #e9e4f2; color: #241a3a; }
  section { min-height: 100vh; padding: 6vw; box-sizing: border-box; }
  .two { background: #2c4a3e; color: #f0f5e9; }
  h1, h2 { font-size: clamp(3.5rem, 15vw, 13rem); line-height: .95; margin: 0; font-weight: 600; }
  canvas { position: fixed; inset: 0; width: 100%; height: 100%; pointer-events: none; }
  #back { z-index: 1; }
  .text { position: relative; z-index: 2; }
  #front { z-index: 3; }
  /* Reduced motion: the picture stays in the first section and scrolls away with it. */
  @media (prefers-reduced-motion: reduce) { canvas { position: absolute; height: 100vh; } }
</style>

<section><div class="text"><h1>Hand<br>thrown</h1></div></section>
<section class="two"><div class="text"><h2>Fired<br>twice</h2></div></section>
<section><div class="text"><p>The page goes on.</p></div></section>
<canvas id="back" aria-hidden="true"></canvas>
<canvas id="front" aria-hidden="true"></canvas>

<script type="module">
  import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.184.0/build/three.module.min.js';

  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const outputs = ['back', 'front'].map(id => document.getElementById(id));
  const pens = outputs.map(c => c.getContext('2d'));
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });   // never added to the page
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(35, 1, .1, 50);
  camera.position.z = 8;

  const sun = new THREE.DirectionalLight(0xffffff, 3);
  sun.position.set(3, 4, 5);
  const sky = new THREE.HemisphereLight(0xffffff, 0x8a7fa8, 1.6);
  scene.add(sun, sky);
  for (const light of [sun, sky]) light.layers.enableAll();

  // Layer 1 goes in front of the text: a vase turned from a simple outline.
  const outline = [[0, -1.4], [.65, -1.4], [.95, -.5], [.8, .4], [.38, .9], [.5, 1.35]]
    .map(([x, y]) => new THREE.Vector2(x, y));
  const curve = new THREE.SplineCurve(outline).getPoints(40);
  const vase = new THREE.Group();
  vase.add(new THREE.Mesh(new THREE.LatheGeometry(curve, 64),
    new THREE.MeshStandardMaterial({ color: 0xd9643a, roughness: .35, side: THREE.DoubleSide })));
  const dot = new THREE.Mesh(new THREE.SphereGeometry(.22, 24, 16),
    new THREE.MeshStandardMaterial({ color: 0xf6e7c8 }));
  dot.position.set(0, -.3, .85);          // makes the turning visible
  vase.add(dot);
  vase.traverse(o => o.layers.set(1));
  scene.add(vase);

  // Layer 0 goes behind the text: loose tiles.
  const tiles = Array.from({ length: 14 }, (_, i) => {
    const tile = new THREE.Mesh(new THREE.BoxGeometry(.6, .6, .05),
      new THREE.MeshStandardMaterial({ color: 0xa99bd0 }));
    tile.position.set(Math.sin(i * 2.4) * 3.6, Math.cos(i * 1.7) * 2.2, -1 - (i % 3));
    tile.rotation.set(i, i * 1.3, 0);
    scene.add(tile);
    return tile;
  });

  function resize() {
    const ratio = Math.min(devicePixelRatio, 1.5);
    renderer.setPixelRatio(ratio);
    renderer.setSize(innerWidth, innerHeight, false);
    for (const c of outputs) { c.width = renderer.domElement.width; c.height = renderer.domElement.height; }
    camera.aspect = innerWidth / innerHeight;
    camera.updateProjectionMatrix();
    draw();
  }

  let turn = 0;
  function draw() {
    const p = reduced ? 0 : Math.min(2, scrollY / innerHeight);   // 0 to 2 over two screens
    const side = Math.min(1.7, camera.aspect * 1.1);
    vase.scale.setScalar(Math.min(1, .35 + camera.aspect * .65));   // smaller on a narrow screen
    const goal = p * Math.PI * 1.5;
    turn += (goal - turn) * .12;
    vase.rotation.set(0, turn, -.18 * Math.min(1, p));
    vase.position.set(side * Math.min(1, p) * .9, p > 1 ? (p - 1) * 5 : -.4 * (1 - p), 0);
    tiles.forEach((t, i) => { t.position.x = Math.sin(i * 2.4) * 3.6 * (1 + p * 1.4); });

    pens.forEach((pen, layer) => {                         // one renderer, two pictures
      camera.layers.set(layer);
      renderer.render(scene, camera);
      pen.clearRect(0, 0, pen.canvas.width, pen.canvas.height);
      pen.drawImage(renderer.domElement, 0, 0);
    });
    return Math.abs(goal - turn) > .001;
  }

  let running = false;                                     // draw only while something moves
  function wake() {
    if (running) return;
    running = true;
    requestAnimationFrame(function frame() {
      running = draw();
      if (running) requestAnimationFrame(frame);
    });
  }
  if (!reduced) addEventListener('scroll', wake, { passive: true });
  addEventListener('resize', resize);
  resize();
</script>
</html>
```

**Reduced motion.** The vase does not turn. Both canvases sit in the first section and scroll away with it.

**When not to use it.** Not when a photo tells the same story. The 3D library alone is a large download, and old phones may struggle. Provide a still picture if the 3D is essential to understanding the page.

## 5. Drag to change the product

**What it does.** The card can be turned by hand. It gets heavier the further it is pulled, then either springs back or turns to the next item.

**How it works**

1. Remember where the pointer went down.
2. Ignore the first 10 px, so clicks and vertical scrolling still work.
3. Turn the card with `tanh`, a formula that starts quickly and flattens towards a limit.
4. On release, check the distance and the speed.
5. Swap the content while the card is edge-on and cannot be seen.
6. Offer buttons and arrow keys for the same action.

**Key numbers**

- On the site: start after 10 px, limit 28°, distance divided by 300, change after 120 px, or after a flick over 0.5 px per ms and 30 px.
- On the site the full turn takes 2 s and input is locked meanwhile.
- In the example: the same drag limits, with a shorter turn of 1.15 s.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Drag to change</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-content: center; justify-items: center; gap: 2rem;
         font: 18px/1.4 system-ui, sans-serif; color: #fff; background: var(--bg, #0f4c5c); transition: background 1s; }
  .stage { perspective: 900px; touch-action: pan-y; cursor: grab; user-select: none; }
  .stage.is-dragging { cursor: grabbing; }
  .card { width: 240px; height: 340px; border-radius: 24px; display: grid; place-items: center;
          font-size: 2rem; background: var(--card, #e36414); box-shadow: 0 30px 60px #0005; }
  .picks { display: flex; gap: .75rem; }
  .picks button { font: inherit; color: inherit; background: none; border: 1px solid #fff8; border-radius: 99px;
                  padding: .75rem 1.25rem; cursor: pointer; }
  .picks button[aria-pressed=true] { background: #fff; color: #111; }
  button:focus-visible { outline: 2px solid #fff; outline-offset: 3px; }
</style>

<div class="stage"><div class="card" aria-live="polite">Citrus</div></div>
<div class="picks" role="group" aria-label="Choose a flavour"></div>

<script>
  const items = [
    { name: 'Citrus', card: '#e36414', bg: '#0f4c5c' },
    { name: 'Berry',  card: '#c9184a', bg: '#3a1230' },
    { name: 'Mint',   card: '#52b788', bg: '#14342b' }
  ];
  const stage = document.querySelector('.stage'), card = stage.firstElementChild;
  const picks = document.querySelector('.picks');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let now = 0, busy = false, angle = 0;

  items.forEach((item, i) => {
    const b = document.createElement('button');
    b.textContent = item.name;
    b.onclick = () => go(i, i > now ? 1 : -1);
    picks.append(b);
  });
  picks.addEventListener('keydown', e => {
    const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
    if (step) go(now + step, step, true);
  });

  function paint() {
    const item = items[now];
    card.textContent = item.name;
    card.style.setProperty('--card', item.card);
    document.body.style.setProperty('--bg', item.bg);
    [...picks.children].forEach((b, i) => b.setAttribute('aria-pressed', i === now));
  }
  const setAngle = a => { angle = a; card.style.transform = `rotateY(${a}deg)`; };

  async function go(next, dir, focus) {
    next = (next + items.length) % items.length;
    if (busy) return;
    if (next === now) return back();
    busy = true;
    now = next;
    if (focus) picks.children[now].focus();
    if (reduced) { setAngle(0); paint(); busy = false; return; }
    // Turn to the thin edge, swap there, then finish from the other side.
    await card.animate([{ transform: `rotateY(${angle}deg)` }, { transform: `rotateY(${dir * 90}deg)` }],
      { duration: 350, easing: 'cubic-bezier(.6, 0, 1, .6)', fill: 'forwards' }).finished;
    paint();
    await card.animate([{ transform: `rotateY(${dir * -90}deg)` }, { transform: 'rotateY(0deg)' }],
      { duration: 800, easing: 'cubic-bezier(.1, .8, .2, 1)', fill: 'forwards' }).finished;
    card.getAnimations().forEach(a => a.cancel());
    setAngle(0);
    busy = false;
  }
  function back() {
    const from = angle;
    setAngle(0);
    if (!reduced) card.animate([{ transform: `rotateY(${from}deg)` }, { transform: 'rotateY(0deg)' }],
      { duration: 500, easing: 'cubic-bezier(.2, 1, .3, 1)' });
  }

  let drag = null;
  stage.addEventListener('pointerdown', e => {
    if (busy || !e.isPrimary) return;
    drag = { x: e.clientX, lastX: e.clientX, lastT: e.timeStamp, speed: 0, on: false };
  });
  addEventListener('pointermove', e => {
    if (!drag) return;
    const dx = e.clientX - drag.x;
    if (!drag.on && Math.abs(dx) > 10) {
      drag.on = true;
      stage.setPointerCapture(e.pointerId);
      stage.classList.add('is-dragging');
    }
    if (!drag.on) return;
    drag.speed = (e.clientX - drag.lastX) / Math.max(1, e.timeStamp - drag.lastT);   // px per ms
    drag.lastX = e.clientX; drag.lastT = e.timeStamp;
    if (!reduced) setAngle(28 * Math.tanh(dx / 300));       // the further, the heavier
  });
  function end(e) {
    if (!drag) return;
    const { x, on, speed } = drag, dx = e.clientX - x;
    drag = null;
    stage.classList.remove('is-dragging');
    if (!on) return;
    const far = Math.abs(dx) > 120;
    const flick = Math.abs(speed) > .5 && Math.abs(dx) > 30;
    if (e.type === 'pointerup' && (far || flick)) go(now + (dx < 0 ? 1 : -1), Math.sign(dx));
    else back();
  }
  addEventListener('pointerup', end);
  addEventListener('pointercancel', end);
  paint();
</script>
</html>
```

**Reduced motion.** The card stays flat and changes at once. Dragging and buttons still work.

**When not to use it.** Not as the only way to change an item: many people will not discover it. Avoid it for more than about five items, where a list is quicker.

## 6. Sheets pushed by the pointer

**What it does.** Loose sheets hang around the title. Near the pointer they move away and tilt, then drift back.

**How it works**

1. Give every sheet a resting place.
2. In each frame, pull it towards that place like a spring.
3. Slow it down a little, so it settles.
4. If the pointer is near, add a push away from it. The closer, the stronger.
5. Turn speed into tilt, so fast sheets lean.
6. Blur and shrink some sheets to suggest distance.

**Key numbers**

- On the site: 12 sheets in 3 depth layers, stiffness 5, damping 1.5, strength 2 in 3D units.
- In the example: 12 sheets, the same stiffness and damping, a reach of 260 px.
- More stiffness returns the sheets faster. More damping stops the swinging sooner.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sheets pushed by the pointer</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui, sans-serif; background: #f3e9dc; color: #3b2a4a; }
  .hero { position: relative; min-height: 100vh; overflow: hidden; display: grid; place-items: center; }
  h1 { position: relative; font-size: clamp(3rem, 13vw, 11rem); margin: 0; line-height: 1; }
  .sheet { position: absolute; left: 0; top: 0; width: 130px; height: 170px; margin: -85px 0 0 -65px;
           border-radius: 4px; background: linear-gradient(160deg, #fffdf8, #d9cfe8); box-shadow: 0 12px 24px #3b2a4a22;
           will-change: transform; }
  .sheet.far { filter: blur(5px); opacity: .7; }
</style>

<div class="hero"><h1>Loose leaf</h1></div>

<script>
  const hero = document.querySelector('.hero');
  const title = hero.firstElementChild;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const STIFFNESS = 5, DAMPING = 1.5, RADIUS = 260, FORCE = 2600;

  const sheets = Array.from({ length: 12 }, (_, i) => {
    const el = document.createElement('div');
    const far = i % 3 === 2;
    el.className = far ? 'sheet far' : 'sheet';
    el.setAttribute('aria-hidden', 'true');
    hero.insertBefore(el, title);
    return { el, scale: far ? .6 : 1, tilt: (i * 47) % 60 - 30, phase: i * 1.7,
             hx: (i * .381966 + .1) % 1, hy: (i * .27 + .15) % 1,       // resting place, 0 to 1
             x: 0, y: 0, vx: 0, vy: 0 };
  });

  const pointer = { x: -9999, y: -9999 };
  hero.addEventListener('pointermove', e => {
    const box = hero.getBoundingClientRect();
    pointer.x = e.clientX - box.left; pointer.y = e.clientY - box.top;
  });
  hero.addEventListener('pointerleave', () => { pointer.x = pointer.y = -9999; });

  function draw(time, dt) {
    const w = hero.clientWidth, h = hero.clientHeight;
    for (const s of sheets) {
      const homeX = s.hx * w, homeY = s.hy * h;
      const dx = homeX + s.x - pointer.x, dy = homeY + s.y - pointer.y;
      const d = Math.hypot(dx, dy) || 1;
      const push = d < RADIUS ? FORCE * (1 - d / RADIUS) * s.scale : 0;
      s.vx += (dx / d * push - STIFFNESS * s.x - DAMPING * s.vx) * dt;
      s.vy += (dy / d * push - STIFFNESS * s.y - DAMPING * s.vy) * dt;
      s.x += s.vx * dt; s.y += s.vy * dt;
      const bob = Math.sin(time + s.phase) * 10;
      s.el.style.transform = `translate(${homeX + s.x}px, ${homeY + s.y + bob}px) perspective(700px)
        rotateX(${s.vy * .04 + bob}deg) rotateY(${s.vx * .04}deg) rotate(${s.tilt + s.x * .08}deg) scale(${s.scale})`;
    }
  }

  if (reduced) {
    draw(0, 0);
    addEventListener('resize', () => draw(0, 0));
  } else {
    let visible = false, last = 0;
    const loop = ms => {
      if (!visible) return;
      const dt = Math.min(.033, (ms - last) / 1000);       // a long pause must not explode the springs
      last = ms;
      draw(ms / 1000, Math.max(0, dt));
      requestAnimationFrame(loop);
    };
    new IntersectionObserver(([e]) => {
      const start = e.isIntersecting && !visible;
      visible = e.isIntersecting;
      if (start) { last = performance.now(); requestAnimationFrame(loop); }
    }).observe(hero);
  }
</script>
</html>
```

**Reduced motion.** The sheets are drawn once in their resting places and do not react.

**When not to use it.** Not behind text that people need to read for long. Large blurred elements cost drawing time, so keep them few. On phones there is no hovering pointer, so it is mostly decoration there.

## 7. Liquid drops that leave a trail

**What it does.** Smooth drops sit on the title. Touch one and it pulls out a trail that melts together and shrinks away.

**How it works**

1. For every pixel, work out the distance to each circle.
2. Join these distances with a soft minimum, so close circles grow a neck instead of overlapping. The formula is a widely used one, published by Inigo Quilez.
3. Colour the pixels inside the shape and add light at the rim.
4. When the pointer touches a resting drop, add small circles along its path.
5. Shrink each one after half a second and remove it.

**Key numbers**

- On the site: up to 24 circles, 4 at rest, joining width 0.045, up to 10 trail drops, return after 0.5 s, each shrinking in 0.25 s.
- In the example: 14 circles, 3 at rest, the same joining width and times.
- The site also bends the picture behind the drops. The example leaves that out.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Liquid drops</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui, sans-serif; background: #dfe8ef; color: #14213d; }
  .pool { position: relative; height: 100vh; display: grid; place-items: center; overflow: hidden; }
  .pool canvas { position: absolute; inset: 0; width: 100%; height: 100%; }
  h1 { font-size: clamp(4rem, 20vw, 17rem); margin: 0; }
</style>

<div class="pool"><h1>Pour</h1><canvas aria-hidden="true"></canvas></div>

<script>
  const pool = document.querySelector('.pool'), canvas = pool.querySelector('canvas');
  const gl = canvas.getContext('webgl', { premultipliedAlpha: true });
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const MAX = 14, BLEND = .045;

  const vertex = `attribute vec2 p; void main() { gl_Position = vec4(p, 0., 1.); }`;
  const fragment = `
    precision highp float;
    uniform vec2 size; uniform vec3 drops[${MAX}];          // x, y, radius
    float melt(float a, float b, float k) {                 // joins two distances softly
      float h = clamp(.5 + .5 * (b - a) / k, 0., 1.);
      return mix(b, a, h) - k * h * (1. - h);
    }
    float field(vec2 p) {
      float d = 10.;
      for (int i = 0; i < ${MAX}; i++)
        if (drops[i].z > .001) d = melt(d, length(p - drops[i].xy) - drops[i].z, ${BLEND});
      return d;
    }
    void main() {
      float unit = min(size.x, size.y);                     // the shorter side counts as 1
      vec2 p = (gl_FragCoord.xy - size * .5) / unit;        // 0, 0 is the centre
      float d = field(p), px = 1.5 / unit;
      float inside = smoothstep(px, -px, d);
      vec2 e = vec2(.004, 0.);
      vec2 slope = vec2(field(p + e.xy) - field(p - e.xy), field(p + e.yx) - field(p - e.yx)) / .008;
      float edge = smoothstep(-.07, 0., d);                 // 0 in the middle, 1 at the rim
      vec3 n = normalize(vec3(slope * edge, 1. - edge * .85));
      float shine = pow(max(dot(n, normalize(vec3(-.5, .7, .6))), 0.), 30.);
      vec3 color = mix(vec3(.05, .16, .36), vec3(.16, .42, .72), edge) + shine * .8;
      gl_FragColor = vec4(color, 1.) * inside * .94;
    }`;

  function build(type, code) {
    const s = gl.createShader(type);
    gl.shaderSource(s, code); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    return s;
  }

  if (gl) {
    const program = gl.createProgram();
    gl.attachShader(program, build(gl.VERTEX_SHADER, vertex));
    gl.attachShader(program, build(gl.FRAGMENT_SHADER, fragment));
    gl.linkProgram(program); gl.useProgram(program);
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
    gl.enableVertexAttribArray(0); gl.bindAttribLocation(program, 0, 'p');
    gl.vertexAttribPointer(gl.getAttribLocation(program, 'p'), 2, gl.FLOAT, false, 0, 0);
    const uSize = gl.getUniformLocation(program, 'size'), uDrops = gl.getUniformLocation(program, 'drops');

    const rest = [[0, .12, .10], [.19, .02, .07], [-.1, -.08, .035]];    // x and y from the centre, radius
    const trail = [];                                                     // { x, y, r, born }
    const data = new Float32Array(MAX * 3);
    let pointer = null, active = false, lastDrop = 0;

    function draw(now) {
      data.fill(0);
      const all = rest.map(([x, y, r], i) => [x, y + (reduced ? 0 : Math.sin(now / 900 + i * 2) * .006), r]);
      for (const t of trail) {
        const age = (now - t.born) / 1000;
        const grow = Math.min(1, age / .15), shrink = 1 - Math.min(1, Math.max(0, age - .5) / .25);
        all.push([t.x, t.y, t.r * grow * shrink]);
      }
      all.slice(0, MAX).forEach((d, i) => data.set(d, i * 3));
      gl.viewport(0, 0, canvas.width, canvas.height);
      gl.uniform2f(uSize, canvas.width, canvas.height);
      gl.uniform3fv(uDrops, data);
      gl.drawArrays(gl.TRIANGLES, 0, 3);
    }

    function resize() {
      const ratio = Math.min(devicePixelRatio, 1.5);
      canvas.width = pool.clientWidth * ratio; canvas.height = pool.clientHeight * ratio;
      draw(0);
    }
    addEventListener('resize', resize);
    resize();

    if (!reduced) {
      pool.addEventListener('pointermove', e => {
        const box = pool.getBoundingClientRect();
        const unit = Math.min(box.width, box.height), now = performance.now();
        const x = (e.clientX - box.left - box.width / 2) / unit, y = (box.top + box.height / 2 - e.clientY) / unit;
        // A trail starts only when the pointer touches a resting drop.
        if (rest.some(([rx, ry, r]) => Math.hypot(rx - x, ry - y) < r)) active = true;
        const moved = pointer ? Math.hypot(pointer.x - x, pointer.y - y) : 1;
        if (active && moved > .03 && trail.length < 10) {
          trail.push({ x, y, r: .018 + Math.random() * .016, born: now });
          pointer = { x, y }; lastDrop = now;
        }
      });
      let visible = false;
      const loop = now => {
        if (!visible) return;
        while (trail.length && now - trail[0].born > 750) trail.shift();
        if (!trail.length && now - lastDrop > 750) { active = false; pointer = null; }
        draw(now);
        requestAnimationFrame(loop);
      };
      new IntersectionObserver(([e]) => {
        const start = e.isIntersecting && !visible;
        visible = e.isIntersecting;
        if (start) requestAnimationFrame(loop);
      }).observe(pool);
    }
  }
</script>
</html>
```

**Reduced motion.** The resting drops are drawn once. There is no trail and no movement.

**When not to use it.** Not over text or controls that must stay readable. The work grows with screen size times the number of circles, so keep both small.

## 8. Page that rises over the old one

**What it does.** After a click, the new page is uncovered from the bottom and moves up slightly over the old one.

**How it works**

1. Ask the browser to record the change with `document.startViewTransition`.
2. Swap the content inside that call.
3. The browser gives you a picture of the old and the new page. Leave the old one still and animate the new one.
4. Move keyboard focus to the new heading and update the page title.
5. Without support, the content simply changes.

**Key numbers**

- On the site: 0.9 s, `cubic-bezier(0.569, 0.006, 0.072, 0.993)`, a rise of 8%, made with the Taxi.js library and copies of the page.
- In the example: the same time and distance, using the browser's own feature. The `#a` and `#b` addresses stand in for pages.
- For separate HTML files, add `@view-transition { navigation: auto; }` to the CSS of both pages and keep the `::view-transition` rules. No script is needed.

**Example**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page A</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui, sans-serif; }
  main { min-height: 100vh; box-sizing: border-box; padding: 6vw; }
  main[data-page=a] { background: #f7d9c4; color: #40211a; }
  main[data-page=b] { background: #1b3a4b; color: #e7f2f0; }
  h1 { font-size: clamp(3rem, 12vw, 9rem); margin: 0 0 1rem; }
  h1:focus { outline: none; }
  a { color: inherit; display: inline-block; padding: .75rem 0; }

  /* The browser takes a picture of the old and the new page. We move those pictures. */
  ::view-transition-old(root), ::view-transition-new(root) { animation: none; mix-blend-mode: normal; }
  ::view-transition-new(root) { animation: rise .9s cubic-bezier(.57, 0, .07, 1) both; }
  @keyframes rise {
    from { clip-path: inset(100% 0 0 0); transform: translateY(8%); }
    to   { clip-path: inset(0); transform: none; }
  }
  @media (prefers-reduced-motion: reduce) {
    ::view-transition-new(root) { animation: none; }
  }
</style>

<main></main>

<script>
  const pages = {
    a: { title: 'Page A', body: 'A short line about the first page.', link: ['b', 'Go to page B'] },
    b: { title: 'Page B', body: 'A short line about the second page.', link: ['a', 'Back to page A'] }
  };
  const main = document.querySelector('main');

  function fill(id, focus) {
    const page = pages[id] ?? pages.a;
    const h1 = Object.assign(document.createElement('h1'), { textContent: page.title, tabIndex: -1 });
    const p = Object.assign(document.createElement('p'), { textContent: page.body });
    const a = Object.assign(document.createElement('a'), { textContent: page.link[1], href: '#' + page.link[0] });
    main.dataset.page = pages[id] ? id : 'a';
    main.replaceChildren(h1, p, a);
    document.title = page.title;
    if (focus) { scrollTo(0, 0); h1.focus({ preventScroll: true }); }   // tells screen readers the page changed
  }
  const current = () => location.hash.slice(1) || 'a';

  // Works for links and for the browser's Back button.
  addEventListener('hashchange', () => {
    const change = () => fill(current(), true);
    document.startViewTransition ? document.startViewTransition(change) : change();
  });
  fill(current(), false);
</script>
</html>
```

**Reduced motion.** The new page appears at once.

**When not to use it.** Not for steps people repeat often, such as filters, tabs or a checkout, where 0.9 s each time feels slow.

## Using them together

- Choose one large effect for a page and one or two small ones. On this site the can is the large one; the titles and cards support it.
- Use one family of curves for everything. A slow start and a long soft stop is what ties this site together.
- Stop drawing when an effect is off screen. Effects 4, 6 and 7 already draw only when needed.
- Test with the keyboard and with reduced motion switched on, before adding the next effect.
