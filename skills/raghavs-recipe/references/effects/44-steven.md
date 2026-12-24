# Steven.com: eight effects rebuilt

Each example is a whole page. Save it as an `.html` file and open it in a browser. The code, shapes and words are original and use no library and nothing from the site. All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

"Reduce motion" is a device setting for people who feel unwell when things move. `prefers-reduced-motion` is how a page reads it. Steven.com mostly ignores it; these versions follow it.

| # | Effect | Where the site uses it | Difficulty |
|---|---|---|---|
| 1 | Line that draws with real loading progress | Opening of every page | Easy |
| 2 | Letters that arrive from the centre | Page titles | Easy |
| 3 | Ring navigation with a short hover delay | Home | Medium |
| 4 | Statement lit up by scrolling | Creator pages | Easy |
| 5 | "Next" link that fills, then goes | End of creator pages | Easy |
| 6 | Side panel with rolling labels | Menu and About | Medium |
| 7 | Short film from a single picture | The sphere on home | Medium |
| 8 | Dive from one scene into the next | Home to a creator page | Harder |

## 1. A line that draws with real loading progress

**What it does.** A hand-drawn line fills while files arrive, with a two-digit counter. The wait looks deliberate, and the progress is honest.

**How it works**

1. Draw the same path twice: a pale one and a coloured one on top.
2. Give the coloured path one dash as long as the path, then push that dash out of view.
3. Count finished files. Finished divided by total gives the real progress.
4. Each frame, move the shown value part of the way towards the real one, so the line does not jump.
5. At 100, fade the cover away.

**Key numbers.** On the site: a two-digit counter; done when all files are loaded and the smoothed value passes 0.99; the grey line draws in 1 s. In this example: smoothing rate 4, cover fade 0.5 s.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Loader line</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui; }
  main { padding: 20vh 10vw; }
  #loader { position: fixed; inset: 0; display: grid; place-items: center;
            background: #f4f1ea; transition: opacity .5s; }
  #loader.done { opacity: 0; visibility: hidden; transition: opacity .5s, visibility 0s .5s; }
  svg { width: min(60vw, 420px); fill: none; stroke-width: 6; stroke-linecap: round; }
  .base { stroke: #cfc8ba; }
  .fill { stroke: #1f6f5c; }
  #count { position: absolute; bottom: 32px; font-variant-numeric: tabular-nums; }
</style>
<div id="loader">
  <svg viewBox="0 0 400 120" aria-hidden="true">
    <path class="base" d="M10 90 C90 10 130 110 200 60 S320 20 390 50"/>
    <path class="fill" d="M10 90 C90 10 130 110 200 60 S320 20 390 50"/>
  </svg>
  <span id="count" role="progressbar" aria-label="Loading" aria-valuemin="0" aria-valuemax="100">00</span>
</div>
<main><h1>Placeholder page</h1><p>Your content is here.</p></main>
<script>
  // Replace these with real work, for example: fetch('/model.glb') or image.decode()
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const jobs = [wait(300), wait(700), wait(1100), wait(1600)];

  const loader = document.querySelector('#loader');
  const line = document.querySelector('.fill');
  const count = document.querySelector('#count');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const length = line.getTotalLength();
  line.style.strokeDasharray = length;
  line.style.strokeDashoffset = length;

  let finished = 0, shown = 0, last = performance.now();
  // A failed file still counts, so the page can never stay locked.
  jobs.forEach(job => job.catch(() => {}).then(() => finished++));

  function tick(now) {
    const seconds = Math.min((now - last) / 1000, .1);
    last = now;
    const real = finished / jobs.length;
    shown = still ? real : shown + (real - shown) * (1 - Math.exp(-4 * seconds));
    if (real === 1 && shown > .99) shown = 1;
    line.style.strokeDashoffset = length * (1 - shown);
    const percent = Math.round(shown * 100);
    count.textContent = String(percent).padStart(2, '0');
    count.setAttribute('aria-valuenow', percent);
    if (shown < 1) requestAnimationFrame(tick);
    else setTimeout(() => loader.classList.add('done'), still ? 0 : 300);
  }
  requestAnimationFrame(tick);
</script>
</html>
```

**With reduced motion.** The line jumps straight to the real progress and the cover goes without the extra pause. This is built into the code above.

**When not to use it.** When the page is ready in under a second. A loader then only adds waiting. It also hides your text, which delays the moment a visitor can read.

## 2. Letters that arrive from the centre

**What it does.** The letters of a title slide in from both sides. The middle ones come first.

**How it works**

1. Split the title into one element per letter.
2. Keep a normal copy of the text for screen readers and hide the split copy from them.
3. Find each letter's distance from the middle.
4. Letters on the left start further left; letters on the right start further right.
5. The delay grows with the distance.

**Key numbers.** Site and example: 2rem of travel, 0.5 s per letter, 0.05 s of delay for each step from the centre.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Centre-out letters</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-content: center;
         justify-items: center; background: #17211e; color: #f4f1ea; font: 18px system-ui; }
  h1 { font-size: clamp(2.5rem, 10vw, 7rem); margin: 0 0 1rem; }
  .letters span { display: inline-block; white-space: pre; }
  .sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
</style>
<h1 class="reveal">Paper Lantern</h1>
<button>Play again</button>
<script>
  const title = document.querySelector('.reveal');
  const text = title.textContent;
  // One readable copy for screen readers, one split copy for the eye.
  title.innerHTML = '<span class="sr"></span><span class="letters" aria-hidden="true"></span>';
  title.querySelector('.sr').textContent = text;
  const box = title.querySelector('.letters');
  const letters = [...text].map(c => {
    const s = document.createElement('span');
    s.textContent = c;
    box.append(s);
    return s;
  });

  function play() {
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
    const middle = (letters.length - 1) / 2;
    letters.forEach((letter, i) => {
      const side = Math.sign(i - middle);         // -1 left, 1 right
      letter.animate(
        [{ opacity: 0, transform: `translateX(${side * 2}rem)` },
         { opacity: 1, transform: 'none' }],
        { duration: 500, delay: Math.abs(i - middle) * 50,
          easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' });
    });
  }
  play();
  document.querySelector('button').onclick = play;
</script>
</html>
```

**With reduced motion.** The title is simply there. This is built into the code above.

**When not to use it.** On long sentences, body text, or scripts with joined letters such as Arabic, where splitting breaks the letter shapes.

## 3. Ring navigation with a short hover delay

**What it does.** Four links form a ring. Resting on one dims the others and enlarges the centre, which shows that room.

**How it works**

1. Draw each link as a thick arc in SVG (a format for shapes in the page).
2. When the pointer enters, wait 200 ms before reacting. If it leaves first, cancel.
3. Mark the ring as active and dim every segment except the chosen one.
4. Enlarge the centre and change its colour and name.
5. Do the same at once on keyboard focus, which the original does not offer.

**Key numbers.** Site and example: 200 ms wait, others at 0.33 opacity over 0.375 s, centre grows over 0.94 s. The site doubles its sphere; this example uses 1.8 times.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Ring navigation</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-items: center;
         background: #101418; color: #fff; font: 600 15px system-ui; }
  svg { width: min(90vmin, 640px); overflow: visible; }
  a { outline: none; }
  .arc { fill: none; stroke: #d9d3c4; stroke-width: 46; transition: stroke .2s; }
  a text { fill: #101418; text-anchor: middle; dominant-baseline: middle; font-size: 15px; }
  .item { transition: opacity .375s ease-in-out; }
  .active .item { opacity: .33; }
  .active .item.on { opacity: 1; }
  a:focus-visible .arc { stroke: #ffc857; }
  #lens { transform-box: fill-box; transform-origin: center;
          transition: transform .94s cubic-bezier(.2,.8,.2,1), fill .4s; fill: #2b333b; }
  .active #lens { transform: scale(1.8); }
  #name { fill: #fff; text-anchor: middle; dominant-baseline: middle; font-size: 20px; }
  @media (prefers-reduced-motion: reduce) {
    .item, #lens { transition: none; }
    .active #lens { transform: none; }
  }
</style>
<nav aria-label="Rooms"><svg id="ring" viewBox="-200 -200 400 400">
  <circle id="lens" r="55"/><text id="name" aria-hidden="true"></text>
</svg></nav>
<script>
  const rooms = [
    { name: 'Garden',  url: '#garden',  colour: '#2f7d4f' },
    { name: 'Kitchen', url: '#kitchen', colour: '#b5533c' },
    { name: 'Library', url: '#library', colour: '#3c5ab5' },
    { name: 'Workshop', url: '#workshop', colour: '#a5842a' }
  ];
  const NS = 'http://www.w3.org/2000/svg';
  const ring = document.querySelector('#ring');
  const make = (tag, attrs, parent) => {
    const el = document.createElementNS(NS, tag);
    for (const key in attrs) el.setAttribute(key, attrs[key]);
    return parent.appendChild(el);
  };
  const at = (deg, r) => {
    const a = (deg - 90) * Math.PI / 180;
    return [r * Math.cos(a), r * Math.sin(a)];
  };
  const size = 360 / rooms.length, gap = 3, radius = 160;
  let timer;

  function show(room, item) {
    ring.classList.add('active');
    ring.querySelectorAll('.item').forEach(el => el.classList.toggle('on', el === item));
    document.querySelector('#lens').style.fill = room.colour;
    document.querySelector('#name').textContent = room.name;
  }
  function hide() {
    clearTimeout(timer);
    ring.classList.remove('active');
    document.querySelector('#lens').style.fill = '';
    document.querySelector('#name').textContent = '';
  }

  rooms.forEach((room, i) => {
    const mid = i * size, half = size / 2 - gap;
    const link = make('a', { href: room.url, class: 'item' }, ring);
    const from = at(mid - half, radius), to = at(mid + half, radius);
    make('path', { class: 'arc', d: `M${from} A${radius} ${radius} 0 0 1 ${to}` }, link);
    const [x, y] = at(mid, radius);
    // Side labels are turned so they follow the ring.
    make('text', { transform: `translate(${x} ${y}) rotate(${mid === 180 ? 0 : mid})` }, link)
      .textContent = room.name;
    link.addEventListener('pointerenter', () => {
      clearTimeout(timer);
      timer = setTimeout(() => show(room, link), 200);   // ignore quick passes
    });
    link.addEventListener('pointerleave', hide);
    link.addEventListener('focus', () => show(room, link));
    link.addEventListener('blur', hide);
  });
</script>
</html>
```

**With reduced motion.** The centre changes colour and name but does not grow, and nothing fades. This is built into the code above.

**When not to use it.** With more than about six links, long names, or visitors who need to find something quickly. Always keep a normal menu as well.

## 4. A statement lit up by scrolling

**What it does.** A large sentence starts almost invisible and brightens word by word as you scroll. Scrolling back dims it.

**How it works**

1. Wrap each word in its own element.
2. On scroll, measure where the sentence sits on the screen.
3. Turn that into a number from 0 to 1.
4. Give each word its own slice of that range, with a little overlap.

**Key numbers.** Site and example: opacity 0.1 to 1, starting when the top is at 90% of the screen height and ending when the centre is at 40%. The site lights single letters; this example uses words, which are easier on screen readers.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Lit by scroll</title>
<style>
  body { margin: 0; background: #14161a; color: #fff; font: 18px/1.5 system-ui; }
  section { min-height: 100vh; display: grid; place-items: center; padding: 0 8vw; }
  .statement { font-size: clamp(1.8rem, 5vw, 4rem); line-height: 1.15; max-width: 18ch;
               text-align: center; margin: 0; }
  .statement em { font-style: normal; color: #ffb454; }
  .statement span { opacity: .1; }
  @media (prefers-reduced-motion: reduce) { .statement span { opacity: 1; } }
</style>
<section>Scroll down</section>
<section><p class="statement">Small rooms make <em>better conversations</em> than large halls.</p></section>
<section>The end</section>
<script>
  const box = document.querySelector('.statement');
  const words = [];
  // Whole words keep the text readable for screen readers and line breaks.
  (function split(node) {
    [...node.childNodes].forEach(child => {
      if (child.nodeType !== Node.TEXT_NODE) return split(child);
      const parts = child.textContent.split(/(\s+)/).map(part => {
        if (!part.trim()) return document.createTextNode(part);
        const s = document.createElement('span');
        s.textContent = part;
        words.push(s);
        return s;
      });
      child.replaceWith(...parts);
    });
  })(box);

  const clamp = n => Math.min(1, Math.max(0, n));
  let queued = false;
  function update() {
    queued = false;
    const r = box.getBoundingClientRect(), h = innerHeight;
    // 0 when the top is at 90% of the screen, 1 when the centre is at 40%.
    const start = h * .9, end = h * .4 - r.height / 2;
    const progress = clamp((start - r.top) / (start - end));
    words.forEach((word, i) => {
      const own = clamp(progress * (words.length + 2) - i);
      word.style.opacity = .1 + own * .9;
    });
  }
  function ask() { if (!queued) { queued = true; requestAnimationFrame(update); } }
  if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
    addEventListener('scroll', ask, { passive: true });
    addEventListener('resize', ask);
    update();
  }
</script>
</html>
```

**With reduced motion.** All words are fully visible and no scroll code runs. This is built into the code above.

**When not to use it.** On text people must read, such as prices, instructions or legal text. At 0.1 opacity it cannot be read, so use it for one sentence a page.

## 5. A "next" link that fills, then goes

**What it does.** Rest the pointer on the next page's title and a line fills over five seconds. When it is full, the next page opens. A click opens it at once.

**How it works**

1. Use a real link, so it works without the effect.
2. Put a pale line and a coloured line over the title.
3. When a mouse enters, fill the coloured line slowly. When it leaves, rewind quickly.
4. When the fill ends and the pointer is still there, follow the link.

**Key numbers.** Site and example: 5 s to fill at constant speed, 0.5 s to rewind.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Next link that fills</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-items: center;
         background: #f4f1ea; color: #1b1b1b; font: 16px system-ui; }
  .next { position: relative; display: block; text-align: center; padding: 1rem 2rem;
          color: inherit; text-decoration: none; }
  .next strong { display: block; font-size: clamp(3rem, 12vw, 8rem); line-height: 1; }
  .next svg { position: absolute; inset: 0; width: 100%; height: 100%;
              overflow: visible; pointer-events: none; }
  .next path { fill: none; stroke-width: 6; stroke-linecap: round; }
  .track { stroke: #d5cfc0; }
  .fill { stroke: #c8452d; stroke-dasharray: 1; stroke-dashoffset: 1;
          transition: stroke-dashoffset .5s ease-out; }
  .next.filling .fill { stroke-dashoffset: 0; transition: stroke-dashoffset 5s linear; }
  .next:focus-visible { outline: 3px solid #c8452d; }
</style>
<a class="next" href="#second-page">
  <small>Next</small><strong>Harbour</strong>
  <svg viewBox="0 0 400 120" preserveAspectRatio="none" aria-hidden="true">
    <path class="track" pathLength="1" d="M5 100 Q200 90 395 20"/>
    <path class="fill" pathLength="1" d="M5 100 Q200 90 395 20"/>
  </svg>
</a>
<script>
  const link = document.querySelector('.next');
  const fill = link.querySelector('.fill');
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
  // Only a real mouse starts the timer. Touch and keyboard use a normal click.
  link.addEventListener('pointerenter', e => {
    if (e.pointerType === 'mouse' && !still) link.classList.add('filling');
  });
  link.addEventListener('pointerleave', () => link.classList.remove('filling'));
  fill.addEventListener('transitionend', () => {
    if (link.classList.contains('filling')) location.href = link.href;
  });
</script>
</html>
```

**With reduced motion.** The timer never starts; it is a normal link. This is built into the code above.

**When not to use it.** Where leaving by accident would hurt: forms, checkout, long reading. A page that changes without a click can surprise people, so the safest version fills the line but still waits for the click.

## 6. A side panel with rolling labels

**What it does.** A panel slides in over a dimmed page. Button letters roll upward one after another. This version also closes with Escape and returns focus to the button, which the original does not do for Escape.

**How it works**

1. Use the browser's own `<dialog>`. `showModal()` keeps the keyboard inside the panel and makes the page behind inactive.
2. Start the panel fully off the right edge, then add a class that moves it in.
3. On closing, remove the class and close the dialog once the movement ends.
4. For the label, give each letter a shadow copy one line below and move both up on hover.

**Key numbers.** Site and example: 0.85 s in, 0.55 s out, dimming 0.35 s in and 0.25 s out, letters 0.5 s with 0.03 s between them.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Side panel</title>
<style>
  body { margin: 0; font: 18px/1.5 system-ui; padding: 2rem; }
  button { font: 600 16px/1.2 system-ui; background: none; border: 0; padding: .75rem; cursor: pointer; }
  .roll { display: inline-block; height: 1.2em; overflow: hidden; vertical-align: bottom; }
  .roll i { display: inline-block; font-style: normal; white-space: pre; text-shadow: 0 1.2em currentColor;
            transition: transform .5s cubic-bezier(.65,0,.35,1); transition-delay: calc(var(--i) * 30ms); }
  button:hover .roll i { transform: translateY(-1.2em); }

  dialog { margin: 0 0 0 auto; width: min(100%, 34rem); height: 100dvh; max-height: none; max-width: none;
           box-sizing: border-box; border: 0; padding: 2rem; background: #1d2b28; color: #fff;
           transform: translateX(100%); transition: transform .55s cubic-bezier(.65,0,.35,1); }
  dialog::backdrop { background: rgb(0 0 0 / .5); opacity: 0; transition: opacity .25s; }
  dialog.open { transform: none; transition: transform .85s cubic-bezier(.16,1,.3,1); }
  dialog.open::backdrop { opacity: 1; transition-duration: .35s; }
  dialog button, dialog a { color: inherit; }
  dialog a { display: block; font-size: 2.5rem; text-decoration: none; padding: .25rem 0; }
  :focus-visible { outline: 3px solid #ffb454; outline-offset: 3px; }
  @media (prefers-reduced-motion: reduce) {
    dialog, dialog.open, dialog::backdrop, .roll i { transition: none; }
  }
</style>
<button id="open" aria-haspopup="dialog">Menu</button>
<h1>Placeholder page</h1>
<dialog aria-label="Menu">
  <button id="close">Close</button>
  <nav><a href="#one">Garden</a><a href="#two">Kitchen</a><a href="#three">Library</a></nav>
</dialog>
<script>
  // Rolling label: each letter carries a copy of itself below, drawn as a shadow.
  document.querySelectorAll('button').forEach(button => {
    const text = button.textContent;
    button.setAttribute('aria-label', text);
    button.innerHTML = '<span class="roll" aria-hidden="true">' +
      [...text].map((c, i) => `<i style="--i:${i}">${c}</i>`).join('') + '</span>';
  });

  const panel = document.querySelector('dialog');
  let timer;
  function open() {
    clearTimeout(timer);
    if (!panel.open) panel.showModal();     // traps focus and makes the page behind inactive
    document.documentElement.style.overflow = 'hidden';
    panel.offsetWidth;                      // fixes the start position before moving
    panel.classList.add('open');
  }
  function close() {
    panel.classList.remove('open');
    const still = matchMedia('(prefers-reduced-motion: reduce)').matches;
    timer = setTimeout(() => { panel.close(); tidy(); }, still ? 0 : 550);
  }
  function tidy() {                         // give the page its scrolling back
    panel.classList.remove('open');
    document.documentElement.style.overflow = '';
  }
  document.querySelector('#open').onclick = open;
  document.querySelector('#close').onclick = close;
  panel.addEventListener('cancel', e => { e.preventDefault(); close(); });   // Escape
  panel.addEventListener('close', tidy);    // also covers a forced close by the browser
  panel.addEventListener('click', e => {
    if (e.target.closest('a')) return close();
    const r = panel.getBoundingClientRect();
    if (e.target === panel && e.clientX < r.left) close();                    // dimmed area
  });
</script>
</html>
```

**With reduced motion.** The panel appears and disappears at once and the letters stay still. This is built into the code above.

**When not to use it.** On a wide screen with only three or four links. Showing them in the header is quicker for everyone.

## 7. A short film from a single picture

**What it does.** A looping clip plays from one large picture that holds every frame in a grid. The original paints it inside a glass sphere.

**How it works**

1. Put all frames in one picture, 16 across and 16 down.
2. Work out the current frame from the time that has passed, not by counting screen refreshes.
3. Copy only that square of the picture to the canvas.
4. Offer a pause button.

**Key numbers.** Site and example: 256 frames at 24 a second, which is about 10.7 s. The site's file is 1,388 KB. This example draws its own sheet, 2,048 × 2,048 pixels.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Film from one picture</title>
<style>
  body { margin: 0; min-height: 100vh; display: grid; place-content: center; justify-items: center;
         gap: 1rem; background: #14161a; color: #fff; font: 16px system-ui; }
  canvas { width: 260px; height: 260px; border-radius: 50%; }
</style>
<canvas id="lens" width="256" height="256" role="img" aria-label="A dot circling a square"></canvas>
<button>Pause</button>
<script>
  const GRID = 16, FRAMES = GRID * GRID, FPS = 24, CELL = 128;

  // Demo sheet drawn in code. In real use: const sheet = new Image(); sheet.src = 'frames.webp'
  // and call start() after await sheet.decode().
  const sheet = document.createElement('canvas');
  sheet.width = sheet.height = GRID * CELL;
  const pen = sheet.getContext('2d');
  for (let i = 0; i < FRAMES; i++) {
    const x = (i % GRID) * CELL, y = Math.floor(i / GRID) * CELL;
    const turn = i / FRAMES * Math.PI * 2;
    pen.fillStyle = `hsl(${i / FRAMES * 360} 45% 35%)`;
    pen.fillRect(x, y, CELL, CELL);
    pen.fillStyle = '#f4f1ea';
    pen.fillRect(x + 52, y + 52, 24, 24);
    pen.beginPath();
    pen.arc(x + 64 + Math.cos(turn * 4) * 40, y + 64 + Math.sin(turn * 4) * 40, 9, 0, Math.PI * 2);
    pen.fill();
  }

  const view = document.querySelector('#lens').getContext('2d');
  const button = document.querySelector('button');
  let playing = false, start = 0, held = 0, shown = -1;

  function draw(frame) {
    if (frame === shown) return;            // nothing new to paint
    shown = frame;
    view.drawImage(sheet, (frame % GRID) * CELL, Math.floor(frame / GRID) * CELL,
                   CELL, CELL, 0, 0, 256, 256);
  }
  function loop(now) {
    if (!playing) return;
    held = now - start;
    draw(Math.floor(held / 1000 * FPS) % FRAMES);
    requestAnimationFrame(loop);
  }
  function play(on) {
    playing = on;
    button.textContent = on ? 'Pause' : 'Play';
    if (on) { start = performance.now() - held; requestAnimationFrame(loop); }
  }
  button.onclick = () => play(!playing);
  draw(0);
  play(!matchMedia('(prefers-reduced-motion: reduce)').matches);
</script>
</html>
```

**With reduced motion.** It shows the first frame and waits for Play. This is built into the code above.

**When not to use it.** For ordinary clips. A `<video>` file is normally smaller, streams, and is easier to control. The grid is worth it when frames must feed a 3D surface or stay exactly in step with something else.

## 8. A dive from one scene into the next

**What it does.** The view rushes into the centre of the first scene, streaks outward, and clears into the second. You can reverse it half-way.

**How it works**

1. Keep both scenes as pictures.
2. Move one number from 0 to 1 over two seconds.
3. Use it to enlarge the first scene six times and the second a little (1.3 times), so both seem to move forward together.
4. For the streaks, draw the same scene 14 times, each slightly larger and fainter. The effect is strongest in the middle.
5. Swap scenes while the streaks are strongest, so the change is hidden.
6. If the button is pressed again, send the number back from where it is.

**Key numbers.** On the site the move is a 3 s timeline played 1.5 times faster, so about 2 s, and its blur averages 30 samples of the picture in a shader (a small program on the graphics card). This example: 2 s, 14 copies, swap between 45% and 65%. The picture is cropped to fill the window, so shapes stay round on a phone.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width">
<title>Dive transition</title>
<style>
  body { margin: 0; overflow: hidden; background: #101418; font: 600 16px system-ui; }
  canvas { position: fixed; inset: 0; width: 100%; height: 100%; object-fit: cover; }
  button { position: fixed; left: 50%; bottom: 40px; translate: -50%; padding: .8rem 1.4rem; font: inherit; }
</style>
<canvas aria-hidden="true"></canvas>
<button>Enter the room</button>
<script>
  const canvas = document.querySelector('canvas'), out = canvas.getContext('2d');
  const button = document.querySelector('button');
  const W = canvas.width = 960, H = canvas.height = 600;
  const still = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Two placeholder pictures. Replace with images or your own scenes.
  function picture(paint) {
    const c = document.createElement('canvas');
    c.width = W; c.height = H;
    paint(c.getContext('2d'));
    return c;
  }
  const outside = picture(p => {
    p.fillStyle = '#101418'; p.fillRect(0, 0, W, H);
    ['#e4572e', '#17bebb', '#ffc914', '#76b041'].forEach((colour, i) => {
      p.strokeStyle = colour; p.lineWidth = 34; p.beginPath();
      p.arc(W / 2, H / 2, 200, i * Math.PI / 2 + .06, (i + 1) * Math.PI / 2 - .06); p.stroke();
    });
    p.fillStyle = '#fff'; p.beginPath(); p.arc(W / 2, H / 2, 60, 0, 7); p.fill();
  });
  const inside = picture(p => {
    p.fillStyle = '#24343a'; p.fillRect(0, 0, W, H);
    p.fillStyle = '#17bebb'; p.fillRect(0, H * .7, W, H * .3);
    p.fillStyle = '#ffc914';
    for (let i = 0; i < 5; i++) p.fillRect(120 + i * 160, 200 + (i % 2) * 40, 90, 220);
  });

  // Speed streaks: the same picture several times, each a little larger.
  function draw(image, zoom, blur, alpha) {
    const copies = blur > .01 ? 14 : 1;
    for (let i = 0; i < copies; i++) {
      const s = zoom * (1 + blur * i / copies);
      out.globalAlpha = alpha / (i + 1);      // equal share for every copy
      out.drawImage(image, (W - W * s) / 2, (H - H * s) / 2, W * s, H * s);
    }
    out.globalAlpha = 1;
  }
  const inOut = t => t < .5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2;
  const mix = (a, b, t) => a + (b - a) * t;
  const step = (a, b, t) => Math.min(1, Math.max(0, (t - a) / (b - a)));

  function render(t) {
    const e = inOut(t), blur = Math.sin(t * Math.PI) * .7;
    if (still) {                               // plain fade
      draw(outside, 1, 0, 1); draw(inside, 1, 0, t); return;
    }
    const swap = step(.45, .65, t);
    if (swap < 1) draw(outside, mix(1, 6, e), blur, 1);
    if (swap > 0) draw(inside, mix(1, 1.3, e), blur, swap);
  }

  let position = 0, goal = 0, last = 0, running = false;
  function tick(now) {
    const change = Math.min(now - last, 50) / (still ? 200 : 2000);
    last = now;
    position = goal > position ? Math.min(goal, position + change) : Math.max(goal, position - change);
    render(position);
    if (position !== goal) requestAnimationFrame(tick); else running = false;
  }
  button.onclick = () => {                     // can be reversed half-way
    goal = goal ? 0 : 1;
    button.textContent = goal ? 'Go back' : 'Enter the room';
    if (!running) { running = true; last = performance.now(); requestAnimationFrame(tick); }
  };
  render(0);
</script>
</html>
```

**With reduced motion.** A plain 0.2 s fade, with no movement or streaks. This is built into the code above.

**When not to use it.** For everyday page changes. Two seconds is long when someone moves often between pages, and zooming is one of the movements most likely to cause dizziness.

## If you only take three things

1. **Wait 200 ms before reacting to a hover.** It costs nothing and stops large effects from firing by accident.
2. **Keep text and controls under a second** and save long movements for scene changes.
3. **Add what the original leaves out:** Escape, visible focus, keyboard access and reduced motion.
