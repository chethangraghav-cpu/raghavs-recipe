# Bella Kitchenware: eight effects rebuilt

Eight effects from the site, rebuilt from scratch. The code, shapes and texts are my own; nothing is copied from the site. "On the site" numbers were read in its scripts and style sheets.

Each example is a complete page: save it as an `.html` file and open it. Only effect 1 loads something from outside (Three.js from cdn.jsdelivr.net). All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

"Reduced motion" is the system setting for people who are disturbed by movement. The studied site has no rule for it; every example here does.

| Example | Effort | Best for |
|---|---|---|
| 1. One 3D scene behind several windows | high | One main product story |
| 2. Overlapping movements on a scroll clock | medium | An object that unfolds or lands |
| 3. Reveal wave | low | Rows of cards |
| 4. Soft-close drawer | low | Questions and answers |
| 5. Card that widens | low | One-row carousels |
| 6. Hotspot label | low | Scenes with several products |
| 7. Before and after slider | medium | Two states of the same view |
| 8. Product loops | medium | Showing a mechanism |

## 1. One 3D scene behind several page windows

**What it does.** An object starts in one panel and lands in the next, although the panels are separate boxes on the page. The gap between them stays solid, so it seems to pass behind the page.

**How it works**

1. One canvas is fixed to the screen, behind all content.
2. The panels are transparent. A thick shadow around each one, in the page colour, paints the frame and hides the rest of the canvas.
3. The camera moves down by exactly the scrolled distance, so the backgrounds appear to scroll with the page.
4. Page pixels are converted to scene units. That is how the shelf ends up at a fixed place inside the second panel at any window size.
5. The object moves from its start point to the shelf as the page scrolls.
6. The first panel keeps a flat colour until the scene is ready, so nothing looks empty.

**Key numbers.** On the site: camera angle 25°, two screen heights of camera travel, landing after one, pixel ratio limited to 1.7 (1.5 on phones), corner radius 12 px.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>One scene behind two windows</title>
<style>
  :root { --frame: #efece2; --gap: 64px; }
  body { margin: 0; font: 18px/1.5 system-ui, sans-serif; color: #222; }
  canvas { position: fixed; inset: 0; z-index: -1; }
  /* The frame is painted by the shadow. The wrapper cuts it off, so square corners stay filled. */
  .cut { overflow: hidden; padding: calc(var(--gap) / 2) 16px; }
  .window { height: 82vh; border-radius: 14px; box-shadow: 0 0 0 60px var(--frame);
            display: grid; align-content: end; padding: 28px; box-sizing: border-box; }
  .window h1 { margin: 0; color: #fff; font-size: clamp(32px, 6vw, 72px); line-height: 1; }
  .after { background: var(--frame); padding: 15vh 24px 60vh; }
  #sky { background: #4b5f9e; }             /* shown until the scene is ready */
  .ready #sky { background: transparent; }
</style>
<body>
<canvas aria-hidden="true"></canvas>
<div class="cut"><section class="window" id="sky"><h1>Soft landing</h1></section></div>
<div class="cut"><section class="window" id="room"></section></div>
<section class="after">The page goes on here.</section>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.168.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const renderer = new THREE.WebGLRenderer({ canvas: document.querySelector('canvas'), antialias: true });
const scene = new THREE.Scene();
const DIST = 12;
const camera = new THREE.PerspectiveCamera(25, 1, 0.1, 40);
scene.add(new THREE.HemisphereLight('#ffffff', '#c9b79a', 2.2));
const sun = new THREE.DirectionalLight('#ffffff', 2); sun.position.set(3, 5, 6); scene.add(sun);

const flat = c => new THREE.MeshBasicMaterial({ color: c });
const solid = c => new THREE.MeshStandardMaterial({ color: c, roughness: .6 });
const sky = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), flat('#4b5f9e'));
const wall = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), flat('#e3d3bd'));
const shelf = new THREE.Mesh(new THREE.BoxGeometry(1, 1, 1), solid('#a86a3c'));
scene.add(sky, wall, shelf);

// The object: a plain crate under a parachute.
const thing = new THREE.Group();
thing.add(new THREE.Mesh(new THREE.BoxGeometry(.8, .8, .8), solid('#c98f4a')));
const chute = new THREE.Group();
const dome = new THREE.Mesh(new THREE.SphereGeometry(.8, 12, 8, 0, Math.PI * 2, 0, Math.PI / 2), solid('#7fc4a8'));
dome.position.y = 1.4; dome.scale.y = .7;
const cords = [-.8, .8].flatMap(x => [new THREE.Vector3(0, .4, 0), new THREE.Vector3(x, 1.4, 0)]);
chute.add(dome, new THREE.LineSegments(new THREE.BufferGeometry().setFromPoints(cords), new THREE.LineBasicMaterial({ color: '#ffffff' })));
thing.add(chute); scene.add(thing);

let unit, start, end, travel;
const worldY = docY => (innerHeight / 2 - docY) * unit;   // page pixels to scene units
function box(el) { const r = el.getBoundingClientRect(); return { top: r.top + scrollY, h: r.height }; }
function layout() {
  renderer.setPixelRatio(Math.min(devicePixelRatio, 1.7));
  renderer.setSize(innerWidth, innerHeight, false);
  Object.assign(renderer.domElement.style, { width: '100%', height: '100%' });
  camera.aspect = innerWidth / innerHeight; camera.updateProjectionMatrix();
  unit = 2 * DIST * Math.tan(THREE.MathUtils.degToRad(12.5)) / innerHeight;
  const a = box(document.querySelector('#sky')), b = box(document.querySelector('#room'));
  const wide = innerWidth * unit * 1.3, edge = (a.top + a.h + b.top) / 2;  // middle of the gap
  sky.scale.set(wide, 30, 1);  sky.position.set(0, worldY(edge) + 15, -1);
  wall.scale.set(wide, 30, 1); wall.position.set(0, worldY(edge) - 15, -1);
  const shelfTop = b.top + b.h * .72;
  shelf.scale.set(wide, .18, 1.6); shelf.position.set(0, worldY(shelfTop) - .09, 0);
  start = worldY(a.top + a.h * .6); end = worldY(shelfTop) + .4;
  travel = b.top + b.h / 2 - innerHeight / 2;              // scroll at which room is centred
}
const clamp = v => Math.min(1, Math.max(0, v));
function draw(t = 0) {
  const p = calm.matches ? 1 : clamp(scrollY / travel);
  const loose = calm.matches ? 0 : 1 - clamp(p / .5);      // idle sway fades out
  camera.position.set(0, -scrollY * unit, DIST);           // the camera scrolls, the canvas does not
  thing.position.set(0, THREE.MathUtils.lerp(start, end, p) + Math.sin(t / 900) * .06 * loose, .3);
  thing.rotation.set(0, (1 - p) * .7, Math.sin(t / 1100) * .05 * loose);
  const up = clamp((p - .05) / .4);
  chute.position.y = up * up * 7; chute.visible = up < 1;     // the parachute flies off early
  renderer.render(scene, camera);
  if (!calm.matches && scrollY < innerHeight * 2.5) requestAnimationFrame(draw); else running = false;
}
let running = true;
const wake = () => { if (!running) { running = true; requestAnimationFrame(draw); } };
layout(); requestAnimationFrame(draw); document.body.classList.add('ready');
addEventListener('scroll', wake, { passive: true });
addEventListener('resize', () => { layout(); wake(); });
calm.addEventListener('change', wake);
</script></body></html>
```

**Reduced motion.** The object is already on the shelf and nothing sways. The backgrounds still scroll, because they behave like normal page content. The example redraws only near the scene. It is built into the code above.

**When not to use it.** When a photo or short film tells the same story. On its home page the site loads 2.4 MB of models, and the browser was busy for about 8 s (one test on a busy Mac). Also avoid it when the panels have unpredictable heights.

## 2. Overlapping movements on one scroll clock

**What it does.** Falling, turning, opening and closing each have their own start and end, but all read the same scroll position. The object is loose at first and firm when it lands.

**How it works**

1. Turn the scroll position into one number, the clock.
2. Give each movement a start, a length and a curve on that clock. Let them overlap.
3. Do not show the clock directly. Each frame, close part of the gap between the shown value and the real one.
4. Raise the closing speed as the scene goes on: slow gives float, fast gives control.
5. Use the time since the last frame in the sum, so 60 and 120 Hz screens feel the same.
6. Stop the loop when the shown value has caught up.

**Key numbers.** On the site, in screen heights: fall 0 to 1, turn 0 to 0.76, open 45° in 0 to 0.25, close 0.25 to 0.65. Follow speed 7 at the start, 500 at the end (10 on touch). The example ends at 100. Unlike the site, it holds the scene still with `position: sticky`.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Overlapping tracks on one scroll clock</title>
<style>
  body { margin: 0; background: #eceae1; font: 18px/1.5 system-ui, sans-serif; }
  .stage { height: 300vh; }
  .hold { position: sticky; top: 0; height: 100vh; display: grid; place-items: center; overflow: hidden; }
  .thing { position: relative; width: min(180px, 36vw); height: min(200px, 40vw); }
  .half { position: absolute; bottom: 0; width: 49%; height: 100%; background: #31556b; border-radius: 10px; }
  .left { left: 0; transform-origin: 100% 100%; } .right { right: 0; transform-origin: 0 100%; }
  .line { position: absolute; bottom: 12vh; margin: 0; }
</style>
<body>
<div class="stage"><div class="hold">
  <div class="thing"><div class="half left"></div><div class="half right"></div></div>
  <p class="line">It closes and lands.</p>
</div></div>
<script>
const stage = document.querySelector('.stage'), thing = document.querySelector('.thing');
const left = document.querySelector('.left'), right = document.querySelector('.right');
const line = document.querySelector('.line');
const calm = matchMedia('(prefers-reduced-motion: reduce)');

// track: value at clock time c, for a change that begins at `at` and lasts `len`
const track = (c, at, len, from, to, ease = x => x) =>
  from + (to - from) * ease(Math.min(1, Math.max(0, (c - at) / len)));
const out = x => 1 - (1 - x) ** 2, inn = x => x * x;

let shown = 0, last = 0, id = 0;
const target = () => Math.min(1, Math.max(0, -stage.getBoundingClientRect().top / (stage.offsetHeight - innerHeight)));

function pose(c) {
  const y = track(c, 0, 1, -24, 0, out);                       // falls the whole time, in vh
  const turn = track(c, 0, .76, -30, 0, out);
  const open = c < .25 ? track(c, 0, .25, 0, 45, inn) : track(c, .25, .4, 45, 0);
  thing.style.transform = `translateY(${y}vh) rotate(${turn}deg)`;
  left.style.transform = `rotate(${-open}deg)`;
  right.style.transform = `rotate(${open}deg)`;
  line.style.opacity = track(c, .7, .15, 0, 1);
}
function tick(now) {
  const dt = Math.min(.05, (now - last) / 1000); last = now;
  const goal = target();
  const speed = 7 + 93 * shown;                                // loose at the start, tight at the end
  shown += (goal - shown) * (1 - Math.exp(-speed * dt));       // same feel at 60 and 120 frames a second
  if (Math.abs(goal - shown) < .0005) shown = goal;
  pose(shown);
  id = shown === goal ? 0 : requestAnimationFrame(tick);
}
function wake() {
  if (calm.matches) { pose(1); return; }
  if (!id) { last = performance.now(); id = requestAnimationFrame(tick); }
}
function setup() { stage.style.height = calm.matches ? '100vh' : ''; wake(); }
addEventListener('scroll', wake, { passive: true });
addEventListener('resize', wake);
calm.addEventListener('change', setup);
pose(0); setup();
</script></body></html>
```

**Reduced motion.** The end pose is shown at once and the tall scroll area shrinks to one screen. It is built into the code above.

**When not to use it.** For content people need quickly, such as price or specifications. Do not use it for more than one object per page.

## 3. Reveal wave

**What it does.** A row of blocks fades in and rises, left to right, once.

**How it works**

1. Prepare the animation in JavaScript, paused. Without JavaScript the content stays visible.
2. An IntersectionObserver (a browser tool that reports when something enters the window) starts the row when it is 60 px inside.
3. Each item starts a little after the one before it.
4. If the keyboard reaches the row first, finish at once.

**Key numbers.** On the site: 50 px, 2 s, 0.2 s between items, curve `.25,.46,.45,.94`, trigger 60 px. The example uses 30 px, 0.9 s and 0.09 s, because the original leaves the fourth item faint for long.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Reveal wave</title>
<style>
  body { margin: 0; background: #eceae1; font: 18px/1.5 system-ui, sans-serif; }
  .space { height: 90vh; padding: 24px; }
  .row { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 16px; padding: 24px; }
  .card { background: #fff; border-radius: 12px; padding: 24px; min-height: 160px; }
</style>
<body>
<div class="space">Scroll down.</div>
<div class="row" data-wave>
  <a class="card" href="#one">One</a><a class="card" href="#two">Two</a>
  <a class="card" href="#three">Three</a><a class="card" href="#four">Four</a>
</div>
<div class="space"></div>
<script>
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const rise = 30, time = 900, step = 90;          // the studied site uses 50 px, 2000 ms, 200 ms

document.querySelectorAll('[data-wave]').forEach(group => {
  const items = [...group.children];
  // Prepared but paused: without JavaScript, everything is simply visible.
  const moves = items.map((el, i) => {
    const frames = calm
      ? { opacity: [0, 1] }
      : { opacity: [0, 1], transform: [`translateY(${rise}px)`, 'none'] };
    const a = el.animate(frames, {
      duration: calm ? 300 : time, delay: calm ? 0 : i * step,
      easing: 'cubic-bezier(.25,.46,.45,.94)', fill: 'backwards' });
    a.pause();
    return a;
  });
  const show = () => { watch.disconnect(); moves.forEach(a => a.play()); };
  const watch = new IntersectionObserver(([e]) => e.isIntersecting && show(),
    { rootMargin: '-60px 0px' });
  watch.observe(group);
  // Keyboard users may arrive before the scroll does.
  group.addEventListener('focusin', () => { watch.disconnect(); moves.forEach(a => a.finish()); }, { once: true });
});
</script></body></html>
```

**Reduced motion.** Fade only, 0.3 s, no order and no movement. It is built into the code above.

**When not to use it.** For the first screen, for long lists, and for anything the visitor searches or filters. Not on every block of a page.

## 4. Soft-close drawer

**What it does.** An answer closes in two beats, like a kitchen drawer: pushed almost shut, a short pause, then pulled in.

**How it works**

1. Opening: height from the current value to the full height with an ease out.
2. Closing, first beat: height goes down to a small lip, speeding up.
3. Hold for a moment.
4. Closing, second beat: the lip shuts fast at first and slows almost to a stop. After two thirds of the time it is 93 % shut. This reads as a catch. (The curve also passes its end value, but only by 0.3 %, which nobody can see on a 16 px lip.)
5. The hidden answer is `inert`, so the keyboard skips it.

**Key numbers.** On the site: open 0.5 s; close 0.8 s to a 16 px lip, then 0.8 s from 0.9 s with `0.43,1.15,1,0.99`. That is 1.7 s in total. The example takes 0.75 s, because people open and close these often.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Soft-close drawer</title>
<style>
  body { margin: 0; background: #eceae1; font: 18px/1.5 system-ui, sans-serif; padding: 10vh 24px; }
  .item { max-width: 640px; margin: 0 auto 8px; background: #fff; border-radius: 12px; overflow: hidden; }
  .item button { all: unset; box-sizing: border-box; width: 100%; padding: 18px 24px; cursor: pointer;
                 display: flex; justify-content: space-between; }
  .item button:focus-visible { outline: 2px solid #000; outline-offset: -4px; border-radius: 12px; }
  .sign { transition: transform .3s ease-out; }
  [aria-expanded=true] .sign { transform: rotate(45deg); }
  .drawer { height: 0; overflow: hidden; }
  .drawer p { margin: 0; padding: 4px 24px 24px; }
  @media (prefers-reduced-motion: reduce) { .sign { transition: none; } }
</style>
<body>
<div class="item"><button aria-expanded="false" aria-controls="d1">First question<span class="sign" aria-hidden="true">+</span></button>
  <div class="drawer" id="d1" inert><p>Placeholder answer with enough words to fill two or three lines, so the height is worth animating.</p></div></div>
<div class="item"><button aria-expanded="false" aria-controls="d2">Second question<span class="sign" aria-hidden="true">+</span></button>
  <div class="drawer" id="d2" inert><p>Another placeholder answer.</p></div></div>
<script>
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const LIP = 14;                                   // px left open before the catch pulls it shut
document.querySelectorAll('.item').forEach(item => {
  const button = item.querySelector('button'), drawer = item.querySelector('.drawer');
  let move;
  button.addEventListener('click', () => {
    const open = button.getAttribute('aria-expanded') !== 'true';
    const now = drawer.offsetHeight;              // start from where it is, even halfway
    move?.cancel();
    button.setAttribute('aria-expanded', open);
    drawer.inert = !open;
    drawer.style.height = open ? 'auto' : '0px';
    if (calm.matches) return;
    if (open) {
      move = drawer.animate([{ height: now + 'px' }, { height: drawer.scrollHeight + 'px' }],
        { duration: 400, easing: 'cubic-bezier(.25,.46,.45,.94)' });
    } else {
      const lip = Math.min(LIP, now);
      move = drawer.animate([
        { height: now + 'px', easing: 'cubic-bezier(.55,.08,.68,.53)' },   // pushed
        { height: lip + 'px', offset: .45, easing: 'linear' },
        { height: lip + 'px', offset: .52, easing: 'cubic-bezier(.43,1.15,1,.99)' }, // caught
        { height: '0px' }
      ], { duration: 750 });
    }
  });
});
</script></body></html>
```

**Reduced motion.** Opens and closes at once. It is built into the code above.

**When not to use it.** In menus or filters used many times an hour, or where the closing delays the next action.

## 5. Card that widens without distorting

**What it does.** On hover a picture card grows 5 % sideways. Its corners stay round, the picture does not look stretched, and the cards after it move over.

**How it works**

1. Make each picture a little wider than its card (13 px) and hide the extra strip with `clip-path`.
2. On hover, open the clip to the full width. Nothing is stretched, so the corners stay round by themselves.
3. Zoom the picture evenly to 1.1 inside the clip.
4. Push all later cards right by the same 13 px. Keep the gap between cards wider than that.
5. Only transforms and clip paths change, so the page does not recalculate its layout.
6. The row itself scrolls sideways, so touch and keyboard users reach the cards that do not fit.

**Key numbers.** On the site: cards 410 px wide from a 1024 px window and 265 px below it, so 5 % adds 20.5 px on a desktop; 0.6 s ease-out, radius 12 px. The site stretches the frame and corrects the corners and the picture; the example opens a clip instead, which needs no correction.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Stretching cards</title>
<style>
  body { margin: 0; background: #eceae1; font: 16px/1.4 system-ui, sans-serif; padding: 12vh 0; }
  .row { --w: 260px; --more: 13px; display: flex; gap: 24px; padding: 8px 24px; overflow-x: auto; scroll-padding: 24px; }
  .card { flex: 0 0 var(--w); color: inherit; text-decoration: none; }
  /* The frame is wider than the card. The clip hides the extra strip on the right. */
  .frame { width: calc(100% + var(--more)); height: 270px; clip-path: inset(0 var(--more) 0 0 round 12px); }
  .art { height: 100%; background: radial-gradient(circle at 50% 60%, #f7d774 0 60px, transparent 61px), var(--c); }
  .label { margin: 8px 0 0; }
  .card:hover .label { text-decoration: underline; }
  .card:focus-visible { outline: 2px solid #000; outline-offset: 4px; }
  @media (hover: hover) and (prefers-reduced-motion: no-preference) {
    .card { transition: translate .6s ease-out; }
    .frame { transition: clip-path .6s ease-out; }
    .art { transition: scale .6s ease-out; }
    .card:hover .frame { clip-path: inset(0 round 12px); }   /* open to the full width */
    .card:hover .art { scale: 1.1; }
    .card:hover ~ .card { translate: var(--more); }          /* make room */
  }
</style>
<body><div class="row">
  <a class="card" href="#a"><div class="frame"><div class="art" style="--c:#4d7f8c"></div></div><p class="label">First card</p></a>
  <a class="card" href="#b"><div class="frame"><div class="art" style="--c:#a5543f"></div></div><p class="label">Second card</p></a>
  <a class="card" href="#c"><div class="frame"><div class="art" style="--c:#5d6b3f"></div></div><p class="label">Third card</p></a>
  <a class="card" href="#d"><div class="frame"><div class="art" style="--c:#6b4f7a"></div></div><p class="label">Fourth card</p></a>
</div>
<script>
// Tab key: bring the whole card into view, also when part of it was visible already.
document.querySelector('.row').addEventListener('focusin', e =>
  e.target.scrollIntoView({ inline: 'nearest', block: 'nearest' }));
</script></body></html>
```

**Reduced motion.** No growth and no push. The label is still underlined. It is built into the code above.

**When not to use it.** In grids with several rows, because only cards in the same row should move. On touch screens it does nothing, so never hide information behind it.

## 6. Hotspot that opens into a label

**What it does.** A pulsing dot on a picture turns into a small label.

**How it works**

1. The ring is a pseudo-element (an extra box made in CSS) that scales up and back.
2. The label is a grid with one row and one column of size 0. Changing both to `1fr` opens it to its content's size without measuring.
3. The lines of text fade in one after the other.
4. The dot is a real button. It opens by hover, tap, Enter or Space, and closes with Escape or by leaving.

**Key numbers.** On the site: 2 s pulse to 1.5 times the size, grid 0.8 s, text lines 0.5 s after 0.25, 0.35 and 0.5 s. The example is quicker and adds the button behaviour.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Hotspot</title>
<style>
  body { margin: 0; background: #eceae1; font: 15px/1.4 system-ui, sans-serif; padding: 24px; }
  .scene { position: relative; height: 70vh; border-radius: 12px;
           background: radial-gradient(circle at 45% 60%, #d9a24b 0 120px, transparent 121px), #2f5d62; }
  .spot { position: absolute; left: 45%; top: 55%; }
  .dot { all: unset; box-sizing: border-box; display: block; width: 24px; height: 24px; border-radius: 50%;
         background: #fff; cursor: pointer; position: relative; }
  .dot::after { content: ""; position: absolute; inset: 0; border: 1px solid #fff; border-radius: 50%;
                animation: pulse 2s linear infinite; }
  .dot::before { content: ""; position: absolute; inset: -10px; }          /* 44 px touch area */
  .dot:focus-visible { outline: 2px solid #fff; outline-offset: 4px; }
  @keyframes pulse { 50% { transform: scale(1.5); } }
  .tag { position: absolute; left: 0; top: 0; width: max-content; display: grid; grid-template: 0fr / 0fr; min-width: 24px; min-height: 24px;
         background: #fff; border-radius: 12px; overflow: hidden; visibility: hidden;
         transition: grid-template .45s cubic-bezier(.32,.94,.6,1), visibility 0s .45s; }
  .clip { overflow: hidden; min-width: 0; min-height: 0; }
  .text { box-sizing: border-box; width: min(222px, 48vw); padding: 14px 16px; }   /* narrower on phones */
  .text > * { display: block; margin: 0; opacity: 0; transition: opacity .15s linear; }
  .spot.open .tag { grid-template: 1fr / 1fr; visibility: visible; transition-delay: 0s; }
  .spot.open .text > * { opacity: 1; transition: opacity .3s linear calc(.15s + var(--i) * .1s); }
  .spot.open .dot::after { animation: none; opacity: 0; }
  @media (prefers-reduced-motion: reduce) {
    .dot::after { animation: none; transform: scale(1.4); }
    .tag, .text > *, .spot.open .text > * { transition: none; }
  }
</style>
<body><div class="scene"><div class="spot">
  <button class="dot" aria-expanded="false" aria-controls="t1" aria-label="About the round shape"></button>
  <div class="tag" id="t1"><div class="clip"><div class="text">
    <span style="--i:0">Small note</span><strong style="--i:1">Round shape</strong><a style="--i:2" href="#more">Read more</a>
  </div></div></div>
</div></div>
<script>
document.querySelectorAll('.spot').forEach(spot => {
  const dot = spot.querySelector('.dot');
  const set = on => { spot.classList.toggle('open', on); dot.setAttribute('aria-expanded', on); };
  dot.addEventListener('click', () => set(true));
  spot.addEventListener('pointerenter', e => e.pointerType === 'mouse' && set(true));
  spot.addEventListener('pointerleave', e => e.pointerType === 'mouse' && set(false));
  spot.addEventListener('focusout', e => { if (!spot.contains(e.relatedTarget)) set(false); });
  document.addEventListener('pointerdown', e => { if (!spot.contains(e.target)) set(false); });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (spot.contains(document.activeElement)) dot.focus();   // do not lose the keyboard position
    set(false);
  });
});
</script></body></html>
```

**Reduced motion.** No pulse, a still ring instead. The label appears at once. It is built into the code above.

**When not to use it.** With more than about four points on one picture, or near the right edge without first turning the label to the left. Never as the only place for a price or a warning.

## 7. Before and after slider that works by keyboard

**What it does.** A bar slides over two pictures and shows more of one or the other.

**How it works**

1. Both pictures fill the same box. The top one is cut with `clip-path` at the bar's position.
2. An invisible range input lies on top. It brings arrow keys and a screen reader value for free.
3. Pointer dragging is added by hand, so the bar goes exactly to the finger.
4. `touch-action: pan-y` keeps vertical page scrolling on phones.
5. The round handle pops in once to show that it can be moved. The site moves the whole bar instead: it shoots in from the left edge, runs past the middle to about 69 % of the width, and swings back to 50 %.

**Key numbers.** On the site: rests at 50 %, the bar arrives in 1.8 s with a strong overshoot (`back.out(4)`), and only pointer and touch work. The example is limited to 2 to 98 %, pops in 0.6 s and has keyboard control.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Comparison slider</title>
<style>
  body { margin: 0; background: #eceae1; font: 18px/1.5 system-ui, sans-serif; padding: 24px; }
  .compare { --x: 50; position: relative; height: 70vh; max-width: 1100px; margin: auto;
             border-radius: 12px; overflow: hidden; touch-action: pan-y; }
  .side { position: absolute; inset: 0;
          background: radial-gradient(circle at 50% 60%, #c8553d 0 110px, transparent 111px), var(--c); }
  .side.a { --c: #d6b98c; } .side.b { --c: #2b4a7a; clip-path: inset(0 0 0 calc(var(--x) * 1%)); }
  .bar { position: absolute; inset: 0 auto 0 calc(var(--x) * 1%); width: 6px; margin-left: -3px;
         background: #fff; pointer-events: none; }
  .knob { position: absolute; top: 50%; left: 50%; width: 44px; height: 44px; margin: -22px;
          border-radius: 50%; background: #fff; display: grid; place-items: center; }
  input { position: absolute; inset: 0; width: 100%; height: 100%; margin: 0; opacity: 0; cursor: ew-resize; }
  .compare:has(input:focus-visible) .knob { outline: 3px solid #000; outline-offset: 2px; }
</style>
<body><div class="compare">
  <div class="side a"></div><div class="side b"></div>
  <div class="bar"><div class="knob" aria-hidden="true">&lt;&nbsp;&gt;</div></div>
  <input type="range" min="2" max="98" step="1" value="50" aria-label="Compare day and night" aria-valuetext="50 percent day">
</div>
<script>
const box = document.querySelector('.compare'), input = box.querySelector('input'), knob = box.querySelector('.knob');
const put = v => { box.style.setProperty('--x', v); input.setAttribute('aria-valuetext', Math.round(v) + ' percent day'); };
let held = false;
// Keyboard. While dragging, the range input's own rounded value is ignored.
input.addEventListener('input', () => held || put(+input.value));
const fromPointer = e => {
  const r = box.getBoundingClientRect();
  const v = Math.min(98, Math.max(2, (e.clientX - r.left) / r.width * 100));
  input.value = v; put(v);
};
input.addEventListener('pointerdown', e => { held = true; input.setPointerCapture(e.pointerId); fromPointer(e); });
input.addEventListener('pointermove', e => held && fromPointer(e));
['pointerup', 'pointercancel'].forEach(n => input.addEventListener(n, () => held = false));
// The knob pops in once, to say "this moves".
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const pop = knob.animate([{ transform: 'scale(0)' }, { transform: 'scale(1)' }],
    { duration: 600, easing: 'cubic-bezier(.3,2,.5,1)', fill: 'backwards' });
  pop.pause();
  new IntersectionObserver(([e], o) => { if (e.isIntersecting) { o.disconnect(); pop.play(); } }, { threshold: .4 }).observe(box);
}
</script></body></html>
```

**Reduced motion.** The handle does not pop. Dragging stays, because the visitor causes it. It is built into the code above.

**When not to use it.** When the two pictures do not have the same framing, or when the difference is small enough to need words.

## 8. Product loops that rest off screen

**What it does.** Small endless product animations that work only while visible and can be paused.

**How it works**

1. Every loop starts and ends in the same still pose, so the restart is not visible.
2. An observer starts and stops each one as it enters and leaves the window.
3. The clock stops too, so a loop continues where it was.
4. Loops have different lengths, so they do not move in step.
5. One button pauses all.

**Key numbers.** On the site: four WebM films with transparent background, 640 × 640, 7 to 9.8 s, 244 to 536 KB each, with a QuickTime version for Safari. No visible pause button on the home page. The example draws its own shapes; for film, call `play()` and `pause()` in `sync`.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Product loops</title>
<style>
  body { margin: 0; background: #eceae1; font: 16px/1.4 system-ui, sans-serif; }
  .space { height: 80vh; padding: 24px; }
  .row { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr)); gap: 24px; padding: 24px; text-align: center; }
  canvas { width: 160px; height: 160px; }
  .stop { display: block; margin: 0 auto; padding: 10px 18px; border-radius: 999px; border: 1px solid #000; background: none; font: inherit; }
  .stop[aria-pressed=true] { background: #000; color: #fff; }
  [hidden] { display: none; }
</style>
<body><div class="space">Scroll down.</div>
<button class="stop" aria-pressed="false">Pause animations</button>
<div class="row">
  <div><canvas data-loop="lid" width="320" height="320" role="img" aria-label="Pot with a lid that lifts"></canvas><p>Pot</p></div>
  <div><canvas data-loop="cup" width="320" height="320" role="img" aria-label="Cup that fills up"></canvas><p>Cup</p></div>
</div><div class="space"></div>
<script>
// Each drawing gets p from 0 to 1 and starts and ends in the same pose, so the loop has no jump.
const hump = p => p < .2 || p > .8 ? 0 : Math.sin((p - .2) / .6 * Math.PI) ** 2;
const draw = {
  lid(c, p) { const h = hump(p); c.fillStyle = '#8b4a3b'; c.fillRect(70, 150, 180, 120);
              c.save(); c.translate(70, 146 - h * 30); c.rotate(-h * .35); c.fillStyle = '#5f2f25'; c.fillRect(0, -18, 180, 18); c.restore(); },
  cup(c, p) { const h = hump(p); c.fillStyle = '#3f7f88'; c.fillRect(96, 250 - h * 120, 128, h * 120);
              c.strokeStyle = '#222'; c.lineWidth = 8; c.strokeRect(92, 110, 136, 144); }
};
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const button = document.querySelector('.stop'); let stopped = false;
const loops = [...document.querySelectorAll('[data-loop]')].map((el, i) => {
  const c = el.getContext('2d'), length = [7000, 8500][i % 2]; let seen = false, id = 0, clock = 0, last;
  const paint = p => { c.clearRect(0, 0, 320, 320); draw[el.dataset.loop](c, p); };
  const tick = now => { clock += Math.min(50, now - last); last = now; paint(clock % length / length); id = requestAnimationFrame(tick); };
  const sync = () => {
    const go = seen && !stopped && !calm;
    if (go && !id) { last = performance.now(); id = requestAnimationFrame(tick); }
    if (!go && id) { cancelAnimationFrame(id); id = 0; }             // keeps its place
  };
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; sync(); }).observe(el);
  paint(calm ? .5 : 0);                                              // calm: one telling picture
  return sync;
});
button.hidden = calm;
button.addEventListener('click', () => { stopped = !stopped; button.setAttribute('aria-pressed', stopped); loops.forEach(f => f()); });
</script></body></html>
```

**Reduced motion.** One still picture from the middle of the action, and no button. It is built into the code above.

**When not to use it.** When the movement explains nothing about the product, or for more than about four at once.
