# Apple: ten effects rebuilt

Ten effects from https://www.apple.com worth learning, captured in December 2026.

**About the code.** Every example is written from scratch with plain HTML, CSS and JavaScript. No library is needed. Shapes, colours and words are placeholders; nothing comes from the site. Copy one into an `.html` file and open it.

**Take the idea, not the look.** Apple asks others not to imitate its website design, logos or typefaces, and its typeface is not licensed for websites. So bring your own colours, words, pictures and type. The examples use the system font only as a stand-in.

**Tested.** All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

**Young browser features.** Example 2 uses `linear()`, 4 uses `interpolate-size` and `::details-content`, 7 uses `@starting-style`. In a browser without them everything still works; it only opens at once instead of gliding.

**Key numbers** are the site's own, measured in a window of 1440 x 900 px or read in its style sheets, unless the text says they belong to the example. The examples use sizes, times and words of their own.

**Reduced motion** is a system setting for people who get dizzy or sick from movement. The site has rules for it, and every example here respects it.

| # | Effect | Difficulty | Runs on phones |
|---|---|---|---|
| 1 | Menu that unfolds in a wave | medium | becomes a full-screen list |
| 2 | Gallery with a control that splits in two | medium | yes |
| 3 | Product bar that comes loose | medium | yes |
| 4 | Pills that open into explanations | medium | picture on top |
| 5 | Frosted sheet over a still picture | easy | yes |
| 6 | Picture that steps back into its screen | medium | yes |
| 7 | Card that opens the whole story | easy | sheet from the bottom |
| 8 | Questions that lead to a price | medium | yes |
| 9 | Comparison whose names stay in view | medium | two columns |
| 10 | Switch whose words change colour at the edge | easy | yes |

## 1. Menu that unfolds in a wave

**What it does.** Pointing at a word unrolls one wide panel under the bar. Its links arrive one after the other, like a small wave, and the page behind goes soft. Moving on to the next word swaps the links at once: the wave plays only when the menu opens.

**How it works**
1. Behind every panel lies one plain box, 100 px high. The script measures the panel and stretches the box to that height with `scaleY`. (The site animates the height itself; stretching costs the browser less.)
2. Every link carries its number in `--i`. Its delay is that number times a small step, so the links follow each other.
3. Going from one word to the next adds a class that takes all delays away.
4. A short wait before opening: a pointer that only passes by opens nothing. A slightly longer wait before closing forgives a small slip.
5. Every word is a normal link. Next to it sits a small arrow button for the keyboard, which shows when it has the focus. Escape closes the panel and puts the focus back.
6. In a narrow window the same list becomes a full-screen menu. Its rows arrive in a wave too, and the arrows open each part in place.

**Key numbers.** The panel starts about 0.28 s after the pointer arrives and grows in 0.254 s with `cubic-bezier(.4,0,.6,1)`. Links take 0.32 s, start 4 px higher and follow each other by 20 ms. The page behind is blurred by 20 px. From word to word the links swap in 0.12 s. On a phone the panel needs 0.42 s; its rows are 28 px semibold text, 46 px apart, and follow each other by 20 ms.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Menu that unfolds in a wave</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.5 system-ui, sans-serif; color: #23262d; background: #f4efe4; }
  ul { list-style: none; padding: 0; }
  a { color: inherit; text-decoration: none; }
  a:hover { text-decoration: underline; text-underline-offset: .2em; }
  button { font: inherit; color: inherit; background: none; border: 0; cursor: pointer; }
  :focus-visible { outline: 3px solid #b4491f; outline-offset: 2px; border-radius: 4px; }
  main { padding: 18vh 8vw; max-width: 60rem; }
  h1 { font-size: clamp(40px, 7vw, 88px); line-height: 1; margin-bottom: .4em; text-wrap: balance; }

  .top { position: sticky; top: 0; z-index: 2; height: 48px; background: #f4efe4; }
  .burger { display: none; }
  .words { position: relative; z-index: 1; display: flex; justify-content: center; gap: 28px; height: 100%; }
  .words > li { display: flex; align-items: center; }
  .words > li > a { font-size: 14px; padding: 12px 4px; }
  .more { width: 24px; height: 24px; opacity: 0; }              /* only the keyboard needs it, so it shows on focus */
  .more::before { content: "▾"; }
  .more:focus-visible { opacity: 1; }

  /* One plain box is stretched behind every panel. Stretching is cheap: nothing is laid out again. */
  .sheet { position: absolute; inset: 48px 0 auto; height: 100px; background: #fffdf8;
           transform: scaleY(0); transform-origin: top; transition: transform .26s cubic-bezier(.45,0,.4,1); }
  .veil { position: fixed; inset: 0; z-index: 1; background: rgb(244 239 228 / .5); -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px);
          opacity: 0; pointer-events: none; transition: opacity .3s; }
  .veil.on { opacity: 1; }

  .panel { position: absolute; inset: 48px 0 auto; padding: 36px max(24px, 50vw - 460px) 60px; display: grid; grid-template-columns: 1fr 2fr; gap: 40px;
           visibility: hidden; transition: visibility 0s .12s; }
  .panel .big { font-size: 26px; font-weight: 600; line-height: 1.25; }
  .panel ul + ul { columns: 2; column-gap: 40px; }
  .panel li { break-inside: avoid; padding: 5px 0; }
  .panel li a { display: inline-block; opacity: 0; translate: 0 -6px; transition: opacity .1s, translate 0s .1s; }
  .open .panel { visibility: visible; transition: none; }
  .open .panel li a { opacity: 1; translate: 0; transition: opacity .3s, translate .3s cubic-bezier(.2,.6,.3,1);
                      transition-delay: calc(90ms + var(--i) * 22ms); }
  .moving .open .panel li a { transition-duration: .14s; transition-delay: 0s; }   /* from word to word: no wave, just a swap */

  @media (max-width: 720px) {
    .burger { display: block; position: absolute; right: 12px; z-index: 2; height: 48px; padding: 0 12px; }
    .sheet, .veil { display: none; }
    .words { position: fixed; inset: 48px 0 0; height: auto; flex-direction: column; justify-content: start; gap: 0; padding: 16px 28px 60px;
             background: #fffdf8; overflow: auto; visibility: hidden; opacity: 0; transition: opacity .2s, visibility 0s .2s; }
    .unfolded .words { visibility: visible; opacity: 1; transition: opacity .2s; }
    .words > li { flex-wrap: wrap; justify-content: space-between; opacity: 0; translate: 0 -10px; }
    .unfolded .words > li { opacity: 1; translate: 0; transition: opacity .28s, translate .28s; transition-delay: calc(120ms + var(--n) * 25ms); }
    .words > li > a { font-size: 30px; font-weight: 600; }
    .more { width: 48px; height: 48px; font-size: 22px; opacity: 1; }
    .open .more { rotate: 180deg; }
    .panel { position: static; width: 100%; padding: 0 0 20px; display: none; }
    .open .panel { display: block; }
    .panel ul + ul { columns: auto; margin-top: 12px; }
  }
  .hide { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }
  @media (prefers-reduced-motion: reduce) { *, ::before { transition-duration: .01s !important; transition-delay: 0s !important; translate: none !important; } }
</style>

<header class="top">
  <button class="burger" aria-expanded="false" aria-controls="words">Menu</button>
  <nav aria-label="Main">
    <ul class="words" id="words">
      <li><a href="#lamps">Lamps</a><button class="more" aria-expanded="false" aria-controls="p1"><span class="hide">Lamps: all links</span></button>
        <div class="panel" id="p1"><ul class="big">
          <li><a href="#1">Desk lamps</a></li><li><a href="#2">Floor lamps</a></li><li><a href="#3">Wall lamps</a></li><li><a href="#4">Garden lamps</a></li></ul>
          <ul><li><a href="#5">Find a size</a></li><li><a href="#6">Compare two lamps</a></li><li><a href="#7">Spare parts</a></li><li><a href="#8">Bulbs</a></li>
          <li><a href="#9">Repair guide</a></li><li><a href="#10">Return an old lamp</a></li></ul></div></li>
      <li><a href="#shades">Shades</a><button class="more" aria-expanded="false" aria-controls="p2"><span class="hide">Shades: all links</span></button>
        <div class="panel" id="p2"><ul class="big">
          <li><a href="#11">Paper</a></li><li><a href="#12">Linen</a></li><li><a href="#13">Glass</a></li></ul>
          <ul><li><a href="#14">Colours</a></li><li><a href="#15">Cleaning</a></li><li><a href="#16">Samples by post</a></li></ul></div></li>
      <li><a href="#workshop">Workshop</a><button class="more" aria-expanded="false" aria-controls="p3"><span class="hide">Workshop: all links</span></button>
        <div class="panel" id="p3"><ul class="big">
          <li><a href="#17">How we work</a></li><li><a href="#18">Visit us</a></li></ul>
          <ul><li><a href="#19">Opening hours</a></li><li><a href="#20">Jobs</a></li></ul></div></li>
    </ul>
  </nav>
  <div class="sheet"></div>
</header>
<div class="veil"></div>
<main><h1>Point at a word above</h1><p>Placeholder text for the page behind the menu. It goes soft while the menu is open, so the links are the only sharp thing in view.</p></main>

<script>
  const top_ = document.querySelector('.top'), sheet = document.querySelector('.sheet'), veil = document.querySelector('.veil');
  const burger = document.querySelector('.burger'), words = [...document.querySelectorAll('.words > li')];
  let open = null, timer;

  function show(word) {
    clearTimeout(timer);
    if (word === open) return;
    top_.classList.toggle('moving', Boolean(open && word));
    for (const w of [open, word]) {
      w?.classList.toggle('open', w === word);
      w?.querySelector('.more').setAttribute('aria-expanded', w === word);
    }
    open = word;
    sheet.style.transform = `scaleY(${word ? word.querySelector('.panel').offsetHeight / 100 : 0})`;
    veil.classList.toggle('on', Boolean(word));
  }
  const soon = (word, ms) => { clearTimeout(timer); timer = setTimeout(show, ms, word); };
  const narrow = matchMedia('(max-width: 720px)');

  words.forEach((word, n) => {
    word.style.setProperty('--n', n);
    word.querySelectorAll('.panel a').forEach((a, i) => a.style.setProperty('--i', i));
    // A short wait before opening: a pointer that only passes by opens nothing
    word.addEventListener('pointerenter', e => { if (e.pointerType === 'mouse' && !narrow.matches) soon(word, open ? 60 : 150); });
    word.querySelector('.more').addEventListener('click', () => show(word === open ? null : word));
  });
  top_.addEventListener('pointerleave', e => { if (e.pointerType === 'mouse' && !narrow.matches) soon(null, 220); });
  top_.addEventListener('focusout', e => { if (!narrow.matches && !top_.contains(e.relatedTarget)) show(null); });
  addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    if (top_.classList.contains('unfolded')) { burger.click(); burger.focus(); }
    else if (open) { const back = open.querySelector('.more'); show(null); back.focus(); }
  });
  burger.addEventListener('click', () => {
    const on = top_.classList.toggle('unfolded');
    burger.setAttribute('aria-expanded', on);
    burger.textContent = on ? 'Close' : 'Menu';
    document.documentElement.style.overflow = on ? 'hidden' : '';
    document.querySelector('main').inert = on;                         // the page behind a full-screen menu cannot be reached with Tab
    if (!on) show(null);
  });
  narrow.addEventListener('change', () => { if (top_.classList.contains('unfolded')) burger.click(); show(null); });
</script>
</html>
```

**Reduced motion.** Panel, links and blur are there at once; nothing travels.

**When not to use it.** On a site with five pages: a plain row of links is quicker. When people look for one thing among hundreds, give them a search field as well.

## 2. Gallery with a control that splits in two

**What it does.** A row of large cards moves on by itself. Its control rises from below as one circle, stretches, and splits into a row of dots and a round button. The dot of the current card is a small bar that fills while the card is on show.

**How it works**
1. The row is an ordinary list that scrolls sideways with `scroll-snap`, so fingers, trackpads and arrow keys work without a script.
2. The dots and the button are two boxes. At first the dots are cut to a circle with `clip-path` and the button lies on top of it: you see one circle.
3. When half of the gallery is in view, the control rises. A moment later the cut opens and the button slides to its own place, so one shape seems to split.
4. Both moves use a spring: `linear()` with a list of points that goes a little too far and comes back.
5. The bar inside the dot is an animation, and that animation is also the clock. When it ends, the next card comes, so bar and card can never drift apart.
6. The clock stops when the gallery leaves the window, when someone presses pause and when someone moves the cards by hand. After the last card the button offers to play again.

**Key numbers.** Cards are 1260 x 612 px with a radius of 28 px, 20 px apart. The row of dots is 192 x 56 px and the button 56 px, both `rgba(42,42,45,.72)` with a blur of 7 px. Dots are 8 px, the current one 48 px. A card stays for 6.15 s; the move to the next takes about 0.9 s, slow at both ends. The control starts 180 px lower. The home page uses the same pattern with cards of 943 x 523 px that stay for about 5 s.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Gallery with a control that splits in two</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.5 system-ui, sans-serif; color: #f6f1e7; background: #1b1d22; padding: 70vh 0 90vh; }
  h2 { font-size: clamp(32px, 5vw, 60px); line-height: 1.05; padding: 0 max(20px, 50vw - 560px) 32px; }
  .track { list-style: none; display: flex; gap: 20px; padding: 0 max(20px, 50vw - 560px); overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; }
  .track:focus-visible { outline: 3px solid #ffb35c; outline-offset: 6px; }
  .card { flex: 0 0 min(1120px, 100%); height: min(66vh, 560px); border-radius: 26px; padding: clamp(24px, 4vw, 48px); scroll-snap-align: center;
          background: radial-gradient(circle at 72% 60%, var(--a), transparent 46%), var(--b); }
  .card p { max-width: 22em; font-size: clamp(20px, 2.2vw, 28px); font-weight: 600; line-height: 1.25; text-wrap: balance; }

  .dock { --size: 52px; --wide: calc(var(--n) * 24px + 64px);              /* --n is the number of cards, set by the script */
          position: sticky; bottom: 20px; margin-top: 24px; display: flex; justify-content: center; gap: 12px;
          translate: 0 140px; transition: translate .8s var(--spring);
          --spring: linear(0, .118, .36, .609, .809, .944, 1.019, 1.051, 1.055, 1.046, 1.031, 1.018, 1.008, 1.002, .998, .997, .998, 1); }
  .dots, .play { height: var(--size); background: rgb(64 66 74 / .78); -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); }
  /* Together they look like one circle: the row of dots is cut to a circle and the button lies on top of it. */
  .dots { width: var(--wide); padding: 0 16px; display: flex; justify-content: center; border-radius: 26px;
          clip-path: inset(0 calc(var(--wide) / 2 - 58px) 0 calc(var(--wide) / 2 + 6px) round 26px); }
  .play { width: var(--size); border: 0; border-radius: 50%; color: inherit; cursor: pointer; display: grid; place-items: center;
          translate: calc(var(--wide) / -2 - 6px) 0; }
  .dots button { width: 24px; height: 100%; padding: 0; border: 0; background: none; cursor: pointer; display: grid; place-items: center; opacity: 0;
                 transition: width .45s cubic-bezier(.4,0,.2,1), opacity .3s; }
  .dots i { position: relative; width: 8px; height: 8px; border-radius: 4px; background: rgb(255 255 255 / .5); overflow: hidden; transition: width .45s cubic-bezier(.4,0,.2,1); }
  .dots [aria-current=true] { width: 56px; }
  .dots [aria-current=true] i { width: 46px; }
  .dots b { position: absolute; inset: 0; border-radius: 4px; background: #fff; clip-path: inset(0 100% 0 0 round 4px); }
  .dock.in { translate: 0; }
  .dock.apart .dots { clip-path: inset(0 round 26px); transition: clip-path .85s var(--spring); }
  .dock.apart .play { translate: 0; transition: translate .85s var(--spring); }
  .dock.apart .dots button { opacity: 1; transition-delay: 0s, .2s; }
  .dock :focus-visible { outline: 3px solid #ffb35c; outline-offset: -4px; border-radius: 26px; }
  .play svg { width: 20px; fill: currentColor; }
  .play path { display: none; }
  .play[data-now=pause] .pause, .play[data-now=play] .go, .play[data-now=again] .again { display: block; }
  @media (prefers-reduced-motion: reduce) { .dock, .dock * { transition: none !important; } }
</style>

<section aria-roledescription="carousel" aria-labelledby="tour">
  <h2 id="tour">Five things about the lamp</h2>
  <ul class="track" tabindex="0" aria-label="Cards, scroll sideways">
    <li class="card" style="--a:#ffb35c;--b:#5b2a1a"><p>Placeholder one. The arm stays where you leave it.</p></li>
    <li class="card" style="--a:#8fd3c0;--b:#173f3a"><p>Placeholder two. The shade turns all the way round.</p></li>
    <li class="card" style="--a:#f3a6b8;--b:#4a1c34"><p>Placeholder three. Warm light in the evening.</p></li>
    <li class="card" style="--a:#a9b8ff;--b:#1f2852"><p>Placeholder four. The base holds your keys.</p></li>
    <li class="card" style="--a:#ffe27a;--b:#54430f"><p>Placeholder five. Every part can be replaced.</p></li>
  </ul>
  <div class="dock"><div class="dots" role="group" aria-label="Choose a card"></div>
    <button class="play" data-now="play" aria-label="Play"><svg viewBox="0 0 20 20" aria-hidden="true">
      <path class="pause" d="M4 3h4v14H4zM12 3h4v14h-4z"/><path class="go" d="M5 2.5 17 10 5 17.5z"/>
      <path class="again" d="M10 3a7 7 0 1 0 7 7h-2.4A4.6 4.6 0 1 1 10 5.4V8l5-4-5-4z"/></svg></button></div>
</section>

<script>
  const STAY = 5000;
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const track = document.querySelector('.track'), cards = [...track.children];
  const dock = document.querySelector('.dock'), play = dock.querySelector('.play');
  let now = -1, wanted = !calm, seen = false, clock;
  dock.style.setProperty('--n', cards.length);

  const dots = cards.map((card, i) => {
    const dot = document.createElement('button');
    dot.type = 'button';
    dot.setAttribute('aria-label', `Card ${i + 1} of ${cards.length}`);
    dot.innerHTML = '<i><b></b></i>';
    dot.addEventListener('click', () => go(i));
    dock.querySelector('.dots').append(dot);
    return dot;
  });
  const middle = card => card.offsetLeft + card.offsetWidth / 2;
  const go = i => track.scrollTo({ left: middle(cards[i]) - track.clientWidth / 2, behavior: calm ? 'instant' : 'smooth' });

  // The bar that fills inside the dot IS the timer: when it is full, the next card comes. The two can never drift apart.
  function arrive(i) {
    now = i;
    dots.forEach((d, k) => d.setAttribute('aria-current', k === i));
    clock?.cancel();
    clock = dots[i].querySelector('b').animate({ clipPath: ['inset(0 100% 0 0 round 4px)', 'inset(0 0 0 0 round 4px)'] }, { duration: STAY, fill: 'both' });
    clock.onfinish = () => { if (now < cards.length - 1) go(now + 1); else { wanted = false; label('again'); } };
    run();
  }
  function run() {
    if (wanted && seen) clock.play(); else clock.pause();
    label(wanted ? 'pause' : 'play');
  }
  function label(what) { play.dataset.now = what; play.setAttribute('aria-label', { pause: 'Pause', play: 'Play', again: 'Play again' }[what]); }

  play.addEventListener('click', () => {
    if (play.dataset.now === 'again') { wanted = true; go(0); if (now === 0) arrive(0); return; }
    wanted = !wanted; run();
  });
  track.addEventListener('scroll', () => {
    const at = track.scrollLeft + track.clientWidth / 2;
    const near = cards.reduce((a, b) => Math.abs(middle(b) - at) < Math.abs(middle(a) - at) ? b : a);
    if (cards.indexOf(near) !== now) arrive(cards.indexOf(near));
  }, { passive: true });
  // Someone who moves the cards by hand wants to read: stop the clock
  for (const what of ['pointerdown', 'keydown']) track.addEventListener(what, () => { wanted = false; run(); });
  track.addEventListener('wheel', e => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) { wanted = false; run(); } }, { passive: true });

  arrive(0);
  new IntersectionObserver(([e]) => {
    seen = e.isIntersecting; run();
    dock.classList.toggle('in', seen);
    if (seen) setTimeout(() => dock.classList.add('apart'), calm ? 0 : 420);
  }, { threshold: .5 }).observe(track);
</script>
</html>
```

**Reduced motion.** The gallery does not start by itself, the control stands in its place from the start, and the cards change without sliding.

**When not to use it.** For anything people must see: many never get past the first card. With more than about seven cards the dots stop being useful.

## 3. Product bar that comes loose

**What it does.** A thin bar with the name of the product and a buy button belongs to the page at first. At the top edge it lets go of the sides and becomes a floating pill of frosted glass. One button lets the pill grow into a panel with all parts of the page. (On the site's iPhone page the pill slides in from above once the opening picture has passed. The letting go is this example's own version.)

**How it works**
1. The bar is `sticky`. An empty line sits just above it. When that line has left the window, the bar is at the top. An observer reports this, so nothing runs on every scroll step.
2. The strip and the pill are one box. Only the opening through which you see it changes: `clip-path` goes from full width to the middle part with round ends.
3. The pill is half clear and blurs what passes below it.
4. The panel lies under the pill with the same opening. Pressing the button only makes the opening larger, so the pill seems to grow.
5. The links follow each other by 30 ms while the page behind goes soft and stops scrolling.
6. Escape, a press outside, a chosen link, or moving on with the Tab key closes the panel.

**Key numbers.** The pill is 1044 x 64 px and arrives in 0.4 s, `ease-out`. The name is 19 px semibold; the buttons are 28 px high with 12 px text (the example makes them larger, easier to press). It opens into the panel in 0.4 s, `ease-out`; the part with the buy button starts 0.25 s later.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Product bar that comes loose</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  html { scrollbar-gutter: stable; }                 /* nothing jumps sideways when the page is held still */
  body { font: 17px/1.5 system-ui, sans-serif; color: #23262d; background: #ece6d8; }
  .hero { height: 82vh; display: grid; place-content: center; text-align: center; background: #dfd6c2; padding: 24px; }
  .hero h1 { font-size: clamp(48px, 9vw, 128px); line-height: .95; margin-bottom: 16px; text-wrap: balance; }
  section { padding: 16vh max(24px, 50vw - 480px); font-size: clamp(22px, 3vw, 36px); line-height: 1.3; font-weight: 600; }
  a { color: inherit; }
  :focus-visible { outline: 3px solid #b4491f; outline-offset: 2px; }

  .bar { --side: max(12px, 50vw - 480px); --high: 60px;
         position: sticky; top: 12px; z-index: 3; height: var(--high); padding: 0 calc(var(--side) + 14px) 0 calc(var(--side) + 24px);
         display: flex; align-items: center; gap: 10px; }
  /* The strip and the pill are one box. Only the window through which you see it changes, so nothing is laid out again. */
  .bar::before { content: ""; position: absolute; inset: 0; z-index: -1; background: #dfd6c2; clip-path: inset(0 round 0px);
                 transition: clip-path .45s cubic-bezier(.3,0,.2,1), background .45s; }
  .bar.loose::before { clip-path: inset(0 var(--side) round 30px); background: rgb(255 252 245 / .74); -webkit-backdrop-filter: blur(18px) saturate(1.5); backdrop-filter: blur(18px) saturate(1.5); }
  .bar strong { flex: 1; min-width: 0; font-size: 18px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
  .bar button, .bar a { flex: none; font: 600 14px/1 system-ui, sans-serif; border-radius: 99px; padding: 10px 14px; cursor: pointer; text-decoration: none; }
  .bar button { background: none; border: 1px solid currentColor; color: inherit; }
  .bar a { background: #b4491f; color: #fff; }

  .panel { --side: max(12px, 50vw - 480px);
           position: fixed; z-index: 2; inset: 12px 0 auto; padding: 92px max(36px, 50vw - 430px) 40px; max-height: calc(100dvh - 24px); overflow: auto;
           background: #fffcf5; visibility: hidden; clip-path: inset(0 var(--side) calc(100% - 60px) round 30px);
           transition: clip-path .4s cubic-bezier(.3,0,.2,1), visibility 0s .4s; }
  .panel.open { visibility: visible; clip-path: inset(0 max(12px, 50vw - 560px) 0 round 30px); transition: clip-path .45s cubic-bezier(.2,.7,.2,1); }
  .panel ul { list-style: none; padding: 0; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 4px 32px; }
  .panel li { opacity: 0; translate: 0 10px; transition: opacity .15s, translate 0s .15s; }
  .panel.open li { opacity: 1; translate: 0; transition: opacity .35s, translate .35s ease-out; transition-delay: calc(160ms + var(--i) * 30ms); }
  .panel li a { display: block; padding: 10px 0; font-size: 22px; font-weight: 600; text-decoration: none; border-bottom: 1px solid #e3dac8; }
  .veil { position: fixed; inset: 0; z-index: 1; background: rgb(35 38 45 / .28); -webkit-backdrop-filter: blur(16px); backdrop-filter: blur(16px); opacity: 0; pointer-events: none; transition: opacity .4s; }
  .open ~ .veil { opacity: 1; pointer-events: auto; }
  @media (prefers-reduced-transparency: reduce) { .bar.loose::before { background: #fffcf5; } .veil { background: #ece6d8; } }
  @media (prefers-reduced-motion: reduce) { *, ::before { transition-duration: .01s !important; transition-delay: 0s !important; } }
</style>

<div class="hero"><h1>Desk lamp</h1><p>Placeholder line about the product.</p></div>
<div class="edge"></div>
<div class="bar"><strong>Desk lamp</strong><button type="button" aria-expanded="false" aria-controls="inside">On this page</button><a href="#buy">Buy</a></div>
<nav class="panel" id="inside" aria-label="On this page">
  <ul><li><a href="#arm">The arm</a></li><li><a href="#shade">The shade</a></li><li><a href="#light">The light</a></li><li><a href="#base">The base</a></li><li><a href="#parts">Spare parts</a></li><li><a href="#buy">Prices</a></li></ul>
</nav>
<div class="veil"></div>
<section id="arm">Placeholder text. The bar belongs to the page until it reaches the top edge. Then it lets go of the sides and floats.</section>
<section id="shade">Placeholder text. Press the outlined button: the pill grows into a panel, and the page behind it goes soft.</section>
<section id="light">Placeholder text. Scroll back up and the bar joins the page again.</section>
<section id="base">Placeholder text.</section><section id="parts">Placeholder text.</section><section id="buy">Placeholder text.</section>

<script>
  const bar = document.querySelector('.bar'), knob = bar.querySelector('button'), panel = document.querySelector('.panel');
  panel.querySelectorAll('li').forEach((li, i) => li.style.setProperty('--i', i));

  // An empty line above the bar tells us when the bar has reached the top. No work on every scroll step.
  new IntersectionObserver(([e]) => bar.classList.toggle('loose', !e.isIntersecting && e.boundingClientRect.top < 13),
    { rootMargin: '-13px 0px 0px' }).observe(document.querySelector('.edge'));

  function open(on, giveFocus = true) {
    panel.classList.toggle('open', on);
    knob.setAttribute('aria-expanded', on);
    knob.textContent = on ? 'Close' : 'On this page';
    document.documentElement.style.overflow = on ? 'hidden' : '';
    if (!on && giveFocus) knob.focus({ preventScroll: true });
  }
  knob.addEventListener('click', () => open(!panel.classList.contains('open')));
  panel.addEventListener('click', e => { if (e.target.closest('a')) open(false, false); });
  document.querySelector('.veil').addEventListener('click', () => open(false));
  addEventListener('keydown', e => { if (e.key === 'Escape' && panel.classList.contains('open')) open(false); });
  document.addEventListener('focusin', e => { if (panel.classList.contains('open') && !panel.contains(e.target) && !bar.contains(e.target)) open(false, false); });
</script>
</html>
```

**Reduced motion.** Every state changes at once. People who ask their system for less transparency get solid colours instead of glass.

**When not to use it.** On short pages. Together with a second bar that stays at the top: on a phone the two leave little room to read.

## 4. Pills that open into explanations

**What it does.** Beside one large picture stands a list of short pills with a plus. Pressing one lets it grow into a card with a short text, while the picture moves to the part it is about. Only one is open at a time.

**How it works**
1. Every pill is a native `<details>`. All share one `name`, so the browser closes the old one when a new one opens.
2. `interpolate-size: allow-keywords` lets CSS glide from "as wide as the words" to the full width. `::details-content` does the same for the height of the text.
3. The text has a fixed width, so its lines do not wrap again while the pill grows.
4. The plus turns by 45 degrees and becomes a cross.
5. The script only writes the number of the open pill on the picture (`data-step`). CSS holds one position of the picture for each number.
6. Two buttons on the picture lead through the list one by one. On a phone the picture stands above the list and stays in view.

**Key numbers.** Pills are 56 px high with 17 px text; the next one starts 68 px lower. A pill grows into its card for 1 s with a spring (mass 1, stiffness 100, damping 14). The old text leaves in 0.3 s; the new one fades in for 0.6 s after a wait of 0.25 s. On the iPhone Air page the picture is a live 3D model, and the program that draws it is about 1.6 MB before compression.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Pills that open into explanations</title>
<style>
  :root { interpolate-size: allow-keywords; }        /* lets sizes such as "as wide as the words" be animated */
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.45 system-ui, sans-serif; color: #23262d; background: #e9e3d5; padding: 10vh max(20px, 50vw - 600px); }
  h2 { font-size: clamp(32px, 5vw, 60px); line-height: 1.05; margin-bottom: 28px; }
  .look { display: grid; grid-template-columns: minmax(0, 24rem) 1fr; gap: 24px; background: #fffcf5; border-radius: 24px; padding: 28px; min-height: 620px; }
  .list { display: grid; gap: 10px; align-content: center; justify-items: start; }

  details { width: max-content; max-width: 100%; border-radius: 26px; background: #ece6d8; overflow: clip; transition: width .45s cubic-bezier(.45,0,.2,1), background .3s; }
  details[open] { width: 100%; background: #e2dac7; }
  summary { display: flex; align-items: center; gap: 12px; height: 52px; padding: 0 20px 0 12px; font-weight: 600; list-style: none; cursor: pointer; white-space: nowrap; }
  summary::-webkit-details-marker { display: none; }
  summary::before { content: "+"; flex: none; width: 28px; height: 28px; border: 1.5px solid; border-radius: 50%; display: grid; place-items: center; font: 400 20px/1 system-ui; padding-bottom: 2px; transition: rotate .45s cubic-bezier(.45,0,.2,1); }
  details[open] summary::before { rotate: 45deg; }
  details:not([open]) summary:hover { background: #e2dac7; }
  details p { padding: 0 20px 22px 52px; width: min(24rem, 100vw - 96px); }          /* fixed width: the lines do not wrap again while the pill grows */
  details::details-content { height: 0; opacity: 0; transition: height .45s cubic-bezier(.45,0,.2,1), opacity .2s, content-visibility .45s allow-discrete; }
  details[open]::details-content { height: auto; opacity: 1; transition-delay: 0s, .2s, 0s; }

  .stage { position: relative; overflow: hidden; border-radius: 18px; background: #f3eee2; min-height: 300px; }
  .stage svg { position: absolute; inset: 0; width: 100%; height: 100%; }
  .lamp, .head, .glow { transition: transform .9s cubic-bezier(.6,0,.2,1), opacity .6s; transform-box: view-box; }
  .lamp { transform-origin: 200px 200px; }
  .glow { opacity: 0; }
  [data-step="0"] .lamp { transform: translate(-60px, 190px) scale(2.1); }
  [data-step="1"] .lamp { transform: translate(60px, 60px) scale(1.7); }
  [data-step="2"] .lamp { transform: translate(-30px, 90px) scale(1.35); }
  [data-step="2"] .glow { opacity: 1; }
  [data-step="3"] .lamp { transform: translate(10px, -260px) scale(2.3); }
  .steps { position: absolute; right: 16px; bottom: 16px; display: flex; gap: 8px; }
  .steps button { width: 44px; height: 44px; border: 0; border-radius: 50%; background: #23262d; color: #fff; font-size: 18px; cursor: pointer; }
  .steps button:disabled { opacity: .3; cursor: default; }
  :focus-visible { outline: 3px solid #b4491f; outline-offset: 2px; border-radius: 26px; }
  @media (max-width: 760px) { .look { grid-template-columns: minmax(0, 1fr); padding: 14px; } .stage { order: -1; position: sticky; top: 8px; z-index: 1; min-height: 44vh; } }
  @media (prefers-reduced-motion: reduce) { *, ::before, ::details-content { transition-duration: .01s !important; transition-delay: 0s !important; } }
</style>

<h2>The lamp, part by part</h2>
<div class="look">
  <div class="list">
    <details name="look"><summary>Shade</summary><p>Placeholder text about the shade. One short paragraph is enough: the picture does the rest.</p></details>
    <details name="look"><summary>Folding arm</summary><p>Placeholder text about the arm, with the one number people ask for.</p></details>
    <details name="look"><summary>Evening light</summary><p>Placeholder text about the light. The picture beside this shows it switched on.</p></details>
    <details name="look"><summary>Heavy base</summary><p>Placeholder text about the base and what it is made of.</p></details>
  </div>
  <div class="stage">
    <!-- Own drawing as a stand-in. Use photos of one object from the same camera, or a 3D model. -->
    <svg viewBox="0 0 400 400" role="img" aria-label="Drawing of a desk lamp">
      <g class="lamp">
        <path class="glow" d="M246 128 330 330H130l70-226z" fill="#ffd27a"/>
        <path d="M150 322 118 214l104-96" fill="none" stroke="#23262d" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
        <circle cx="118" cy="214" r="10" fill="#b4491f"/>
        <path d="M202 78l60 40-14 26q-34 4-62-14t-14-34z" fill="#b4491f"/>
        <rect x="94" y="318" width="112" height="16" rx="8" fill="#23262d"/>
      </g>
    </svg>
    <div class="steps"><button type="button" aria-label="Previous detail" disabled>↑</button><button type="button" aria-label="Next detail">↓</button></div>
  </div>
</div>

<script>
  const items = [...document.querySelectorAll('.list details')], stage = document.querySelector('.stage');
  const [back, next] = stage.querySelectorAll('button');
  let at = -1;
  // The browser closes the open pill by itself, because all share one name. The script only tells the picture.
  items.forEach((item, i) => item.addEventListener('toggle', () => {
    if (item.open) at = i; else if (at === i) at = -1; else return;
    if (at < 0) delete stage.dataset.step; else stage.dataset.step = at;
    back.disabled = at < 1; next.disabled = at === items.length - 1;
  }));
  back.addEventListener('click', () => { items[at - 1].open = true; });
  next.addEventListener('click', () => { items[at + 1].open = true; });
</script>
</html>
```

**Reduced motion.** Pills open at once and the picture changes without travelling.

**When not to use it.** For facts that everyone needs before buying, such as size or price: text that must be opened is often skipped. The drawing in the example is only a stand-in. Use photos of one object from the same camera, or a 3D model.

## 5. Frosted sheet over a still picture

**What it does.** The first picture stays where it is. As you scroll, a sheet of frosted glass slides over it with the first sentences, and at its lower end it turns into the plain page.

**How it works**
1. The picture is `position: sticky` and exactly one window high. `100svh` counts the bars of a phone browser too, so they do not cover the foot of the picture.
2. The sheet is ordinary page content that comes after it. It scrolls and the picture does not, so the sheet seems to be pushed over the picture.
3. `backdrop-filter: blur()` softens what lies below, and a half-clear colour keeps the text easy to read.
4. The colour of the sheet is a gradient that ends in the colour of the page, so there is no seam.
5. There is no script at all.

**Key numbers.** On the Vision Pro page the picture is 848 px high and stays for 952 px of scrolling. The blur of the sheet is 20 px, under a layer of `#fbfbfd` at 80%.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Frosted sheet over a still picture</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.5 system-ui, sans-serif; color: #1f2a2c; background: #f7f3ea; }
  .still { position: sticky; top: 0; height: 100svh; overflow: hidden; display: flex; align-items: end; justify-content: space-between; gap: 24px; padding: 6vh 6vw; color: #fffdf6; }
  .still svg { position: absolute; inset: 0; width: 100%; height: 100%; z-index: -1; }
  .still h1 { font-size: clamp(44px, 8vw, 112px); line-height: .95; }
  .still a { flex: none; color: #1f2a2c; background: #fffdf6; border-radius: 99px; padding: 12px 20px; font-weight: 600; text-decoration: none; }
  .still a:focus-visible { outline: 3px solid #fffdf6; outline-offset: 3px; }

  /* The sheet is ordinary page content that scrolls. The picture stays, so the sheet seems to be pushed over it. */
  .frost { position: relative; margin-top: 12vh; padding: 16vh 8vw 34vh; min-height: 135svh; text-align: center;
           background: linear-gradient(rgb(247 243 234 / .62) 55%, #f7f3ea);
           -webkit-backdrop-filter: blur(34px) saturate(1.3); backdrop-filter: blur(34px) saturate(1.3); }
  .frost p { max-width: 17em; margin: 0 auto 1.1em; font-size: clamp(28px, 4.2vw, 54px); font-weight: 600; line-height: 1.14; text-wrap: balance; }
  .next { padding: 14vh 8vw; max-width: 60rem; margin: auto; }
  @media (prefers-reduced-transparency: reduce) { .frost { background: #f7f3ea; } }
  @supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) { .frost { background: rgb(247 243 234 / .95); } }
</style>

<div class="cover">
  <header class="still">
    <!-- Own drawing as a stand-in: one strong photo with calm edges works best here. -->
    <svg viewBox="0 0 1600 1000" preserveAspectRatio="xMidYMid slice" aria-hidden="true">
      <defs><linearGradient id="sky" x2="0" y2="1"><stop stop-color="#1f4a5f"/><stop offset=".6" stop-color="#e58f5a"/><stop offset="1" stop-color="#f7cf8a"/></linearGradient></defs>
      <path fill="url(#sky)" d="M0 0h1600v1000H0z"/><circle cx="1060" cy="520" r="120" fill="#fff0c9"/>
      <path fill="#7d4a4a" d="M0 640q260-190 520-40t520-60 560 60v400H0z"/><path fill="#43333f" d="M0 760q300-140 640-20t960-60v320H0z"/><path fill="#1f2a2c" d="M0 880q420-120 900-30t700-40v190H0z"/>
    </svg>
    <h1>Evening<br>light</h1><a href="#next">See more</a>
  </header>
  <div class="frost">
    <p>Placeholder sentence that says in plain words what this is.</p>
    <p>A second one that says what you can do with it.</p>
    <p>A third, short one.</p>
  </div>
</div>
<section class="next" id="next"><h2>The page goes on here</h2><p>Placeholder text on the same plain colour the sheet ended with, so there is no visible seam.</p></section>
</html>
```

**Reduced motion.** Nothing has to be switched off: the only movement is the scrolling itself. With "less transparency" the sheet is solid.

**When not to use it.** Over a busy picture or a film: the blur is worked out again for every frame, which is hard work for older phones.

## 6. Picture that steps back into its screen

**What it does.** A picture fills the whole window. Scrolling makes it smaller, until a frame and a foot come into view: you were looking at a screen all the time. Then one sentence appears.

**How it works**
1. The scene is 2.8 windows high. A box inside it stays pinned while you scroll through.
2. Picture, frame and foot sit in one box, drawn at its final size and shown larger at the start.
3. The script measures how large the box must be so that only its screen fits in the window. That makes it right for every shape of window.
4. The size follows the scrolling as `start ** (1 - way)`. Equal steps shrink by equal factors, which the eye reads as an even speed.
5. The movement uses the first 70% of the way. The last 30% is a rest, so there is time to read the sentence.

**Key numbers.** On the Studio Display XDR page the scene is pinned for 951 px of scrolling. On the MacBook Neo page a laptop shrinks from 2.3 times its size to 1 in a scene pinned for 1,745 px; on the HomeView page the device goes from 2.7 to 0.6 in 1,620 px.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Picture that steps back into its screen</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.5 system-ui, sans-serif; color: #f5efe2; background: #131417; }
  .before, .after { min-height: 70vh; display: grid; place-content: center; text-align: center; padding: 8vw; }
  .before h2 { font-size: clamp(44px, 8vw, 112px); line-height: 1; }
  .scene { height: 280svh; }
  .pin { position: sticky; top: 0; height: 100svh; overflow: hidden; }

  /* Everything that must shrink together sits in one box, drawn at its final size. */
  .rig { position: absolute; left: 50%; top: 9%; width: min(980px, 82vw, 88svh); margin-left: calc(min(980px, 82vw, 88svh) / -2); will-change: transform; }
  .frame { background: #2a2c31; border-radius: 2.2% / 3.6%; padding: 1.6%; box-shadow: inset 0 0 0 1px #4a4d55; }
  .view { aspect-ratio: 16 / 9; overflow: hidden; border-radius: .6%; }
  .view svg { display: block; width: 100%; height: 100%; }
  .foot { width: 34%; aspect-ratio: 34 / 13; margin: auto; background: linear-gradient(#8b8e96, #c9ccd2 30%, #9a9da5); clip-path: polygon(20% 0, 80% 0, 80% 93%, 100% 93%, 100% 100%, 0 100%, 0 93%, 20% 93%); }

  .words { position: absolute; inset: auto 8vw 7vh; text-align: center; font-size: clamp(20px, 2.6vw, 32px); font-weight: 600; line-height: 1.25; opacity: 0; translate: 0 24px; transition: opacity .6s, translate .6s ease-out; }
  .there .words { opacity: 1; translate: 0; }
  @media (max-aspect-ratio: 1) { .rig { top: 24%; } .words { bottom: 24vh; } }
  @media (prefers-reduced-motion: reduce) { .scene { height: auto; } .pin { position: static; height: auto; padding: 8vh 0; } .rig { position: static; margin: auto; transform: none !important; }
    .words { position: static; opacity: 1; translate: 0; transition: none; margin-top: 32px; padding: 0 8vw; } }
</style>

<section class="before"><h2>All you see is the picture.</h2></section>
<section class="scene">
  <div class="pin">
    <div class="rig">
      <div class="frame"><div class="view">
        <!-- Own drawing as a stand-in. A real photo must be large enough to fill the window at the start. -->
        <svg viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Drawing of dunes at night">
          <path fill="#17324d" d="M0 0h1600v900H0z"/><circle cx="1180" cy="250" r="90" fill="#ffe6b0"/>
          <path fill="#c65f3b" d="M0 560q380-220 800-60t800-90v490H0z"/><path fill="#8c3a2e" d="M0 700q300-150 760-30t840-100v330H0z"/><path fill="#4d2130" d="M0 810q500-120 960-20t640-60v170H0z"/>
        </svg></div></div>
      <div class="foot"></div>
    </div>
    <p class="words">Then the frame comes into view, and you know what you were looking at.</p>
  </div>
</section>
<section class="after"><p>The page goes on here.</p></section>

<script>
  const scene = document.querySelector('.scene'), pin = scene.querySelector('.pin'), rig = scene.querySelector('.rig'), view = scene.querySelector('.view');
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  let start = 1, x = 0, y = 0;

  // How big must the whole thing be so that only its screen fits in the window? Measured, so it is right for every window.
  function measure() {
    if (calm.matches) return;
    rig.style.transform = 'none';
    const v = view.getBoundingClientRect(), r = rig.getBoundingClientRect(), p = pin.getBoundingClientRect();
    start = 1.02 * Math.max(p.width / v.width, p.height / v.height);
    x = p.left + p.width / 2 - (v.left + v.width / 2);
    y = p.top + p.height / 2 - (v.top + v.height / 2);
    rig.style.transformOrigin = `${v.left + v.width / 2 - r.left}px ${v.top + v.height / 2 - r.top}px`;
    draw();
  }
  function draw() {
    if (calm.matches) return;
    const box = scene.getBoundingClientRect();
    const way = Math.min(1, Math.max(0, -box.top / (box.height - innerHeight) / .7));      // the last 30% is a rest
    const size = start ** (1 - way);                                                     // equal scroll steps shrink by equal factors: an even speed for the eye
    const left = (size - 1) / (start - 1);
    rig.style.transform = `translate(${x * left}px, ${y * left}px) scale(${size})`;
    scene.classList.toggle('there', way > .9);
  }
  let asked = false;
  addEventListener('scroll', () => { if (!asked) { asked = true; requestAnimationFrame(() => { asked = false; draw(); }); } }, { passive: true });
  addEventListener('resize', measure);
  measure();
</script>
</html>
```

**Reduced motion.** No pinning and no shrinking: the screen stands still with its sentence below.

**When not to use it.** When the picture has nothing to do with a screen, a window or a frame. More than once on a page. The drawing in the example is a stand-in: a real photo must be large enough to fill the window at the start.

## 7. Card that opens the whole story

**What it does.** Every card shows one sentence and a plus. Pressing it opens a window with the whole story, while the page behind goes soft and stays where it is.

**How it works**
1. The window is a native `<dialog>`, opened with `showModal()`. The browser keeps the keyboard inside, closes it on Escape and puts the focus back on the plus.
2. `@starting-style` and `allow-discrete` let it rise and fade in, and out again, without a script.
3. Only the plus is a button. An empty layer that belongs to it covers the card. So the whole card can be pressed, and a screen reader still meets one clear button.
4. `html:has(dialog[open])` holds the page still, and `scrollbar-gutter: stable` keeps it from jumping sideways.
5. The close button is sticky, so it stays in reach in a long story. A press beside the window closes it too.
6. On a phone the window becomes a sheet from the bottom, almost as high as the screen.

**Key numbers.** The window is 816 px wide with a radius of 28 px, and the page behind is blurred by 20 px. The close button is 36 px on `#e8e8ed`. A card under the pointer grows to 1.015 times its size in 0.3 s with `cubic-bezier(0,0,.5,1)`.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Card that opens the whole story</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  html { scrollbar-gutter: stable; }
  html:has(dialog[open]) { overflow: hidden; }                       /* the page behind stays where it is */
  body { font: 17px/1.5 system-ui, sans-serif; color: #23262d; background: #e9e3d5; padding: 12vh max(20px, 50vw - 560px); min-height: 160vh; }
  h2 { font-size: clamp(32px, 5vw, 60px); line-height: 1.05; margin-bottom: 32px; }
  .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(300px, 100%), 1fr)); gap: 20px; }
  .card { position: relative; display: flex; flex-direction: column; min-height: 420px; padding: 26px; border-radius: 26px; color: #fffcf5;
          background: radial-gradient(circle at 70% 72%, var(--a), transparent 42%), var(--b); transition: scale .22s cubic-bezier(.2,.7,.3,1); }
  .card p { font-size: 14px; font-weight: 600; opacity: .85; }
  .card h3 { font-size: 27px; line-height: 1.12; max-width: 9em; }
  .plus { margin: auto 0 0 auto; width: 40px; height: 40px; border: 0; border-radius: 50%; background: #fffcf5; color: #23262d; font: 400 26px/1 system-ui; cursor: pointer; }
  .plus::after { content: ""; position: absolute; inset: 0; border-radius: 26px; }     /* the whole card can be pressed, but there is only one real button */
  .plus:focus-visible { outline: none; }
  .plus:focus-visible::after { outline: 3px solid #b4491f; outline-offset: 4px; }
  @media (hover: hover) { .card:hover { scale: 1.025; } }

  dialog { width: min(780px, 100% - 32px); max-width: none; max-height: min(860px, 100dvh - 64px); margin: auto; padding: 0; border: 0; border-radius: 22px; background: #fffcf5; color: inherit; overflow: auto; overscroll-behavior: contain;
           opacity: 0; translate: 0 28px; transition: opacity .25s, translate .4s cubic-bezier(.2,.8,.2,1), display .4s allow-discrete, overlay .4s allow-discrete; }
  dialog[open] { opacity: 1; translate: 0; }
  dialog::backdrop { background: rgb(35 38 45 / 0); transition: background .35s, -webkit-backdrop-filter .35s, backdrop-filter .35s, display .4s allow-discrete, overlay .4s allow-discrete; }
  dialog[open]::backdrop { background: rgb(35 38 45 / .38); -webkit-backdrop-filter: blur(18px); backdrop-filter: blur(18px); }
  @starting-style { dialog[open] { opacity: 0; translate: 0 28px; } dialog[open]::backdrop { background: rgb(35 38 45 / 0); -webkit-backdrop-filter: blur(0); backdrop-filter: blur(0); } }
  .story { padding: 20px clamp(20px, 7vw, 64px) 64px; }
  .shut { position: sticky; top: 16px; float: right; margin-right: calc(clamp(20px, 7vw, 64px) * -1 + 16px); width: 40px; height: 40px; border: 0; border-radius: 50%; background: #23262d; color: #fff; font: 400 24px/1 system-ui; cursor: pointer; }
  .shut:focus-visible { outline: 3px solid #b4491f; outline-offset: 3px; }
  .story h3 { font-size: clamp(30px, 4.6vw, 48px); line-height: 1.08; margin: 40px 0 28px; max-width: 11em; }
  .story p { font-size: 21px; line-height: 1.4; margin-bottom: 20px; }
  .art { height: 280px; border-radius: 20px; margin: 28px 0; background: radial-gradient(circle at 60% 60%, var(--a), transparent 45%), var(--b); }
  @media (max-width: 600px) { dialog { width: 100%; max-height: none; height: calc(100dvh - 20px); margin: 20px 0 0; border-radius: 22px 22px 0 0; } }
  @media (prefers-reduced-motion: reduce) { .card, dialog, dialog::backdrop { transition-duration: .01s !important; } dialog, .card:hover { translate: none !important; scale: none !important; } }
</style>

<h2>Get to know it</h2>
<div class="cards">
  <article class="card" style="--a:#ffb35c;--b:#5b2a1a"><p>Light</p><h3>Bright for work, warm for evenings.</h3><button class="plus" type="button" aria-haspopup="dialog" data-story="light" aria-label="More about the light">+</button></article>
  <article class="card" style="--a:#8fd3c0;--b:#173f3a"><p>Arm</p><h3>Stays where you leave it.</h3><button class="plus" type="button" aria-haspopup="dialog" data-story="arm" aria-label="More about the arm">+</button></article>
  <article class="card" style="--a:#a9b8ff;--b:#1f2852"><p>Repair</p><h3>Every part can be replaced.</h3><button class="plus" type="button" aria-haspopup="dialog" data-story="repair" aria-label="More about repair">+</button></article>
</div>

<dialog id="light" aria-labelledby="t1" style="--a:#ffb35c;--b:#5b2a1a"><div class="story"><button class="shut" type="button" aria-label="Close">×</button>
  <h3 id="t1">Bright for work, warm for evenings.</h3><p>Placeholder story. The card shows one sentence; everything else waits here, for people who want it.</p><div class="art"></div><p>Placeholder text that goes on for a while, so the window scrolls and the close button stays in reach.</p><p>Placeholder text.</p></div></dialog>
<dialog id="arm" aria-labelledby="t2" style="--a:#8fd3c0;--b:#173f3a"><div class="story"><button class="shut" type="button" aria-label="Close">×</button>
  <h3 id="t2">Stays where you leave it.</h3><p>Placeholder story about the arm.</p><div class="art"></div><p>Placeholder text.</p></div></dialog>
<dialog id="repair" aria-labelledby="t3" style="--a:#a9b8ff;--b:#1f2852"><div class="story"><button class="shut" type="button" aria-label="Close">×</button>
  <h3 id="t3">Every part can be replaced.</h3><p>Placeholder story about repair.</p><div class="art"></div><p>Placeholder text.</p></div></dialog>

<script>
  // showModal() does the hard part by itself: the page behind cannot be reached, Escape closes, and focus returns to the plus.
  document.querySelectorAll('[data-story]').forEach(plus => plus.addEventListener('click', () => {
    const story = document.getElementById(plus.dataset.story);
    story.showModal();
    story.scrollTop = 0;
  }));
  document.querySelectorAll('dialog').forEach(d => d.addEventListener('click', e => {
    if (e.target === d || e.target.closest('.shut')) d.close();      // a press outside the text counts as "close"
  }));
</script>
</html>
```

**Reduced motion.** The window appears without rising, and the cards do not grow.

**When not to use it.** For facts people want to compare or look up: text in a closed window cannot be found with the browser's own search. Put those on the page itself.

## 8. Questions that lead to a price

**What it does.** Choosing a product becomes a short row of questions. At first only one can be answered. Every answer wakes the next question and moves the page on. The picture follows the choice, and the price at the top changes with a small slide.

**How it works**
1. Every question is a `fieldset` with radio buttons, so keyboards and screen readers know what to do. Later questions are `disabled`.
2. An answer switches on the next question. The page moves on only after a tap or a click: with arrow keys every step is an answer, and the page would run away.
3. The script writes colour and size into CSS variables, and the picture follows.
4. The old price fades quickly and the new one rises into its place. The price sits in an `<output>`, so a screen reader can say the new one.
5. `tabular-nums` makes all figures equally wide. The price says "From" until every question has an answer.
6. The last button wakes up when all is chosen. In the example it only shows a message.

**Key numbers.** The chosen answer has a line of 2 px in `#0071e3`, a radius of 12 px and 14 px of room inside. The price slides by its own height in 0.5 s, `ease-out`. Pictures change over 0.4 s. After every answer the page moves to the next question.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Questions that lead to a price</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.45 system-ui, sans-serif; color: #23262d; background: #fffcf5; }
  .sum { position: sticky; top: 0; z-index: 2; display: flex; justify-content: space-between; gap: 20px; padding: 14px max(20px, 50vw - 560px); background: #fffcf5; border-bottom: 1px solid #e3dac8; font-weight: 600; }
  .price { position: relative; display: inline-grid; justify-items: end; overflow: hidden; font-variant-numeric: tabular-nums; }
  .price span { grid-area: 1 / 1; }
  form { display: grid; grid-template-columns: 1fr minmax(0, 24rem); gap: 40px; padding: 6vh max(20px, 50vw - 560px) 30vh; }
  .shot { position: sticky; top: 90px; height: min(70vh, 560px); border-radius: 26px; background: #ece6d8; display: grid; place-items: center; }
  .shot svg { height: 80%; max-width: 90%; }
  .shot .paint { fill: var(--paint, #b4491f); transition: fill .4s; }
  .shot g { transform-box: view-box; transform-origin: 200px 340px; transform: scale(var(--big, .8)); transition: transform .5s cubic-bezier(.3,0,.1,1); }
  h1 { font-size: clamp(34px, 4.6vw, 56px); line-height: 1.05; padding: 7vh max(20px, 50vw - 560px) 0; }

  fieldset { border: 0; padding: 0; margin-bottom: 12vh; min-width: 0; scroll-margin-top: 90px; transition: opacity .4s; }
  fieldset:disabled { opacity: .4; }
  legend { font-size: 24px; line-height: 1.2; font-weight: 600; padding: 0 0 18px; }
  label { position: relative; display: flex; justify-content: space-between; align-items: center; gap: 16px; padding: 18px; margin-bottom: 12px; border-radius: 14px; box-shadow: inset 0 0 0 1px #a59c89; cursor: pointer; }
  label small { display: block; font-size: 14px; color: #6c675c; }
  label input { position: absolute; inset: 0; opacity: 0; cursor: inherit; }
  label:has(:checked) { box-shadow: inset 0 0 0 2.5px #b4491f; }
  label:has(:focus-visible) { outline: 3px solid #23262d; outline-offset: 3px; }
  label:has(:disabled) { cursor: default; }
  .dot { width: 34px; height: 34px; border-radius: 50%; background: var(--c); box-shadow: inset 0 0 0 1px rgb(0 0 0 / .2); }
  .done { width: 100%; padding: 16px; border: 0; border-radius: 99px; background: #b4491f; color: #fff; font: inherit; font-weight: 600; cursor: pointer; }
  .done:disabled { opacity: .35; cursor: default; }
  @media (max-width: 760px) { form { grid-template-columns: minmax(0, 1fr); gap: 28px; } .shot { height: 34vh; top: 62px; z-index: 1; box-shadow: 0 0 0 20px #fffcf5; } fieldset { scroll-margin-top: calc(34vh + 84px); } }
  @media (prefers-reduced-motion: reduce) { .shot *, fieldset { transition: none; } }
</style>

<h1>Put your lamp together</h1>
<div class="sum"><span>Desk lamp</span><output class="price" for="order"><span>From $90</span></output></div>
<form id="order">
  <div class="shot"><!-- Own drawing as a stand-in: use one photo per choice, all from the same camera. -->
    <svg viewBox="0 0 400 400" role="img" aria-label="Drawing of the lamp you are choosing"><g>
      <path d="M150 322 118 214l104-96" fill="none" stroke="#23262d" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/><circle cx="118" cy="214" r="10" fill="#23262d"/>
      <path class="paint" d="M202 78l60 40-14 26q-34 4-62-14t-14-34z"/><rect x="94" y="318" width="112" height="16" rx="8" fill="#23262d"/></g></svg></div>
  <div>
    <fieldset><legend>How big is your table?</legend>
      <label><input type="radio" name="size" value="small" data-cost="0"><span>Small<small>32 cm</small></span>$90</label>
      <label><input type="radio" name="size" value="large" data-cost="40"><span>Large<small>46 cm</small></span>$130</label></fieldset>
    <fieldset disabled><legend>Which colour goes with your room?</legend>
      <label><input type="radio" name="colour" value="#b4491f" data-cost="0"><span>Brick</span><i class="dot" style="--c:#b4491f"></i></label>
      <label><input type="radio" name="colour" value="#2f6b62" data-cost="0"><span>Pine</span><i class="dot" style="--c:#2f6b62"></i></label>
      <label><input type="radio" name="colour" value="#d9a441" data-cost="0"><span>Honey</span><i class="dot" style="--c:#d9a441"></i></label></fieldset>
    <fieldset disabled><legend>Should the light be dimmable?</legend>
      <label><input type="radio" name="bulb" value="plain" data-cost="0"><span>No, on and off is enough</span>+ $0</label>
      <label><input type="radio" name="bulb" value="dim" data-cost="15"><span>Yes, dimmable</span>+ $15</label></fieldset>
    <button class="done" disabled>Continue</button>
  </div>
</form>

<script>
  const form = document.querySelector('form'), price = document.querySelector('.price'), sets = [...form.querySelectorAll('fieldset')], done = form.querySelector('.done');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const money = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD', maximumFractionDigits: 0 });
  let byHand = false, shown = 'From $90';
  form.addEventListener('pointerdown', () => { byHand = true; });
  form.addEventListener('keydown', () => { byHand = false; });

  form.addEventListener('change', e => {
    const next = sets[sets.indexOf(e.target.closest('fieldset')) + 1];
    if (next?.disabled) {
      next.disabled = false;
      // Move on only after a tap or a click. With arrow keys every step is a "change", and the page would run away.
      if (byHand) next.scrollIntoView({ behavior: calm ? 'instant' : 'smooth', block: 'center' });
    }
    const chosen = [...form.querySelectorAll(':checked')], left = sets.length - chosen.length;
    done.disabled = left > 0;
    const { size, colour } = Object.fromEntries(new FormData(form));
    form.style.setProperty('--big', size === 'large' ? 1.05 : .8);
    if (colour) form.style.setProperty('--paint', colour);
    say((left ? 'From ' : '') + money.format(90 + chosen.reduce((sum, i) => sum + Number(i.dataset.cost), 0)));
  });

  // The old price fades quickly and the new one rises into its place. A screen reader hears only the new one.
  function say(text) {
    if (text === shown) return;
    shown = text;
    const old = price.lastElementChild, now = document.createElement('span');
    now.textContent = text;
    price.append(now);
    if (calm) return old.remove();
    old.ariaHidden = 'true';
    old.animate({ opacity: [1, 0] }, { duration: 140, fill: 'both' }).onfinish = () => old.remove();
    now.animate({ transform: ['translateY(60%)', 'none'], opacity: [0, 1] }, { duration: 380, delay: 90, easing: 'cubic-bezier(.2,.8,.2,1)', fill: 'both' });
  }
  form.addEventListener('submit', e => { e.preventDefault(); done.textContent = 'Example only: nothing was ordered'; });
</script>
</html>
```

**Reduced motion.** Price and picture change at once, and the page goes to the next question without gliding.

**When not to use it.** For two or three choices that fit side by side. Never use the steps to hide costs: show the full price as soon as you know it.

## 9. Comparison whose names stay in view

**What it does.** Three products stand side by side in a long table. The row with their names stays at the top while you scroll, and every name is a list from which you can choose another product. One tick box hides everything that is equal (this box is the example's own idea).

**How it works**
1. It is a real `<table>` with a sticky head. Every column starts with a `<select>`.
2. The data is one short list per product, always in the same order. `null` means "does not have it" and shows as a dash.
3. Every row is a small group: a line with the name of the row, a line with the values. So a screen reader knows what a value belongs to.
4. After a change only the values that are different fade in. Equal ones do not blink, so the eye sees what changed.
5. The tick box compares the columns you can see and hides the groups where all are equal.
6. In a narrow window the third column goes away, and it no longer counts in the comparison.

**Key numbers.** The site has three lists with 42 models each, 305 x 57 px. The row of names stays in view, and a row of prices stays below it, on a page that is 22,655 px high. A missing feature shows as a dash.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Comparison whose names stay in view</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.4 system-ui, sans-serif; color: #23262d; background: #fffcf5; padding: 10vh max(16px, 50vw - 520px) 50vh; }
  h2 { font-size: clamp(34px, 5.4vw, 64px); line-height: 1.05; margin-bottom: 20px; }
  .only { display: inline-flex; gap: 10px; align-items: center; padding: 10px 0 28px; cursor: pointer; }
  .only input { width: 20px; height: 20px; accent-color: #b4491f; }

  table { width: 100%; border-collapse: separate; border-spacing: 0; table-layout: fixed; }
  thead { position: sticky; top: 0; z-index: 1; background: #fffcf5; }
  thead th { padding: 12px 8px; border-bottom: 1px solid #cfc6b3; text-align: left; vertical-align: top; }
  select { width: 100%; padding: 12px 8px; border: 1px solid #a59c89; border-radius: 12px; background: #fff; color: inherit; font: inherit; font-weight: 600; }
  select:focus-visible { outline: 3px solid #b4491f; outline-offset: 2px; }
  thead small { display: block; padding: 8px 4px 0; font-size: 14px; font-weight: 400; }
  tbody th { text-align: left; font-size: 14px; font-weight: 600; color: #6c675c; padding: 26px 8px 4px; }
  tbody td { padding: 0 8px 26px; font-size: 19px; font-weight: 600; border-bottom: 1px solid #ebe4d4; overflow-wrap: anywhere; }
  .no { color: #a59c89; }
  /* On a phone two columns are enough. The third stays in the page for wider windows. */
  @media (max-width: 640px) { .third { display: none; } tbody td { font-size: 17px; } }
</style>

<h2>Compare lamps</h2>
<label class="only"><input type="checkbox"> Show only what differs</label>
<table>
  <caption style="position:absolute;clip-path:inset(50%);width:1px;height:1px;overflow:hidden">Three lamps side by side. Choose others at the top of each column.</caption>
  <thead><tr></tr></thead>
</table>

<script>
  // Your data goes here: one line per lamp, always in the order of ROWS. null means "does not have it".
  const ROWS = ['Height', 'Light', 'Dimmable', 'Arm', 'Weight', 'Cable', 'Spare parts'];
  const LAMPS = {
    'Desk lamp S': ['$90',  '32 cm', '450 lumen', null, 'One joint', '1.1 kg', '1.8 m', '10 years'],
    'Desk lamp L': ['$130', '46 cm', '800 lumen', '3 steps', 'Two joints', '1.6 kg', '1.8 m', '10 years'],
    'Floor lamp':  ['$210', '158 cm', '1100 lumen', 'Stepless', 'Two joints', '4.2 kg', '2.5 m', '10 years'],
    'Wall lamp':   ['$75',  '18 cm', '350 lumen', null, null, '0.6 kg', null, '10 years'],
  };
  const names = Object.keys(LAMPS), table = document.querySelector('table'), head = table.tHead.rows[0], only = document.querySelector('.only input');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const third = i => i === 2 ? ' class="third"' : '';

  head.innerHTML = [0, 1, 2].map(i => `<th scope="col"${third(i)}><select aria-label="Lamp ${i + 1}">${names.map((n, k) => `<option${k === i ? ' selected' : ''}>${n}</option>`).join('')}</select><small></small></th>`).join('');
  // Every row is a small group of its own: a line with the name, a line with the values. So a screen reader knows which name belongs to a value.
  table.insertAdjacentHTML('beforeend', ROWS.map(r => `<tbody><tr><th scope="rowgroup" colspan="3">${r}</th></tr><tr>${[0, 1, 2].map(i => `<td${third(i)}></td>`).join('')}</tr></tbody>`).join(''));
  const groups = [...table.tBodies];
  const picks = [...head.querySelectorAll('select')];

  function fill(i, fade) {
    const lamp = LAMPS[picks[i].value];
    const cells = [head.querySelectorAll('small')[i], ...groups.map(g => g.rows[1].cells[i])];
    cells.forEach((cell, k) => {
      if (cell.textContent === (lamp[k] ?? '–')) return;                      // an equal value does not blink
      cell.textContent = lamp[k] ?? '–';
      cell.classList.toggle('no', lamp[k] === null);
      if (fade && !calm) cell.animate({ opacity: [0, 1], transform: ['translateY(6px)', 'none'] }, { duration: 260, easing: 'ease-out' });
    });
    differ();
  }
  function differ() {
    const shown = picks.filter(p => p.offsetParent).map(p => LAMPS[p.value]);          // hidden third column does not count
    groups.forEach((g, k) => { g.hidden = only.checked && shown.every(lamp => lamp[k + 1] === shown[0][k + 1]); });
  }
  picks.forEach((p, i) => { p.addEventListener('change', () => fill(i, true)); fill(i, false); });
  only.addEventListener('change', differ);
  const narrow = matchMedia('(max-width: 640px)');
  const columns = () => { groups.forEach(g => { g.rows[0].cells[0].colSpan = narrow.matches ? 2 : 3; }); differ(); };
  narrow.addEventListener('change', columns); columns();
</script>
</html>
```

**Reduced motion.** New values appear without fading.

**When not to use it.** For products that differ in one point: say it in a sentence. With fewer than about five rows a normal table is enough.

## 10. Switch whose words change colour at the edge

**What it does.** A few words sit in one dark pill. The light pill behind the chosen word slides to the next one, and the letters change colour exactly where its edge passes. Above it the picture changes. (On the site the words fade to their new colour. The exact edge is this example's own version.)

**How it works**
1. The words exist twice: light on dark as buttons, and dark on light as a copy that lies exactly on top.
2. You see the copy only through a `clip-path` in the shape of the pill. Moving the pill means changing its left and right side.
3. So the letters change colour at the edge by themselves, and it still looks right when the pill is stopped halfway.
4. The buttons are a real list of tabs: arrow keys, Home and End work. The copy is hidden from screen readers.
5. On a phone the row is wider than the window, so the chosen word scrolls to the middle.

**Key numbers.** The switch is 36 px high with 14 px text (the example is larger). The pill moves in 0.32 s, `ease-out`. The old word changes colour in 0.12 s, the new one in 0.16 s after a wait of 0.16 s. The text below leaves in 0.3 s, then the new one comes in 0.3 s.

```html
<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Switch whose words change colour at the edge</title>
<style>
  * { box-sizing: border-box; margin: 0; }
  body { font: 17px/1.5 system-ui, sans-serif; color: #f6f1e7; background: #17191d; padding: 10vh 20px; display: grid; justify-items: center; gap: 28px; }
  .stage { position: relative; width: min(960px, 100%); height: min(56vh, 480px); border-radius: 26px; overflow: hidden; }
  .stage div { position: absolute; inset: 0; opacity: 0; transition: opacity .45s; background: radial-gradient(circle at var(--x) 60%, var(--a), transparent 48%), var(--b); }
  .stage .on { opacity: 1; }

  .switch { position: relative; max-width: 100%; overflow-x: auto; scrollbar-width: none; border-radius: 99px; }
  .row { display: flex; width: max-content; padding: 4px; border-radius: 99px; background: #34373f; }
  .row > * { flex: none; border: 0; background: none; color: inherit; font: 600 15px/1 system-ui, sans-serif; padding: 13px 18px; white-space: nowrap; }
  .row button { cursor: pointer; }
  .row button:focus-visible { outline: 3px solid #ffb35c; outline-offset: -3px; border-radius: 99px; }
  /* A second copy of the same words, dark on light, lies exactly on top. You see it only through the window of the pill. */
  .copy { position: absolute; inset: 0 auto auto 0; background: #f6f1e7; color: #17191d; pointer-events: none;
          clip-path: inset(4px var(--right, 100%) 4px var(--left, 0px) round 99px); transition: clip-path .34s cubic-bezier(.3,.1,.2,1); }
  .text { max-width: 34em; text-align: center; min-height: 6em; }
  @media (prefers-reduced-motion: reduce) { .copy, .stage div { transition: none; } }
</style>

<div class="stage" aria-hidden="true"><div style="--x:30%;--a:#ffb35c;--b:#5b2a1a"></div><div style="--x:50%;--a:#8fd3c0;--b:#173f3a"></div><div style="--x:70%;--a:#a9b8ff;--b:#1f2852"></div><div style="--x:40%;--a:#ffe27a;--b:#54430f"></div></div>
<div class="switch"><div class="row" role="tablist" aria-label="Rooms">
  <button role="tab" id="t0" aria-controls="text" data-text="Placeholder text for the desk: bright and close.">Desk</button>
  <button role="tab" id="t1" aria-controls="text" data-text="Placeholder text for the reading chair: warm, from the side.">Reading chair</button>
  <button role="tab" id="t2" aria-controls="text" data-text="Placeholder text for the kitchen: wide and even.">Kitchen</button>
  <button role="tab" id="t3" aria-controls="text" data-text="Placeholder text for the bed: low, and off with one tap.">Next to the bed</button></div></div>
<p class="text" id="text" role="tabpanel" tabindex="0"></p>

<script>
  const row = document.querySelector('.row'), tabs = [...row.children], text = document.querySelector('.text'), pictures = document.querySelectorAll('.stage div');
  const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const copy = document.createElement('div');
  copy.className = 'row copy'; copy.ariaHidden = 'true';
  copy.innerHTML = tabs.map(t => `<span>${t.textContent}</span>`).join('');
  row.after(copy);

  function choose(i, focus) {
    const tab = tabs[i];
    tabs.forEach((t, k) => { t.ariaSelected = String(k === i); t.tabIndex = k === i ? 0 : -1; });
    copy.style.setProperty('--left', tab.offsetLeft + 'px');
    copy.style.setProperty('--right', row.offsetWidth - tab.offsetLeft - tab.offsetWidth + 'px');
    pictures.forEach((p, k) => p.classList.toggle('on', k === i));
    text.textContent = tab.dataset.text;
    text.setAttribute('aria-labelledby', tab.id);
    if (focus) tab.focus({ preventScroll: true });
    const box = row.parentElement;                                             // on a phone the row is wider than the window
    box.scrollTo({ left: tab.offsetLeft + tab.offsetWidth / 2 - box.clientWidth / 2, behavior: calm ? 'instant' : 'smooth' });
  }
  tabs.forEach((t, i) => t.addEventListener('click', () => choose(i)));
  row.addEventListener('keydown', e => {
    const at = tabs.findIndex(t => t.ariaSelected === 'true'), last = tabs.length - 1;
    const to = { ArrowRight: at === last ? 0 : at + 1, ArrowLeft: at === 0 ? last : at - 1, Home: 0, End: last }[e.key];
    if (to !== undefined) { e.preventDefault(); choose(to, true); }
  });
  document.fonts.ready.then(() => { copy.style.transition = 'none'; choose(0); requestAnimationFrame(() => requestAnimationFrame(() => { copy.style.transition = ''; })); });
  addEventListener('resize', () => { const at = tabs.findIndex(t => t.ariaSelected === 'true'); if (at >= 0) choose(at); });
</script>
</html>
```

**Reduced motion.** Pill and picture change at once.

**When not to use it.** For more than about five words. For parts of a site that have a page of their own: those need links.

## Using them together

- 1 and 3 both want the top edge. On the site's product pages the menu scrolls away and the product bar takes its place.
- Let one thing move at a time. Put a calm part with plain words between 2, 4 and 6.
- Keep one set of times for the whole page. The site uses about 0.25 to 0.4 s for things people press and about 1 s for large pictures.
