# 38 · Sofia — workplace-complaint software, Canada
https://mysofia.ca/en/ · captured 2026-12-23
Legal software sold with floating interface cards, stacked paper-like sections and pages that shrink into cards. Footer
credit: Tux (site 31). Listed in Louis Paquet's portfolio (site 2).

## Concept & art direction
The headline says complicated things need simple answers, and the first screen acts it out: ten pieces of the product
land all over the headline, then file themselves into a tidy wall.
Folder tabs, stacked sheets and window frames carry the office theme; warm photos and pastels calm a hard subject.

## Typography
| Use | Font, tracking | Size/line, desktop → phone |
|---|---|---|
| H1, closing question | Cambon Light, -0.02em | 128px/1.2 (closing 1.0) → 50 |
| Section titles; feature titles | Cambon Light, -0.02em | 69px/1; 69px/1.25 → 35/1 |
| Intro statements | Inter 400, -0.02em | 32px/1.1 → 25 |
| Small card titles | Cambon Light | 29px/1.15 → 32 |
| Folder tabs | Inter 400 | 26px, line 70px → 22px, line 50px |
| FAQ questions | Arial (fallback) | 23px/1.05 → 18 |
| Step counter | Cambon Light, -0.02em | 21px/1 → 22 |
| Body, nav, buttons | Inter 400 | 18px/1.15 → 18 |
| FR, Login | Inter 500, uppercase | 12px/1.1 → 13 |

Sizes follow the shorter side of the window: H1 is `min(9.26vw, 14.26vh)`, body `min(20px, min(1.32vw, 2.04vh))`.
At 1440×900 the height decides. Cambon is commercial (General Type Studio); free stand-in: Newsreader Light. Inter is
free.

## Colour
Charcoal `#1E1E1E` for text and footer, paper `#F3F3EF`, white header. One action colour, mauve `#5D4B7A`. Sections and
cards take one flat pastel each: orange-beige `#F2DABC`, blue `#CBCEDA`, green `#D4D9C9`, brown-beige `#DBD4CD`. Grey
labels `#9194A5`.

## Layout
16 columns, 20px gutters and margins, breakpoint 1024px. Big text left, small paragraph far right. Every section is a sheet with 20–25px corners; cards and media have 10px.

## Components
- **Header**: white 70px bar. Scrolling down, it slides off but the three links stay as a white 56px pill; scrolling up
  brings the bar back.
- **Button**: mauve pill. Hover: the background grows to 1.1 while a dark circle opens from its centre.
- **Widget wall**: four columns of 335px, mixing photos and interface cards with counting numbers (Lottie).
- **Media frame**: padlock, address and three circles over the media, like a browser window.
- **Feature stepper**: title, "1 — 5" counter and media stay put while five steps scroll by.
- **"Learn more" sheet**: rises from the bottom over a 20% dark veil, with arrows through seven features.
- **Folder cards** (FAQ): tab with one slanted edge; one answer open at a time, plus turns to minus.
- **Bottom tabs** (Features page): "Main features" and "Pricing" wait at the window's foot as stacked sheet edges;
  click jumps there.
- **Pricing**: three cards, then a comparison table. **404**: title and button on plain blue.

## Motion
Values read from the site's scripts and styles. Curves: A `cubic-bezier(.435,.25,.15,.965)`, B `cubic-bezier(.215,.61,.355,1)`.

| What | How |
|---|---|
| H1 | words rise 110% out of a mask, 1.2s power2.inOut, .0175s apart |
| Hero cards | from about 1s: fade and scale .6→1, .6s `elastic.out(1.2,.75)`, .12s apart; 2s after that starts, fly to the wall, .8s power2.inOut, .12s apart |
| Wall on scroll | columns drift 100, -60, 50, -80px; scrub .5, 1, .75, 1.5s |
| Video | scale .497→.997 while its top goes from 90% of the window to 70px; never shrinks back |
| Three cards | outer two turn from -5° and 5° to 0, pivot 150% down; middle drifts 10%→-10% |
| Sheets | finished section pins; a charcoal layer goes 0→1 as the next slides over (window height minus 50px). Mouse devices only |
| Photo, closing section, footer | photo stays pinned while its heading scrolls off and the next sheet covers it; closing section and footer are uncovered from beneath the sheet above |
| Avatars in a sentence | width 0→1em, 1s `cubic-bezier(.645,.045,.355,1)`; faces swap every 1.8s |
| Feature step | media wipes between 80% and 20% of the window; title words rise .6s A, delay .3s + .075s each |
| Passing cards | small ones travel 100%→-100% of their height, scrub 1s |
| Page change | old page shrinks to .6 (.75s power2.out) and drops 100vh (1s expo.inOut); new one grows from .57, .75s power2.inOut, starting at .5s |
| Footer ovals | fan out to 45, 45, 47, 52, 65°, 1.2s B, .075s apart |
| Closing button hover | pale oval behind the title grows from 0, turning 15°→-32°, .6s A |
| Link underline; button | .6s A; background .6s B |
| Answers; sheet; phone menu | .3s B; .6s A; .6s A |

## Tech
Nuxt (Vue), WordPress as content source, GSAP 3.11.2 with ScrollTrigger and Flip, Lottie. Wheel scrolling is
smoothed by their own code: each frame covers 14% of the remaining distance. 101 requests, 1.9 MB.

## Mobile
No scattered cards: headline, paragraph, video. Features become a plain list, and the tilted cards straighten one by
one. Round-ended burger button top right; its blue menu drops from above. "Get started" floats at the bottom through
the hero.

## Corners explored
Home, Features & Pricing, FAQ, Contact, French home, 404, feature sheet, page change, footer, "Stop animations" (hidden
until keyboard focus), reduced motion, phone menu, phone FAQ and pricing.

## Steal this
1. **Mess, then order.** Lay out the finished wall below a full-height hero; only the animation scatters it. Needs
   `.wall` as a grid (four columns, 20px gap, up to ten cards) and `overflow-x:clip` on `body`. The spots are the site's own,
   rounded. Like the site, it skips screens under 1024px: give those a simpler wall.
   ```js
   const cards = [...document.querySelectorAll('.wall > *')];
   const spots = [[44,-5],[52,28],[14,79],[65,61],[57,49],[12,12],[5,59],[74,86],[79,21],[31,41]]; // top vh, left vw
   if (matchMedia('(min-width:1024px) and (prefers-reduced-motion:no-preference)').matches) addEventListener('load', () =>
     cards.forEach((c, i) => {
       const r = c.getBoundingClientRect(), [top, left] = spots[i % spots.length];
       const at = `translate(${left*innerWidth/100 - r.x}px, ${top*innerHeight/100 - r.y}px)`;
       c.animate([
         { opacity:0, transform:at + ' scale(.6)', easing:'cubic-bezier(.3,1.5,.6,1)' },
         { opacity:1, transform:at + ' scale(1)', offset:.21 },
         { opacity:1, transform:at + ' scale(1)', offset:.71, easing:'cubic-bezier(.65,0,.35,1)' },
         { opacity:1, transform:'none' }
       ], { duration:2800, delay:1000 + i*120, fill:'backwards' });
     }));
   ```
2. **Sheets that darken.** Put one-screen sections directly after each other in one wrapper, each with its own `--bg`.
   ```css
   .sheet { position:sticky; top:0; min-height:100vh; border-radius:20px; background:var(--bg) }
   .sheet::after { content:""; position:absolute; inset:0; border-radius:inherit;
     background:#1e1e1e; opacity:var(--p,0); pointer-events:none }
   ```
   ```js
   const sheets = [...document.querySelectorAll('.sheet')];
   addEventListener('scroll', () => sheets.forEach((s, i) => {
     const next = sheets[i + 1]; if (!next) return;
     const p = 1 - next.getBoundingClientRect().top / innerHeight;
     s.style.setProperty('--p', Math.min(1, Math.max(0, p)));
   }), { passive:true });
   ```
3. **Folder tab.** `<section class="folder"><h2>Features</h2>…</section>`.
   ```css
   .folder { --c:#cbceda; position:relative; margin-top:70px; padding:28px;
     background:var(--c); border-radius:0 20px 20px 20px }
   .folder > h2 { position:absolute; left:0; bottom:calc(100% - 1px); margin:0; padding:0 28px;
     font:400 26px/70px Inter,sans-serif; background:var(--c); border-radius:20px 20px 0 0 }
   .folder > h2::after { content:""; position:absolute; left:calc(100% - 1px); bottom:0; width:.5em;
     height:75%; background:linear-gradient(to bottom left, transparent 50%, var(--c) 0) }
   ```
4. **Links that outlive the header.** On scrolling down, hide the fixed bar with `translateY(-70px)` and give the
   link pill inside it `translateY(70px)`: both .6s with curve A, so the pill seems never to move.
5. **Fanned ovals.** Five ellipses (ratio 152/320) in a row, `transform-origin:50% 100%`. When the footer appears, set
   `transform:translate(25%,0) rotate(45deg)`, in that order: angles as above, shifts 0, 25, 48, 70, 95% of their own width;
   lift the last two by 2 and 5% of their height.

## Watch out
- Phone menu is broken: three of its links are empty and lead to `/en/undefined/`, a blank page.
- Prices show only "-".
- Under reduced motion, CSS transitions stop but the hero cards still fly.
- "Stop animations" is not remembered in local storage.
- FAQ questions and some buttons fall back to Arial: `button` does not inherit fonts unless told to.

## Not verified
Form and newsletter (nothing sent), the app behind Login, privacy page, tablet, other browsers. How the FAQ folders
overlap at first was seen, not traced. No cookie panel was noticed.
