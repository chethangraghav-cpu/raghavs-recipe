# 34 · Bromont — contest page: win your name on a ski run
https://staging--bromont-winter-2023-2024.netlify.app/ · captured 2026-12-23
A one-screen poster with a peephole onto a snowy hill and a trail sign that spells your name. By TUX; digital
creative director Louis Paquet (site 2), code Adrien Vanderpotte and Michaël Garcia (source: Grenier aux nouvelles).

This is the staging copy, in French. The contest is over, so the button says "Concours terminé" (contest finished).

## Concept & art direction
You see your name on the mountain before any form. First a flat navy poster: prize cards, giant title, one button. The
mouse cuts a round window onto the hill; a click opens it to full screen, where a wooden signpost rises and types three
sample names, then "Ton nom ici" (your name here), and waits for yours.

## Typography
Chalet Book Bold 700 (House Industries, commercial), 400 in dialog text; tracking -0.02em except on the sign. Free
stand-in: Arimo or Hanken Grotesk Bold.

| Use | Size/line, 1440×900 → phone | Design px |
|---|---|---|
| Title, capitals | 137.5px/.85 → 38.7 | 150 |
| Sign, capitals | 105.4px/.8 → 40 | 115 |
| Dialog title | 68.7px/1 → 40 | 75 |
| Cards, buttons (dialog text) | 22px/.85 (1.25) → 20 | 24 |
| Small text; footer | 16.5px/1.1 → 16; 14px | 18; 15 |

Design px (calculated): shares of a 1512×982 screen; the tighter side wins.

## Colour
Navy `#213569`, sign blue `#244BB2`, white plates and buttons, title `#E3E3E3`, small text and outlines `#D1D8E6` (9.2:1
and 8.3:1 on navy, calculated).

## Layout
One 100svh screen; 30px margins, 20px gutters. Four 330×150px cards, title right below; button, text line and wordmark
centred at the bottom, links bottom right. Layers: poster, scene, then button and links.

## Components
- **Prize card**: 3px outline, 23px radius. **Button**: white pill, 49px high.
- **Sign**, sized in em of its letters: 1.6em high, white edge .08em, corners .2em; a white plate with a blue square, the
  trail symbol, sits at its left end. The whole grows from 333 to 1292px: a 10px middle strip is
  scaled across, both ends slide out by half, so corners never distort.
- **Name field**: invisible input, 12 letters at most. The placeholder has 11, so the first key fits, then replaces it.
- **Dialogs** (Infos, Terms, form): scratched white plastic, 72vw wide; the round X sticks while the panel scrolls.

## Motion
| What | How |
|---|---|
| Title | 1s after load, letters rise their own height and fade in: 1s `power4.out`, .02s apart from the centre, lines .25s apart |
| Cards | 1s later, fall from above: 1.2s `elastic.out(.4,.4)`, .04s apart; button and logo rise 4vh, `back.out(2)` |
| Hole | radius 0 → 8vw at first mouse move, .5s `power4.inOut`; follows in .4s `power3.out`; closes on `mouseleave` |
| Click | radius 200vw, 1s `power4.inOut`; .4s in, the sign rises 100vh: .6s `back.out(1)`, overshoots 33px |
| Sample names | .65s after the click: .1s per letter, .6s pause, .04s per deletion |
| Mouse in scene | sign turns 2° to -2° around its foot, `perspective: 20vw`; near snow slides 46px, trees 28px, sky 2px; .6s `power3.out` |
| Hover | button `#D1D8E6` .2s, label leaves upwards, returns from below; links navy .3s `cubic-bezier(.215,.61,.355,1)` |
| Dialog | rises one screen, navy veil to 25%, .6s `power2.out`; closing first scrolls back to its top |
| 404 → home | navy sheet wipes upwards: covers 1s, uncovers 1s, `power2.inOut` |

## Tech
Nuxt 3, GSAP 3.12.2, OGL (WebGL), Splitting.js, Netlify. The hill is a Vimeo film (chairlift, snow), 540p to 1080p by
window width; a grey depth picture steers the parallax shader. 8.9 MB, 7.5 of it film.

## Mobile
Below 1024px the poster scrolls and shows one prize card at a time, next every 4s. The hole opens by itself to 20vw,
between title and button. Dialogs full width, no tilt or depth.

## Corners explored
Hole, click, typing limits, three dialogs (form opened by script), 404, keyboard, reduced motion, widths 390–1920.

## Steal this
1. **One design pixel.** Write sizes as multiples of `--u`: the poster scales as one.
   ```css
   :root { --u: min(100vw / 1512, 100svh / 982) }
   h1 { font-size: max(30px, 150 * var(--u)) }
   ```
2. **Peephole, then full screen.** `@property` gives each value its own timer; curves ≈ `power3.out`, `power4.inOut`.
   ```html
   <section class="cover">
     <h1>Your title</h1>
     <div class="scene"></div>
     <button>Enter</button>
   </section>
   <style>
   @property --x { syntax:'<length>'; inherits:false; initial-value:0px }
   @property --y { syntax:'<length>'; inherits:false; initial-value:0px }
   @property --r { syntax:'<length>'; inherits:false; initial-value:0px }
   .cover { position:relative; height:100svh; overflow:hidden; background:#213569; color:#fff }
   .cover button { position:relative }
   .scene { position:absolute; inset:0; display:grid; place-items:center; background:#b9cbe0 url(hill.jpg) center/cover;
     --x:50vw; --y:50svh; clip-path:circle(var(--r) at var(--x) var(--y));
     transition:--x .4s cubic-bezier(.25,1,.5,1), --y .4s cubic-bezier(.25,1,.5,1), --r .5s cubic-bezier(.83,0,.17,1) }
   @media (hover:none) { .scene { --r:20vw } }
   .peek .scene { --r:8vw }
   .open .scene { --r:200vw; transition-duration:.4s, .4s, 1s }
   .open > button { visibility:hidden }
   </style>
   <script>
   const cover = document.querySelector('.cover'), scene = cover.querySelector('.scene');
   cover.onpointermove = e => {
     const box = cover.getBoundingClientRect();
     scene.style.setProperty('--x', e.clientX - box.left + 'px');
     scene.style.setProperty('--y', e.clientY - box.top + 'px');
     cover.classList.add('peek');
   };
   cover.onpointerleave = () => cover.classList.remove('peek');
   cover.onclick = () => cover.classList.add('open');
   </script>
   ```
3. **Sign that fits its text.** A hidden copy sets the width. It works alone. With recipe 2, put the `<label>` inside
   `.scene` and the rest after it: the sign waits below, hidden so Tab skips it, rises on `.open` (exactly `back.out(1)`)
   and takes the cursor.
   ```html
   <label class="sign"><input maxlength="12" value="Your name" aria-label="Name on the sign"></label>
   <style>
   .sign { display:inline-grid; padding:.3em .4em; border:.08em solid; border-radius:.2em; background:#244bb2;
     color:#fff; font:700 max(30px, 7vw)/1 Arimo, sans-serif; text-transform:uppercase }
   .sign::after { content:attr(data-t) '.'; grid-area:1/1; visibility:hidden; white-space:pre }
   .sign input { all:unset; grid-area:1/1; width:0; min-width:100%; text-align:center }
   .sign:focus-within { outline:3px solid #244bb2; outline-offset:4px }
   .scene .sign { visibility:hidden; transform:translateY(100vh) }
   .open .sign { visibility:visible; transform:none; transition:transform .6s .4s cubic-bezier(.333,1.333,.667,1) }
   </style>
   <script>
   const sign = document.querySelector('.sign'), field = sign.querySelector('input');
   (field.oninput = () => sign.dataset.t = field.value)();
   field.onfocus = () => field.select();
   document.querySelector('.cover')?.addEventListener('click', () => field.focus({ preventScroll:true }));
   </script>
   ```
4. **Depth from one photo.** Paint a grey copy, white for near. In a full-screen shader (needs a WebGL library such
   as OGL):
   `texture2D(photo, uv + .1 * mouse * texture2D(depth, uv).r)`, `mouse` = (.5 - x/width, y/height - .5) × .4.
   Without WebGL, stack three cut-out layers: set `--m` from -1 (mouse left) to 1 (right) and give them
   `translate:calc(var(--m) * 1px)`, 14px and 23px, the nearest most.
5. **One soft bounce.** For the cards, ≈ `elastic.out(.4,.4)`.
   ```css
   .card { animation:drop 1.2s both cubic-bezier(.22,1.5,.26,.93) }
   @keyframes drop { from { transform:translateY(calc(-100% - 5vh)) } }
   ```

## Watch out
- At line height .85 the accent of "À" hits the O above: "NOM" reads "NQM".
- Splitting swaps the `<h1>` for an `aria-hidden` copy; no heading remains.
- Reduced motion only stops link fades. For the recipes add `@media (prefers-reduced-motion:reduce)
  { .scene, .open .sign { transition:none } .card { animation:none } }`.
- `<html>` has no `lang`, so a screen reader may read the French with the wrong voice.
- Three invisible tab stops on the first screen.
- The light text line vanishes over the snow.
- Twelve wide letters overflow a phone: 486px of 390.

## Not verified
Sending the form; the shareable sign picture (code only); Safari, Firefox, real phones.
