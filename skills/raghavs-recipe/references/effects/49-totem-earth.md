# Totem.Earth (OFF+BRAND showcase): eight effects rebuilt

All code below is new, with its own shapes and placeholder words. Nothing comes from the site. Each example is one complete HTML file. Save it and open it in a browser. Examples 1, 2 and 8 load a library from cdn.jsdelivr.net, so they need a connection.

All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

**One idea used in several examples: follow with a delay.** Instead of putting something exactly at its target, move it part of the way on every frame. The site moves 5% of the remaining distance per frame, which runs faster on a 120 Hz screen. The examples use `1 - Math.exp(-speed * seconds)`, which gives the same result on any screen. A speed of 3.1 equals 5% per frame at 60 Hz.

| # | Effect | Difficulty | Library |
|---|---|---|---|
| 1 | One object directed by the scroll, with weight | Medium | GSAP |
| 2 | Glow on chosen parts only | Hard | Three.js |
| 3 | A word that falls apart | Easy | none |
| 4 | Film grain at low cost | Easy | none |
| 5 | A cursor that becomes an eye | Medium | none |
| 6 | Text rising from behind an edge | Easy | none |
| 7 | Guide lines with pulses and a drifting glow | Easy | none |
| 8 | Grab and spin stacked pieces | Medium | Three.js |

## 1. One object directed by the scroll, with weight

**What it does.** A fixed object stays on screen while the text passes. It moves, opens and lights up in step with the page, always slightly late, so it feels heavy.

**How it works**

1. Fix the object behind the page.
2. Write all its movements into one paused timeline, one unit per step.
3. On every frame, work out how far down the page the visitor is, from 0 to 1.
4. Move your own value part of the way to that number and set the timeline to it.

**Key numbers.** Site: 10 units over the whole page, eleven sections, gentle curve at both ends (sine.inOut), 5% follow per frame, parts staggered by 0.1 unit. Sections are 130% of the window height, so the object has free space between texts.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Heavy scroll timeline</title>
<style>
  body { margin: 0; background: #14161a; color: #eee; font: 18px/1.5 system-ui; }
  section { min-height: 130vh; padding: 0 8vw; display: grid; align-content: center; }
  p { max-width: 24rem; }
  .stage { position: fixed; inset: 0; z-index: -1; display: grid; place-items: center; }
  .stack { display: grid; gap: 8px; }
  .slab { width: 160px; height: 60px; border-radius: 12px; background: #3a4048; }
</style>
<div class="stage" aria-hidden="true">
  <div class="stack"><div class="slab"></div><div class="slab"></div><div class="slab"></div></div>
</div>
<main>
  <section><p>One: the object is whole.</p></section>
  <section><p>Two: it moves aside and opens.</p></section>
  <section><p>Three: it lights up.</p></section>
  <section><p>Four: it returns.</p></section>
</main>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.12.5/dist/gsap.min.js"></script>
<script>
  // One timeline, one unit per step between sections.
  const tl = gsap.timeline({ paused: true, defaults: { duration: 1, ease: "sine.inOut" } });
  tl.to(".stack", { x: "22vw", rotation: 12 }, 0)
    .to(".slab", { x: i => (i - 1) * 50, stagger: 0.1, duration: 0.8 }, 0)
    .to(".slab", { backgroundColor: "#e8a33d", stagger: 0.2, duration: 0.6 }, 1)
    .to(".stack", { x: 0, rotation: 0, scale: 1.3 }, 2)
    .to(".slab", { x: 0 }, 2);

  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const FOLLOW = 3.1;            // per second; about 5% per frame at 60 Hz
  let shown = 0, last = performance.now();

  function target() {
    const room = document.documentElement.scrollHeight - innerHeight;
    return room > 0 ? scrollY / room : 0;
  }
  function frame(now) {
    const dt = Math.min((now - last) / 1000, 0.1);
    last = now;
    if (calm.matches) {
      // Reduced motion: no travel. Jump to the nearest finished state.
      shown = Math.round(target() * 3) / 3;
    } else {
      shown += (target() - shown) * (1 - Math.exp(-FOLLOW * dt));
    }
    tl.progress(shown);
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
</script>
</html>
```

**Reduced motion (built in).** The object jumps to the nearest finished state and does not travel.

**On a phone** the object and the text share one column, so the text runs over the object (seen at 390 px). Lower the object's opacity there, or let it stay above the text.

**When not to use it.** When the page is short, when text length changes often (the steps slip out of line), or when the visitor needs an answer quickly.

## 2. Glow on chosen parts only

**What it does.** Only selected parts of a 3D scene give off light. Everything else stays matte and hides a glowing part that is behind it. The soft haze around the part still spills over the edges.

**How it works**

1. Give the glowing objects a mark.
2. Paint everything else black and draw the scene. Only marked parts have light.
3. Blur that picture (bloom).
4. Restore the materials, draw the scene normally, and add the blurred picture on top.

**Key numbers.** Site: radius 1, threshold 0.2 (only pixels brighter than about a fifth of white glow), blur at half size, pixel ratio fixed at 1. The scroll changes the strength: 1 at the top, 0.6 by unit 2 of the timeline, 2 at unit 2.5, 0 at 3, 2 at 3.5, 0 at 5 and 1 at 9. The site is less strict than this example: the totem, smoke and sun keep their materials in the glow picture, the title and the background are left out, and the threshold does the rest. The example uses 0.8, 0.8 and threshold 0 because everything unwanted is already black.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Glow on chosen parts</title>
<style>body { margin: 0; background: #0c0e12; overflow: hidden } canvas { display: block }</style>
<script type="importmap">
{ "imports": {
  "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js",
  "three/addons/": "https://cdn.jsdelivr.net/npm/three@0.160.0/examples/jsm/"
} }
</script>
<script type="module">
import * as THREE from "three";
import { EffectComposer } from "three/addons/postprocessing/EffectComposer.js";
import { RenderPass } from "three/addons/postprocessing/RenderPass.js";
import { ShaderPass } from "three/addons/postprocessing/ShaderPass.js";
import { OutputPass } from "three/addons/postprocessing/OutputPass.js";
import { UnrealBloomPass } from "three/addons/postprocessing/UnrealBloomPass.js";

const renderer = new THREE.WebGLRenderer();
renderer.setPixelRatio(1);
document.body.append(renderer.domElement);
const scene = new THREE.Scene();
const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 50);
camera.position.z = 8;
const sun = new THREE.DirectionalLight(0xffffff, 2);
sun.position.set(3, 4, 5);
scene.add(sun);

const box = new THREE.Mesh(
  new THREE.BoxGeometry(2.4, 2.4, 2.4), new THREE.MeshStandardMaterial({ color: 0x59606b }));
const ring = new THREE.Mesh(
  new THREE.TorusGeometry(2.2, 0.06, 12, 80), new THREE.MeshBasicMaterial({ color: 0xffa040 }));
ring.userData.glows = true;
scene.add(box, ring);

// Composer A: glow only. Composer B: normal picture plus the result of A.
const glow = new EffectComposer(renderer);
glow.renderToScreen = false;
glow.addPass(new RenderPass(scene, camera));
const bloom = new UnrealBloomPass(new THREE.Vector2(1, 1), 0.8, 0.8, 0);
glow.addPass(bloom);

const mix = new ShaderPass(new THREE.ShaderMaterial({
  uniforms: { tDiffuse: { value: null }, glowMap: { value: glow.renderTarget2.texture } },
  vertexShader: `varying vec2 v; void main(){ v = uv; gl_Position = vec4(position.xy, 0., 1.); }`,
  fragmentShader: `uniform sampler2D tDiffuse, glowMap; varying vec2 v;
    void main(){ gl_FragColor = texture2D(tDiffuse, v) + texture2D(glowMap, v); }`
}));
mix.needsSwap = true;
const full = new EffectComposer(renderer);
full.addPass(new RenderPass(scene, camera));
full.addPass(mix);
full.addPass(new OutputPass());

const black = new THREE.MeshBasicMaterial({ color: 0x000000 });
function draw() {
  const kept = new Map();
  scene.traverse(o => {
    if (o.isMesh && !o.userData.glows) { kept.set(o, o.material); o.material = black; }
  });
  glow.render();
  kept.forEach((material, o) => { o.material = material; });
  full.render();
}
function resize() {
  camera.aspect = innerWidth / innerHeight;
  camera.position.z = 8 / Math.min(1, camera.aspect);   // step back on tall, narrow screens
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
  glow.setSize(innerWidth, innerHeight);
  full.setSize(innerWidth, innerHeight);
  draw();
}
addEventListener("resize", resize);
resize();

const calm = matchMedia("(prefers-reduced-motion: reduce)");
renderer.setAnimationLoop(ms => {
  if (calm.matches || document.hidden) return;   // reduced motion: keep the still picture
  const t = ms / 1000;
  box.rotation.y = t * 0.3;
  ring.rotation.set(Math.sin(t * 0.5), t * 0.4, 0);
  bloom.strength = 0.6 + 0.3 * Math.sin(t * 2);
  draw();
});
</script>
</html>
```

**Reduced motion (built in).** One still picture is drawn, and again after resizing.

**When not to use it.** When everything may glow (use one normal bloom pass), when the page already has a heavy scene, or on pages for weak phones. The scene is drawn twice per frame.

## 3. A word that falls apart

**What it does.** A title made of bars and dots. On scroll the bars wipe away and each letter drifts off at its own distance.

**How it works**

1. Draw each letter from a few lines and one dot in SVG (vector drawing in the page).
2. Give each letter a random distance once, at the start.
3. Turn the first screen of scrolling into a number from 0 to 1.
4. Use it to shorten the lines, shrink the dots and move the letters.

**Key numbers.** Site: finished after about one screen of scrolling, sine.inOut, letters stacked vertically under 500 px. Drift here is 30 to 100 units of the drawing. `pathLength="1"` makes every line count as length 1, so one number wipes them all.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>A word that falls apart</title>
<style>
  body { margin: 0; height: 250vh; background: #101216; color: #f4f4f4; }
  h1 { position: fixed; inset: 0; margin: auto; width: min(80vw, 700px); height: fit-content; }
  svg { display: block; width: 100%; overflow: visible; }
  path { fill: none; stroke: currentColor; stroke-width: 3; }
  .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
</style>
<h1>
  <span class="sr">Halo</span>
  <!-- Four own letters, each a group of bars and dots in a 40 x 40 box -->
  <svg viewBox="0 0 220 40" aria-hidden="true">
    <g data-x="0"><path pathLength="1" d="M2 0V40"/><path pathLength="1" d="M38 0V40"/><circle cx="20" cy="20" r="4" fill="currentColor"/></g>
    <g data-x="60"><path pathLength="1" d="M2 40L20 2L38 40"/><circle cx="20" cy="30" r="4" fill="currentColor"/></g>
    <g data-x="120"><path pathLength="1" d="M2 0V38H38"/><circle cx="20" cy="20" r="4" fill="currentColor"/></g>
    <g data-x="180"><path pathLength="1" d="M2 2H38V38H2Z"/><circle cx="20" cy="20" r="4" fill="currentColor"/></g>
  </svg>
</h1>
<script>
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const letters = [...document.querySelectorAll("g")].map(el => ({
    el, x: +el.dataset.x,
    drift: 30 + Math.random() * 70,          // each letter gets its own distance
    bars: el.querySelectorAll("path"), dots: el.querySelectorAll("circle")
  }));
  const ease = t => (1 - Math.cos(Math.PI * t)) / 2;   // same shape as sine.inOut

  function draw() {
    const raw = Math.min(scrollY / innerHeight, 1);    // finished after one screen
    const p = calm.matches ? 0 : ease(raw);
    for (const l of letters) {
      l.el.setAttribute("transform", `translate(${l.x} ${-l.drift * p})`);
      l.bars.forEach(b => { b.style.strokeDasharray = p ? `${1 - p} 2` : "none"; });
      l.dots.forEach(d => d.setAttribute("r", 4 * (1 - p)));
    }
    // Reduced motion: the word stays put and only fades.
    document.querySelector("svg").style.opacity = calm.matches ? 1 - raw : 1;
  }
  addEventListener("scroll", draw, { passive: true });
  calm.addEventListener("change", draw);
  draw();
</script>
</html>
```

**Reduced motion (built in).** The word stays in place and fades.

**When not to use it.** For a name people must be able to read at once and which is new to them. Always keep the real word as text for screen readers, as in the example.

## 4. Film grain at low cost

**What it does.** Fine moving noise over the page, like old film. It joins 3D, pictures and flat colour into one image and hides colour steps in dark gradients.

**How it works**

1. Make one small square with random black dots.
2. Repeat it over the window as a CSS background.
3. Move it to a random position 25 times a second.

**Key numbers.** Site: 10% of pixels black, 10 pictures, aimed at 25 per second. The timer plus the wait for the next frame gives nearer 20 per second on a 60 Hz screen (calculated). It stores ten full-window pictures, about 52 MB at 1440 x 900. The tile here is 256 x 256, about 0.26 MB unpacked, and it also survives resizing.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Light film grain</title>
<style>
  body { margin: 0; min-height: 200vh; background: linear-gradient(#2b3440, #7a5a3c); }
  .grain { position: fixed; inset: 0; z-index: 10; pointer-events: none; opacity: .5; }
</style>
<div class="grain" aria-hidden="true"></div>
<script>
  const SIZE = 256, SHARE = 0.10, FPS = 25;
  const grain = document.querySelector(".grain");

  // One small tile, repeated by CSS. It covers any window size.
  const tile = document.createElement("canvas");
  tile.width = tile.height = SIZE;
  const ctx = tile.getContext("2d");
  const image = ctx.createImageData(SIZE, SIZE);
  for (let i = 3; i < image.data.length; i += 4) {
    image.data[i] = Math.random() < SHARE ? 255 : 0;   // black pixel or clear pixel
  }
  ctx.putImageData(image, 0, 0);
  grain.style.backgroundImage = `url(${tile.toDataURL()})`;

  // Shift the tile to a random place 25 times a second.
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  setInterval(() => {
    if (calm.matches || document.hidden) return;       // reduced motion: still grain
    const x = Math.random() * SIZE | 0, y = Math.random() * SIZE | 0;
    grain.style.backgroundPosition = `${x}px ${y}px`;
  }, 1000 / FPS);
</script>
</html>
```

**Reduced motion (built in).** The grain stays still.

**When not to use it.** Over long reading text, product photos that must show true colour, or strongly at full opacity. Keep it under 50% on text pages.

## 5. A cursor that becomes an eye

**What it does.** Two rings follow the pointer at different speeds. Over a link one shrinks to an iris and the other flattens into an eyelid.

**How it works**

1. Remember the pointer position.
2. Move both rings towards it, one fast, one slow.
3. Over a link, set a class. CSS changes the ring sizes.
4. Stop the loop when the rings have arrived.

**Key numbers.** Site: rings of 60 and 40 px, follow 50% and 18% per frame; over a link 30 px and 60 x 30 px, 0.35 s, very fast start and soft stop. The normal pointer stays visible.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Eye cursor</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: #15181d; }
  a { color: #fff; font: 28px system-ui; padding: 20px; }
  .ring { position: fixed; left: 0; top: 0; pointer-events: none; opacity: 0; transition: opacity .2s; }
  .ring i { position: absolute; width: 60px; height: 60px; border-radius: 50%;
            transform: translate(-50%, -50%);
            transition: width .35s cubic-bezier(.16,1,.3,1), height .35s cubic-bezier(.16,1,.3,1); }
  .iris i { border: 1px solid #fff; }
  .lid  i { width: 40px; height: 40px; box-shadow: 0 0 10px #ffb35c, inset 0 0 6px #ffb35c; }
  .over .iris i { width: 30px; height: 30px; }
  .over .lid  i { width: 60px; height: 30px; }
  .on .ring { opacity: 1; }
</style>
<a href="#work">See the work</a>
<div class="ring iris" aria-hidden="true"><i></i></div>
<div class="ring lid" aria-hidden="true"><i></i></div>
<script>
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const mouse = matchMedia("(hover: hover) and (pointer: fine)");
  const root = document.documentElement;
  const rings = [
    { el: document.querySelector(".iris"), speed: 42, x: 0, y: 0 },  // about 50% per frame at 60 Hz
    { el: document.querySelector(".lid"),  speed: 12, x: 0, y: 0 }   // about 18% per frame
  ];
  let px = 0, py = 0, last = 0, running = false;

  function frame(now) {
    const dt = Math.min((now - last) / 1000, 0.1);
    last = now;
    let moving = false;
    for (const r of rings) {
      const k = 1 - Math.exp(-r.speed * dt);
      r.x += (px - r.x) * k;
      r.y += (py - r.y) * k;
      r.el.style.transform = `translate(${r.x}px, ${r.y}px)`;
      if (Math.abs(px - r.x) + Math.abs(py - r.y) > 0.1) moving = true;
    }
    running = moving;                    // stop working when the rings have arrived
    if (moving) requestAnimationFrame(frame);
  }
  addEventListener("pointermove", e => {
    if (!mouse.matches || calm.matches) return root.classList.remove("on"); // reduced motion: no rings
    px = e.clientX; py = e.clientY;
    if (!root.classList.contains("on")) {        // first move: start at the pointer
      rings.forEach(r => { r.x = px; r.y = py; });
      root.classList.add("on");
    }
    root.classList.toggle("over", !!e.target.closest("a, button"));
    if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); }
  });
  root.addEventListener("pointerleave", () => root.classList.remove("on"));
</script>
</html>
```

**Reduced motion (built in).** No rings. The normal pointer is enough.

**When not to use it.** On touch screens (the example checks), in forms and tools, or if you plan to hide the real pointer.

## 6. Text rising from behind an edge

**What it does.** Each line slides up from behind an invisible edge and fades in, once.

**How it works**

1. Wrap each line in a box that hides overflow.
2. Push the inner text down by its own height.
3. When the section is in view, let it slide back. Movement and fade have different lengths.
4. Hide text only if the script runs, so it is never lost.

**Key numbers.** Site: 1.0 s move with cubic-bezier(.15,.85,.45,1), 0.6 s fade with cubic-bezier(.32,.94,.6,1), first delay 0.2 s, 0.05 s per following item. The example uses 0.1 s between items.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Masked rise</title>
<style>
  body { margin: 0; background: #17191d; color: #f2f2f2; font: 20px/1.5 system-ui; }
  section { min-height: 130vh; display: grid; align-content: center; padding: 0 10vw; }
  h2 { font-size: clamp(30px, 5vw, 60px); line-height: 1.1; margin: 0 0 20px; }
  .mask { display: block; overflow: hidden; }
  .mask > span { display: block; }
  /* Only hide text when the script is running. */
  .js .mask > span {
    transform: translateY(100%); opacity: 0;
    transition: transform 1s cubic-bezier(.15,.85,.45,1) var(--wait, .2s),
                opacity .6s cubic-bezier(.32,.94,.6,1) var(--wait, .2s);
  }
  .js .seen .mask > span { transform: none; opacity: 1; }
  @media (prefers-reduced-motion: reduce) {
    .js .mask > span { transform: none; transition: opacity .3s linear; }
  }
</style>
<script>document.documentElement.classList.add("js")</script>
<section data-reveal>
  <h2><span class="mask"><span>First line of a title</span></span>
      <span class="mask" style="--wait:.3s"><span>and the second line</span></span></h2>
  <p class="mask" style="--wait:.4s"><span>A short paragraph that follows a moment later.</span></p>
</section>
<section data-reveal>
  <h2><span class="mask"><span>Another title</span></span></h2>
</section>
<script>
  const watcher = new IntersectionObserver(entries => {
    for (const e of entries) if (e.isIntersecting) {
      e.target.classList.add("seen");
      watcher.unobserve(e.target);          // play once
    }
  }, { threshold: 0.3 });
  document.querySelectorAll("[data-reveal]").forEach(el => watcher.observe(el));
</script>
</html>
```

**Reduced motion (built in).** Text fades in 0.3 s without moving.

**When not to use it.** For long paragraphs, for the first heading if it delays reading, or on every element of a page. Reveal a group, not each part.

## 7. Guide lines with pulses and a drifting glow

**What it does.** The layout's column lines are visible and stay in place. Small lights run down them as the page scrolls, and a large blurred colour moves slowly across the background.

**How it works**

1. Draw the lines at your real column edges, fixed to the window.
2. Give each pulse its own part of the page, such as 20% to 70%.
3. Turn page progress into that pulse's own 0 to 1 and move it down.
4. Move the blurred circle with the full progress.

**Key numbers.** Site: three lines at 20% opacity, seven pulses, circle 280 px with 150 px blur and 70% opacity, travelling 80 em by 50 em (1,120 x 700 px at 14 px). Different ranges keep the pulses from moving as a group.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Guide lines with pulses</title>
<style>
  body { margin: 0; height: 500vh; background: #1b1f2a; }
  .back { position: fixed; inset: 0; overflow: hidden; z-index: -1; }
  .lines { position: absolute; inset: 0 6vw; }
  .line { position: absolute; top: 0; bottom: 0; width: 1px; background: rgb(255 180 100 / .2); }
  .pulse { position: absolute; left: -1px; top: 0; width: 3px; height: 14px; border-radius: 2px;
           background: #ffb464; box-shadow: 0 0 12px 2px #ffb464; }
  .blob { position: absolute; width: 320px; height: 320px; border-radius: 50%; opacity: .55;
          background: linear-gradient(160deg, #ffb464, #6a5cff); filter: blur(90px); }
</style>
<div class="back" aria-hidden="true">
  <div class="blob"></div>
  <div class="lines">
    <div class="line" style="left:0"><i class="pulse" data-from="0" data-to=".8"></i></div>
    <div class="line" style="left:50%"><i class="pulse" data-from=".05" data-to=".4"></i><i class="pulse" data-from=".5" data-to=".95"></i></div>
    <div class="line" style="left:100%"><i class="pulse" data-from=".2" data-to=".7"></i></div>
  </div>
</div>
<script>
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const pulses = [...document.querySelectorAll(".pulse")];
  const blob = document.querySelector(".blob");
  const clamp = v => Math.min(Math.max(v, 0), 1);
  let shown = 0, last = 0, running = false;

  const target = () => scrollY / Math.max(document.documentElement.scrollHeight - innerHeight, 1);
  function paint(p) {
    for (const el of pulses) {
      const from = +el.dataset.from, to = +el.dataset.to;
      const local = clamp((p - from) / (to - from));     // this pulse's own part of the page
      el.style.transform = `translateY(${-20 + local * innerHeight * 1.1}px)`;
    }
    blob.style.transform = `translate(${p * (innerWidth - 320)}px, ${p * (innerHeight - 320)}px)`;
  }
  function frame(now) {
    const dt = Math.min((now - last) / 1000, 0.1);
    last = now;
    shown += (target() - shown) * (1 - Math.exp(-3.1 * dt));
    paint(shown);
    running = Math.abs(target() - shown) > 0.0002;
    if (running) requestAnimationFrame(frame);
  }
  function wake() {
    if (calm.matches) return paint(0.4);                 // reduced motion: one fixed picture
    if (!running) { running = true; last = performance.now(); requestAnimationFrame(frame); }
  }
  addEventListener("scroll", wake, { passive: true });
  addEventListener("resize", () => paint(calm.matches ? 0.4 : shown));
  paint(0);
  wake();
</script>
</html>
```

**Reduced motion (built in).** One fixed picture, with the pulses at rest.

**When not to use it.** If your content does not line up with the lines: they make every misalignment visible, as on this site's tablet layout.

## 8. Grab and spin stacked pieces

**What it does.** Each piece of a stack can be grabbed and flicked. It turns on, slows down and stops.

**How it works**

1. On press, find out which piece is under the pointer (a raycast, a line from the camera through the pointer).
2. While dragging, turn it by the horizontal movement.
3. Remember the last speed.
4. After release keep turning and lose a little speed on every frame.

**Key numbers.** Site: speed kept at 95% per frame, so it is halved after about 0.23 s. The site listens to the mouse only. The example uses pointer events for mouse, pen and touch, still lets the page scroll vertically by touch, and adds arrow keys.

**Complete example**

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Grab and spin</title>
<style>body { margin: 0; background: #14161a; overflow: hidden } canvas { display: block; cursor: grab; touch-action: pan-y }</style>
<script type="importmap">
{ "imports": { "three": "https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js" } }
</script>
<script type="module">
import * as THREE from "three";
const renderer = new THREE.WebGLRenderer({ antialias: true });
const canvas = renderer.domElement;
canvas.tabIndex = 0;
canvas.setAttribute("role", "img");
canvas.setAttribute("aria-label", "Four stacked blocks. Arrow keys left and right turn them.");
document.body.append(canvas);
const scene = new THREE.Scene();
scene.background = new THREE.Color(0x14161a);
const camera = new THREE.PerspectiveCamera(45, 1, 0.1, 50);
camera.position.set(0, 1, 9);
camera.lookAt(0, 0, 0);
scene.add(new THREE.HemisphereLight(0xffffff, 0x334455, 1.5));
const sun = new THREE.DirectionalLight(0xffffff, 2);
sun.position.set(3, 4, 5);
scene.add(sun);

const blocks = [0, 1, 2, 3].map(i => {
  const m = new THREE.Mesh(
    new THREE.CylinderGeometry(1.3 - i * 0.15, 1.4 - i * 0.15, 0.9, 5),
    new THREE.MeshStandardMaterial({ color: [0x8b6f4e, 0x5f7a72, 0xb58d4a, 0x74688f][i], flatShading: true }));
  m.position.y = i - 1.5;
  m.userData.speed = 0;                    // radians per second
  scene.add(m);
  return m;
});

const ray = new THREE.Raycaster(), point = new THREE.Vector2();
let held = null, lastX = 0;
function pick(e) {
  point.set(e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2);
  ray.setFromCamera(point, camera);
  return ray.intersectObjects(blocks)[0]?.object ?? null;
}
const calm = matchMedia("(prefers-reduced-motion: reduce)");
canvas.addEventListener("pointerdown", e => {   // pointer events cover mouse, pen and touch
  held = pick(e);
  if (!held) return;
  lastX = e.clientX;
  canvas.setPointerCapture(e.pointerId);
  canvas.style.cursor = "grabbing";
});
canvas.addEventListener("pointermove", e => {
  if (!held) { canvas.style.cursor = pick(e) ? "grab" : "default"; return; }
  const dx = e.clientX - lastX;
  lastX = e.clientX;
  held.rotation.y += dx * 0.01;
  held.userData.speed = calm.matches ? 0 : THREE.MathUtils.clamp(dx * 0.5, -12, 12);  // no coasting
});
const drop = () => { held = null; canvas.style.cursor = "default"; };
canvas.addEventListener("pointerup", drop);
canvas.addEventListener("pointercancel", drop);
canvas.addEventListener("keydown", e => {
  const way = { ArrowLeft: -1, ArrowRight: 1 }[e.key];
  if (way) blocks.forEach(b => { b.rotation.y += way * 0.3; });
});

function resize() {
  camera.aspect = innerWidth / innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(innerWidth, innerHeight);
}
addEventListener("resize", resize);
resize();
let last = 0;
renderer.setAnimationLoop(ms => {
  const dt = Math.min((ms - last) / 1000, 0.1);
  last = ms;
  for (const b of blocks) if (b !== held) {
    b.rotation.y += b.userData.speed * dt;
    b.userData.speed *= Math.exp(-3.1 * dt);   // about 95% kept per frame at 60 Hz
  }
  renderer.render(scene, camera);
});
</script>
</html>
```

**Reduced motion (built in).** Pieces follow the hand but do not coast.

**When not to use it.** When the object fills the screen on phones and could catch the scroll, or when nobody is told that it can be dragged. Add a visible hint.

## Using them together
Totem.Earth uses all eight at once. For your own site choose one main effect (1, 2 or 8) and at most two quiet ones (4, 6 or 7). Budget the main effect first: test it on a mid-range phone before adding anything on top.
