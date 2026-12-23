# 37 · Latitude — workplace harassment prevention and mediation firm, Canada
https://latitudemgmt.ca/ · captured 2026-12-23
A painful subject told calmly: serif sentences, sand and slate, one ring everywhere. Credits link to Tux (tux.co); listed
in Louis Paquet's portfolio (site 2).

## Concept & art direction
Pages open with one serif sentence, key words in sand, near a soft office photo. The ring dotting the logo's "i" returns
as menu button, footer mark, service icons and slider cursor. Photos open from a mask or travel onwards.

## Typography
| Use | Font | Size/line, desktop → phone |
|---|---|---|
| Big statements | Amasis MT W1G | 105.4px/1.1 → 35 |
| Opening sentences, sheet titles | Amasis | 36.7px/normal → 28 |
| Menu links; card titles | Amasis | 32px → 28; 21.1px/normal → 20 |
| Service labels | Amasis, capitals, .08em | 16.5px/normal → 14 |
| Buttons; body, footer | Calibre | 19.2px/1.2 → 18; 17px/1.5 → 17 |

Weight 400, sentence case, tracking 0 unless noted. Sizes follow width or height, whichever is tighter:
`font-size:max(35px, min(7.6vw, 11.7vh))` equals 115px on a 1512 × 982 window. Commercial fonts: Amasis (Ron Carpenter,
Monotype), Calibre (Kris Sowersby, Klim). Free stand-ins: Aleo, Hanken Grotesk.

## Colour
Beige page `#EFEDE9`, deeper beige `#DFD7CD` (menu, About), slate `#B3BECA` sections; blue `#1B3F60` text, buttons and
service panels, 60% for secondary text. Key words sand `#B08D6B`, white on slate. Yellow `#E8BC79` marks what is active:
sheet backdrop, chosen options.

## Layout
12 columns, 35px gutters, 25px margins from 1024px; below that 6 columns, 15px gutters and margins. Home: sentence on
five columns from x 737.5px, last column free for the menu, full-width 16:9 film from y 412px. Closing statement: 230px of
air above and below. Team: six portraits per row; articles: five.

## Components
- **Header**: logo, "Menu", 51px ring, no bar; recolours per section. Scrolling down hides only the logo.
- **Menu**: beige panel over the top half; links 48px apart, 60% on hover.
- **Button**: 46px high, 5px corners; a slate circle grows from the centre, vanishing at once on leaving.
- **Contact button**: 49px disc with a pencil, fixed bottom right on every page; recolours per section, grows 1.2 on
  hover.
- **Sheet** (service, profile, article): white, 975px wide, over 90% yellow, each with its own address. Closing returns
  focus to the link.
- **Contact**: 63.5px fields; slider: 440px portrait disc over a city photo, click either half.

## Motion
| What | How |
|---|---|
| Hovers, menu, sheet | .6s `cubic-bezier(.215,.61,.355,1)`; menu links .075s apart |
| Page change | blue sheet grows from the bottom 1s, waits 1s, shrinks out the top 1s, `power2.inOut` |
| Home entrance | header drops 1s after 1s; lines rise 40px, 1s, .1s apart (closing statement 80px, 1.6s); film unmasks 2s after .5s; button after 2s |
| Travelling photo (About, Team) | scroll carries it from 322px to 702.5px wide, into an empty slot below |
| Pinned words (home) | held one screen height; photo doubles, lines turn in from 60°, .6s lag |
| Word swap | every 1.6s letters squash flat .4s, .05s apart; next word grows .38s later |
| Services | half-screen panels move sideways; icon circle rolls in from -60°, 2s |
| Value cards (About, Culture) | endless strip, 100px/s; hover slows it to a stop (read in the code) |
| Word cloud (Culture) | four layers trail the scroll by up to .21s, shift 1–4% with the mouse |
| Contact slider | 1.5s `power4.inOut`; advances after 5s |

## Tech
Nuxt 3, Netlify, WordPress, GSAP 3.12.2 + ScrollTrigger, Splitting.js, Lottie, Vimeo; home-made smooth scroll (84% of a
wheel step in 184ms). Home: 96 requests, 2.1 MB without the film.

## Mobile
Below 1024px everything stacks: no pinned words or travelling photo, and services scroll downwards. Phones:
one-column menu, 69px close disc at the sheet's foot, full-screen slider with arrows and dots.

## Corners explored
Ten French pages, English home and Sofia, sheets, filter, cookie options, contact choices (nothing sent), 404, keyboard
focus, reduced motion, tablet, phone.

## Steal this
1. **Travelling photo.** Scrolling flies the photo into an empty slot in the next section.
   ```html
   <section class="hero"><img class="fly" src="photo.jpg" alt=""></section>
   <section class="next"><div class="spot"></div></section>
   <style>
   .hero, .next { position:relative; height:100vh }
   .fly { position:absolute; right:25px; bottom:-190px; width:22vw; object-fit:cover; transform-origin:0 0; z-index:1 }
   .spot { position:absolute; inset:0 0 0 50% }
   @media (max-width:1023px) { .spot { left:0 } }
   </style>
   <script>
   const [fly, spot] = document.querySelectorAll('.fly, .spot');
   const travel = () => {
     fly.style = `aspect-ratio:${spot.offsetWidth}/${spot.offsetHeight}`;
     const a = fly.getBoundingClientRect(), b = spot.getBoundingClientRect(), p = Math.min(1, scrollY / (b.y + scrollY));
     fly.style.transform = `translate(${(b.x-a.x)*p}px,${(b.y-a.y)*p}px) scale(${1+(b.width/a.width-1)*p})`;
   };
   if (matchMedia('(max-width:1023px), (prefers-reduced-motion:reduce)').matches) {
     spot.append(fly); fly.style = 'position:static; width:100%; height:100%';
   } else { ['scroll','resize'].forEach(e => addEventListener(e, travel)); travel() }
   </script>
   ```
2. **Squashing word swap.** Words share one grid cell, so nothing jumps. The `aria-label` gives screen readers one
   plain sentence.
   ```html
   <h2 aria-label="Teams that are open, respectful and calm.">
     Teams that are <span class="swap"><b>open.</b><b>respectful.</b><b>calm.</b></span></h2>
   <style>
   .swap { display:inline-grid }
   .swap b { grid-area:1/1; font-weight:inherit; white-space:pre }
   .swap i { display:inline-block; font-style:normal; transform:scaleY(0); transform-origin:50% 30%;
     transition:transform .4s cubic-bezier(.895,.03,.685,.22) calc(var(--i)*50ms) }
   .swap .on i { transform:none; transform-origin:50% 70%;
     transition:transform .4s cubic-bezier(.165,.84,.44,1) calc(380ms + var(--i)*50ms) }
   </style>
   <script>
   const words = document.querySelectorAll('.swap b'); let turn = 0;
   words.forEach(w => w.innerHTML = [...w.textContent].map((c,i) => `<i style="--i:${i}">${c}</i>`).join(''));
   const show = () => words.forEach((w,i) => w.classList.toggle('on', i === turn % words.length));
   show();
   if (!matchMedia('(prefers-reduced-motion:reduce)').matches) setInterval(() => { turn++; show() }, 1600);
   </script>
   ```
3. **Header matching its section.** Dark sections get `data-ink="#fff"`; the fixed header gets
   `color:var(--ink); transition:color .6s`.
   ```js
   const parts = [...document.querySelectorAll('section')];
   const paint = () => document.documentElement.style.setProperty('--ink',
     parts.findLast(s => s.getBoundingClientRect().top <= 85)?.dataset.ink || '#1b3f60');
   addEventListener('scroll', paint); paint();
   ```
4. **Counter-moving mask.** Frame and photo move in opposite directions, so the photo stays put.
   ```html
   <div class="mask"><div><img src="photo.jpg" alt=""></div></div>
   <style>
   .mask, .mask div { overflow:hidden }
   .mask img { display:block; width:100% }
   @media (prefers-reduced-motion:no-preference) {
     .mask div, .mask img { animation:rise 2s cubic-bezier(.86,0,.07,1) .5s both }
     .mask img { animation-name:sink }
   }
   @keyframes rise { from { transform:translateY(100%) } }
   @keyframes sink { from { transform:translateY(-100%) scale(1.6) } }
   </style>
   ```
5. **Disc slider.** Portraits in a round box over city photos. New pair on top, 1.5s: portrait frame scales 0 → 1, its
   image 2 → 1; city enters from 100%, the old one leaves to -50%.

## Watch out
- Contrast (calculated): sand on beige 2.6:1, white on slate 1.9:1; large text needs 3:1.
- Reduced motion stops only CSS transitions; entrance, smooth scroll and letters keep moving.
- At the page end the returning logo covers the newsletter line.
- Sheets stay blank until their text arrives: 1.9s for one article.
- No focus ring; focus only borrows the hover look.

## Not verified
Home film (Vimeo refused this browser), form sending, Safari, real phones, ctrl-wheel zoom (the code cancels every wheel
event). Recipe curves approximate GSAP's.
