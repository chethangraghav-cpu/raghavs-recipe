# 30 · The Martin Family Initiative — Canadian charity for Indigenous children and youth
https://themfi.ca/ · captured 2026-12-23
Photos seen through slits, ink and flowers. By Tux (site 31), creative director Louis Paquet (site 2).

## Concept & art direction
Key photos are revealed, never just placed. Flat shapes do the rest: five woven page wipes inspired by Indigenous crafts
(says Tux), three flowers, a vase of 23 discs. Best idea: slow connections are offered patterns instead of photos, so
light mode looks designed, not broken. Ground colour tells the page type: mostly beige, navy About, coral Funding,
blue-grey programmes.

## Typography
| Use | Font, case | Size/line, desktop → phone |
|---|---|---|
| Area, About, Funding titles | Louize capitals; small word italic, .65em | 160px/.8 → 48 |
| Big numbers | Libre Baskerville | 183px/1.2 → 100 |
| Programme, article titles | Louize capitals | 105px/.95 → 44 |
| Link tiles; home headline (capitals), quotes | Louize | 75px/1 → 42; 69px/.95 → 38 |
| Area names, tabs | Louize capitals | 32px/.95 → 30 |
| Card titles; intros | Libre Baskerville | 23px/1.35 → 20; 19px/1.45 → 16 |
| Body, nav, buttons | Inter Display | 16.5px/1.45 → 16 |
| Labels | Inter Display 500, capitals, .04em | 12px/.95 → 12 |

Otherwise weight 400, tracking 0. Body `max(16px,min(1.19vw,1.83svh))`: low windows shrink it too. Free stand-in for
Louize (Matthieu Cortat): Linden Hill; the others are free.

## Colour
Beige `#F7F5E8` ground, navy `#01284F` text, coral `#FF583E` accent, blue-grey `#CFDEDC`, white cards and footer, grey
`#B4BBC2` secondary text; the vase adds brown `#705348`, light green `#C9FBA2`. Wide photos fade to coral:
`linear-gradient(rgba(255,88,62,0) 30%,rgba(255,88,62,.75))`.

## Layout
12 columns, 30px gutters and margins from 1024px; below, 6 columns, 15px gutters, 20px margins. Text starts at column 7.
Hairlines `rgba(26,26,26,.1)`, photo radii 10–15px, a 20px coral stripe left of panels and wide photos.

## Components
- **Header**: glass pill (45px, black 25%, 5px blur); hover charcoal, current page coral.
- **Hero panel**: 217px beige box at the foot; half a screen of scroll widens it fully.
- **Button**: 41px pill, triple arrow; a circle (scale 0→2, .6s `cubic-bezier(.645,.045,.355,1)`) fills it from where the
  mouse enters.
- **Journal**, hover: greyscale, coral tint, scale 1.05.
- **Team row**: hover brings a 322px portrait, click a side panel.
- **Quick-load button**: 58px circle, right edge; swaps photos and patterns.

## Motion
| What, trigger | How |
|---|---|
| Home intro | 93px navy strip grows to 70% height 1s, then opens fully 1s, power3.inOut |
| Hero entrance | panel 2s power4.out after 1.6s; lines 2s power3.out after 2s, .14s apart |
| Hero photo, every 8s | mask: a 2s black-to-white ink film |
| Headline's last word, every 4s | "well-being", then five Indigenous-language words; letters swap upwards, 1.3s power4.inOut, .04s apart |
| Home flowers | quarter turn on entry, 2–2.8s power4.inOut |
| Area page | photo from scale 2, blur 10px, 2.4s power4.out after 1.2s; flower turns 180° with scroll |
| About, Funding photo, scroll | 93px slit to full width over 846px, power4.in |
| Moving cards | 72px/s, half speed under the mouse; height: sine wave, 150px |
| Vase | discs drop 1.7 screens with scroll; those near the mouse spring away, .8s elastic.out(1,.75) |
| Page wipe, link | fills, holds, clears: 1s each, linear |

GSAP's power4.out in CSS: about `cubic-bezier(.23,1,.32,1)`.

## Tech
Nuxt 3, Prismic, Netlify. GSAP 3.12.2, ScrollTrigger, OGL for the ink, Splitting.js, Lottie for wipes, own smooth
scroll. Home: 124 requests, 2.9 MB; ink film 98 KB.

## Mobile
Below 1440px (laptops too): 55px white bar with burger. Phone: same reveals; areas slide one at a time over the still
photo; cards swipe.

## Corners explored
All page types, menu, light mode, 404, French, keyboard, reduced motion, 1280px, tablet, phone.

## Steal this
1. **Woven page wipe.** First thing in every `<body>`; internal links get class `wipe`. Colour and delay share `step`:
   a zigzag front.
   ```html
   <style>
   .weave { position:fixed; inset:0; z-index:99; pointer-events:none; display:grid;
     grid-template:repeat(17,1fr)/repeat(4,11fr) repeat(5,3fr) repeat(4,11fr) repeat(4,6fr) repeat(3,3fr) }
   .weave i { visibility:hidden; transition:visibility 0s var(--d) }
   .weave.on i { visibility:visible }
   </style>
   <div class="weave on"></div>
   <script>
   if (!matchMedia('(prefers-reduced-motion:reduce)').matches) {
     const weave = document.querySelector('.weave');
     const inks = ['#1f3d2b','#e0a526','#f4efe2','#b5452c','#7fa7b5'];
     for (let i=0; i<340; i++) {
       const step = i%20 + Math.abs((i/20|0)%8-4);
       weave.insertAdjacentHTML('beforeend', `<i style="--d:${step/24}s;background:${inks[step%5]}"></i>`);
     }
     addEventListener('pageshow', () => weave.classList.remove('on'));
     addEventListener('click', e => {
       const a = e.target.closest('a.wipe');
       if (!a || e.metaKey || e.ctrlKey) return;
       e.preventDefault();
       weave.classList.add('on');
       setTimeout(() => location = a.href, 1100);
     });
   }
   </script>
   ```
2. **Photo that cuts the title.** `<section class="slit"><h1>Title</h1><img src="photo.jpg" alt=""></section>`, script
   below it, no `overflow:hidden` around it. The fifth power keeps it narrow, then bursts it open.
   ```css
   .slit h1 { position:sticky; top:0; height:100vh; margin:0; display:grid; place-content:center }
   .slit img { position:relative; display:block; width:100%; height:100vh; margin-top:-6vh; object-fit:cover;
     clip-path:inset(0 calc((50% - 46px)*(1 - var(--p,0)))) }
   ```
   ```js
   const slit = document.querySelector('.slit');
   addEventListener('scroll', () => {
     const t = (scrollY-slit.offsetTop)/(slit.offsetHeight-innerHeight);
     slit.style.setProperty('--p', Math.min(1,Math.max(0,t))**5);
   });
   ```
3. **Flower window.** `<div class="flower"><img src="photo.jpg" alt=""></div>`: the photo turns back as the flower
   turns, so petals change colour. Without `animation-timeline` it stands still.
   ```css
   @property --a { syntax:"<angle>"; inherits:true; initial-value:0deg }
   @keyframes turn { to { --a:180deg } }
   .flower { width:370px; aspect-ratio:1; overflow:hidden; rotate:var(--a);
     animation:turn linear both; animation-timeline:view();
     mask:url("data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='-45,-45,90,90'><g id='b'><g id='a'><path id='p' d='M4,-12L10,-29.7A10.5,10.5,0,1,0,-10,-29.7L-4,-12Z'/><use href='%23p' transform='rotate(45)'/></g><use href='%23a' transform='rotate(90)'/></g><use href='%23b' transform='rotate(180)'/><circle r='6'/></svg>") }
   .flower img { width:100%; height:100%; object-fit:cover; filter:blur(12px); scale:1.6; rotate:calc(-1*var(--a)) }
   ```
4. **Light mode with its own art.** Put `<img data-src="photo.jpg" alt="">` in a box with a size and a pattern:
   `background:repeating-conic-gradient(from 45deg,#01284F 0 25%,#CFDEDC 0 50%) 0/60px 60px`. On slow lines the photo is
   never fetched. Script last in `<body>`.
   ```js
   const start = performance.now(), dot = new Image();
   dot.onload = dot.onerror = () => performance.now() - start < 300 &&
     document.querySelectorAll('[data-src]').forEach(img => img.src = img.dataset.src);
   dot.src = 'dot.gif?' + Math.random();
   ```
   The site's limit, 300ms, also caught a normal 430ms line. Add a switch that remembers; the site's forgets.

## Watch out
- Reduced motion stops only CSS transitions; intro, ink, wipes, cards still play. No pause button.
- Blur behind the home flowers fails on desktop: `clip-path` on the section hides the page from `backdrop-filter`.
- Contrast (calculated): white nav over beige 2.0:1, inactive tab 1.8:1.
- The vase and, on phones, the quick-load button cover text.
- About and Funding have no h1; contact fields no labels.
- The motifs belong to a culture: draw your own.

## Not verified
Launch date, pattern artists, real phones, Safari, Firefox, forms, Donate, login.
