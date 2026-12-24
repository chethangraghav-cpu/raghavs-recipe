# Sovrun: seven effects rebuilt

Seven effects worth learning. All code here is newly written, with its own shapes and placeholder text. Nothing is taken from the site. Each block is a full page: save it as an `.html` file and open it. No libraries are needed.

**Tested.** All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

`prefers-reduced-motion` in the code is the browser's name for the system setting "reduce motion".

## 1. Text that arrives like a bad signal

**What it does.** Each word appears in the wrong place, blinks a few times, and is suddenly correct. It gives plain paragraphs the game-screen character of the site.

**How it works.**
1. Cut the text into words.
2. Give each word a random offset, sideways or vertical.
3. Blink its opacity a few times while it stays displaced.
4. End the animation without a glide, so the word is simply in place.

**Key numbers.** Offset 4 rem (64 px at a 16 px base). Blink 0.1 s, 3 to 5 times on the site, with opacity from 0 to 1. Start when the text reaches 90 % of the window height. The example plays 3 to 5 blinks between 0.2 and 0.7 opacity, which is softer, and adds a random delay of up to 0.3 s, which is my choice.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Bad-signal text</title>
<style>
  body { margin: 0; background: #101216; color: #f4f4f2; font: 18px/1.5 system-ui; }
  section { min-height: 100vh; display: grid; place-content: center; padding: 24px; }
  h2 { font-size: clamp(32px, 6vw, 72px); line-height: 1.1; margin: 0; max-width: 12ch; }
  .word { display: inline-block; }
</style>
<section><p>Scroll down</p></section>
<section><h2 data-signal>Small boats leave the harbour early</h2></section>
<script>
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;

function split(el) {
  const words = el.textContent.trim().split(/\s+/);
  el.textContent = '';
  return words.map((text, i) => {
    const span = document.createElement('span');
    span.className = 'word';
    span.textContent = text;
    if (i) el.append(' ');
    el.append(span);
    return span;
  });
}

function arrive(word) {
  const far = (Math.random() < .5 ? -1 : 1) * 64;
  const away = Math.random() < .5 ? `translateX(${far}px)` : `translateY(${far}px)`;
  word.animate(
    [{ opacity: .2, transform: away }, { opacity: .7, transform: away }],
    { duration: 100, iterations: 3 + Math.floor(Math.random() * 3),
      delay: Math.random() * 300, fill: 'backwards' }
  ); // when it ends, the word is simply back in place
}

const watcher = new IntersectionObserver(entries => {
  for (const entry of entries) {
    if (!entry.isIntersecting) continue;
    watcher.unobserve(entry.target);
    entry.target.words.forEach(arrive);
  }
}, { rootMargin: '0px 0px -10% 0px' });

if (!calm) document.querySelectorAll('[data-signal]').forEach(el => {
  el.words = split(el);
  watcher.observe(el);
});
</script></html>
```

**Reduced motion (included above).** The script leaves the text untouched, so it is readable at once.

**When not to use it.** Do not use it for long reading text, legal text or errors, or on many blocks at once. Large areas that flash more than three times a second can harm people with photosensitive epilepsy. Keep it to a short heading.

## 2. Block scramble

**What it does.** A label writes itself while the unfinished part flickers through block characters. The site uses it for status messages and code decoration.

**How it works.**
1. Keep the real text in a safe place.
2. Work out which share of time has passed.
3. Show that share of real letters, and random blocks for the rest.
4. Stop on the exact original text.

**Key numbers.** 1 s per label on the site. Block characters such as ░ ▒ ▓ ▀ ▄. The example swaps blocks 20 times a second, which is my choice. Use a monospaced typeface so the line does not change width.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Block scramble</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-content: center; gap: 24px;
         background: #101216; color: #f4f4f2; font: 500 24px/1.4 ui-monospace, monospace; }
  button { font: inherit; padding: 12px 20px; }
</style>
<p data-scramble>STATION READY</p>
<button>Play again</button>
<script>
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const blocks = '░▒▓▀▄';

function scramble(el, duration = 1000) {
  const text = el.dataset.text ??= el.textContent;
  if (calm) { el.textContent = text; return; }
  el.setAttribute('role', 'img');
  el.setAttribute('aria-label', text);   // screen readers get the real words
  cancelAnimationFrame(el.frame);
  const start = performance.now();
  let lastStep = -1;
  function draw(now) {
    const done = Math.min(1, Math.max(0, (now - start) / duration));
    const step = Math.floor((now - start) / 50);   // new blocks 20 times a second
    if (step !== lastStep || done === 1) {
      lastStep = step;
      const fixed = Math.floor(text.length * done);
      let out = text.slice(0, fixed);
      for (const letter of text.slice(fixed))
        out += letter === ' ' ? ' ' : blocks[Math.floor(Math.random() * blocks.length)];
      el.textContent = out;
    }
    if (done < 1) el.frame = requestAnimationFrame(draw);
  }
  el.frame = requestAnimationFrame(draw);
}

const label = document.querySelector('[data-scramble]');
scramble(label);
document.querySelector('button').onclick = () => scramble(label);
</script></html>
```

**Reduced motion (included above).** The real text is shown at once.

**When not to use it.** Do not use it on buttons people need to read quickly, or on links and headings: the example gives the element the role of an image so that screen readers get the clean text, and that would hide a heading's or link's own role.

## 3. A loader that fills with real progress

**What it does.** A shape fills from its middle while a number counts up. On the site, in a recording on a busy Mac in December 2026, the number stood at 0 for most of 24.5 s. The example avoids that: it counts real jobs and has a time limit.

**How it works.**
1. Make a list of the jobs that must finish.
2. Count finished jobs.
3. Move the shown number smoothly towards that count, based on time and not on frames.
4. Fill the shape with a clip that opens from the middle.
5. Leave when all is done, or after a fixed limit.

**Key numbers.** The site moves 2 % of the rest per frame, which takes at least about 3.8 s at 60 frames a second. The example moves by time and closes after 4 s at the latest. Fade 0.4 s. These two limits are my choices.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Honest filling loader</title>
<style>
  body { margin: 0; background: #f3efe6; color: #16302b; font: 20px/1.5 system-ui; }
  main { padding: 15vh 8vw; }
  .loader { position: fixed; inset: 0; display: grid; place-content: center; justify-items: center;
            gap: 20px; background: #16302b; color: #f3efe6; transition: opacity .4s ease; }
  .loader.gone { opacity: 0; pointer-events: none; }
  .shape { width: 120px; height: 120px; background: #ffffff22;
           clip-path: polygon(50% 0, 100% 38%, 82% 100%, 18% 100%, 0 38%); }
  .fill { height: 100%; background: linear-gradient(90deg, #f2a541, #f3d9a0);
          clip-path: inset(50% 0); }
</style>
<div class="loader" role="status"><div class="shape"><div class="fill"></div></div>
  <span aria-hidden="true">0</span><span>Loading</span></div>
<main><h1>The page</h1><p>Everything is ready.</p></main>
<script>
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const loader = document.querySelector('.loader');
const fill = document.querySelector('.fill');
const number = loader.querySelector('span');

// Replace these with real work: image.decode(), fetch(), document.fonts.ready ...
const wait = ms => new Promise(done => setTimeout(done, ms));
const jobs = [wait(200), wait(500), wait(700), wait(1100)];

let finished = 0, shown = 0, last = performance.now(), closed = false;
jobs.forEach(job => job.catch(() => {}).then(() => finished++));

function close() {
  if (closed) return;
  closed = true;
  loader.classList.add('gone');
  setTimeout(() => loader.remove(), 450);
}
setTimeout(close, 4000);                    // never hold a visitor longer than this

function tick(now) {
  if (closed) return;
  const seconds = Math.max(0, (now - last) / 1000); last = now;
  const target = finished / jobs.length;
  shown += (target - shown) * (1 - Math.exp(-8 * seconds)); // same speed on every screen
  if (calm || target - shown < .01) shown = target;
  number.textContent = Math.round(shown * 100);
  fill.style.clipPath = `inset(${50 - shown * 50}% 0)`;
  shown === 1 ? close() : requestAnimationFrame(tick);
}
requestAnimationFrame(tick);
</script></html>
```

**Reduced motion (included above).** The number and shape follow the real count without smoothing. The short fade stays.

**When not to use it.** Do not use it if the page can show its text without waiting. A normal website should start with its content. Do not count files the first screen does not need.

## 4. A shape assembled from slices

**What it does.** A large shape rises in vertical strips and locks together at the end of the page, then leans towards the pointer.

**How it works.**
1. Stack eight copies of the same shape.
2. Cut each copy so that it shows only its own strip.
3. Start each strip below and tilted, and bring it up a moment after its neighbour.
4. Play it backwards when the visitor leaves.
5. Let the whole shape follow the mouse a little.

**Key numbers.** 8 slices, 1.5 s each, 0.1 s apart, tilt 100 degrees, power3.out curve (written as a cubic-bezier below). Pointer: up to 10 degrees over 0.5 s. The site moves each slice separately with the pointer; the example moves the whole shape, which is simpler.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Sliced shape</title>
<style>
  body { margin: 0; background: #1c1330; color: #fff; font: 18px system-ui; }
  .space { height: 100vh; display: grid; place-content: center; }
  footer { height: 100vh; overflow: hidden; display: grid; place-items: center;
           background: radial-gradient(#e4572e, #1c1330 70%); }
  .shape { --n: 8; position: relative; width: min(70vw, 520px); aspect-ratio: 1; perspective: 900px; }
  .slice { position: absolute; inset: 0; background: #ffd9c7; border-radius: 50%;
           /* each copy shows one strip; 1px of overlap hides the seams */
           clip-path: inset(0 calc(100% - (var(--i) + 1) * 100% / var(--n) - 1px)
                            0 calc(var(--i) * 100% / var(--n) - 1px)); }
</style>
<div class="space">Scroll down</div>
<footer><div class="shape" aria-hidden="true"></div></footer>
<script>
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const mouse = matchMedia('(hover: hover) and (min-width: 992px)').matches;
const shape = document.querySelector('.shape');
const slices = Array.from({ length: 8 }, (_, i) => {
  const s = document.createElement('div');
  s.className = 'slice';
  s.style.setProperty('--i', i);
  shape.append(s);
  return s;
});

if (!calm) {
  const moves = slices.map((s, i) => {
    const move = s.animate(
      [{ transform: 'translateY(100vh) rotateX(-100deg) rotateY(-100deg)' }, { transform: 'none' }],
      { duration: 1500, delay: i * 100, easing: 'cubic-bezier(.215,.61,.355,1)', fill: 'both' });
    move.pause();
    return move;
  });
  let arrived = false;
  new IntersectionObserver(([entry]) => {
    if (entry.isIntersecting === arrived) return;   // ignore the first call at page load
    arrived = entry.isIntersecting;
    moves.forEach(m => { m.playbackRate = entry.isIntersecting ? 1 : -1; m.play(); });
  }, { threshold: .5 }).observe(shape.parentElement);

  if (mouse) {
    shape.style.transition = 'transform .5s ease-out';
    shape.parentElement.addEventListener('pointermove', e => {
      const x = e.clientX / innerWidth - .5, y = e.clientY / innerHeight - .5;
      shape.style.transform =
        `perspective(900px) translate(${x * 80}px, ${y * 80}px) rotateY(${x * 20}deg) rotateX(${y * -20}deg)`;
    });
    shape.parentElement.addEventListener('pointerleave', () => shape.style.transform = '');
  }
}
</script></html>
```

**Reduced motion (included above).** The finished shape stands still. Pointer movement is off as well.

**When not to use it.** Do not use it for something a visitor must read or click. Avoid it on phones, as the site does. Use a simple shape: eight copies of a heavy picture cost memory.

## 5. A section that moves sideways

**What it does.** The page holds still while a row of tiles travels left. It turns a long logo grid into one scene.

**How it works.**
1. Measure how much wider the row is than the window.
2. Make the section that much taller than the window.
3. Hold the inner part with `position: sticky`.
4. Turn the scrolled distance into sideways movement, with a short catch-up.

**Key numbers.** Site: from 992 px up, track moves by its own width, 1 s catch-up. Example: 1 px of scroll moves 1 px sideways, with a shorter catch-up so the row does not feel loose.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Sideways section</title>
<style>
  body { margin: 0; background: #e9ecdf; color: #20301c; font: 18px system-ui; overflow-x: clip; }
  .before, .after { height: 80vh; display: grid; place-content: center; }
  .track { display: flex; flex-wrap: wrap; gap: 24px; padding: 24px; }
  .tile { flex: 0 0 260px; height: 180px; display: grid; place-content: center;
          background: #20301c; color: #e9ecdf; border-radius: 12px; }
  .is-sideways .hold { position: sticky; top: 0; height: 100vh; overflow: hidden;
                       display: flex; align-items: center; }
  .is-sideways .track { flex-wrap: nowrap; width: max-content; padding: 0 10vw; }
</style>
<div class="before">Before</div>
<section class="scene"><div class="hold"><div class="track">
  <div class="tile">One</div><div class="tile">Two</div><div class="tile">Three</div>
  <div class="tile">Four</div><div class="tile">Five</div><div class="tile">Six</div>
  <div class="tile">Seven</div><div class="tile">Eight</div>
</div></div></section>
<div class="after">After</div>
<script>
const scene = document.querySelector('.scene'), track = document.querySelector('.track');
const allowed = matchMedia('(min-width: 992px) and (prefers-reduced-motion: no-preference)');
let distance = 0, x = 0, last = 0, running = false;

function measure() {
  scene.classList.toggle('is-sideways', allowed.matches);
  scene.style.height = track.style.transform = '';
  distance = allowed.matches ? Math.max(0, track.offsetWidth - innerWidth) : 0;
  if (distance) scene.style.height = innerHeight + distance + 'px'; // 1px down = 1px sideways
  start();
}
function start() {
  if (running || !distance) return;
  running = true; last = performance.now(); requestAnimationFrame(frame);
}
function frame(now) {
  if (!distance) { running = false; return; }
  const seconds = Math.max(0, now - last) / 1000; last = now;
  const target = Math.min(distance, Math.max(0, -scene.getBoundingClientRect().top));
  x += (target - x) * (1 - Math.exp(-10 * seconds));   // short, soft catch-up
  const settled = Math.abs(target - x) < .2;
  if (settled) x = target;
  track.style.transform = `translate3d(${-x}px, 0, 0)`;
  settled ? running = false : requestAnimationFrame(frame);
}
addEventListener('scroll', start, { passive: true });
addEventListener('resize', measure);
allowed.addEventListener('change', measure);
measure();
</script></html>
```

**Reduced motion (included above).** The tiles are a normal wrapped grid. The same grid appears below 992 px and without JavaScript.

**When not to use it.** Do not use it for text people want to skim, or for more than about two window widths of content. If tiles contain links, add code that scrolls a focused link into view; the example has none. Do not add blinking on top, because moving and flashing together makes names hard to read.

## 6. A button that splits

**What it does.** One white button with a cut corner separates into a label and an arrow when the pointer arrives, and the label rolls.

**How it works.**
1. Build two touching parts of one colour.
2. Cut the corner of the second part with `clip-path`.
3. On hover, move the second part and round the inner corners.
4. Roll a second copy of the label into view.

**Key numbers.** Gap 8 px, corners 8 px, parts 0.3 s ease, label 0.4 s ease and 1.25 em. On the site one button is 68 px high; the example uses 60 px.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Splitting button</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-content: center; background: #22252b; }
  .split { --fill: #f6e7c8; --ink: #22252b; display: inline-flex; color: var(--ink);
           font: 500 16px/1.25 ui-monospace, monospace; text-decoration: none; }
  .split > span { background: var(--fill); height: 60px; display: flex; align-items: center;
                  transition: transform .3s ease, border-radius .3s ease, background-color .3s ease; }
  .text { padding: 0 12px 0 28px; border-radius: 8px 0 0 8px; }
  .end  { padding: 0 24px 0 16px; border-radius: 0 8px 0 0; margin-left: -1px;
          clip-path: polygon(0 0, 100% 0, 100% calc(100% - 16px), calc(100% - 16px) 100%, 0 100%); }
  .roll { display: block; height: 1.25em; overflow: hidden; }
  .roll b { display: block; font-weight: inherit; transition: transform .4s ease; }
  .roll b::after { content: attr(data-label); display: block; }
  .split:focus-visible { outline: 2px solid #8fc7ff; outline-offset: 6px; }

  @media (hover: hover) { .split:hover { --fill: #2f6f5e; --ink: #fff; } }
  .split:focus-visible { --fill: #2f6f5e; --ink: #fff; }
  @media (prefers-reduced-motion: no-preference) {
    .split:is(:hover, :focus-visible) .text { border-radius: 8px; }
    .split:is(:hover, :focus-visible) .end  { transform: translateX(8px); border-radius: 8px 8px 0 8px; }
    .split:is(:hover, :focus-visible) .roll b { transform: translateY(-1.25em); }
  }
</style>
<a class="split" href="#next">
  <span class="text"><span class="roll"><b data-label="See the workshop">See the workshop</b></span></span>
  <span class="end" aria-hidden="true">→</span>
</a></html>
```

**Reduced motion (included above).** Only the colours change.

**When not to use it.** Do not use it for small buttons in tables, or for more than a few buttons per screen. Leave free space at the right, so the moving part does not touch its neighbour.

## 7. Cards that colour the page

**What it does.** The card in the middle is largest, and the light behind the whole page takes its colour, with fine grain over it. The site does this in a 3D canvas. The example needs only CSS and a few lines of script.

**How it works.**
1. Give every card its own colour.
2. Let the browser do the sliding with scroll snapping.
3. Find the card nearest to the middle.
4. Write its colour into one page variable that is allowed to animate.
5. Lay a faint noise drawing over the gradient.

**Key numbers.** Card 9:16, gap 16 px, card change 0.3 s, colour change 0.6 s. The site scales neighbours to 90, 80, 70 and 60 %; the example uses 80 % for all of them. The grain sits at 35 % opacity; at 18 % it was measurable but could not be seen.

```html
<!doctype html>
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width">
<title>Cards that light the page</title>
<style>
  @property --glow { syntax: '<color>'; inherits: true; initial-value: #c98a2b; }
  body { --glow: #c98a2b; margin: 0; min-height: 100vh; display: grid; align-content: center;
         color: #fff; font: 18px system-ui; transition: --glow .6s ease;
         background: radial-gradient(circle at 50% 45%, var(--glow), #0e0e10 70%) #0e0e10; }
  .grain { position: fixed; inset: 0; width: 100%; height: 100%; opacity: .35;
           mix-blend-mode: overlay; pointer-events: none; }
  .row { display: flex; gap: 16px; overflow-x: auto; scroll-snap-type: x mandatory;
         padding: 40px calc(50vw - 110px); scrollbar-width: none; position: relative; }
  .card { flex: 0 0 220px; aspect-ratio: 9/16; scroll-snap-align: center; box-sizing: border-box;
          padding: 16px; border: 6px solid #0e0e10; background: var(--c); font-weight: 700;
          scale: .8; opacity: .6; transition: scale .3s ease, opacity .3s ease; }
  .card.now { scale: 1; opacity: 1; }
  @media (prefers-reduced-motion: reduce) { body, .card { transition: none; } .card { scale: 1; } }
</style>
<svg class="grain" aria-hidden="true"><filter id="g"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2"/>
  <feColorMatrix type="saturate" values="0"/></filter><rect width="100%" height="100%" filter="url(#g)"/></svg>
<div class="row" tabindex="0" role="region" aria-label="Seasons">
  <div class="card" style="--c:#c98a2b">Harvest</div><div class="card" style="--c:#a3324a">Dusk</div>
  <div class="card" style="--c:#4f8a3c">Meadow</div><div class="card" style="--c:#2a8fa3">Tide</div>
  <div class="card" style="--c:#5b4bb5">Night</div>
</div>
<script>
const row = document.querySelector('.row'), cards = [...row.children];
let waiting = false;
function choose() {
  waiting = false;
  const middle = row.scrollLeft + row.clientWidth / 2;
  const gap = c => Math.abs(c.offsetLeft + c.offsetWidth / 2 - middle);
  const best = cards.reduce((a, b) => gap(b) < gap(a) ? b : a);
  cards.forEach(c => c.classList.toggle('now', c === best));
  document.body.style.setProperty('--glow', best.style.getPropertyValue('--c'));
}
row.addEventListener('scroll', () => {
  if (!waiting) { waiting = true; requestAnimationFrame(choose); }
}, { passive: true });
addEventListener('resize', choose);
choose();
</script></html>
```

**Reduced motion (included above).** Colours and sizes change at once, and all cards stay at full size. Swiping still works.

**When not to use it.** Do not use it if text sits on the changing light without a check of every colour. Do not use it when the page has a fixed brand background, or where cards must be compared side by side.
