# Dropbox Brand: seven effects rebuilt

Site studied: https://brand.dropbox.com. The examples are new code with placeholder words and shapes. Nothing is copied from the site.

**To try one:** save the code as an `.html` file and open it. No library is needed.

**Tested.** All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

Terms used below:

- **Reduced motion**: a system setting for people who are made unwell by movement. CSS and JavaScript can both read it.
- **Easing**: how speed changes during a movement.
- **`requestAnimationFrame`**: asks the browser to run code just before the next screen update. The scroll examples use it so they draw at most once per frame.

| No. | Effect | Seen on | Needs JavaScript |
|---|---|---|---|
| 1 | Tiles that assemble round a shrinking card | Home | Yes |
| 2 | An opening drawn with construction lines | Inner pages | No |
| 3 | A sentence that fills in as you scroll | Color, Motion | Yes |
| 4 | Colour cards that rise under the pointer | Color | Yes |
| 5 | A curve editor you can feel | Motion | Yes |
| 6 | A menu button that squashes and travels | Inner pages | Yes |
| 7 | A picture wipe that recolours the heading | Imagery | Yes |

## 1. Tiles that assemble round a shrinking card

**What it does.** On the Home page a large card shrinks to a small square while eight coloured tiles fly in and lock round it. The result is the site's menu.

**How it works**

1. Make a tall section. Inside it, a stage with `position: sticky` stays on screen while the section scrolls past.
2. Turn the scroll position into a number from 0 to 1.
3. Bend that number so little happens at first and most happens late.
4. Give each tile a direction. Push it out by that direction times the distance still to go.
5. Shrink the card with the same number.

**Key numbers**

- Scroll distance on the site: 1800 px at a 900 px tall window. The example uses two window heights.
- Tiles go from 2x to 1x size. Gap: 10 px. Final square: 90 px.
- Curve on the site: `cubic-bezier(1,.25,.85,1)`. The example squares the number instead, which is simpler and less extreme.

**Code**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Mosaic</title>
<style>
  body { margin: 0; font-family: system-ui, sans-serif; background: #fff; }
  .scene { height: 300vh; }
  .stage { position: sticky; top: 0; height: 100vh; overflow: hidden; }
  .grid { position: absolute; inset: 0; display: grid; gap: 10px;
          grid-template: repeat(3, 1fr) / repeat(3, 1fr); }
  .grid a { display: grid; place-items: end start; padding: 16px; color: #111;
            font-size: 1.4rem; text-decoration: none; will-change: transform; }
  .grid a:focus-visible { outline: 4px solid #111; outline-offset: -8px; }
  .card { position: absolute; inset: 0; margin: auto; display: grid;
          place-items: center; background: #3a2bd8; color: #fff;
          overflow: hidden; pointer-events: none; }
  .card p { width: min(320px, 56vw); font-size: 2rem; text-align: center; }
</style>
<main>
  <h1 style="padding:16px">Studio handbook</h1>
  <section class="scene">
    <div class="stage">
      <nav class="grid" aria-label="Chapters">
        <a href="#1" style="background:#ffd166">Shape</a>
        <a href="#2" style="background:#ef8354">Sound</a>
        <a href="#3" style="background:#9bd1e5">Paper</a>
        <a href="#4" style="background:#b8e0b0">Light</a>
        <span></span>
        <a href="#5" style="background:#f4b6c2">Grid</a>
        <a href="#6" style="background:#cdb4f6">Ink</a>
        <a href="#7" style="background:#e9e3d5">Pace</a>
        <a href="#8" style="background:#8fd3c1">Words</a>
      </nav>
      <div class="card"><p>Eight parts, one system</p></div>
    </div>
  </section>
</main>
<script>
  const scene = document.querySelector('.scene');
  const card = document.querySelector('.card');
  const text = card.querySelector('p');
  const tiles = [...document.querySelectorAll('.grid a')];
  // Direction each tile comes from: left/right, up/down.
  const from = [[-1,-1],[0,-1],[1,-1],[-1,0],[1,0],[-1,1],[0,1],[1,1]];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = n => Math.min(1, Math.max(0, n));
  let queued = false;

  function draw() {
    queued = false;
    const room = scene.offsetHeight - innerHeight;
    const raw = clamp(-scene.getBoundingClientRect().top / room);
    const p = calm.matches ? 1 : raw * raw;   // slow start, fast finish
    tiles.forEach((tile, i) => {
      const [x, y] = from[i];
      const away = 1 - p, far = away * 0.7;
      tile.style.transform =
        `translate(${x * far * innerWidth}px, ${y * far * innerHeight}px) scale(${1 + away})`;
    });
    const big = Math.min(500, innerWidth - 64, innerHeight - 64);
    const shrink = clamp((p - 0.3) / 0.7);
    const size = big + (90 - big) * shrink;
    card.style.width = card.style.height = size + 'px';
    text.style.opacity = 1 - clamp(shrink * 3);
  }
  function ask() {
    if (!queued) { queued = true; requestAnimationFrame(draw); }
  }
  function setup() {
    scene.style.height = calm.matches ? '100vh' : '300vh';
    draw();
  }
  // A keyboard user who tabs to a tile is taken to the finished mosaic.
  scene.addEventListener('focusin', () => {
    const end = scene.offsetTop + scene.offsetHeight - innerHeight;
    if (scrollY < end) scrollTo(0, end);
  });
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  calm.addEventListener('change', setup);
  setup();
</script>
</html>
```

**Reduced motion.** The scene drops to one window height and shows the finished mosaic at once. This is already in the code.

**When not to use it.** When visitors come for one fact and need the menu straight away. The original leaves keyboard users with nothing to reach until the end. The example fixes that: tabbing to a tile jumps to the finished state.

## 2. An opening drawn with construction lines

**What it does.** Inner pages open with thin lines drawing across the screen. Objects then fade up, and a shape is traced before it fills.

**How it works**

1. Place 1 px lines and grow each from zero length with `scaleX` or `scaleY`.
2. Start them bright, then settle to a quiet colour.
3. Give each line and object its own delay through a CSS variable.
4. For the traced shape, set `pathLength="1"` so its outline counts as one unit, then animate the dash offset from 1 to 0.

**Key numbers**

- Lines: 0.7 s, `cubic-bezier(.6,0,.6,1)`, 200 ms apart. Vertical lines start 100 ms later.
- Colour change: 0.3 s, starting 0.4 s after the line.
- Objects: from 90% size, first at 160 ms.
- Outline on the Logo page: 1 s.

**Code**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Line opening</title>
<style>
  body { margin: 0; font-family: system-ui, sans-serif; }
  .hero { position: relative; height: 100vh; overflow: hidden;
          background: #17201c; color: #fff; }
  h1 { position: absolute; left: 12vw; top: 40vh; margin: 0; font-size: 12vw; }
  .line { position: absolute; background: #4d6b5f; }
  .h { left: 0; width: 100%; height: 1px; transform-origin: left; }
  .v { top: 0; height: 100%; width: 1px; transform-origin: top; }
  .h { animation-name: colour, growX; }
  .v { animation-name: colour, growY; }
  .line { animation-duration: .3s, .7s;
          animation-timing-function: ease-in-out, cubic-bezier(.6,0,.6,1);
          animation-delay: calc(var(--wait) + .4s), var(--wait);
          animation-fill-mode: backwards; }
  .thing { position: absolute;
           animation: arrive .7s cubic-bezier(.6,0,.6,1) var(--wait) backwards; }
  .shape { fill: #f2b84b; stroke: #f2b84b; stroke-width: 2;
           stroke-dasharray: 1; stroke-dashoffset: 0;
           animation: trace 1s ease-in-out, fillIn .4s linear 1s backwards; }
  @keyframes growX { from { transform: scaleX(0); } }
  @keyframes growY { from { transform: scaleY(0); } }
  @keyframes colour { from { background: #fff; } }
  @keyframes arrive { from { opacity: 0; transform: scale(.9); } }
  @keyframes trace { from { stroke-dashoffset: 1; } }
  @keyframes fillIn { from { fill: transparent; } }
  @media (prefers-reduced-motion: reduce) {
    .line, .thing, .shape { animation: none; }
  }
</style>
<header class="hero">
  <i class="line h" style="top:38vh; --wait:0s"></i>
  <i class="line h" style="top:66vh; --wait:.2s"></i>
  <i class="line v" style="left:12vw; --wait:.1s"></i>
  <i class="line v" style="left:78vw; --wait:.3s"></i>
  <h1>Shape</h1>
  <svg class="thing" style="right:6vw; top:10vh; --wait:.16s" width="180"
       viewBox="0 0 100 100" aria-hidden="true">
    <path class="shape" pathLength="1" d="M50 5 L95 85 L5 85 Z"/>
  </svg>
</header>
</html>
```

**Reduced motion.** All animations are removed. The finished picture is there from the start. This is already in the code.

**When not to use it.** On pages people open many times a day. Keep the title visible from the first frame, as most of the site's pages do.

## 3. A sentence that fills in as you scroll

**What it does.** On Color, a pinned sentence turns from outline to solid, word by word, while the background steps through dark colours.

**How it works**

1. Wrap each word in a `span`.
2. Draw the word as an outline with see-through letters.
3. Put a colour behind each word and clip it to the letter shapes.
4. Widen that colour with scroll. Longer words get more scroll, so the pace feels even.
5. Change the background at set points, using a short transition.

**Key numbers**

- Four background stages on the site: off-white, green, brown, purple.
- Background transition in the example: 0.4 s (my choice).
- Codes on the site: `#061E16`, `#2D1202` and `#2B0E28`, with lime, orange and lavender text.
- The original can skip its last colour on a fast scroll. In our tests it did not appear at desktop and phone width, but did at tablet and wide sizes. The example sets the colour on every update, including at 0 and 1.

**Code**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Sentence fill</title>
<style>
  body { margin: 0; font-family: system-ui, sans-serif; }
  .scene { height: 400vh; background: var(--bg, #f3efe6); color: var(--ink, #1d1d1b);
           transition: background-color .4s, color .4s; }
  .pin { position: sticky; top: 0; height: 100vh; display: grid; place-items: center; }
  h2 { max-width: 12em; margin: 0; padding: 0 6vw; font-size: clamp(2rem, 6vw, 5rem);
       line-height: 1.1; }
  .word { --fill: 0%; display: inline-block; color: transparent;
          background: linear-gradient(90deg, var(--ink, #1d1d1b) 0 0) no-repeat
                      0 0 / var(--fill) 100%;
          -webkit-background-clip: text; background-clip: text;
          -webkit-text-stroke: 1px var(--ink, #1d1d1b); }
</style>
<main>
  <section class="scene">
    <div class="pin">
      <h2>Good tools leave plenty of room for the people using them</h2>
    </div>
  </section>
  <section style="height:60vh; padding:6vw">Next section</section>
</main>
<script>
  const scene = document.querySelector('.scene');
  const heading = scene.querySelector('h2');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const steps = [['#f3efe6', '#1d1d1b'], ['#10281f', '#a9e5b9'],
                 ['#33160a', '#ffb27a'], ['#2a1233', '#e0b3ff']];
  const clamp = n => Math.min(1, Math.max(0, n));

  // Wrap words in spans. The spaces stay, so it still reads as one sentence.
  const words = heading.textContent.trim().split(/\s+/);
  heading.textContent = '';
  const spans = words.map((word, i) => {
    const span = document.createElement('span');
    span.className = 'word';
    span.textContent = word;
    heading.append(span, i < words.length - 1 ? ' ' : '');
    return span;
  });
  const total = words.join('').length;
  let queued = false;

  function draw() {
    queued = false;
    const room = Math.max(1, scene.offsetHeight - innerHeight);
    const p = calm.matches ? 1 : clamp(-scene.getBoundingClientRect().top / room);
    let done = clamp(p / 0.9) * total;          // last 10% is time to read
    spans.forEach((span, i) => {
      span.style.setProperty('--fill', clamp(done / words[i].length) * 100 + '%');
      done -= words[i].length;
    });
    // Always set the colour, even at 0 and 1, so a fast scroll cannot skip it.
    const n = calm.matches ? 0 : Math.min(steps.length - 1, Math.floor(p * steps.length));
    scene.style.setProperty('--bg', steps[n][0]);
    scene.style.setProperty('--ink', steps[n][1]);
  }
  function ask() { if (!queued) { queued = true; requestAnimationFrame(draw); } }
  function setup() { scene.style.height = calm.matches ? '100vh' : '400vh'; draw(); }
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  calm.addEventListener('change', setup);
  setup();
</script>
</html>
```

**Reduced motion.** The sentence is solid from the start, the background stays light and the extra scroll length is removed. This is already in the code.

**When not to use it.** For text people must read quickly, or for more than one or two sentences on a page. Some fonts show overlapping lines inside outlined letters; use a faded colour there instead.

## 4. Colour cards that rise under the pointer

**What it does.** Overlapping colour cards lift and tilt near the pointer. The nearest shows its name, and a click copies its code.

**How it works**

1. Let cards overlap by giving each list item less width than its card.
2. Measure how far the pointer is from the middle of each item.
3. Turn that distance into a lift from 0 to 1 with a cosine, which gives a smooth hill.
4. Pass the lift to CSS as a variable. CSS does the easing.
5. Copy on click and announce it in a `role="status"` line, which screen readers read aloud.

**Key numbers**

- Rise: up to 50% of card height. Tilt: up to 1.5 degrees, or 0.75 on the row of three large cards.
- Reach on the site: a hill 0.2 of the row's width across on the two long rows, 0.5 on the short one, so half of that on each side of the pointer. The example reaches 0.2 on each side, which lifts more neighbours.
- Movement: 0.4 s, `cubic-bezier(.15,.5,.05,1)`.
- Message stays for 2 s.
- A fault to avoid: on the site the label follows the pointer's sideways position, but the click copies the card that was hit. In one of five test clicks the label named one colour and another was copied. The example names the colour it really copied.

**Code**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Colour cards</title>
<style>
  body { margin: 0; font-family: system-ui, sans-serif; }
  .row { display: flex; list-style: none; margin: 30vh 150px 0 6vw; padding: 0;
         overflow: visible; }
  .row li { flex: 1 1 0; min-width: 0; }
  .chip { position: relative; display: block; width: 150px; height: 200px; padding: 12px;
          border: 0; border-radius: 6px 6px 0 0; text-align: left; font: inherit;
          background: var(--c); color: var(--t); cursor: pointer;
          transform: translateY(calc(var(--lift, 0) * -50%))
                     rotate(calc(var(--lift, 0) * -1.5deg));
          transition: transform .4s cubic-bezier(.15,.5,.05,1); }
  .chip span { opacity: 0; transition: opacity .15s; }
  /* Keeps the raised card clickable down to where it started. */
  .chip::after { content: ''; position: absolute; inset: 0 0 -60%; }
  .chip.on { z-index: 1; }
  .chip.on span { opacity: 1; }
  .chip:focus-visible { outline: 3px solid var(--t); outline-offset: -8px; }
  @media (max-width: 700px) {
    .row { overflow-x: auto; gap: 12px; margin: 10vh 0 0 6vw; }
    .row li { flex: 0 0 150px; }
    .chip { transform: none; }          /* a scrolling row would cut off raised cards */
    .chip::after { content: none; }
    .chip span { opacity: 1; }
  }
  @media (prefers-reduced-motion: reduce) {
    .chip { transform: none; transition: none; }
    .chip::after { content: none; }
    .chip span { opacity: 1; transition: none; }
    .row { flex-wrap: wrap; gap: 12px; margin-top: 10vh; }
    .row li { flex: 0 0 150px; }
  }
</style>
<main>
  <ul class="row"></ul>
  <p role="status" style="padding:6vw"></p>
</main>
<script>
  const colours = [['Clay','#b5523b'],['Rust','#d9733f'],['Sand','#e8c07d'],
    ['Moss','#6f8f4e'],['Pine','#24523f'],['Lake','#2f7f93'],['Dusk','#4a4e8f'],
    ['Plum','#7a3b69'],['Rose','#d9849b'],['Ink','#22242b']];
  const pale = ['#e8c07d', '#d9849b', '#d9733f'];
  const row = document.querySelector('.row');
  const status = document.querySelector('[role=status]');

  const chips = colours.map(([name, hex]) => {
    const li = document.createElement('li');
    const chip = document.createElement('button');
    const label = document.createElement('span');
    chip.className = 'chip';
    chip.type = 'button';
    chip.setAttribute('aria-label', `Copy ${name}, ${hex}`);
    chip.style.setProperty('--c', hex);
    chip.style.setProperty('--t', pale.includes(hex) ? '#111' : '#fff');
    label.textContent = `${name} ${hex}`;
    chip.append(label);
    li.append(chip);
    row.append(li);
    chip.addEventListener('focus', () => {
      if (chip.matches(':focus-visible')) lift(centre(chip));
    });
    chip.addEventListener('blur', () => { if (!row.matches(':hover')) lift(null); });
    chip.addEventListener('click', () => copy(name, hex));
    return chip;
  });
  // Measure the list item, not the chip: the item never moves.
  const centre = chip => {
    const box = chip.parentElement.getBoundingClientRect();
    return box.left + box.width / 2;
  };
  function lift(x) {
    const reach = row.offsetWidth * 0.2;
    let best = null, bestGap = Infinity;
    chips.forEach(chip => {
      const gap = x === null ? Infinity : Math.abs(centre(chip) - x);
      const near = gap < reach ? (1 + Math.cos(Math.PI * gap / reach)) / 2 : 0;
      chip.style.setProperty('--lift', near.toFixed(3));
      if (gap < bestGap) { bestGap = gap; best = chip; }
    });
    chips.forEach(chip => chip.classList.toggle('on', chip === best));
  }
  let timer;
  async function copy(name, hex) {
    clearTimeout(timer);     // an earlier message must not wipe this one
    try {
      await navigator.clipboard.writeText(hex);
      status.textContent = `Copied ${name}, ${hex}`;
    } catch {
      status.textContent = `Copy did not work. The code is ${hex}`;
    }
    timer = setTimeout(() => { status.textContent = ''; }, 2000);
  }
  row.addEventListener('pointermove', e => { if (e.pointerType === 'mouse') lift(e.clientX); });
  row.addEventListener('pointerleave', () => lift(null));
</script>
</html>
```

**Reduced motion.** Cards sit in a plain wrapped grid with every name visible. Nothing lifts. This is already in the code.

**When not to use it.** When people need to compare colours side by side, since overlap hides most of each card. On narrow screens the example becomes a swipe row.

## 5. A curve editor you can feel

**What it does.** On Motion, visitors drag two handles to shape an easing curve. Letting go sends a paper plane across the screen with that curve.

**How it works**

1. Draw a 100 by 100 box in SVG with a curve and two handles.
2. Turn the pointer position into box coordinates.
3. Limit the sideways value to 0 to 1, because CSS rejects anything else.
4. Write the four numbers as `cubic-bezier(...)`.
5. Play a shape with the same text as its easing.

**Key numbers**

- Starting curve on the site: `(.65,0,.45,1)`.
- Flight on the site: 3 s. The example uses 1.2 s so changes are quicker to compare.
- Arrow keys move a handle by 0.05 (my addition).

**Code**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Curve editor</title>
<style>
  body { margin: 6vw; font-family: system-ui, sans-serif; overflow-x: hidden; }
  svg { width: min(320px, 80vw); overflow: visible; touch-action: none; display: block; }
  .curve { fill: none; stroke: #1d1d1b; stroke-width: 2; }
  .arm { stroke: #c2410c; }
  .knob { fill: #c2410c; cursor: grab; }
  .knob:focus { outline: 0; }      /* no ring while dragging */
  .knob:focus-visible { outline: 3px solid #1d1d1b; outline-offset: 3px; }
  .ball { width: 48px; height: 48px; margin: 24px 0; border-radius: 50%; background: #c2410c; }
</style>
<main>
  <h1>Shape a movement</h1>
  <svg viewBox="0 -20 100 140" role="group" aria-label="Curve editor">
    <rect width="100" height="100" fill="#f3efe6"/>
    <path class="curve"/>
    <line class="arm" x1="0" y1="100"/><line class="arm" x1="100" y1="0"/>
    <circle class="knob" r="5" tabindex="0" role="button"
            aria-label="Start handle. Use the arrow keys."/>
    <circle class="knob" r="5" tabindex="0" role="button"
            aria-label="End handle. Use the arrow keys."/>
  </svg>
  <p><output></output></p>
  <button type="button">Play</button>
  <div class="ball"></div>
</main>
<script>
  const svg = document.querySelector('svg');
  const knobs = [...document.querySelectorAll('.knob')];
  const arms = [...document.querySelectorAll('.arm')];
  const curve = document.querySelector('.curve');
  const output = document.querySelector('output');
  const ball = document.querySelector('.ball');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const points = [{ x: .65, y: 0 }, { x: .45, y: 1 }];
  const clamp = (n, a, b) => Math.min(b, Math.max(a, n));
  const css = () => 'cubic-bezier(' +
    points.flatMap(p => [p.x, p.y]).map(n => +n.toFixed(2)).join(', ') + ')';

  function draw() {
    const [a, b] = points.map(p => ({ x: p.x * 100, y: 100 - p.y * 100 }));
    curve.setAttribute('d', `M0 100 C${a.x} ${a.y} ${b.x} ${b.y} 100 0`);
    [a, b].forEach((p, i) => {
      knobs[i].setAttribute('cx', p.x); knobs[i].setAttribute('cy', p.y);
      arms[i].setAttribute('x2', p.x);  arms[i].setAttribute('y2', p.y);
    });
    output.textContent = css();
  }
  function move(i, x, y) {
    points[i] = { x: clamp(x, 0, 1), y: clamp(y, -.2, 1.2) };  // x must stay in 0 to 1
    draw();
  }
  function play() {
    ball.getAnimations().forEach(a => a.cancel());
    const far = Math.max(0, document.querySelector('main').clientWidth - 48);
    const frames = calm.matches
      ? [{ opacity: .2 }, { opacity: 1 }]
      : [{ transform: 'none' }, { transform: `translateX(${far}px)` }];
    ball.animate(frames, { duration: 1200, easing: css() });
  }
  knobs.forEach((knob, i) => {
    knob.addEventListener('pointerdown', e => knob.setPointerCapture(e.pointerId));
    knob.addEventListener('pointermove', e => {
      if (!knob.hasPointerCapture(e.pointerId)) return;
      const spot = new DOMPoint(e.clientX, e.clientY)
        .matrixTransform(svg.getScreenCTM().inverse());
      move(i, spot.x / 100, 1 - spot.y / 100);
    });
    knob.addEventListener('pointerup', play);
    knob.addEventListener('keydown', e => {
      const step = { ArrowLeft: [-.05, 0], ArrowRight: [.05, 0],
                     ArrowUp: [0, .05], ArrowDown: [0, -.05] }[e.key];
      if (!step) return;
      e.preventDefault();
      move(i, points[i].x + step[0], points[i].y + step[1]);
    });
  });
  document.querySelector('button').addEventListener('click', play);
  draw();
</script>
</html>
```

**Reduced motion.** The ball fades in place instead of crossing the screen. The editor still works. This is already in the code.

**When not to use it.** Where visitors do not care about animation settings. It suits documentation and teaching pages. The original responds to a mouse only; the example uses pointer events, so touch works too.

## 6. A menu button that squashes and travels

**What it does.** The menu button jumps from the left edge to the centre, stretching as it goes, while large tiles slide in round it.

**How it works**

1. Move the button with `transform`.
2. Squash it with the separate `scale` property, so the two movements do not overwrite each other.
3. Park each tile outside its own corner, then remove that offset.
4. Use `inert` to switch off whichever layer is hidden, so the keyboard cannot land there.
5. Keep focus on the button when opening and closing.

**Key numbers**

- Tiles and button: 0.5 s, `cubic-bezier(.6,0,0,1)`.
- Button size: 90 px. Widest stretch on the site: about 2x wide and 0.7x tall.
- The squash duration on the site was not measured. The example uses 0.5 s.

**Code**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Travelling menu button</title>
<style>
  :root { --swoop: cubic-bezier(.6,0,0,1); }
  body { margin: 0; font-family: system-ui, sans-serif; }
  main { min-height: 150vh; padding: 10vh 10vw 10vh 120px; }
  .toggle { position: fixed; z-index: 2; left: 0; top: calc(50vh - 45px);
            width: 90px; height: 90px; border: 0; background: #3a2bd8; color: #fff;
            font: inherit; cursor: pointer; transition: transform .5s var(--swoop); }
  .toggle b { display: block; font-weight: 600; }
  .toggle:focus-visible { outline: 3px solid #fff; outline-offset: -8px; }
  .open .toggle { transform: translateX(calc(50vw - 45px)); }
  .menu { position: fixed; z-index: 1; inset: 0; display: grid; gap: 10px;
          grid-template-columns: 1fr 1fr; visibility: hidden;
          transition: visibility 0s .5s; }
  .menu a { display: grid; place-items: center; background: var(--c); color: #111;
            font-size: 2rem; text-decoration: none; transform: translate(var(--from));
            transition: transform .5s var(--swoop); }
  .menu a:hover, .menu a:focus-visible { background: #111; color: #fff; outline: 0; }
  .open .menu { visibility: visible; transition-delay: 0s; }
  .open .menu a { transform: none; }
  @media (prefers-reduced-motion: reduce) {
    .toggle, .menu, .menu a { transition: none; }
  }
</style>
<button class="toggle" type="button" aria-expanded="false" aria-controls="menu"><b>Menu</b></button>
<nav class="menu" id="menu" aria-label="Main" inert>
  <a href="#a" style="--c:#ffd166; --from:-100%,-100%">Shape</a>
  <a href="#b" style="--c:#ef8354; --from:100%,-100%">Sound</a>
  <a href="#c" style="--c:#9bd1e5; --from:-100%,100%">Paper</a>
  <a href="#d" style="--c:#b8e0b0; --from:100%,100%">Light</a>
</nav>
<main>
  <h1>Page title</h1>
  <p>Placeholder text with <a href="#x">a link</a>.</p>
</main>
<script>
  const root = document.documentElement;
  const button = document.querySelector('.toggle');
  const label = button.querySelector('b');
  const menu = document.querySelector('.menu');
  const main = document.querySelector('main');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');

  function setMenu(open) {
    root.classList.toggle('open', open);
    button.setAttribute('aria-expanded', open);
    label.textContent = open ? 'Close' : 'Menu';
    menu.inert = !open;      // closed: links cannot be reached
    main.inert = open;       // open: the page behind cannot be reached
    document.body.style.overflow = open ? 'hidden' : '';
    if (!calm.matches) {
      // "scale" is separate from "transform", so squash and travel do not clash.
      button.animate(
        { scale: ['1 1', '1.9 .7', '1.2 .9', '1 1'], offset: [0, .25, .6, 1] },
        { duration: 500, easing: 'ease-out' });
    }
    button.focus();
  }
  const isOpen = () => root.classList.contains('open');
  button.addEventListener('click', () => setMenu(!isOpen()));
  addEventListener('keydown', e => { if (e.key === 'Escape' && isOpen()) setMenu(false); });
  menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
</script>
</html>
```

**Reduced motion.** The menu appears at once, with no squash and no travel. This is already in the code.

**When not to use it.** On sites with two or three links, where a plain visible menu is faster. Avoid the site's habit of opening the menu when someone scrolls past the end of the page.

## 7. A picture wipe that recolours the heading

**What it does.** On Imagery, a photo slides in behind a pinned heading. The letters switch from black to white exactly at the photo's edge.

**How it works**

1. Stack two identical layers: black text on white, and white text on the picture.
2. Clip the top layer with `clip-path`.
3. Open the clip as the visitor scrolls. The text never moves; only the visible part changes.
4. Hide the second copy from screen readers with `aria-hidden`.

**Key numbers**

- Easing on the site: fifth power, slow at both ends, tied to scroll.
- Left to right on wide screens and tablets. Below 768 px the photo rises from the bottom edge upwards instead.
- The wipe starts when the section's top has passed 40% of the window height.
- Phone switch in the example: 700 px (my choice).

**Code**

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Picture wipe</title>
<style>
  body { margin: 0; font-family: system-ui, sans-serif; }
  .scene { height: 300vh; }
  .pin { position: sticky; top: 0; height: 100vh; overflow: hidden; background: #fff; }
  .layer { position: absolute; inset: 0; display: grid; align-items: center; padding: 0 10vw; }
  .layer > * { max-width: 11em; margin: 0; font-size: clamp(2rem, 6vw, 5rem);
               font-weight: 700; line-height: 1.1; }
  .top { color: #fff; clip-path: inset(0 calc(100% - var(--cut, 0%)) 0 0);
         /* Swap this gradient for: url(your-photo.jpg) center / cover */
         background: radial-gradient(circle at 70% 30%, #3f7d6b, #14342b 70%); }
  @media (max-width: 700px) {
    .top { clip-path: inset(calc(100% - var(--cut, 0%)) 0 0 0); }
  }
</style>
<main>
  <section class="scene">
    <div class="pin">
      <div class="layer"><h2>A picture can change the room</h2></div>
      <div class="layer top" aria-hidden="true"><p>A picture can change the room</p></div>
    </div>
  </section>
  <section style="height:60vh; padding:10vw">Next section</section>
</main>
<script>
  const scene = document.querySelector('.scene');
  const topLayer = document.querySelector('.top');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const ease = t => t < .5 ? 16 * t ** 5 : 1 - (-2 * t + 2) ** 5 / 2;
  let queued = false;

  function draw() {
    queued = false;
    const room = Math.max(1, scene.offsetHeight - innerHeight);
    const raw = Math.min(1, Math.max(0, -scene.getBoundingClientRect().top / room));
    const p = calm.matches ? 1 : ease(raw);
    topLayer.style.setProperty('--cut', p * 100 + '%');
  }
  function ask() { if (!queued) { queued = true; requestAnimationFrame(draw); } }
  function setup() { scene.style.height = calm.matches ? '100vh' : '300vh'; draw(); }
  addEventListener('scroll', ask, { passive: true });
  addEventListener('resize', ask);
  calm.addEventListener('change', setup);
  setup();
</script>
</html>
```

**Reduced motion.** The picture is fully shown and the extra scroll length is removed. This is already in the code.

**When not to use it.** When the photo is busy behind the text, because white letters may become hard to read. Both layers must wrap at the same points, so give them the same width and font size.
