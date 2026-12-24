# Aptos Labs: eight effects rebuilt

Eight effects worth learning from this site. Every example is new code with its own shapes and placeholder text. Save each one as an `.html` file and open it in a browser. Only number 4 needs a library (Three.js, from cdn.jsdelivr.net).

All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

"Reduced motion" is a device setting for people who want less movement. The Aptos Labs site ignores it; all the examples respect it.

| # | Effect | Difficulty |
|---|---|---|
| 1 | Headline that scrambles open between brackets | Easy |
| 2 | Faulty-light fade | Easy |
| 3 | Window that grows into the background | Easy |
| 4 | Wire grid with even line width | Harder |
| 5 | Dots that make room for the pointer | Medium |
| 6 | Turning box between scenes | Medium |
| 7 | Cards that tip in, can be moved and tidied | Medium |
| 8 | Hidden lines lit by the pointer | Easy |

## 1. Headline that scrambles open between brackets

**What it does.** Two brackets start in the middle and travel outwards. Between them the headline opens from its centre, and block characters turn into real letters from left to right.

**How it works**
1. Keep the real text in the page, and give screen readers a fixed label.
2. Replace letters that are not settled yet with random filler.
3. Settle more letters as time passes, following a slow-fast-slow curve.
4. Open a clip shape from the centre over the same time.
5. Move the brackets with the same timing, so all three read as one movement.

**Key numbers on the site**
- 1.5 s with `power4.inOut` for the text; 1.5 s with `power3.inOut` for the brackets
- Brackets start 46% of the window width away from their final place
- Filler set `[]░▒▓█▀▄⣿`; scramble speed 0.2 on home (a filler change about every 0.25 s) and 0.6 on inner pages (about every 0.08 s)
- Inner page titles: 1.2 s

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Scramble reveal</title>
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#111;color:#f5f5f5;font-family:system-ui,sans-serif}
.title{position:relative;padding:0 48px;margin:0;font-size:clamp(24px,4vw,48px);line-height:1;text-transform:uppercase;text-align:center}
.line{display:block;white-space:nowrap}
.brk{position:absolute;top:0;bottom:0;width:10px;border:2px solid currentColor}
.brk.l{left:0;border-right:0}.brk.r{right:0;border-left:0}
</style>
<h1 class="title" aria-label="Plain words arrive late">
  <span class="brk l" aria-hidden="true"></span>
  <span class="line" aria-hidden="true">Plain words</span>
  <span class="line" aria-hidden="true">arrive late</span>
  <span class="brk r" aria-hidden="true"></span>
</h1>
<script>
const GLYPHS = '▚▞░▒#=+', DURATION = 1500, SWAP = 250; // ms; SWAP = how often filler changes
const ease = t => t < .5 ? 8*t**4 : 1 - (-2*t + 2)**4/2;   // slow, fast, slow
const pick = () => GLYPHS[Math.random()*GLYPHS.length | 0];

function scramble(el) {
  const text = el.textContent, start = performance.now();
  let lastSwap = -Infinity, filler = [];
  const lock = el.getBoundingClientRect().width;            // keep the line from changing width
  el.style.width = lock + 'px'; el.style.overflow = 'hidden'; el.style.marginInline = 'auto';
  (function frame(now) {
    const p = Math.max(0, Math.min(1, (now - start)/DURATION)), k = ease(p);
    if (now - lastSwap > SWAP) { filler = [...text].map(c => c === ' ' ? ' ' : pick()); lastSwap = now; }
    const fixed = Math.round(k*text.length);
    el.textContent = text.slice(0, fixed) + filler.slice(fixed).join('');
    if (p < 1) requestAnimationFrame(frame);
    else { el.textContent = text; el.removeAttribute('style'); }
  })(start);
}
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const title = document.querySelector('.title');
  const half = title.offsetWidth/2 - 12;
  const opts = { duration: DURATION, easing: 'cubic-bezier(.65,0,.35,1)', fill: 'backwards' };
  title.querySelector('.l').animate({ transform: [`translateX(${half}px)`, 'none'] }, opts);
  title.querySelector('.r').animate({ transform: [`translateX(${-half}px)`, 'none'] }, opts);
  title.querySelectorAll('.line').forEach(line => {
    line.animate({ clipPath: ['inset(0 50%)', 'inset(0 0)'] }, opts);
    scramble(line);
  });
}
</script></html>
```

**Reduced motion.** The script does nothing, so the finished headline is there from the start.

**When not to use it.** On body text, on more than one heading per screen, or where people must read fast. Filler is wider than most letters, so lock the line's width as the example does.

## 2. Faulty-light fade

**What it does.** Letters appear with a stutter, like a tube light starting. The outer letters flicker first, then the others fade in towards the middle. Links blink briefly on hover.

**How it works**
1. Draw a straight line from 0 to 1.
2. Add random kicks up and down at 50 points, and cut anything below 0 or above 1.
3. Use that list as opacity keyframes.
4. Run it on the first and last letters only.
5. Fade the rest in from the edges.

**Key numbers on the site**
- 0.62 s, 50 points, strength 4 (titles use 0.3 s; the rule line uses 20 points)
- Middle letters: 0.975 s each, spread over 0.175 s from the edges
- Hover blink: 0.3 s, opacity down to 0.7 once and held there from 32% to 80% of the time (the example below blinks twice, which is my variation)

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Faulty-light fade</title>
<style>
body{margin:0;min-height:100vh;display:grid;place-content:center;gap:32px;background:#111;color:#f5f5f5;font-family:system-ui,sans-serif}
.word{margin:0;font-size:clamp(40px,10vw,120px);line-height:1;letter-spacing:-.03em}
.word span{display:inline-block}
a{color:inherit;justify-self:start;text-decoration:none}
a:focus-visible{outline:2px solid #ffb454;outline-offset:6px}
@keyframes blink{0%,100%{opacity:1}35%{opacity:.6}60%{opacity:.95}80%{opacity:.6}}
@media (hover:hover) and (prefers-reduced-motion:no-preference){a:hover{animation:blink .3s}}
</style>
<h1 class="word" aria-label="WORKSHOP"></h1>
<a href="#">[ Hover over me ]</a>
<script>
const word = document.querySelector('.word');
[...word.getAttribute('aria-label')].forEach(c => {
  const s = document.createElement('span'); s.textContent = c; s.ariaHidden = 'true'; word.append(s);
});
// A line from 0 to 1 with random kicks up and down, clamped so it never leaves 0..1
function rough(points = 50, strength = 4) {
  const amp = .4*strength;
  const list = Array.from({ length: points }, () => {
    const t = Math.random();
    return { offset: t, opacity: Math.min(1, Math.max(0, t + (Math.random() - .5)*amp)) };
  }).sort((a, b) => a.offset - b.offset);
  return [{ offset: 0, opacity: 0 }, ...list, { offset: 1, opacity: 1 }];
}
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const letters = [...word.children], mid = (letters.length - 1)/2;
letters.forEach((el, i) => {
  const edge = 1 - Math.abs(i - mid)/mid;                   // 0 at the ends, 1 in the middle
  if (calm) return;
  if (edge === 0) el.animate(rough(), { duration: 620, fill: 'backwards' });
  else el.animate({ opacity: [0, 1] }, { duration: 975, delay: 620 + edge*175, easing: 'ease-out', fill: 'backwards' });
});
</script></html>
```

**Reduced motion.** Letters are shown at once, and the hover blink is off.

**When not to use it.** Not on large areas and never in a loop. Fast flashing can harm people with photosensitive epilepsy; the usual rule is no more than three flashes in a second. A rough fade on big text can go past that, so keep it small and short, or use a plain fade.

## 3. Window that grows into the background

**What it does.** The picture is first seen through a framed window. As you scroll, the window opens until the picture fills the screen and becomes the page background.

**How it works**
1. Fix the picture behind the page at full size from the beginning.
2. Hide its edges with `clip-path: inset(...)`.
3. Measure how much of the hero has scrolled away, from 0 to 1.
4. Shrink the four insets to zero in step with that number.
5. The picture itself never changes size, so nothing is stretched.

**Key numbers on the site**
- Window at the start: 1372 x 520 px on a 1440 x 900 screen
- Runs from the hero's top touching the top of the screen until its bottom does
- The frame line fades in the first 2.5% of the range; the opening takes the rest

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Window that grows</title>
<style>
body{margin:0;background:#141414;color:#f5f5f5;font-family:system-ui,sans-serif}
.scene{position:fixed;inset:0;z-index:0;background:repeating-conic-gradient(from 0deg at 50% 55%,#1c2b2a 0 10deg,#0c1413 10deg 20deg);
  clip-path:inset(var(--t,42vh) var(--s,24px) var(--b,24px) var(--s,24px))}
.hero{position:relative;z-index:1;height:100vh;padding-top:20vh;box-sizing:border-box;text-align:center}
.hero h1{margin:0;font-size:clamp(28px,4vw,52px)}
.next{position:relative;z-index:1;min-height:120vh;padding:20vh 10vw;font-size:28px}
</style>
<div class="scene" aria-hidden="true"></div>
<main>
  <section class="hero"><h1>A small window first</h1></section>
  <section class="next">The same picture now fills the screen.</section>
</main>
<script>
const scene = document.querySelector('.scene'), hero = document.querySelector('.hero');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
let waiting = false;
function draw() {
  waiting = false;
  let p = Math.min(1, Math.max(0, scrollY/hero.offsetHeight));
  if (calm.matches) p = p < .5 ? 0 : 1;                     // two states, no travel
  scene.style.setProperty('--t', 42*(1 - p) + 'vh');
  scene.style.setProperty('--s', 24*(1 - p) + 'px');
  scene.style.setProperty('--b', 24*(1 - p) + 'px');
}
const ask = () => { if (!waiting) { waiting = true; requestAnimationFrame(draw); } };
addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask);
calm.addEventListener('change', ask); draw();
</script></html>
```

**Reduced motion.** Two states only: small window, then full screen, with no travel between.

**When not to use it.** When the text over the picture would lose contrast once it fills the screen, or when the picture has an important subject that the small window cuts off.

## 4. Wire grid with even line width

**What it does.** A 3D shape is drawn as a net of thin lines. The lines stay equally thin near and far, unlike a wireframe made of triangles.

**How it works**
1. Give the shape a plain dark surface.
2. Read its surface coordinates (called UV, from 0 to 1 in both directions) and multiply them by the number of cells.
3. Find the distance to the nearest line.
4. Divide by `fwidth`, which tells how fast the coordinates change from one screen pixel to the next. The distance is now in pixels.
5. Colour the pixel as line or surface.

This is a published method. Evan Wallace explains it at madebyevan.com/shaders/grid, and the site's own code names that page.

**Key numbers on the site**
- 30 x 30 cells on the spiral, line factor 0.8 times the screen's pixel ratio
- Turns 0.2 radian per second (about 11 degrees)
- Surface 90% black, so the far side is mostly hidden
- The spiral grows from 0.6 to 0.9 over the first 1000 px of scroll

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Even-width wire grid</title>
<style>body{margin:0;background:#101010}canvas{display:block;width:100vw;height:100vh}</style>
<canvas role="img" aria-label="A slowly turning ring drawn as a wire grid"></canvas>
<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.184.0/build/three.module.min.js';
const canvas = document.querySelector('canvas');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: false });
const ratio = Math.min(2, devicePixelRatio);
renderer.setPixelRatio(ratio); renderer.setClearColor(0x101010);
const scene = new THREE.Scene(), camera = new THREE.PerspectiveCamera(40, 1, .1, 50);
camera.position.z = 7;
const material = new THREE.ShaderMaterial({
  side: THREE.DoubleSide,
  uniforms: { cells: { value: new THREE.Vector2(60, 24) }, width: { value: 1.2*ratio } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix*modelViewMatrix*vec4(position,1.); }`,
  fragmentShader: `varying vec2 vUv; uniform vec2 cells; uniform float width;
    void main(){
      vec2 inCell = fract(vUv*cells);                         // place inside the current cell, 0 to 1
      vec2 toEdge = min(inCell, 1. - inCell);                 // distance to the nearest cell edge
      vec2 px = toEdge/fwidth(vUv*cells);                     // the same distance in screen pixels
      float ink = 1. - smoothstep(0., width, min(px.x, px.y));
      gl_FragColor = vec4(mix(vec3(.02), vec3(.55,.75,.7), ink), 1.);
    }`
});
const ring = new THREE.Mesh(new THREE.TorusGeometry(1.5, .75, 48, 120), material);
ring.rotation.x = -1; scene.add(ring);
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const render = () => renderer.render(scene, camera);
function size() {
  renderer.setSize(innerWidth, innerHeight, false);
  camera.aspect = innerWidth/innerHeight;
  camera.position.z = 7*Math.max(1, 1/camera.aspect);        // step back on narrow screens, so the ring fits
  camera.updateProjectionMatrix(); render();
}
function start() {
  renderer.setAnimationLoop(calm.matches ? null : ms => {
    ring.rotation.z = -.2*ms/1000; render();
  });
  render();
}
addEventListener('resize', size); calm.addEventListener('change', start); size(); start();
</script></html>
```

**Reduced motion.** One still picture is drawn, and the loop does not run.

**When not to use it.** When a drawn SVG or a picture would do the job: Three.js adds a lot of code. Very dense grids turn into solid colour far away; use fewer cells.

## 5. Dots that make room for the pointer

**What it does.** A square of dots stays still until the pointer passes. Nearby dots move aside and then drift back.

**How it works**
1. Store a home position for every dot.
2. When the pointer moves, set an energy value to 1. It then fades within a few seconds.
3. Each dot inside the reach gets a target a little further from the pointer.
4. A soft spring pulls every dot to its target, and a brake stops it from bouncing. This gives a soft, slightly late movement.
5. Stop the loop when nothing moves.

**Key numbers on the site**
- 20 x 20 dots, 0.22 units apart (units of the 3D scene)
- Reach 1 unit (about 4.5 dots), largest push 0.15 units; the push fades by 1% per frame
- Follow values: 10 per second for speed, 20 per second for position. The example uses a spring instead, with my own values
- Holding the button down reverses the push into a pull

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dots that make room</title>
<style>body{margin:0;background:#111}canvas{display:block;width:100vw;height:100vh}</style>
<canvas aria-hidden="true"></canvas>
<script>
const canvas = document.querySelector('canvas'), ctx = canvas.getContext('2d');
const N = 17, calm = matchMedia('(prefers-reduced-motion: reduce)');
let dots = [], gap = 0, W = 0, H = 0, running = false, last = 0;
const mouse = { x: -9999, y: -9999 }; let energy = 0;       // 1 = just moved, fades to 0
function setup() {
  const r = Math.min(2, devicePixelRatio); W = innerWidth; H = innerHeight;
  canvas.width = W*r; canvas.height = H*r; ctx.setTransform(r, 0, 0, r, 0, 0);
  gap = Math.min(W, H)*.8/(N - 1);
  dots = Array.from({ length: N*N }, (_, i) => {
    const hx = W/2 + (i%N - (N - 1)/2)*gap, hy = H/2 + ((i/N | 0) - (N - 1)/2)*gap;
    return { hx, hy, x: hx, y: hy, vx: 0, vy: 0 };
  });
  draw();
}
function draw() {
  ctx.clearRect(0, 0, W, H); ctx.fillStyle = '#8fb3ad';
  for (const d of dots) ctx.fillRect(d.x - 1.5, d.y - 1.5, 3, 3);
}
function frame(now) {
  const dt = Math.min(.033, (now - last)/1000); last = now;
  energy *= Math.exp(-.8*dt);
  const reach = gap*4, PULL = 90, BRAKE = 16; let moving = energy > .01;
  for (const d of dots) {
    const ax = d.hx - mouse.x, ay = d.hy - mouse.y;
    const near = Math.exp(-(ax*ax + ay*ay)/(reach*reach*.3))*energy;     // 1 under the pointer, 0 far away
    const tx = d.hx + ax*near*.6, ty = d.hy + ay*near*.6;   // where this dot wants to be
    d.vx += ((tx - d.x)*PULL - d.vx*BRAKE)*dt;              // a spring with a brake
    d.vy += ((ty - d.y)*PULL - d.vy*BRAKE)*dt;
    d.x += d.vx*dt; d.y += d.vy*dt;
    if (Math.abs(d.vx) + Math.abs(d.vy) > .5) moving = true;
  }
  draw();
  if (moving) requestAnimationFrame(frame); else running = false;   // sleep when still
}
addEventListener('pointermove', e => {
  if (calm.matches) return;
  mouse.x = e.clientX; mouse.y = e.clientY; energy = 1;
  if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); }
});
addEventListener('resize', setup); setup();
</script></html>
```

**Reduced motion.** The dots stay in their grid.

**When not to use it.** Behind text that people need to read, or as the only sign that something can be clicked. Phones have no hovering pointer, so the field will mostly look still there.

## 6. Turning box between scenes

**What it does.** The page has one backdrop at a time. Between chapters the backdrop turns out to be the side of a box: it shrinks, tips over and shows the next side.

**How it works**
1. Put three flat sides on a box that fills most of the screen.
2. Mark the sections that should cause a turn.
3. Turn each marked section's position into a number from 0 to 1, and add them up.
4. Every whole number is a quarter turn. Make the box smaller halfway.
5. Let the shown value chase the wanted value, so mouse wheel steps become smooth.

**Key numbers on the site**
- Sides of 8 x 8 units; they shrink to 50% or 70% during the turn
- Turns use `sine.inOut`, shrinking uses `power2.out` and growing `power2.in`
- The shown value closes the gap at 5 per second
- Black covers fade in at 1.75 times the speed, so unused scenes go dark early

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Turning box between scenes</title>
<style>
body{margin:0;background:#181818;color:#f5f5f5;font-family:system-ui,sans-serif}
.stage{position:fixed;inset:0;display:grid;place-items:center;perspective:1400px;overflow:hidden}
.box{--size:80vmin;position:relative;width:var(--size);height:var(--size);transform-style:preserve-3d}
.face{position:absolute;inset:0;background-color:#0b0b0b;backface-visibility:hidden}
.a{transform:translateZ(calc(var(--size)/2));background-image:radial-gradient(circle,transparent 30%,#4b7f78 30% 31%,transparent 31%)}
.b{transform:rotateX(90deg) translateZ(calc(var(--size)/2));background-image:radial-gradient(#b8894a 2px,transparent 3px);background-size:32px 32px}
.c{transform:rotateX(180deg) translateZ(calc(var(--size)/2));background-image:repeating-linear-gradient(100deg,#7a5c8c 0 2px,transparent 2px 40px)}
section{position:relative;min-height:150vh;padding:30vh 8vw;box-sizing:border-box}
section p{max-width:24ch;padding:20px;background:#262626;font-size:22px}
</style>
<div class="stage" aria-hidden="true"><div class="box"><div class="face a"></div><div class="face b"></div><div class="face c"></div></div></div>
<main>
  <section><p>First subject</p></section>
  <section data-turn><p>Second subject</p></section>
  <section data-turn><p>Third subject</p></section>
</main>
<script>
const box = document.querySelector('.box'), marks = [...document.querySelectorAll('[data-turn]')];
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const clamp = v => Math.min(1, Math.max(0, v)), smooth = t => t*t*(3 - 2*t);
let shown = 0, last = 0, running = false;
// Each marked section adds one quarter turn while its top edge crosses the screen
const wanted = () => marks.reduce((sum, m) => sum + clamp((innerHeight - m.getBoundingClientRect().top)/innerHeight), 0);
function paint(v) {
  const whole = Math.floor(v), part = v - whole;
  const size = 1 - .4*Math.sin(Math.PI*part);               // smaller halfway, so corners stay on screen
  box.style.transform = `scale3d(${size},${size},${size}) rotateX(${-90*(whole + smooth(part))}deg)`;
}
function frame(now) {
  const dt = Math.min(.05, (now - last)/1000); last = now;
  const goal = calm.matches ? Math.round(wanted()) : wanted();
  shown = calm.matches ? goal : shown + (goal - shown)*Math.min(1, 5*dt);   // catch up softly
  if (Math.abs(goal - shown) < .0005) { shown = goal; running = false; }
  paint(shown); if (running) requestAnimationFrame(frame);
}
function wake() { if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); } }
addEventListener('scroll', wake, { passive: true }); addEventListener('resize', wake);
calm.addEventListener('change', wake); paint(0); wake();
</script></html>
```

**Reduced motion.** The box jumps to the nearest side, with no turn in between.

**When not to use it.** With more than three or four chapters, because the turn gets tiring. Avoid it behind long text. If each side holds a heavy 3D scene, switch off the ones that are not in view.

## 7. Cards that tip in, can be moved and tidied

**What it does.** Cards tip up from below as they enter and tip away at the top. In between they can be dragged anywhere, and one button puts all of them back.

**How it works**
1. Use two layers per card: the outer one holds the dragged position, the inner one holds the scroll movement. They never fight over the same property.
2. Turn the row's position on screen into an enter value and a leave value.
3. Use those for opacity, tilt, height and scale.
4. Start dragging only from the handle, so text stays selectable and the page still scrolls.
5. The reset button sets every offset to zero with a transition.

**Key numbers on the site**
- Enter: 30 px lower, 18 degrees back, scale 0.95. Leave: 40 px higher, 20 degrees, scale 0.95
- Enter uses the first 19% of the range and leave the last 10%
- Depth of view (perspective) 800 px
- Return: 0.8 s with `expo.out`
- The site turns all of this off below 1024 px

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Cards you can move and tidy</title>
<style>
body{margin:0;background:#161616;color:#f5f5f5;font-family:system-ui,sans-serif}
main{padding:90vh 5vw}
.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.slot{perspective:800px}                                     /* depth belongs to the parent */
.card{padding:12px;background:#262626;border:1px solid #555}
.bar{display:flex;justify-content:space-between;align-items:center}
.grip{padding:10px;border:0;background:none;color:inherit;font:14px monospace;cursor:grab;touch-action:none}
.grip:active{cursor:grabbing}
button:focus-visible{outline:2px solid #ffb454;outline-offset:2px}
.tidy{position:fixed;top:12px;left:12px;z-index:9;padding:12px;background:#f5f5f5;border:0}
</style>
<button class="tidy">Put cards back</button>
<main><div class="row">
  <div class="slot"><article class="card"><div class="bar"><span>One</span><button class="grip" aria-label="Move card one">[ drag ]</button></div><p>Placeholder text.</p></article></div>
  <div class="slot"><article class="card"><div class="bar"><span>Two</span><button class="grip" aria-label="Move card two">[ drag ]</button></div><p>Placeholder text.</p></article></div>
  <div class="slot"><article class="card"><div class="bar"><span>Three</span><button class="grip" aria-label="Move card three">[ drag ]</button></div><p>Placeholder text.</p></article></div>
</div></main>
<script>
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const slots = [...document.querySelectorAll('.slot')], clamp = v => Math.min(1, Math.max(0, v));
const reset = []; let front = 1;
slots.forEach(slot => {
  const grip = slot.querySelector('.grip'); let x = 0, y = 0, from = null;
  const place = (ms = 0) => { slot.style.transition = ms && !calm.matches ? `translate ${ms}ms cubic-bezier(.16,1,.3,1)` : 'none'; slot.style.translate = `${x}px ${y}px`; };
  grip.addEventListener('pointerdown', e => { grip.setPointerCapture(e.pointerId); from = { px: e.clientX - x, py: e.clientY - y }; slot.style.position = 'relative'; slot.style.zIndex = ++front; });
  grip.addEventListener('pointermove', e => { if (!from) return; x = e.clientX - from.px; y = e.clientY - from.py; place(); });
  for (const end of ['pointerup', 'pointercancel']) grip.addEventListener(end, () => from = null);
  grip.addEventListener('keydown', e => {
    const step = { ArrowLeft: [-20, 0], ArrowRight: [20, 0], ArrowUp: [0, -20], ArrowDown: [0, 20] }[e.key];
    if (!step) return; e.preventDefault(); x += step[0]; y += step[1]; place(150);
  });
  reset.push(() => { x = y = 0; place(800); });
});
document.querySelector('.tidy').addEventListener('click', () => reset.forEach(f => f()));

const row = document.querySelector('.row'); let waiting = false;
function tilt() {
  waiting = false;
  const r = row.getBoundingClientRect(), vh = innerHeight;
  const enter = clamp((vh - r.top)/(vh*.25)), leave = clamp((vh*.15 - r.bottom + r.height*.5)/(vh*.15));
  slots.forEach(s => {
    const c = s.firstElementChild;
    if (calm.matches) { c.style.cssText = ''; return; }
    c.style.opacity = Math.min(enter, 1 - leave);
    c.style.transform = `translateY(${30*(1 - enter) - 40*leave}px) rotateX(${-18*(1 - enter) + 20*leave}deg) scale(${1 - .05*(1 - enter + leave)})`;
  });
}
const ask = () => { if (!waiting) { waiting = true; requestAnimationFrame(tilt); } };
addEventListener('scroll', ask, { passive: true }); addEventListener('resize', ask); calm.addEventListener('change', ask); tilt();
</script></html>
```

**Reduced motion.** No tilt or fade. Dragging still works, because the visitor controls it, and the return is instant.

**When not to use it.** For content with a fixed order, such as steps or prices, and for forms. If you allow moving, always offer a reset. The example adds arrow keys, for which I found no equivalent on the site.

## 8. Hidden lines lit by the pointer

**What it does.** A large line drawing covers the background, almost invisible. The pointer acts like a torch and lights the part near it.

**How it works**
1. Draw the lines twice: once very faint, once bright.
2. Cover the bright copy with a round soft mask.
3. Move the mask towards the pointer, closing part of the gap each frame.
4. Stop when it has arrived.

**Key numbers on the site**
- The pointer value closes 12.5% of the gap, 60 times a second
- The site does this in a shader with a 4096 x 2048 picture (45 KB) and two glows of different sizes
- At rest the picture changes the background by only 0.25%

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Lines lit by the pointer</title>
<style>
body{margin:0;min-height:100vh;display:grid;place-items:center;background:#121212;color:#f5f5f5;font-family:system-ui,sans-serif}
.lines{position:fixed;inset:0;width:100%;height:100%;fill:none;stroke:#fff}
.faint{opacity:.05}
.lit{--x:50vw;--y:50vh;-webkit-mask:radial-gradient(circle 220px at var(--x) var(--y),#000,transparent);mask:radial-gradient(circle 220px at var(--x) var(--y),#000,transparent)}
h1{position:relative}
@media (hover:none){.lit{display:none}}
</style>
<svg class="lines faint" viewBox="0 0 1000 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
  <g id="art"><circle cx="500" cy="300" r="120"/><circle cx="500" cy="300" r="240"/><circle cx="500" cy="300" r="380"/><path d="M0 300H1000M500 0V600M200 0 800 600"/></g>
</svg>
<svg class="lines lit" viewBox="0 0 1000 600" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><use href="#art"/></svg>
<h1>Move the pointer</h1>
<script>
const lit = document.querySelector('.lit'), calm = matchMedia('(prefers-reduced-motion: reduce)');
const goal = { x: innerWidth/2, y: innerHeight/2 }, at = { ...goal }; let running = false, last = 0;
function frame(now) {
  const dt = Math.min(.05, (now - last)/1000); last = now;
  const k = calm.matches ? 1 : 1 - Math.pow(.875, dt*60);    // close 12.5% of the gap each 1/60 s
  at.x += (goal.x - at.x)*k; at.y += (goal.y - at.y)*k;
  lit.style.setProperty('--x', at.x + 'px'); lit.style.setProperty('--y', at.y + 'px');
  running = Math.hypot(goal.x - at.x, goal.y - at.y) > .3;
  if (running) requestAnimationFrame(frame);
}
addEventListener('pointermove', e => {
  goal.x = e.clientX; goal.y = e.clientY;
  if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); }
});
</script></html>
```

**Reduced motion.** The light jumps straight to the pointer without trailing. It only moves when the visitor moves.

**When not to use it.** If the drawing carries information, since most people will never see all of it. On touch screens the bright copy is hidden. Large masks can be slow on old computers; make the circle smaller if it stutters.

## Using them together

The site gets its calm from spacing the effects out: one opening, one growing window, two box turns, and long still stretches between. Pick two or three per page. Numbers 1 and 3 fit well in an opening, and number 6 replaces number 3 rather than joining it.
