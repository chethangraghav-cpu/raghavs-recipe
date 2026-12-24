# Morningstar Ventures: eight effects rebuilt

Eight effects worth learning from this site, each with a small complete page you can save as an `.html` file and open.

- All example code, shapes, colours and text here are original. Nothing is copied from the site. The examples show **one way to get the effect**, not the studio's code.
- "On the site" numbers were read from its scripts and interaction list. "In the example" numbers are my choices.
- All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.
- Only effect 1 needs a connection: it loads Three.js (a 3D library) from cdn.jsdelivr.net.

| # | Effect | Needs | Difficulty |
|---|---|---|---|
| 1 | Shell that bursts and closes with the scroll | Three.js | Hard |
| 2 | Light beams through gaps | plain canvas | Medium |
| 3 | Line-drawn loader and focus pull | plain | Easy |
| 4 | Walk through the title | plain | Easy |
| 5 | Two ways to arrive | plain | Easy |
| 6 | Section track and scroll ring | plain | Medium |
| 7 | Viewfinder cursor | plain | Medium |
| 8 | Menu that steps back | plain | Easy to medium |

**Two terms.** *Scale* is size, where 1 is normal. A *shader* is a small program that runs on the graphics chip.

## 1. Shell that bursts and closes with the scroll

**What it does.** A ball made of separate stone tiles hides a light. Scrolling makes it burst. The tiles become a quiet background while people read, and the ball closes again at the end of the page.

**How it works**

1. Fix a canvas behind the page and let the sections create the scroll distance.
2. Cut the shape into pieces. The site did this in Blender; the example does it in code, one tile per face of a ball. Remember each piece's home position.
3. Give each piece its own distance, delay and turn, chosen once. Random timing is what makes it look like a burst and not like a growing ball.
4. Turn the scroll into a number from 0 to 1. Every position is worked out from that number, so scrolling back rebuilds the ball.
5. Do not jump to the number. Move part of the remaining way each frame, so wheel steps become a glide.
6. While closed, let the pieces breathe a little so light shows through the cracks.

**Key numbers.** **On the site** (distances in units of the 3D scene): pieces fly 4 to 7 units, the burst takes the first 10 to 20% of the scroll, the ball closes between 70 and 90%, the camera moves from distance 4 to 2 and back, and the scene covers 10% of the remaining way each frame. 400 extra chips are drawn as copies of two shapes. **In the example**: 180 tiles, 1.6 to 4.6 units, open by 25%, closing from 72 to 92%, glide strength 6 per second.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bursting shell</title>
<style>
  body { margin: 0; background: #16130f; color: #f6efe4; font: 18px/1.5 system-ui, sans-serif; }
  canvas { position: fixed; inset: 0; width: 100%; height: 100%; z-index: -1; }
  section { min-height: 100vh; display: grid; align-content: center; padding: 0 8vw; box-sizing: border-box; }
  section.long { min-height: 220vh; }
  h1, h2 { font-size: clamp(2rem, 6vw, 4.5rem); line-height: 1; margin: 0 0 1rem; text-shadow: 0 0 24px #16130f; }
  p { max-width: 34ch; margin: 0; text-shadow: 0 0 12px #16130f; }
</style>
<canvas aria-hidden="true"></canvas>
<section><h1>Kiln No. 4</h1><p>Scroll to open the shell.</p></section>
<section class="long"><h2>The reading part</h2><p>The pieces are now a quiet background.</p></section>
<section><h2>Closed again</h2><p>The one thing you want people to do goes here.</p></section>

<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js';

const still = matchMedia('(prefers-reduced-motion: reduce)');
const canvas = document.querySelector('canvas');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(devicePixelRatio, 1.5));
const scene = new THREE.Scene();
scene.background = new THREE.Color('#16130f');
scene.fog = new THREE.Fog('#16130f', 5, 11);
const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 50);
const lamp = new THREE.PointLight('#ffb668', 14, 9);
const key = new THREE.DirectionalLight('#cfe0ff', 3.2);
key.position.set(-3, 4, 5);
scene.add(lamp, key, new THREE.AmbientLight('#a89888', 2));

// The light inside
const core = new THREE.Mesh(new THREE.SphereGeometry(0.86, 32, 20),
                            new THREE.MeshBasicMaterial({ color: '#ffd9a0', fog: false }));
scene.add(core);

// Cut a ball into thick triangular tiles: one tile per face
const shell = new THREE.Group();
scene.add(shell);
const stone = new THREE.MeshStandardMaterial({ color: '#4b433b', roughness: 0.85, flatShading: true });
const ball = new THREE.IcosahedronGeometry(1.25, 2).attributes.position;
const tiles = [];
for (let i = 0; i < ball.count; i += 3) {
  const outer = [0, 1, 2].map(k => new THREE.Vector3().fromBufferAttribute(ball, i + k));
  const mid = outer[0].clone().add(outer[1]).add(outer[2]).divideScalar(3);
  const o = outer.map(v => v.clone().sub(mid));
  const n = outer.map(v => v.clone().multiplyScalar(0.8).sub(mid));
  const tri = [o[0], o[1], o[2], n[2], n[1], n[0]];
  for (let k = 0; k < 3; k++) {
    const m = (k + 1) % 3;
    tri.push(o[k], n[k], o[m], o[m], n[k], n[m]);
  }
  const g = new THREE.BufferGeometry().setFromPoints(tri);
  g.computeVertexNormals();
  const mesh = new THREE.Mesh(g, stone);
  const dir = mid.clone().normalize();
  tiles.push({
    mesh, home: mid, dir,
    far: 1.6 + Math.random() * 3,          // how far it flies
    late: Math.random() * 0.4,               // when it leaves
    spin: new THREE.Vector3().randomDirection().multiplyScalar(2),
    beat: Math.random() * 6.28
  });
  shell.add(mesh);
}

const clamp = x => Math.min(1, Math.max(0, x));
const ease = x => 0.5 - Math.cos(Math.PI * clamp(x)) / 2;   // sine in and out
const range = (x, a, b) => ease((x - a) / (b - a));

let p = 0, last = 0;
function target() {
  const room = document.documentElement.scrollHeight - innerHeight;
  return room > 0 ? clamp(scrollY / room) : 0;
}
function draw(time) {
  // open between 0 and 25% of the scroll, closed again between 72 and 92%
  const back = range(p, 0.72, 0.92);
  for (const t of tiles) {
    const open = range(p, t.late * 0.25, 0.15 + t.late * 0.25) * (1 - back);
    const breathe = still.matches ? 0.06 : 0.05 + 0.05 * Math.sin(time * 1.2 + t.beat);
    t.mesh.position.copy(t.home).addScaledVector(t.dir, open * t.far + breathe * (1 - open));
    t.mesh.rotation.set(t.spin.x * open, t.spin.y * open, t.spin.z * open);
  }
  const gone = range(p, 0.05, 0.3) * (1 - back);
  core.scale.setScalar(Math.max(0.001, 1 - gone));
  lamp.intensity = 14 - 11 * gone;
  shell.rotation.set(p * 0.5, p * Math.PI * 2 + time * 0.05, 0);
  const near = innerWidth < innerHeight ? 7.5 : 4.6;
  camera.position.z = near - 1.4 * range(p, 0.2, 0.4) * (1 - back);
  renderer.render(scene, camera);
}
function size() {
  renderer.setSize(innerWidth, innerHeight, false);
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
}
function loop(now) {
  const dt = Math.min(0.05, (now - last) / 1000); last = now;
  p += (target() - p) * (1 - Math.exp(-6 * dt));            // same glide on every screen
  draw(now / 1000);
  if (!still.matches) requestAnimationFrame(loop);
}
function start() {
  size();
  if (still.matches) { p = 0; draw(0); }                    // one still picture, no scroll link
  else { last = performance.now(); requestAnimationFrame(loop); }
}
addEventListener('resize', () => { size(); if (still.matches) draw(0); });
still.addEventListener('change', start);
start();
</script>
</html>
```

**Reduced motion** (in the code above). One still picture of the closed ball. It is not tied to the scroll.

**When not to use it.** Pages with little to scroll; pages where people come to compare or fill in things; or when the object says nothing about the subject. Test it on an ordinary phone first: 180 separate tiles are 180 drawing jobs per frame. For many more pieces use `InstancedMesh` (one job for all copies).

## 2. Light beams through gaps

**What it does.** Light seems to shine out through the openings of a dark object, with beams that move as the gaps move.

**How it works**

1. Draw a small copy of the scene in which the lamp is bright and everything in front of it is black.
2. Smear that picture outwards from the lamp: add copies of it, each slightly larger. Where black covered the lamp, no light is smeared.
3. Doubling saves work. Five passes give 32 copies.
4. Draw the real scene, then add the smeared picture on top as light.

**Key numbers.** **On the site**: a quarter of the screen size, 32 steps, each step 93% as strong as the one before, done in a shader. **In the example**: a quarter of the size, 5 doubling passes, first enlargement 1.045, strength 0.6, plain 2D canvas and no library.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Light beams through gaps</title>
<style>
  body { margin: 0; background: #0c1411; color: #eef6f0; font: 18px/1.5 system-ui, sans-serif; }
  canvas { display: block; width: 100%; height: 100vh; }
  h1 { position: absolute; left: 6vw; bottom: 6vh; margin: 0; font-size: clamp(2rem, 6vw, 4rem); line-height: 1; }
</style>
<canvas aria-hidden="true"></canvas>
<h1>Lantern room</h1>
<script>
const still = matchMedia('(prefers-reduced-motion: reduce)');
const view = document.querySelector('canvas');
const ctx = view.getContext('2d');
const make = () => { const c = document.createElement('canvas'); return [c, c.getContext('2d')]; };
const [mask, m] = make();                    // small picture: lamp and black slats
const [a, actx] = make(), [b, bctx] = make(); // two buffers for the smear
let W, H, w, h;

function size() {
  W = view.width = innerWidth; H = view.height = innerHeight;
  w = Math.ceil(W / 4); h = Math.ceil(H / 4); // a quarter of the size is enough
  for (const c of [mask, a, b]) { c.width = w; c.height = h; }
}
// Draw the slats once for the mask, once for the real view
function slats(c, W, H, t, color) {
  const r = Math.min(W, H) * 0.3;
  c.save();
  c.translate(W / 2, H / 2);
  c.rotate(t * 0.12);
  c.fillStyle = color;
  for (let i = 0; i < 9; i++) {
    const wide = 0.62 + 0.06 * Math.sin(t * 0.9 + i * 1.7); // each gap breathes on its own
    c.beginPath();
    c.arc(0, 0, r, i * 0.698, i * 0.698 + wide);
    c.arc(0, 0, r * 0.2, i * 0.698 + wide, i * 0.698, true);
    c.fill();
  }
  c.restore();
}
function draw(t) {
  const lx = w / 2, ly = h / 2, r = Math.min(w, h) * 0.24;
  // 1. The lamp on black, with black slats in front
  m.fillStyle = '#000'; m.fillRect(0, 0, w, h);
  const g = m.createRadialGradient(lx, ly, 0, lx, ly, r);
  g.addColorStop(0, '#fff3cf'); g.addColorStop(0.5, '#c98f35'); g.addColorStop(1, '#000');
  m.fillStyle = g; m.fillRect(0, 0, w, h);
  slats(m, w, h, t, '#000');
  // 2. Smear outwards from the lamp: 5 passes, each doubles the number of copies (32 in all)
  actx.globalCompositeOperation = 'source-over'; actx.globalAlpha = 1;
  actx.drawImage(mask, 0, 0);
  let from = a, to = b, tc = bctx, fc = actx, step = 1.045;
  for (let i = 0; i < 5; i++) {
    tc.globalCompositeOperation = 'source-over'; tc.globalAlpha = 1;
    tc.drawImage(from, 0, 0);
    tc.globalAlpha = 0.5;
    tc.setTransform(step, 0, 0, step, lx * (1 - step), ly * (1 - step));
    tc.drawImage(from, 0, 0);
    tc.setTransform(1, 0, 0, 1, 0, 0);
    [from, to] = [to, from]; [tc, fc] = [fc, tc];
    step *= step;
  }
  // 3. The real view, then the beams added on top as light
  ctx.globalCompositeOperation = 'source-over';
  ctx.fillStyle = '#0c1411'; ctx.fillRect(0, 0, W, H);
  ctx.drawImage(mask, 0, 0, W, H);
  slats(ctx, W, H, t, '#24352d');
  ctx.globalCompositeOperation = 'lighter';
  ctx.globalAlpha = 0.6;
  ctx.drawImage(from, 0, 0, W, H);
  ctx.globalAlpha = 1;
}
function loop(now) { draw(now / 1000); if (!still.matches) requestAnimationFrame(loop); }
function start() { size(); still.matches ? draw(2) : requestAnimationFrame(loop); }
addEventListener('resize', () => { size(); draw(2); });
still.addEventListener('change', start);
start();
</script>
</html>
```

**Reduced motion** (in the code above). One still frame. The beams stay, the turning stops.

**When not to use it.** On light backgrounds, where added light cannot be seen, and behind small text. Do not raise the strength until the lamp turns into a white blot.

## 3. Line-drawn loader and focus pull

**What it does.** A mark draws itself in thin lines while the page loads. Then the cover fades and the title sharpens, as if a camera found its focus.

**How it works**

1. Cover the page in its own background colour, so there is no flash.
2. Draw the mark as an SVG line. `pathLength="1"` makes any line exactly 1 long, so one rule can draw it.
3. Wait for two things: the page is loaded, and the line is finished. Add a longest wait, so a slow file cannot trap anyone.
4. Fade the cover, then sharpen the title and the text one after the other.

**Key numbers.** **On the site**: 0.8 s hold and a 0.6 s fade; title 0.2 s and line 0.4 s after the header, 0.5 s each. The mark is a Lottie file. **In the example**: the line takes 1.1 s, the wait is at least 1.2 s and at most 4 s, and the blur starts at 12 px.

```html
<!doctype html>
<html lang="en" class="js-off">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Line-drawn loader and focus pull</title>
<style>
  :root { --page: #1d1a2b; }
  body { margin: 0; background: var(--page); color: #f3f0ff; font: 18px/1.5 system-ui, sans-serif; }
  main { min-height: 100vh; display: grid; place-content: center; text-align: center; padding: 0 6vw; }
  h1 { font-size: clamp(2.4rem, 8vw, 6rem); line-height: 1; margin: 0 0 1rem; }
  p { margin: 0; }
  .cover { position: fixed; inset: 0; display: grid; place-items: center; background: var(--page);
           transition: opacity .6s ease, visibility 0s .6s; }
  .cover path { fill: none; stroke: #f3f0ff; stroke-width: 1.5; stroke-dasharray: 1; stroke-dashoffset: 1;
                animation: line 1.1s cubic-bezier(.65, 0, .35, 1) forwards; }
  @keyframes line { to { stroke-dashoffset: 0; } }
  .focus { opacity: 0; filter: blur(12px); transition: opacity .5s ease-out, filter .5s ease-out;
           transition-delay: var(--wait, 0s); }
  .ready .cover { opacity: 0; visibility: hidden; }
  .ready .focus { opacity: 1; filter: none; }
  .js-off .cover { display: none; }
  .js-off .focus { opacity: 1; filter: none; }
  @media (prefers-reduced-motion: reduce) {
    .cover path { animation: none; stroke-dashoffset: 0; }
    .focus { filter: none; transition-delay: 0s; }
  }
</style>
<script>document.documentElement.classList.remove('js-off');</script>
<div class="cover" aria-hidden="true">
  <svg width="96" height="96" viewBox="0 0 96 96"><path pathLength="1" d="M48 6 84 34 70 84H26L12 34Z M48 6V52 M12 34 48 52 84 34 M26 84 48 52 70 84"/></svg>
</div>
<main>
  <h1 class="focus" style="--wait:.2s">Paper lamps</h1>
  <p class="focus" style="--wait:.4s">Folded by hand, one a day.</p>
</main>
<script>
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const wait = ms => new Promise(done => setTimeout(done, ms));
  const loaded = new Promise(done => addEventListener('load', done));
  // Leave when the page is loaded AND the line is drawn, but never hold a visitor over 4 seconds
  Promise.race([Promise.all([loaded, wait(calm ? 0 : 1200)]), wait(4000)])
    .then(() => document.documentElement.classList.add('ready'));
</script>
</html>
```

**Reduced motion** (in the code above). No drawing and no blur. The cover leaves as soon as the page is loaded.

**When not to use it.** On pages people open many times a day, and on every inner page. This site plays it at each page change, which adds a wait to every click. Once per visit is enough. Without JavaScript the example shows the page at once.

## 4. Walk through the title

**What it does.** The hero title stays in place while it grows, blurs and fades, as if the visitor walked through it.

**How it works**

1. Make the section taller than the window and let the inner box stick to the top.
2. Measure how far the section has gone, from 0 to 1.
3. Use only the middle part of that range, so the title is still at first and fully gone before the next text comes.
4. Pass the number to CSS as one variable. Scale, opacity and blur all read from it.

**Key numbers.** **On the site**: scale 1 to 1.3 and opacity 1 to 0, between 33% and 60% of the section. On phones it only blurs and fades. **In the example**: the same scale, from 33% to 75%, blur up to 12 px.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Walk through the title</title>
<style>
  body { margin: 0; background: #f2ede2; color: #22301f; font: 18px/1.5 system-ui, sans-serif; }
  .scene { height: 200vh; }
  .hold { position: sticky; top: 0; height: 100vh; display: grid; place-content: center; text-align: center;
          overflow: hidden; background: radial-gradient(closest-side at 50% 55%, #d9e4c5, #f2ede2); }
  .hold > div { transform: scale(calc(1 + var(--out, 0) * .3)); opacity: calc(1 - var(--out, 0));
                filter: blur(calc(var(--out, 0) * 12px)); }
  h1 { font-size: clamp(2.6rem, 9vw, 7rem); line-height: 1; margin: 0; }
  .next { padding: 20vh 8vw 40vh; max-width: 36rem; }
  @media (max-width: 700px) { .hold > div { transform: none; } }
  @media (prefers-reduced-motion: reduce) {
    .scene { height: auto; }
    .hold { position: static; }
    .hold > div { transform: none; opacity: 1; filter: none; }
  }
</style>
<div class="scene"><div class="hold"><div><h1>Moss garden</h1><p>Open from the first of April.</p></div></div></div>
<div class="next"><h2>Past the gate</h2><p>The title has gone by, and this is where the reading starts.</p></div>
<script>
  const scene = document.querySelector('.scene'), box = scene.querySelector('.hold > div');
  let queued = false;
  function update() {
    queued = false;
    const done = -scene.getBoundingClientRect().top / (scene.offsetHeight - innerHeight || 1); // 0 to 1
    const out = Math.min(1, Math.max(0, (done - 0.33) / (0.75 - 0.33)));
    box.style.setProperty('--out', out.toFixed(3));
    box.style.visibility = out === 1 && !matchMedia('(prefers-reduced-motion: reduce)').matches ? 'hidden' : '';
  }
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(update); } };
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  update();
</script>
</html>
```

**Reduced motion** (in the code above). The section takes its normal height, nothing sticks, and the title scrolls away like any other text.

**When not to use it.** When the hero holds a form or a button people need: it fades away under them. Large blurred areas are slow on weak devices, so blur the text only and never the whole background.

## 5. Two ways to arrive: rise and soft focus

**What it does.** Headings rise from behind an invisible edge. Larger blocks grow slightly and come into focus. Using one for text and one for cards gives the page a simple rule.

**How it works**

1. Put text in a box with `overflow: hidden`. Move the inside down, not the box.
2. Start cards at 80% size, clear and blurred.
3. Watch the outer box, which does not move, and add a class once when it enters the window.
4. Delay neighbours by a small step.

**Key numbers.** **On the site**: rise 1 s, with opacity in 0.6 s; steps of 0.05 s; soft focus 2 s from scale 0.8. **In the example**: the same times with my own curves; cards 0.08 s apart; the trigger is 12% above the bottom edge.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Two ways to arrive</title>
<style>
  body { margin: 0; background: #fff8ee; color: #3a1f14; font: 18px/1.5 system-ui, sans-serif; }
  section { padding: 22vh 8vw; }
  section:first-of-type { min-height: 100vh; box-sizing: border-box; } /* keeps the demo below the fold */
  h2 { font-size: clamp(2rem, 6vw, 4rem); line-height: 1.1; margin: 0; }
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 24px; margin-top: 40px; }
  .card { background: #3a1f14; color: #fff8ee; padding: 28px; }
  /* The mask stays, the text inside moves */
  .js .rise { overflow: hidden; }
  .js .rise > * { transform: translateY(105%); opacity: 0;
    transition: transform 1s cubic-bezier(.16, .84, .44, 1), opacity .6s ease-out;
    transition-delay: calc(var(--i, 0) * 50ms); }
  .js .soft { opacity: 0; scale: .8; filter: blur(10px);
    transition: opacity 2s cubic-bezier(.16, 1, .3, 1), scale 2s cubic-bezier(.16, 1, .3, 1), filter 2s cubic-bezier(.16, 1, .3, 1);
    transition-delay: calc(var(--i, 0) * 80ms); }
  .js .seen.rise > *, .js .seen .soft { transform: none; opacity: 1; scale: 1; filter: none; }
  @media (prefers-reduced-motion: reduce) {
    .js .rise > *, .js .soft { transform: none; scale: 1; filter: none; transition: opacity .3s; transition-delay: 0s; }
  }
</style>
<script>document.documentElement.classList.add('js');</script>
<section><h2>Scroll down</h2></section>
<section>
  <div class="rise" data-show><h2>Three loaves</h2></div>
  <div class="rise" data-show style="--i:2"><p>Baked at five, sold by ten.</p></div>
  <div class="cards" data-show>
    <div class="card soft">Rye and caraway</div>
    <div class="card soft" style="--i:1">Oat and honey</div>
    <div class="card soft" style="--i:2">Plain white</div>
  </div>
</section>
<script>
  // Watch the outer boxes. They do not move, so the trigger stays reliable.
  const watch = new IntersectionObserver(list => {
    for (const e of list) if (e.isIntersecting) { e.target.classList.add('seen'); watch.unobserve(e.target); }
  }, { rootMargin: '0px 0px -12% 0px' });
  document.querySelectorAll('[data-show]').forEach(el => watch.observe(el));
</script>
</html>
```

**Reduced motion** (in the code above). No movement, size or blur change; only a 0.3 s fade.

**When not to use it.** On long lists, tables and search results, and on anything people jump to with a link. Two seconds is long for text that must be read, so keep it for pictures and cards.

## 6. Section track and scroll ring

**What it does.** A row of dots shows the sections, and the lines between them fill as you read. A ring shows the whole page and becomes a link back to the top.

**How it works**

1. Build the dots from the sections, so they never disagree.
2. Choose a reading line, here the middle of the window. The current section is the last one that line has passed.
3. Fill each line by the share of its section already passed.
4. Draw the ring as a circle with length 1 and hide the part not yet read.
5. Show the section names on hover, and on keyboard focus too.

**Key numbers.** **On the site**: seven dots, names from 5 px blur in 0.35 s, a ring drawn as a Lottie file (a vector animation), and a delay behind the scroll: Webflow's smoothing is set to 50 for the track and 77 for the ring, on a scale of 0 to 100. **In the example**: four dots 54 px apart, a 92 px ring (56 px on phones, without text), no smoothing.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Section track and scroll ring</title>
<style>
  html { scroll-behavior: smooth; }
  body { margin: 0; background: #0f2233; color: #eaf4fb; font: 18px/1.5 system-ui, sans-serif; }
  section { min-height: 110vh; padding: 18vh 8vw 0 max(8vw, 120px); box-sizing: border-box; }
  h2 { font-size: clamp(2rem, 6vw, 4rem); line-height: 1; margin: 0 0 1rem; }
  .track { position: fixed; left: 24px; top: 50%; translate: 0 -50%; }
  .track a { display: flex; align-items: center; height: 54px; color: inherit; text-decoration: none; position: relative; }
  .track i { width: 10px; height: 10px; margin-left: 7px; border: 1px solid; border-radius: 50%; box-sizing: border-box; }
  .track a[aria-current] i { background: currentColor; }
  .track a + a::before, .track a + a::after { content: ''; position: absolute; left: 11.5px; top: -18px; width: 1px; height: 36px; background: #3f6580; }
  .track a + a::after { background: #ffd166; transform-origin: top; transform: scaleY(var(--fill, 0)); }
  .track span { margin-left: 12px; padding: 2px 8px; background: #0f2233; opacity: 0; filter: blur(5px); pointer-events: none;
                transition: opacity .3s cubic-bezier(.16, 1, .3, 1), filter .3s cubic-bezier(.16, 1, .3, 1); }
  .track:hover span, .track:focus-within span { opacity: 1; filter: none; }
  .ring { position: fixed; right: 24px; bottom: 24px; width: 92px; height: 92px; display: grid; place-items: center;
          border-radius: 50%; background: #0f2233cc; color: inherit; font-size: 13px; text-decoration: none; }
  .ring svg { position: absolute; inset: 0; rotate: -90deg; }
  .ring circle { fill: none; stroke: #3f6580; }
  .ring .done { stroke: #ffd166; stroke-width: 3; stroke-dasharray: 1; stroke-dashoffset: calc(1 - var(--page, 0)); }
  a:focus-visible { outline: 2px solid #ffd166; outline-offset: 3px; }
  @media (max-width: 760px) { .track { display: none; } section { padding-left: 8vw; }
    .ring { width: 56px; height: 56px; right: 12px; bottom: 12px; font-size: 0; } }
  @media (prefers-reduced-motion: reduce) { html { scroll-behavior: auto; } .track span { transition: none; } }
</style>
<nav class="track" aria-label="Sections"></nav>
<section id="tide"><h2>Tide</h2><p>High water at nine.</p></section>
<section id="boats"><h2>Boats</h2><p>Four berths are free.</p></section>
<section id="weather"><h2>Weather</h2><p>Light wind from the west.</p></section>
<section id="office"><h2>Office</h2><p>Knock twice.</p></section>
<a class="ring" href="#tide" aria-label="Back to top">
  <svg viewBox="0 0 92 92" aria-hidden="true"><circle cx="46" cy="46" r="44"/><circle class="done" cx="46" cy="46" r="44" pathLength="1"/></svg>
  <span aria-hidden="true">scroll</span>
</a>
<script>
  const parts = [...document.querySelectorAll('section')], track = document.querySelector('.track');
  const ring = document.querySelector('.ring'), word = ring.querySelector('span');
  track.innerHTML = parts.map(s => `<a href="#${s.id}"><i></i><span>${s.querySelector('h2').textContent}</span></a>`).join('');
  const links = [...track.children];
  const clamp = x => Math.min(1, Math.max(0, x));
  function update() {
    const room = document.documentElement.scrollHeight - innerHeight, page = clamp(scrollY / room);
    const line = scrollY + innerHeight / 2;               // the reading line: middle of the window
    let now = 0;
    parts.forEach((s, i) => {
      if (line >= s.offsetTop) now = i;
      if (i) links[i].style.setProperty('--fill', clamp((line - parts[i - 1].offsetTop) / parts[i - 1].offsetHeight));
    });
    links.forEach((a, i) => i === now ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
    ring.style.setProperty('--page', page);
    word.textContent = page > .97 ? 'to top' : 'scroll';
  }
  let queued = false;
  const ask = () => { if (!queued) { queued = true; requestAnimationFrame(() => { queued = false; update(); }); } };
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  update();
</script>
</html>
```

**Reduced motion** (in the code above). The page jumps to a section without gliding. The fills stay, since they only move with the visitor's own scrolling.

**When not to use it.** On short pages, or if a normal menu already shows the sections. On phones keep the ring small: on this site it covers text.

## 7. Viewfinder cursor

**What it does.** Four corner marks follow the pointer a little late and close around whatever can be clicked, like a camera finding its focus. The tiles invert in the same moment.

**How it works**

1. Place a dot exactly at the pointer. It must never lag, or aiming becomes hard.
2. Let the frame cover part of the remaining way each frame.
3. Over a link, hide the dot and make the frame smaller.
4. Use `mix-blend-mode: difference`, so white marks turn dark over white tiles.
5. Hide the normal arrow only once the custom one is running.

**Key numbers.** **On the site**: dot 0.55em, frame 3em closing to 1.5em, 0.2 s; tiles 0.35 s in and 0.3 s out. **In the example**: dot 9 px, frame 46 px closing to 26 px, follow strength 14 per second; the loop stops when the frame has arrived.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Viewfinder cursor</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-content: center; gap: 28px; background: #20242b; color: #fff;
         font: 18px/1.5 system-ui, sans-serif; }
  .tiles { display: flex; flex-wrap: wrap; gap: 16px; justify-content: center; padding: 0 20px; }
  .tiles a { display: grid; place-items: center; width: 170px; height: 84px; color: #fff; background: #343b46; text-decoration: none;
             clip-path: polygon(0 0, 88% 0, 100% 24%, 100% 100%, 12% 100%, 0 76%);
             transition: background-color .3s cubic-bezier(.16, 1, .3, 1), color .3s cubic-bezier(.16, 1, .3, 1); }
  .tiles a:focus-visible { background: #fff; color: #20242b; }
  @media (hover: hover) { .tiles a:hover { background: #fff; color: #20242b; transition-duration: .35s; } }
  .dot, .frame { position: fixed; left: 0; top: 0; pointer-events: none; opacity: 0; mix-blend-mode: difference; z-index: 9; }
  .dot::before { content: ''; position: absolute; translate: -50% -50%; width: 9px; height: 9px; border-radius: 50%; background: #fff;
                 transition: scale .2s; }
  .frame::before { content: ''; position: absolute; translate: -50% -50%; width: 46px; height: 46px; transition: width .2s, height .2s;
    --c: #fff 0 0; /* eight short lines make four corners */
    background: linear-gradient(var(--c)) 0 0/6px 1px, linear-gradient(var(--c)) 0 0/1px 6px, linear-gradient(var(--c)) 100% 0/6px 1px,
      linear-gradient(var(--c)) 100% 0/1px 6px, linear-gradient(var(--c)) 0 100%/6px 1px, linear-gradient(var(--c)) 0 100%/1px 6px,
      linear-gradient(var(--c)) 100% 100%/6px 1px, linear-gradient(var(--c)) 100% 100%/1px 6px;
    background-repeat: no-repeat; }
  .custom, .custom a { cursor: none; }
  .custom .dot, .custom .frame { opacity: 1; }
  .aim .dot::before { scale: 0; }
  .aim .frame::before { width: 26px; height: 26px; }
</style>
<h1 style="margin:0;text-align:center">Field notes</h1>
<div class="tiles"><a href="#1">Heron</a><a href="#2">Otter</a><a href="#3">Reed</a></div>
<div class="dot"></div><div class="frame"></div>
<script>
  const root = document.documentElement, dot = document.querySelector('.dot'), frame = document.querySelector('.frame');
  const fine = matchMedia('(hover: hover) and (pointer: fine)'), calm = matchMedia('(prefers-reduced-motion: reduce)');
  let x = 0, y = 0, fx = 0, fy = 0, last = 0, running = false;
  const put = (el, a, b) => el.style.transform = `translate(${a}px, ${b}px)`;
  function loop(now) {
    const k = 1 - Math.exp(-14 * Math.min(.05, (now - last) / 1000)); last = now;
    fx += (x - fx) * k; fy += (y - fy) * k;
    put(frame, fx, fy);
    running = Math.abs(x - fx) + Math.abs(y - fy) > .1;  // rest when it has caught up
    if (running) requestAnimationFrame(loop);
  }
  addEventListener('pointermove', e => {
    if (!fine.matches || calm.matches || e.pointerType !== 'mouse') return root.classList.remove('custom', 'aim');
    x = e.clientX; y = e.clientY; put(dot, x, y);
    if (!root.classList.contains('custom')) { fx = x; fy = y; root.classList.add('custom'); }
    root.classList.toggle('aim', !!e.target.closest('a, button'));
    if (!running) { running = true; last = performance.now(); requestAnimationFrame(loop); }
  });
  root.addEventListener('pointerleave', () => root.classList.remove('custom', 'aim'));
</script>
</html>
```

**Reduced motion** (in the code above). The normal arrow stays; the tiles still change colour. Touch screens get the same.

**When not to use it.** On tools, forms, long texts and shops. Text fields need the normal text cursor. If the marks are the only hover signal, as on several buttons of this site, keyboard users get nothing, so always change the element as well.

## 8. Menu that steps back from the scene

**What it does.** Opening the menu does not cover the scene. The scene moves away and goes out of focus, which makes room for large links.

**How it works**

1. Keep the background object in its own fixed layer.
2. On open, shrink, blur and darken it slowly, and fade the page text quickly.
3. Let the links rise from their masks one after another.
4. Close faster than you open.
5. Use a real button, close on Escape, and make the page behind unreachable while the menu is open.

**Key numbers.** **On the site**: the camera widens from 45 to 90 degrees in 2 s (fast start, slow end); closing the links takes 0.35 s; opening times were not recorded. **In the example**: scale 1 to 0.42 in 2 s, links 0.9 s each and 0.07 s apart, closing 0.35 s.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Menu that steps back</title>
<style>
  body { margin: 0; background: #2a1730; color: #fdeef4; font: 18px/1.5 system-ui, sans-serif; }
  .moon { position: fixed; inset: 0; margin: auto; width: min(58vw, 58vh); aspect-ratio: 1; border-radius: 50%; z-index: -1;
          background: radial-gradient(circle at 35% 30%, #ff9db8, #a93c6b 60%, #5a2150);
          transition: scale 2s cubic-bezier(.16, 1, .3, 1), filter 2s cubic-bezier(.16, 1, .3, 1); }
  main { min-height: 100vh; display: grid; place-content: center; text-align: center; transition: opacity .4s; }
  h1 { font-size: clamp(2.6rem, 9vw, 6rem); line-height: 1; margin: 0; }
  .toggle { position: fixed; right: 20px; top: 20px; z-index: 3; width: 52px; height: 52px; background: none; border: 0; color: inherit; cursor: pointer; }
  .toggle i { position: absolute; left: 12px; right: 12px; top: 25px; height: 2px; background: currentColor; transition: transform .35s cubic-bezier(.16, 1, .3, 1); }
  .toggle i:first-child { transform: translateY(-5px); } .toggle i:last-child { transform: translateY(5px); }
  nav { position: fixed; inset: 0; z-index: 2; display: grid; place-content: center; visibility: hidden; transition: visibility 0s .35s; }
  nav ul { list-style: none; margin: 0; padding: 0; }
  nav li { overflow: hidden; }
  nav a { display: block; color: inherit; font-size: clamp(2.2rem, 7vw, 4.4rem); line-height: 1.25; text-decoration: none;
          transform: translateY(102%); transition: transform .35s cubic-bezier(.16, 1, .3, 1); }
  nav a:hover { text-decoration: underline; text-decoration-thickness: 2px; }
  :focus-visible { outline: 2px solid #ffd3e0; outline-offset: -2px; }
  .open { overflow: hidden; }
  .open .moon { scale: .42; filter: blur(9px) brightness(.55); }
  .open main { opacity: 0; }
  .open nav { visibility: visible; transition-delay: 0s; }
  .open nav a { transform: none; transition-duration: .9s; transition-delay: calc(.35s + var(--i) * 70ms); }
  .open .toggle i:first-child { transform: rotate(45deg); } .open .toggle i:last-child { transform: rotate(-45deg); }
  @media (prefers-reduced-motion: reduce) {
    .moon { transition: filter .2s; } .open .moon { scale: 1; filter: brightness(.35); }
    nav a, .open nav a { transform: none; transition: none; } .toggle i { transition: none; }
  }
</style>
<div class="moon" aria-hidden="true"></div>
<button class="toggle" aria-expanded="false" aria-controls="menu" aria-label="Menu"><i></i><i></i></button>
<nav id="menu" aria-label="Main"><ul>
  <li><a href="#a" style="--i:0">Programme</a></li><li><a href="#b" style="--i:1">Tickets</a></li>
  <li><a href="#c" style="--i:2">The hall</a></li><li><a href="#d" style="--i:3">Contact</a></li>
</ul></nav>
<main><div><h1>Night choir</h1><p>Every second Friday.</p></div></main>
<script>
  const root = document.documentElement, btn = document.querySelector('.toggle');
  const nav = document.querySelector('nav'), main = document.querySelector('main');
  function set(open) {
    root.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open);
    main.inert = open;                               // nothing behind the menu can be reached
  }
  btn.addEventListener('click', () => set(!root.classList.contains('open')));
  nav.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  addEventListener('keydown', e => {
    if (e.key === 'Escape' && root.classList.contains('open')) { set(false); btn.focus(); }
  });
</script>
</html>
```

**Reduced motion** (in the code above). The object keeps its size and only darkens. The links appear at once.

**When not to use it.** When five links would fit in the header: a visible menu is quicker to use. Skip it if there is no background object to step back from.

## How they fit together

The site uses one idea throughout: things come into focus. The title, the cards, the section names, the cursor and the menu all do it, with one family of curves that starts fast and settles slowly. If you take only two examples, take 5 and 6: they need no 3D and work on almost any page. Effects 1 and 2 belong together, and they are the hardest to build and the heaviest to run.
