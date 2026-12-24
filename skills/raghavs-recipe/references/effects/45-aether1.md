# Aether 1: eight effects rebuilt

Eight effects worth learning from this site, each with a small complete page you can save as an `.html` file and open.

- All example code, shapes, colours and text here are original. Nothing is copied from the site.
- Each example shows **one way to get the effect**, not the studio's own code. "On the site" numbers were measured, unless the text names the code or the studio's article; "In the example" numbers are my choices.
- All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested. The sound in effect 8 was not listened to.
- Effects 1 and 2 load Three.js from cdn.jsdelivr.net, so they need a connection.

| # | Effect | Needs | Difficulty |
|---|---|---|---|
| 1 | Object that follows the scroll | Three.js | Medium |
| 2 | Labels tied to a 3D object | Three.js | Medium |
| 3 | Endless scroll with a progress ring | plain | Easy to medium |
| 4 | Soft wipe for text | plain | Easy |
| 5 | Shockwave entrance | plain | Easy |
| 6 | Glass data sheet over a fixed object | plain | Easy |
| 7 | Loader that shows real progress | plain | Easy |
| 8 | Sound that waits for permission | plain | Medium |

## 1. Object that follows the scroll

**What it does.** The 3D object stays on screen while the page scrolls. It turns, comes apart and closes again, and the text beside it changes.

**How it works**

1. Fix a canvas behind the page and let tall sections create the scroll distance.
2. Write a short list of poses, each with a scroll position from 0 to 1.
3. On every frame, find the two poses around the current position and blend them.
4. Do not jump to the scroll position. Move a part of the remaining distance each frame, so wheel steps turn into a glide.

**Key numbers.** **On the site**: five chapters over a 9,000 px loop; seven fixed scroll points with 200 animation frames between each pair (from the studio's making-of article). **In the example**: four poses over 600% of the window height, follow strength 5 (a higher number follows faster), camera angle 33 degrees. Check the widest pose on a wide, low window first: that is where an opened object leaves the frame.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Scroll-driven object</title>
<style>
  body { margin: 0; background: #0b0d12; color: #fff; font: 500 16px/1.4 system-ui, sans-serif; }
  canvas { position: fixed; inset: 0; width: 100%; height: 100%; }
  section { position: relative; height: 200vh; }
  h2 { position: sticky; top: 35vh; margin: 0 7vw; max-width: 8em; font-size: clamp(24px, 4vw, 56px); line-height: 1.2; }
  @media (max-width: 767px) { h2 { top: 12vh; } }          /* above the object, not on it */
</style>
<canvas id="view" aria-hidden="true"></canvas>
<main>
  <section><h2>First idea</h2></section>
  <section><h2>Second idea</h2></section>
  <section><h2>Third idea</h2></section>
</main>
<script type="module">
  import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.175.0/build/three.module.js';

  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('view'), antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(33, 1, 0.1, 100);

  // The object: a lid and a body that can come apart
  const paint = new THREE.MeshStandardMaterial({ color: 0xd9622b, roughness: 0.6 });
  const lid = new THREE.Mesh(new THREE.CapsuleGeometry(0.8, 0.5, 12, 40), paint);
  const body = new THREE.Mesh(new THREE.CylinderGeometry(0.8, 0.6, 1.4, 48), paint);
  const thing = new THREE.Group();
  thing.add(lid, body);
  scene.add(thing, new THREE.HemisphereLight(0xffffff, 0x223344, 1));
  const rim = new THREE.DirectionalLight(0xffe2c4, 4);
  rim.position.set(3, 4, -2);
  scene.add(rim);

  // One row per anchor: scroll position 0 to 1, then the pose
  const keys = [
    { at: 0.00, turn: 0.0, tilt: 0.1, gap: 0.0, dist: 9.0 },
    { at: 0.35, turn: 2.2, tilt: 0.5, gap: 0.0, dist: 8.0 },
    { at: 0.70, turn: 4.0, tilt: 0.2, gap: 1.0, dist: 9.5 },
    { at: 1.00, turn: 6.3, tilt: 0.1, gap: 0.0, dist: 9.0 }
  ];
  const smooth = t => t * t * (3 - 2 * t);
  function pose(p) {
    let i = 0;
    while (i < keys.length - 2 && p > keys[i + 1].at) i++;
    const a = keys[i], b = keys[i + 1];
    const t = smooth(THREE.MathUtils.clamp((p - a.at) / (b.at - a.at), 0, 1));
    const mix = name => THREE.MathUtils.lerp(a[name], b[name], t);
    thing.rotation.set(mix('tilt'), mix('turn'), 0);
    lid.position.y = 0.8 + mix('gap') * 0.5;     // both halves move, so it stays in the frame
    body.position.y = -0.7 - mix('gap') * 0.5;
    camera.position.z = mix('dist') * Math.max(1, 1.1 / camera.aspect);
  }

  function resize() {
    renderer.setSize(innerWidth, innerHeight, false);
    camera.aspect = innerWidth / innerHeight;
    camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize);
  resize();

  let shown = 0, last = performance.now();
  renderer.setAnimationLoop(now => {
    const dt = Math.min((now - last) / 1000, 0.1);
    last = now;
    const max = document.documentElement.scrollHeight - innerHeight;
    // Reduced motion: hold one good pose and let only the words change
    const target = still.matches ? 0 : scrollY / max;
    shown = still.matches ? target : THREE.MathUtils.damp(shown, target, 5, dt);
    pose(shown);
    renderer.render(scene, camera);
  });
</script>
</html>
```

**Reduced motion (built in).** The object holds its first pose. Only the text moves, with the normal scroll.

**When not to use it.** When the product is flat or simple, or when visitors come to compare facts quickly. A few good pictures load sooner and say the same.

## 2. Labels tied to a 3D object

**What it does.** Thin lines run from points on the object to small labels. They follow the object and disappear when their point turns away.

**How it works**

1. Attach empty marker objects to the 3D object where the labels belong.
2. Each frame, convert the marker's 3D position to a screen position.
3. Draw the line in an SVG on top, and move an ordinary HTML label to its end. The text stays sharp and readable by screen readers.
4. Compare the direction the marker faces with the direction to the camera. Hide the label when it faces away.

**Key numbers.** **On the site**: 11 labels, 8 of them with a separate phone drawing; each fades in 0.3 s. **In the example**: hidden when the facing value drops below 0.15 (1 means the spot faces the camera, 0 means it is side-on), fade 0.3 s, line reach 170 px or 20% of the width. The end point is limited so the text cannot leave the screen, a fault seen on the site's phone version.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Labels tied to a 3D object</title>
<style>
  body { margin: 0; height: 100vh; overflow: hidden; background: #10130f; color: #eef4ea; }
  canvas, svg { position: fixed; inset: 0; width: 100%; height: 100%; }
  svg { pointer-events: none; }
  polyline { fill: none; stroke: #eef4ea; stroke-width: 1; opacity: .7; }
  .tag { position: fixed; left: 0; top: 0; width: 9em; font: 400 13px/1.3 ui-monospace, monospace; transition: opacity .3s; }
  .tag.off { opacity: 0; }
</style>
<canvas id="view" aria-hidden="true"></canvas>
<svg aria-hidden="true"><polyline/><polyline/></svg>
<div class="tag">Upper part label</div>
<div class="tag">Lower part label</div>
<script type="module">
  import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.175.0/build/three.module.js';

  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('view'), antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(33, 1, 0.1, 100);
  scene.add(new THREE.HemisphereLight(0xffffff, 0x20301c, 1.5));
  const lamp = new THREE.DirectionalLight(0xffffff, 3);
  lamp.position.set(-3, 2, 5);
  scene.add(lamp);
  const thing = new THREE.Mesh(
    new THREE.BoxGeometry(1.6, 3, 1),
    new THREE.MeshStandardMaterial({ color: 0x6fa05a, roughness: 0.5 })
  );
  scene.add(thing);

  // Empty objects mark the spots. "side" is the way that spot faces.
  const lines = document.querySelectorAll('polyline');
  const tags = document.querySelectorAll('.tag');
  const spots = [
    { pos: [0.3, 1.1, 0.5], side: [0, 0, 1], rise: -60 },
    { pos: [0.3, -1.1, 0.5], side: [0, 0, 1], rise: 60 }
  ].map((s, i) => {
    const mark = new THREE.Object3D();
    mark.position.set(...s.pos);
    thing.add(mark);
    return { mark, side: new THREE.Vector3(...s.side), rise: s.rise, line: lines[i], tag: tags[i] };
  });

  const world = new THREE.Vector3(), facing = new THREE.Vector3(), toEye = new THREE.Vector3();
  function placeLabels() {
    for (const s of spots) {
      s.mark.getWorldPosition(world);
      facing.copy(s.side).transformDirection(thing.matrixWorld);
      toEye.copy(camera.position).sub(world).normalize();
      const seen = facing.dot(toEye) > 0.15;          // hide it once the spot turns away
      world.project(camera);                          // now from -1 to 1 on screen
      const x = (world.x + 1) / 2 * innerWidth;
      const y = (1 - world.y) / 2 * innerHeight;
      const reach = Math.min(170, innerWidth * 0.2);
      const endX = Math.min(x + reach, innerWidth - 130);
      s.line.setAttribute('points', `${x},${y} ${x + reach * 0.35},${y + s.rise} ${endX},${y + s.rise}`);
      s.line.style.display = seen ? '' : 'none';
      s.tag.style.transform = `translate(${endX + 8}px, ${y + s.rise - 9}px)`;
      s.tag.classList.toggle('off', !seen);
    }
  }

  function resize() {
    renderer.setSize(innerWidth, innerHeight, false);
    camera.aspect = innerWidth / innerHeight;
    camera.position.z = 9 * Math.max(1, 1.1 / camera.aspect);   // step back on narrow screens
    camera.updateProjectionMatrix();
  }
  addEventListener('resize', resize);
  resize();

  renderer.setAnimationLoop(now => {
    // Reduced motion: a fixed angle that shows both labels
    thing.rotation.y = still.matches ? -0.4 : Math.sin(now / 2500) * 1.5;
    thing.updateMatrixWorld();
    camera.updateMatrixWorld();
    placeLabels();
    renderer.render(scene, camera);
  });
</script>
</html>
```

**Reduced motion (built in).** The object rests at an angle where both labels show.

**When not to use it.** With more than about four labels at a time, or long text. Use a normal list beside the picture instead.

## 3. Endless scroll with a progress ring

**What it does.** Scrolling past the last section brings the first one back without a visible jump. A ring shows how far through the loop you are.

**How it works**

1. Place a copy of the first section after the last.
2. Measure the distance from the start to the copy. That is one loop.
3. When the scroll passes that distance, subtract it. Both places look the same, so nothing seems to happen.
4. Give the ring's circle a `pathLength` of 1, so its progress is simply a number from 0 to 1.

**Key numbers.** **On the site**: one loop is 9,000 px at a 900 px high window (ten windows) and the ring is about 650 px wide. **In the example**: three sections of 150% window height; the copy must be at least as tall as the window.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Endless scroll with a progress ring</title>
<style>
  body { margin: 0; background: #14100c; color: #fff4e6; font: 500 18px/1.4 system-ui, sans-serif; }
  section { min-height: 150vh; display: grid; place-items: center; }
  section:nth-of-type(2) { background: #21170f; }
  section:nth-of-type(3) { background: #2e1f13; }
  h2 { font-size: clamp(28px, 6vw, 80px); margin: 0; }
  .ring { position: fixed; inset: 0; margin: auto; width: min(70vmin, 640px); pointer-events: none; transform: rotate(-90deg); }
  .ring circle { fill: none; stroke: #ffb454; stroke-width: .4; stroke-dasharray: 1; stroke-dashoffset: 1; }
</style>
<main id="loop">
  <section><h2>One</h2></section>
  <section><h2>Two</h2></section>
  <section><h2>Three</h2></section>
</main>
<svg class="ring" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="49" pathLength="1"/></svg>
<script>
  const loop = document.getElementById('loop');
  const ring = document.querySelector('.ring circle');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let length = 0, lastY = scrollY;

  if (!still) {
    // A copy of the first section sits at the end, so the swap cannot be seen
    const copy = loop.firstElementChild.cloneNode(true);
    copy.setAttribute('aria-hidden', 'true');
    copy.inert = true;
    copy.dataset.copy = '';
    loop.append(copy);
  }
  function measure() {
    const copy = loop.querySelector('[data-copy]');
    length = copy ? copy.offsetTop - loop.offsetTop
                  : document.documentElement.scrollHeight - innerHeight;
  }
  function update() {
    let y = scrollY;
    if (!still && y >= length) {                 // past the end: back to the same spot at the start
      y -= length;
      scrollTo({ top: y, behavior: 'instant' });
    } else if (!still && y <= 0 && lastY > 0) {  // scrolled up past the start: go to the copy
      y = length - 1;
      scrollTo({ top: y, behavior: 'instant' });
    }
    lastY = y;
    ring.style.strokeDashoffset = 1 - Math.min(y / length, 1);
  }
  addEventListener('scroll', update, { passive: true });
  addEventListener('resize', () => { measure(); update(); });
  measure();
  update();
</script>
</html>
```

**Reduced motion (built in).** No copy and no loop. The page ends normally and the ring shows ordinary progress.

**When not to use it.** On any page with a footer, a form or legal links, since visitors could never reach the end. The copy is hidden from screen readers and the keyboard, so keep real links in the original.

## 4. Soft wipe for text

**What it does.** Text appears from left to right behind a wide soft edge, as if light moved over it.

**How it works**

1. Put a mask on the text: solid on the left, clear on the right.
2. Keep the two ends 100% apart, so the soft edge is as wide as the text.
3. Move both ends with one number. At 0% nothing shows; at 200% everything does.
4. Register that number with `@property`. Without it the browser cannot animate it and will jump.

**Key numbers.** **On the site**: the same range, 0 to 200% with a gap of 100%, on headings and sentences. **In the example**: 1.2 s in, 0.5 s out, sentence 0.1 s after its title.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Soft wipe for text</title>
<style>
  @property --wipe { syntax: '<percentage>'; inherits: false; initial-value: 0%; }
  body { margin: 0; background: #f3efe6; color: #1d2b22; font: 500 18px/1.4 system-ui, sans-serif; }
  section { min-height: 110vh; padding: 30vh 8vw 0; box-sizing: border-box; }
  h2 { font-size: clamp(28px, 5vw, 64px); line-height: 1.2; margin: 0 0 .5em; max-width: 9em; }
  p { max-width: 22em; margin: 0; }
  .js .wipe {
    /* solid up to one point, clear 100% further on */
    -webkit-mask-image: linear-gradient(90deg, #000 calc(var(--wipe) - 100%), transparent var(--wipe));
    mask-image: linear-gradient(90deg, #000 calc(var(--wipe) - 100%), transparent var(--wipe));
    transition: --wipe .5s cubic-bezier(.165, .84, .44, 1);
  }
  .js .wipe.in { --wipe: 200%; transition: --wipe 1.2s cubic-bezier(.24, .34, 0, 1); }
  .js .wipe.in + .wipe { transition-delay: .1s; }
  @media (prefers-reduced-motion: reduce) {
    .js .wipe { -webkit-mask-image: none; mask-image: none; transition: none; }
  }
</style>
<script>document.documentElement.classList.add('js')</script>
<section><h2 class="wipe">A short title in two lines</h2><p class="wipe">One plain sentence that follows it.</p></section>
<section><h2 class="wipe">Another title arrives here</h2><p class="wipe">And its own sentence, a moment later.</p></section>
<script>
  const watch = new IntersectionObserver(entries => {
    for (const e of entries) e.target.classList.toggle('in', e.isIntersecting);
  }, { rootMargin: '-15% 0px -15% 0px' });
  document.querySelectorAll('.wipe').forEach(el => watch.observe(el));
</script>
</html>
```

**Reduced motion (built in).** No mask at all: the text is simply there. It is also fully visible if JavaScript fails.

**When not to use it.** On long paragraphs, on buttons, or on every text of a page. People should not have to wait to read.

## 5. Shockwave entrance

**What it does.** A bright ring grows from the object and leaves the screen. Grid lines show only where the ring passes.

**How it works**

1. Draw the ring as a circular gradient whose colour stops are all placed around one number.
2. Animate that number from 0 to 130%, so the ring starts at the centre and ends outside.
3. Lay a line pattern on top and mask it with a second circular gradient that uses the same number.
4. Let the object land in the first 0.9 s, while the ring is still small.

**Key numbers.** **On the site**: drawn in the 3D scene, about one second at its brightest; in the code the whole wave lasts 6 s with `power1.out` (starts fast, then slows down gently). **In the example**: 2.6 s, curve `.215, .61, .355, 1`, line spacing 60 px. The curve starts fast, so the ring has left the screen after a little over 1 s.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shockwave entrance</title>
<style>
  @property --r { syntax: '<percentage>'; inherits: true; initial-value: 0%; }
  body { margin: 0; background: #12060a; color: #fff; font: 500 16px/1.4 system-ui, sans-serif; }
  .stage { position: relative; height: 100svh; overflow: hidden; display: grid; place-items: center; }
  .wave, .grid { position: absolute; inset: 0; opacity: 0; }
  .wave {
    background: radial-gradient(circle at 50% 50%,
      transparent calc(var(--r) - 26%), #7a1230 calc(var(--r) - 16%),
      #ff5a36 calc(var(--r) - 8%), #d9c9bd calc(var(--r) - 2%),
      #ff5a36 calc(var(--r) + 4%), transparent calc(var(--r) + 16%));
  }
  .grid {                                          /* lines that show only where the wave is */
    background: repeating-linear-gradient(60deg, #ffd0a0 0 1px, transparent 1px 60px),
                repeating-linear-gradient(-60deg, #ffd0a0 0 1px, transparent 1px 60px);
    -webkit-mask-image: radial-gradient(circle, transparent calc(var(--r) - 24%), #000 var(--r), transparent calc(var(--r) + 14%));
    mask-image: radial-gradient(circle, transparent calc(var(--r) - 24%), #000 var(--r), transparent calc(var(--r) + 14%));
  }
  .object { position: relative; width: 180px; height: 110px; border-radius: 50px; background: linear-gradient(#ffb199, #6b1a2c); }
  .play .wave { animation: grow 2.6s cubic-bezier(.215, .61, .355, 1) both; }
  .play .grid { animation: grow-faint 2.6s cubic-bezier(.215, .61, .355, 1) both; }
  .play .object { animation: land .9s cubic-bezier(.19, 1, .22, 1) both; }
  @keyframes grow { from { --r: 0%; opacity: 1 } 70% { opacity: .9 } to { --r: 130%; opacity: 0 } }
  @keyframes grow-faint { from { --r: 0%; opacity: .4 } 70% { opacity: .35 } to { --r: 130%; opacity: 0 } }
  @keyframes land { from { transform: translateY(-40px) scale(1.25); opacity: 0 } }
  button { position: absolute; left: 20px; bottom: 20px; font: inherit; padding: 10px 20px; border-radius: 60px; border: 1px solid #fff8; background: #12060a; color: #fff; }
  @media (prefers-reduced-motion: reduce) {
    .play .wave, .play .grid { animation: none; }
    .play .object { animation: fade .4s linear both; }
  }
  @keyframes fade { from { opacity: 0 } }
</style>
<div class="stage" id="stage">
  <div class="wave" aria-hidden="true"></div>
  <div class="grid" aria-hidden="true"></div>
  <div class="object" role="img" aria-label="Placeholder object"></div>
  <button type="button">Play again</button>
</div>
<script>
  const stage = document.getElementById('stage');
  function play() {
    stage.classList.remove('play');
    void stage.offsetWidth;                        // makes the browser start the animation afresh
    stage.classList.add('play');
  }
  stage.querySelector('button').addEventListener('click', play);
  play();
</script>
</html>
```

**Reduced motion (built in).** No ring. The object fades in over 0.4 s.

**When not to use it.** Behind text that must be read at that moment (on the site the ring almost hides a sentence), and never repeated automatically. Large bright flashes can be harmful to some people, so keep it to one slow wave.

## 6. Glass data sheet over a fixed object

**What it does.** The object stays in place. A see-through table scrolls over it and blurs it, so numbers stay readable while the object remains present.

**How it works**

1. Fix the object in the centre.
2. Scroll a panel with a see-through fill, a thin border and `backdrop-filter: blur()`.
3. Leave empty space after the panel, so the object is seen sharp again at the end.
4. Turn the object with one CSS number that the scroll updates, at most once per frame.

**Key numbers.** **On the site**: blur 5 px, fill white 2%, lines white 10%, panel 929 px wide and 20 px from the right, titles 140 px in weight 300, values 54 px in weight 200, notes 10 px. **In the example**: the same proportions, but labels at 12 px so they can be read, and a dark 60% fill in place of white 2%. The site's nearly clear fill only works because its earbud is dark; over a bright object the text disappears.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Glass data sheet over a fixed object</title>
<style>
  * { box-sizing: border-box; }
  body { margin: 0; background: #0d1512; color: #eafff5; font: 500 14px/1.4 system-ui, sans-serif; }
  .object { position: fixed; left: 50%; top: 50%; width: 220px; height: 460px; margin: -230px 0 0 -110px;
    border-radius: 110px; background: linear-gradient(115deg, #b8ffe0, #1b8f68 35%, #0a3a2b);
    transform: rotate(calc(-20deg + var(--p, 0) * 140deg)); }
  .intro { height: 100vh; padding: 32vh 7vw; position: relative; }
  .sheet { position: relative; width: min(65%, 930px); margin: 0 20px 60vh auto;
    background: rgb(13 21 18 / .6); border: 1px solid rgb(255 255 255 / .12);
    -webkit-backdrop-filter: blur(5px); backdrop-filter: blur(5px); }
  h1 { font-size: clamp(28px, 4vw, 54px); margin: 0; }
  h2 { font-weight: 300; font-size: clamp(44px, 9.7vw, 140px); line-height: 1.2; margin: 0; padding: 50px 6%; color: #58e0ac; }
  dl { display: grid; grid-template-columns: 1fr 1fr; margin: 0; }
  dl div { border: solid rgb(255 255 255 / .12); border-width: 1px 1px 0 0; padding: 32px 24px; text-align: center; }
  dl div:nth-child(2n) { border-right: 0; }
  dt { font: 400 12px/1.3 ui-monospace, monospace; text-align: left; }
  dd { margin: 24px 0 8px; font-weight: 200; font-size: clamp(24px, 3.75vw, 54px); font-variant-numeric: tabular-nums; }
  @media (max-width: 767px) { .sheet { width: auto; margin-inline: 20px; } .intro { padding-top: 12vh; } }
  @media (prefers-reduced-motion: reduce) { .object { transform: rotate(-20deg); } }
  @media (prefers-reduced-transparency: reduce) { .sheet { background: #12201b; backdrop-filter: none; -webkit-backdrop-filter: none; } }
</style>
<div class="object" aria-hidden="true"></div>
<div class="intro"><h1>Data sheet</h1></div>
<div class="sheet">
  <h2>Size</h2>
  <dl><div><dt>Length</dt><dd>12.4 cm</dd></div><div><dt>Width</dt><dd>6.0 cm</dd></div>
      <div><dt>Height</dt><dd>3.1 cm</dd></div><div><dt>Weight</dt><dd>85 g</dd></div></dl>
  <h2>Power</h2>
  <dl><div><dt>Battery</dt><dd>18 h</dd></div><div><dt>Charge</dt><dd>40 min</dd></div></dl>
</div>
<script>
  let waiting = false;
  function update() {
    const max = document.documentElement.scrollHeight - innerHeight;
    document.documentElement.style.setProperty('--p', (scrollY / max).toFixed(4));
    waiting = false;
  }
  addEventListener('scroll', () => {
    if (!waiting) { waiting = true; requestAnimationFrame(update); }
  }, { passive: true });
  update();
</script>
</html>
```

**Reduced motion (built in).** The object keeps one angle. People who ask for less transparency get a solid panel.

**When not to use it.** Over bright or busy pictures, where thin text loses contrast. Check contrast at the brightest spot the panel passes. Several large blurred areas also slow down weaker phones.

## 7. Loader that shows real progress

**What it does.** Discs grow and a three-digit counter climbs while files load. It closes as soon as everything is ready.

**How it works**

1. Collect the things you wait for as a list of promises (a promise is a task that reports when it is finished).
2. Each finished task adds its share to the real progress.
3. The shown number climbs towards the real one, a small step per frame, and never passes it.
4. Close at 100%. Also close after a fixed time, so one failed file cannot lock the page.

**Key numbers.** **On the site**: six discs, counter from [ 000 ] to [ 100 ], and over 6 s even with stored files. **In the example**: 2% per frame at most, so about 0.8 s minimum on a 60 Hz screen, and a 6 s safety limit.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Loader that shows real progress</title>
<style>
  body { margin: 0; min-height: 100vh; background: #17120b; color: #fff3dc; font: 500 18px/1.4 system-ui, sans-serif; }
  main { padding: 30vh 8vw; }
  .loader { position: fixed; inset: 0; display: grid; place-items: center; background: #17120b; perspective: 900px; transition: opacity .6s, visibility 0s .6s; }
  .loader.done { opacity: 0; visibility: hidden; }
  .disc { grid-area: 1 / 1; width: 60vmin; max-width: 500px; aspect-ratio: 1; border-radius: 50%;
    box-sizing: border-box; border: 1px solid rgb(255 180 80 / .28); background: rgb(255 180 80 / .05);
    transform: scale(0); transition: transform .7s cubic-bezier(.2, .7, .2, 1); }
  .count { position: absolute; right: 20px; bottom: 20px; font: 400 14px/1 ui-monospace, monospace; }
  @media (prefers-reduced-motion: reduce) { .disc { display: none; } .count { position: static; grid-area: 1 / 1; } }
</style>
<main><h1>The page</h1><p>Placeholder content.</p></main>
<div class="loader" id="loader" role="status" aria-label="Loading"><span class="count" aria-hidden="true">[ 000 ]</span></div>
<script>
  // Replace these with your real jobs: fetch(), image.decode(), document.fonts.ready
  const jobs = [300, 700, 900, 1400, 1800].map(ms => new Promise(done => setTimeout(done, ms)));

  const loader = document.getElementById('loader');
  const count = loader.querySelector('.count');
  const discs = Array.from({ length: 6 }, (_, i) => {
    const d = document.createElement('div');
    d.className = 'disc';
    d.style.transitionDelay = i * 0.05 + 's';
    loader.append(d);
    return d;
  });
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let real = 0, shown = 0, closed = false;
  jobs.forEach(job => job.catch(() => {}).then(() => { real += 1 / jobs.length; }));

  function frame() {
    if (closed) return;
    shown = still ? real : Math.min(real, shown + 0.02);   // counts up, never ahead of the truth
    count.textContent = `[ ${String(Math.round(shown * 100)).padStart(3, '0')} ]`;
    discs.forEach((d, i) => { d.style.transform = `scale(${shown * (1 - i / 6)})`; });
    if (shown > 0.999) return close();
    requestAnimationFrame(frame);
  }
  function close() {
    if (closed) return;
    closed = true;
    loader.classList.add('done');
    setTimeout(() => loader.remove(), 700);
  }
  setTimeout(close, 6000);                                  // never trap the visitor
  requestAnimationFrame(frame);
</script>
</html>
```

**Reduced motion (built in).** No discs. Only the counter is shown, and it follows real progress directly.

**When not to use it.** On text pages. If the first screen can show within a second or two, show it. Never add waiting time to display the animation.

## 8. Sound that waits for permission

**What it does.** A small label follows the pointer and says the sound is off. A button starts it, and resting on a card muffles it.

**How it works**

1. Create nothing until the visitor presses the button. Browsers block sound before that anyway.
2. Pass the sound through a low-pass filter, which removes high tones, then through a volume control.
3. Change both values gradually, so there are no clicks.
4. Let the label cover 12% of the distance to the pointer per frame, which makes it trail.
5. Pause the sound when the visitor leaves the tab.

**Key numbers.** **On the site**: two loops and five short effects, about 2,335 KB, loaded before permission. **In the example**: three generated tones and no files; filter from 8,000 to 400 Hz; glide 0.15 s. Only the button starts the sound, while on the site any first click did.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sound that waits for permission</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-items: center; background: #0e0b16; color: #f1ecff; font: 500 16px/1.4 system-ui, sans-serif; }
  .hint { position: fixed; left: 0; top: 0; pointer-events: none; font: 400 13px/1 ui-monospace, monospace; opacity: 0; transition: opacity .35s; }
  .hint.show { opacity: 1; }
  .card { margin: 20px; padding: 60px clamp(24px, 6vw, 80px); border: 1px solid #f1ecff40; border-radius: 16px; }
  .sound { position: fixed; right: 20px; top: 20px; display: flex; gap: 10px; align-items: center; padding: 10px 16px; border-radius: 60px; border: 1px solid #f1ecff60; background: none; color: inherit; font: inherit; }
  .sound path { fill: none; stroke: currentColor; stroke-width: 2; transition: d .4s cubic-bezier(.23, 1, .32, 1); }
  .sound[aria-pressed=true] path { d: path('M0 6 Q6 -4 12 6 T24 6'); }
</style>
<button class="sound" type="button" aria-pressed="false">Sound
  <svg width="24" height="12" aria-hidden="true"><path d="M0 6 Q6 6 12 6 T24 6"/></svg></button>
<div class="card" id="card">Rest the pointer here to muffle the sound</div>
<div class="hint" id="hint" aria-hidden="true">[ sound is off ]</div>
<script>
  const button = document.querySelector('.sound');
  const hint = document.getElementById('hint');
  const card = document.getElementById('card');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let ctx, volume, filter;

  function build() {                                // runs only after a click
    ctx = new AudioContext();
    volume = new GainNode(ctx, { gain: 0 });
    filter = new BiquadFilterNode(ctx, { type: 'lowpass', frequency: 8000 });
    filter.connect(volume).connect(ctx.destination);
    for (const hz of [110, 165, 220]) {             // a quiet chord in place of a music file
      const tone = new OscillatorNode(ctx, { type: 'sawtooth', frequency: hz });
      tone.connect(new GainNode(ctx, { gain: 0.05 })).connect(filter);
      tone.start();
    }
  }
  const glide = (param, value) => param.setTargetAtTime(value, ctx.currentTime, 0.15);

  button.addEventListener('click', () => {
    if (!ctx) build();
    ctx.resume();
    const on = button.getAttribute('aria-pressed') !== 'true';
    button.setAttribute('aria-pressed', on);
    glide(volume.gain, on ? 0.5 : 0);
    hint.classList.remove('show');
  });
  card.addEventListener('pointerenter', () => ctx && glide(filter.frequency, 400));
  card.addEventListener('pointerleave', () => ctx && glide(filter.frequency, 8000));
  document.addEventListener('visibilitychange', () => {
    if (ctx) document.hidden ? ctx.suspend() : ctx.resume();
  });

  // The label trails the mouse until sound has been switched on once
  if (matchMedia('(hover: hover)').matches && !still) {
    let x = 0, y = 0, px = 0, py = 0;
    addEventListener('pointermove', e => {
      x = e.clientX; y = e.clientY;
      if (!ctx) hint.classList.add('show');
    });
    (function follow() {
      px += (x - px) * 0.12;
      py += (y - py) * 0.12;
      hint.style.transform = `translate(${px + 16}px, ${py + 16}px)`;
      if (!ctx) requestAnimationFrame(follow);
    })();
  }
</script>
</html>
```

**Reduced motion (built in).** The label does not follow the pointer. The button works the same, and the muffling stays because it is not movement.

**When not to use it.** On shops, documents and anything opened at work. Never make sound the only way to learn something. Touch screens get the button but no label and no muffling.

## If you combine them

- Pick one main effect per page. Effect 1 is the subject; 2, 4 and 6 support it.
- Run everything from one animation loop. Several separate loops compete for the same frame.
- Test on a mid-range phone before adding the next effect.
- Build the reduced-motion version first. It shows whether the page still makes sense without the movement.
