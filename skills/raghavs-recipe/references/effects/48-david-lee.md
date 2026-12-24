# David Lee: eight effects rebuilt

Eight effects worth learning from this site. The code is my own, with placeholder shapes and text. Nothing is copied from the site.

Each example is one complete page: save it as an `.html` file and open it. Only the third needs an outside library (Three.js). All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

"Reduced motion" is a system setting for people who are made unwell or distracted by movement. The original site ignores it; every example here respects it.

## 1. Text and buttons that invert against the background

**What it does.** The header and buttons stay readable over white, black and most pictures without separate colours for each. Hovering fills a button from the right.

**How it works**

1. Put the fixed header in one layer and give it `mix-blend-mode: exclusion`.
2. Colour its text white. The browser subtracts it from what is behind, so it shows black on white and white on black.
3. Give buttons a dark grey fill (#232323). On white they appear pale grey (#dcdcdc).
4. Place a white panel inside the button, pushed out to the right. On hover, slide it in.

**Key numbers.** Fill 0.6 s, `cubic-bezier(.215, .61, .355, 1)`, starting at 102% to the right. Arrow (on the original) moves 0.5em.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Blend header</title>
<style>
  body { margin: 0; background: #fff; font: 16px/1.3 ui-monospace, monospace; }
  body.dark { background: #000; }
  .bar { position: fixed; inset: 20px 20px auto; z-index: 9; display: flex;
         justify-content: space-between; align-items: center; color: #fff;
         mix-blend-mode: exclusion; }
  .pill { position: relative; overflow: hidden; border: 0; border-radius: 99px;
          padding: 10px 26px; font: inherit; color: #fff; background: #232323; cursor: pointer; }
  .pill::before { content: ""; position: absolute; inset: 0; background: #fff;
                  transform: translateX(102%); transition: transform .6s cubic-bezier(.215,.61,.355,1); }
  .pill span { position: relative; mix-blend-mode: difference; }
  .pill:hover::before, .pill:focus-visible::before { transform: none; }
  .pill:focus-visible { outline: 3px solid #fff; outline-offset: 3px; }
  .block { height: 70vh; margin: 30vh 20vw; background: linear-gradient(120deg, #123a6b, #e8a13a); }
  @media (prefers-reduced-motion: reduce) { .pill::before { transition: none; } }
</style>
<header class="bar"><strong>STUDIO NAME</strong>
  <button class="pill" id="mode" aria-pressed="false"><span>DARK MODE</span></button></header>
<main><div class="block"></div><div class="block"></div></main>
<script>
  mode.onclick = () => mode.setAttribute('aria-pressed', document.body.classList.toggle('dark'));
</script></html>
```

**Reduced motion.** The fill appears at once, without sliding.

**When not to use it.** Over photographs with many mid-greys, where inverted text has little contrast. Avoid it for brand colours that must be exact, and for long text.

## 2. Words that scramble into place

**What it does.** A sentence appears word by word in random order. Each word flickers through random letters before settling.

**How it works**

1. Split the sentence into words and hide them.
2. When the sentence is 80% down the screen, start each word after a random wait.
3. Replace letters from left to right with the real ones. Fill the rest with characters from a short list, which gives the noise a consistent look.
4. Keep an untouched copy for screen readers. The original site does not do this.

**Key numbers.** Fade 0.5 s, waits spread over 1 s, scramble 1 s. The original uses the characters in "061ZEROSIXONE". A monospaced font keeps the words the same width.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Scramble text</title>
<style>
  body { margin: 0; padding: 110vh 8vw; background: #fff; }
  p { max-width: 22em; font: 32px/1.3 ui-monospace, monospace; text-transform: uppercase; }
  .word { display: inline-block; opacity: 0; transition: opacity .5s ease-out; }
  .on .word { opacity: 1; }
  .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
</style>
<p data-scramble>Placeholder words arrive in random order and settle one by one.</p>
<script>
  const CHARS = 'QXNZ0174';
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  function settle(el, text, ms = 1000) {
    const t0 = performance.now();
    (function frame(now) {
      const done = Math.min(1, Math.max(0, now - t0) / ms) * text.length;
      el.textContent = [...text].map((c, i) =>
        i < done ? c : CHARS[Math.random() * CHARS.length | 0]).join('');
      if (done < text.length) requestAnimationFrame(frame);
    })(t0);
  }

  document.querySelectorAll('[data-scramble]').forEach(p => {
    if (still) return;                        // plain text stays as written
    const words = p.textContent.trim().split(/\s+/);
    p.innerHTML = '<span class="sr"></span><span aria-hidden="true"></span>';
    p.firstChild.textContent = words.join(' ');   // the version screen readers get
    const spans = words.map(w => {
      const s = document.createElement('span');
      s.className = 'word'; s.textContent = w;
      p.lastChild.append(s, ' ');
      return s;
    });
    new IntersectionObserver(([e], io) => {
      if (!e.isIntersecting) return;
      io.disconnect();
      p.classList.add('on');
      spans.forEach(s => {
        const wait = Math.random() * 1000;    // random order, spread over 1 s
        s.style.width = s.offsetWidth + 'px'; // stops the line from jumping
        s.style.transitionDelay = wait + 'ms';
        setTimeout(settle, wait, s, s.textContent);
      });
    }, { rootMargin: '0px 0px -20% 0px' }).observe(p);
  });
</script></html>
```

**Reduced motion.** The sentence is left as plain text.

**When not to use it.** On text people must read quickly, such as prices, errors or forms. More than one or two per screen becomes tiring.

## 3. A scroll that walks through a 3D room

**What it does.** The page scrolls normally while a fixed 3D view moves between four viewpoints, one for each section.

**How it works**

1. Keep the canvas fixed behind the page.
2. Store a camera position and a target for each stop.
3. Turn the scroll position into a number from 0 to 1. Let a second number chase it, so the camera glides.
4. Blend between the two nearest stops with an ease that is slow at both ends.
5. Turn the camera a little toward the pointer.
6. Widen the view on narrow screens so the same width stays visible.

**Key numbers.** Original: 40-degree view, four moves with power3.inOut, pointer turn up to 0.1 radian, screen density limited to 2, view adjusted when narrower than 4:3. The smoothing speed in the example is my own.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Scroll through a room</title>
<style>
  body { margin: 0; font: 40px ui-monospace, monospace; }
  canvas { position: fixed; inset: 0; z-index: -1; }
  section { height: 150vh; padding: 30vh 6vw; box-sizing: border-box; }
  section:last-child { height: 100vh; }   /* the last title then lines up with the last stop */
</style>
<main><section>One</section><section>Two</section><section>Three</section><section>Four</section></main>
<script type="importmap">{"imports":{"three":"https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js"}}</script>
<script type="module">
import * as THREE from 'three';
const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.shadowMap.enabled = true;
document.body.append(renderer.domElement);
const scene = new THREE.Scene();
scene.background = new THREE.Color('#e6e6e6');
const camera = new THREE.PerspectiveCamera(40, 1, .1, 100);

const white = new THREE.MeshStandardMaterial({ color: '#fff', roughness: .7 });
const floor = new THREE.MeshStandardMaterial({ color: '#b8b8b8', roughness: .9 });   // darker, so white furniture shows from above
function box(w, h, d, x, y, z, mat = white) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat);
  m.position.set(x, y, z); m.castShadow = m.receiveShadow = true; scene.add(m);
}
box(8, .1, 6, 0, -.05, 0, floor);  box(8, 3, .1, 0, 1.5, -3);  box(.1, 3, 6, -4, 1.5, 0);
box(1.6, .08, 1, 0, .8, -.5);                            // table top
[[-.7,-.9],[.7,-.9],[-.7,-.1],[.7,-.1]].forEach(([x, z]) => box(.07, .8, .07, x, .4, z));
box(.6, 2, .5, 3, 1, -2.6);                              // cupboard
box(.06, 1.3, 1.1, -3.9, 1.5, 0, new THREE.MeshStandardMaterial({ color: '#2f6f8f' }));
scene.add(new THREE.AmbientLight('#fff', 1));
const sun = new THREE.DirectionalLight('#fff', 2.5);
sun.position.set(4, 4, 3); sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); scene.add(sun);

// Four stops: where the camera stands, and what it looks at.
const v = (...a) => new THREE.Vector3(...a);
const stops = [
  { p: v(-1.4, 1.5, 0),  l: v(-4, 1.5, 0) },
  { p: v(3, 2.2, 3.5),   l: v(-1, .9, -.8) },
  { p: v(-2, 2, 3),      l: v(2.4, 1, -2.4) },
  { p: v(0, 8, .6),      l: v(0, 0, 0) } ];
const ease = t => t < .5 ? 4 * t ** 3 : 1 - (-2 * t + 2) ** 3 / 2;
const pos = v(), look = v(), mouse = { x: 0, y: 0, sx: 0, sy: 0 };
let smooth = 0, last = performance.now();

function size() {
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  renderer.setSize(innerWidth, innerHeight);
  camera.aspect = innerWidth / innerHeight;
  camera.fov = camera.aspect > 4 / 3 ? 40                // keep the width on tall screens
    : 2 * THREE.MathUtils.radToDeg(Math.atan(Math.tan(THREE.MathUtils.degToRad(20)) * (4 / 3) / camera.aspect));
  camera.updateProjectionMatrix();
}
addEventListener('resize', size); size();
addEventListener('pointermove', e => {
  mouse.x = e.clientX / innerWidth * 2 - 1; mouse.y = e.clientY / innerHeight * 2 - 1; });

renderer.setAnimationLoop(now => {
  const dt = Math.max(0, Math.min(now - last, 50)); last = now;
  const target = scrollY / (document.documentElement.scrollHeight - innerHeight);
  const lag = still ? 1 : 1 - Math.exp(-dt * .006);      // same feel at any frame rate
  smooth += (target - smooth) * lag;
  let f = Math.min(Math.max(smooth, 0), .9999) * (stops.length - 1);
  if (still) f = Math.round(f);                          // cut between stops, no travel
  const i = Math.min(Math.floor(f), stops.length - 2), t = ease(f - i);
  pos.lerpVectors(stops[i].p, stops[i + 1].p, t);
  look.lerpVectors(stops[i].l, stops[i + 1].l, t);
  camera.position.copy(pos); camera.lookAt(look);
  if (!still) {
    mouse.sx += (mouse.x - mouse.sx) * lag; mouse.sy += (mouse.y - mouse.sy) * lag;
    camera.rotateY(-mouse.sx * .1); camera.rotateX(-mouse.sy * .1);
  }
  renderer.render(scene, camera);
});
</script></html>
```

**Reduced motion.** The camera cuts from stop to stop, with no travel and no pointer movement.

**When not to use it.** When the 3D adds nothing to the content, when visitors arrive for one quick fact, or when many use slow phones.

## 4. A full-screen background that becomes a card

**What it does.** As the last section arrives, the background shrinks and gains rounded corners. It signals the end of the page and gives the footer a frame.

**How it works**

1. Keep the background fixed.
2. Measure how far the last section has entered the screen, from 0 to 1.
3. Use that number for both the scale and the corner radius.

**Key numbers.** Scale 1 to 0.8, radius 0 to 6.25em (95 px at 1440), constant speed, tied to the scroll. Only above 991 px.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Background becomes a card</title>
<style>
  body { margin: 0; background: #fff; font: 48px ui-monospace, monospace; }
  .stage { position: fixed; inset: 0; z-index: -1; overflow: hidden;
           background: repeating-linear-gradient(115deg, #ddd 0 90px, #c6c6c6 90px 150px); }
  section { min-height: 100vh; display: grid; place-items: center; }
</style>
<div class="stage" aria-hidden="true"></div>
<main><section>First</section><section>Second</section><section id="end">Contact</section></main>
<script>
  const stage = document.querySelector('.stage'), end = document.getElementById('end');
  const wide = matchMedia('(min-width: 992px)');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  function draw() {
    const r = end.getBoundingClientRect();
    let p = Math.min(1, Math.max(0, (innerHeight - r.top) / r.height)); // 0 entering, 1 fully in
    if (still.matches) p = p > .5 ? 1 : 0;
    if (!wide.matches) p = 0;
    stage.style.transform = `scale(${1 - .2 * p})`;
    stage.style.borderRadius = `${95 * p}px`;
  }
  addEventListener('scroll', () => requestAnimationFrame(draw), { passive: true });
  addEventListener('resize', draw); draw();
</script></html>
```

**Reduced motion.** The card switches directly between its two sizes halfway through.

**When not to use it.** On a phone, where the lost space matters, or when the background holds something the visitor is using.

## 5. A loader that turns into the logo

**What it does.** The counter's two marks become the name, then fly to the corner and stay as the site's logo. The loading screen flows into the page.

**How it works**

1. Count real files as they finish. Move a panel and a number by that share.
2. Replace the marks with the name.
3. Record where the marks are, jump them to their final place, then animate from the old position to the new one. This method is called FLIP.
4. Lift the panel away at the same time.
5. Remember the visit, so the animation plays only once per tab. To see it again while testing, open the file in a new tab.

**Key numbers.** Original: 0.7 s wait, 1 to 1.2 s moves, panel lifts in 1 s. My version is shorter and leaves out the middle step. The original needs about 6.7 s after loading on a first visit. On later visits in the same tab it skips the name sequence and needs about 3.3 s. The example skips the whole animation on a repeat visit.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Loader that becomes the logo</title>
<style>
  body { margin: 0; font: 16px sans-serif; }
  .load { position: fixed; inset: 0; z-index: 5; overflow: hidden; background: #fff; }
  .wipe { position: absolute; inset: 0; background: #dcdcdc; transform: translateX(100%); }
  .mark { position: fixed; z-index: 6; margin: 0; font-size: clamp(64px, 13vw, 190px); line-height: 1; }
  #a { top: 20px; left: 20px; } #b { right: 20px; bottom: 20px; }
  .logo #a, .logo #b { font-size: 48px; right: auto; bottom: auto; left: 20px; }
  .logo #b { top: 68px; }
  main { padding: 40vh 20px; }
</style>
<div class="load"><div class="wipe"></div></div>
<div class="mark" id="a">%</div><div class="mark" id="b">0</div>
<main><h1>Page content</h1></main>
<script>
  let seen = false;                                   // storage can be blocked, so it is optional
  try { seen = sessionStorage.getItem('seen'); sessionStorage.setItem('seen', '1'); } catch {}
  const still = seen || matchMedia('(prefers-reduced-motion: reduce)').matches;
  const load = document.querySelector('.load'), wipe = document.querySelector('.wipe');
  // List the real files the first screen needs. These two are drawn here as stand-ins.
  const svg = c => 'data:image/svg+xml,' + encodeURIComponent(
    `<svg xmlns="http://www.w3.org/2000/svg" width="9" height="9"><rect width="9" height="9" fill="${c}"/></svg>`);
  const files = [svg('teal'), svg('tomato')];
  let ready = 0;
  const one = src => new Promise(ok => {
    const i = new Image(); i.onload = i.onerror = ok; i.src = src;
  }).then(() => {
    ready++;
    b.textContent = Math.round(ready / files.length * 100);
    wipe.style.transition = 'transform .4s';
    wipe.style.transform = `translateX(${100 - ready / files.length * 100}%)`;
  });
  const wait = ms => new Promise(r => setTimeout(r, ms));

  Promise.all(files.map(one)).then(async () => {
    if (!still) await wait(700);
    a.textContent = 'YOUR'; b.textContent = 'NAME';
    if (!still) await wait(700);
    const marks = [a, b], from = marks.map(m => m.getBoundingClientRect());
    document.body.classList.add('logo');              // jump to the final place...
    if (!still) marks.forEach((m, i) => {             // ...then play the difference
      const to = m.getBoundingClientRect();
      m.animate([
        { transformOrigin: '0 0', transform:
          `translate(${from[i].left - to.left}px, ${from[i].top - to.top}px) scale(${from[i].height / to.height})` },
        { transformOrigin: '0 0', transform: 'none' }
      ], { duration: 1100, easing: 'cubic-bezier(.65,0,.1,1)' });
    });
    if (!still) await load.animate([{ transform: 'none' }, { transform: 'translateY(-100%)' }],
      { duration: 1000, easing: 'cubic-bezier(.65,0,.1,1)' }).finished;
    load.remove();
  });
</script></html>
```

**Reduced motion.** The logo appears in place and the loader is removed at once.

**When not to use it.** On pages that load in under a second. Never add time only to show the animation.

## 6. A loose gallery with pictures that uncover

**What it does.** Pictures of different widths sit in a 12-column grid with deliberate holes. Each uncovers from the top or bottom while settling from slightly enlarged.

**How it works**

1. Give each picture a random width of 2, 3 or 4 columns.
2. After every third picture, add an empty block.
3. Hide each picture with `clip-path`, alternating the direction, at 120% size.
4. When it enters the screen, open the clip and return to 100%. Do it once.

**Key numbers.** 2 s, power2.out, 0.5 s wait, gap 32 px, empty block 3 columns by 2 rows. Two plain columns below 992 px.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Loose gallery</title>
<style>
  body { margin: 0; padding: 20px; font: 13px ui-monospace, monospace; }
  .grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 32px; grid-auto-flow: row dense; }
  figure { margin: auto 0; grid-column: span var(--w, 3); }
  .pic { overflow: hidden; }
  .pic div { aspect-ratio: var(--r); background: var(--c); }
  figcaption { display: flex; justify-content: space-between; padding-top: 12px; }
  .gap { grid-column: span 3; grid-row: span 2; }
  @media (max-width: 991px) { .grid { grid-template-columns: 1fr 1fr; } figure { grid-column: auto; } .gap { display: none; } }
  @media (prefers-reduced-motion: no-preference) {
    .js .pic div { clip-path: inset(100% 0 0 0); transform: scale(1.2);
      transition: clip-path 2s .5s cubic-bezier(.22,.61,.36,1), transform 2s .5s cubic-bezier(.22,.61,.36,1); }
    .js figure:nth-of-type(even) .pic div { clip-path: inset(0 0 100% 0); }
    .js figure.in .pic div { clip-path: inset(0); transform: none; }
  }
</style>
<main class="grid" id="grid"></main>
<script>
  document.documentElement.classList.add('js');
  const ratios = ['1/1', '4/5', '6/5', '1/1.2'];
  for (let i = 0; i < 12; i++) {
    const f = document.createElement('figure');
    f.style.setProperty('--w', 2 + Math.floor(Math.random() * 3));      // 2, 3 or 4 columns
    f.style.setProperty('--r', ratios[i % 4]);
    f.style.setProperty('--c', `linear-gradient(${i * 40}deg, hsl(${i * 47} 45% 35%), hsl(${i * 47 + 60} 60% 65%))`);
    f.innerHTML = `<div class="pic"><div role="img" aria-label="Sample ${i + 1}"></div></div>
      <figcaption><span>SAMPLE ${i + 1}</span><span>80X80</span></figcaption>`;
    grid.append(f);
    if (i % 3 === 2) grid.append(Object.assign(document.createElement('div'), { className: 'gap' }));
  }
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }));
  document.querySelectorAll('figure').forEach(f => io.observe(f));
</script></html>
```

**Reduced motion.** Pictures are simply visible. The hidden state is only applied when motion is allowed and the script is running.

**When not to use it.** When visitors compare or search items, because random places make a work hard to find again. Use fixed widths if the layout must be the same at each visit.

## 7. Buttons that fold into one menu button

**What it does.** A row of section buttons is fully visible at first. Once the visitor scrolls down, it folds into one MENU button, and opens again when they scroll up.

**How it works**

1. Remember the point where the scroll direction last changed.
2. Close when moving down and more than 100 px from the top.
3. Open after 50 px of scrolling up in total, on a click, or after 8 s without scrolling.
4. Do nothing while the pointer or keyboard focus is on the row.
5. Slide each button by its distance from the last one, so they stack.

**Key numbers.** 0.7 s to close, 1 s to open, 8 px gap in the example (7.6 px on the site). The original buttons shrink to 80 px. The original opens on upward scrolling only when one scroll event jumps more than 50 px, so slow scrolling does nothing. Adding up the distance, as here, is more dependable.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Buttons that fold into a menu</title>
<style>
  body { margin: 0; font: 15px ui-monospace, monospace; }
  section { height: 120vh; padding: 20vh 5vw; box-sizing: border-box; }
  nav { position: fixed; right: 20px; bottom: 20px; display: flex; gap: 8px; }
  nav > * { box-sizing: border-box; width: 150px; height: 40px; border: 0; border-radius: 99px;
    display: grid; place-items: center; background: #dcdcdc; color: #000; font: inherit;
    text-decoration: none; overflow: hidden; white-space: nowrap;
    transition: transform .7s cubic-bezier(.65,0,.1,1), opacity .3s; }
  #menu { position: absolute; right: 0; opacity: 0; visibility: hidden; width: 90px; cursor: pointer; }
  nav.closed a { transform: translateX(calc(var(--n) * 158px)); opacity: 0; visibility: hidden;
    transition: transform .7s cubic-bezier(.65,0,.1,1), opacity .3s .4s, visibility 0s .7s; }
  nav.closed #menu { opacity: 1; visibility: visible; transition: opacity .3s .4s; }
  nav :focus-visible { outline: 3px solid #06c; outline-offset: 2px; }
  @media (max-width: 700px) { nav { flex-direction: column; } #menu { bottom: 0; }
    nav.closed a { transform: translateY(calc(var(--n) * 48px)); } }
  @media (prefers-reduced-motion: reduce) { nav > *, nav.closed a, nav.closed #menu { transition: none; } }
</style>
<main><section id="one">One</section><section id="two">Two</section><section id="three">Three</section></main>
<nav id="nav" aria-label="Sections">
  <a href="#one" style="--n:2">ONE →</a><a href="#two" style="--n:1">TWO →</a><a href="#three" style="--n:0">THREE →</a>
  <button id="menu" aria-expanded="true">MENU</button></nav>
<script>
  let turn = 0, idle;
  const set = shut => { nav.classList.toggle('closed', shut); menu.setAttribute('aria-expanded', !shut); };
  addEventListener('scroll', () => {
    const y = scrollY;
    if (nav.matches(':hover, :focus-within')) { turn = y; return; }
    if (nav.classList.contains('closed')) {
      turn = Math.max(turn, y);                 // lowest point reached
      if (y < turn - 50) { set(false); turn = y; }
    } else {
      turn = Math.min(turn, y);                 // highest point reached
      if (y > 100 && y > turn + 10) { set(true); turn = y; }
    }
    clearTimeout(idle); idle = setTimeout(set, 8000, false);
  }, { passive: true });
  menu.onclick = () => { set(false); turn = scrollY; nav.querySelector('a').focus(); };
</script></html>
```

**Reduced motion.** The row and the button swap without movement.

**When not to use it.** With more than about five links, or when the buttons are the main way to use the page and should never hide.

## 8. Colour fringes while the page moves

**What it does.** A picture splits slightly into red, green and blue during scrolling and becomes sharp when it stops.

**How it works**

1. Copy the picture into three colour layers with an SVG filter.
2. Move red one way and blue the other. Green stays.
3. Raise the distance while the page is moving and ease it to zero at rest.
4. Remove the filter completely when it reaches zero.

**Key numbers.** Original: a 3D effect pass with a target of 0.0075 of the screen width, about 11 px at 1440. The example uses 8 px in ordinary HTML.

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Colour fringes while scrolling</title>
<style>
  body { margin: 0; background: #eee; }
  .art { position: sticky; top: 15vh; width: min(70vw, 600px); height: 70vh; margin: auto;
    background: radial-gradient(circle at 40% 40%, #fff 0 12%, #222 12.5% 30%, #e6b04a 30.5% 45%, #2b6a88 45.5%); }
  .run { height: 400vh; }
</style>
<svg width="0" height="0" style="position:absolute" aria-hidden="true">
  <filter id="split" x="-5%" width="110%" color-interpolation-filters="sRGB">
    <feColorMatrix in="SourceGraphic" values="1 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0" result="r"/>
    <feOffset in="r" id="red" dx="0" result="r2"/>
    <feColorMatrix in="SourceGraphic" values="0 0 0 0 0  0 1 0 0 0  0 0 0 0 0  0 0 0 1 0" result="g"/>
    <feColorMatrix in="SourceGraphic" values="0 0 0 0 0  0 0 0 0 0  0 0 1 0 0  0 0 0 1 0" result="b"/>
    <feOffset in="b" id="blue" dx="0" result="b2"/>
    <feBlend in="r2" in2="g" mode="screen" result="rg"/>
    <feBlend in="rg" in2="b2" mode="screen"/>
  </filter></svg>
<div class="run"><div class="art" role="img" aria-label="Sample picture"></div></div>
<script>
  const art = document.querySelector('.art');
  let shift = 0, y0 = scrollY, last = 0, running = false;
  function frame(now) {
    const dt = Math.max(0, Math.min(now - last, 50)); last = now;
    const moving = Math.abs(scrollY - y0) > 1; y0 = scrollY;
    shift += ((moving ? 8 : 0) - shift) * (1 - Math.exp(-dt * .006));   // 8 px at most
    red.setAttribute('dx', shift); blue.setAttribute('dx', -shift);
    if (shift > .1 || moving) requestAnimationFrame(frame);
    else { running = false; art.style.filter = ''; }                    // costs nothing at rest
  }
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches)
    addEventListener('scroll', () => {
      if (running) return;
      running = true; last = performance.now(); y0 = scrollY - 2;
      art.style.filter = 'url(#split)'; requestAnimationFrame(frame);
    }, { passive: true });
</script></html>
```

**Reduced motion.** The effect is never started.

**When not to use it.** Over text, on large areas (SVG filters are slow on some phones), or on art where exact colour matters while scrolling.
