# 36 · Bolide — shop for 3D-printed toy cars
https://bolide.toys/ · captured 2026-12-23
Canadian shop, four cars. Footer credit: Tux. Listed by Louis Paquet (site 2), role unstated.

## Concept & art direction
Everything behaves like a toy: letters somersault, menu cars can be nudged, pages vanish through a ragged hole in beige
paper. That hole frames every page and opens the menu. Only the cars bring colour: lime, orange, dark green.

## Typography
| Use | Font | Size/line, 1440 → 390 |
|---|---|---|
| Menu words | Reform ST, capitalized | 192px/.8 → 60/1 |
| Article title; product name | Inter 400 | 68.7px/1 → 45; 50px/1 → 50 |
| Labels, "add to cart" | Reform ST 700, .04em | 28px/.85 → 28 |
| Section titles, main button | Inter 400 | 22.9px/1.25 → 20 |
| Body, h1, h2 | Inter 400 | 18.3px/1.35 → 16 |
| Header; uppercase footer | Inter 400 | 16px/1.2 → 16; 12px/1.35 → 12 |

All sizes are fluid (recipe 4). Reform ST (Source Type, commercial; a trial cut is served) has square, slit letters;
nearest of 18 free fonts: Rubik 900.

## Colour
`#131313` ink, `#f6f2ea` paper (frame, wipe, menu, shop), `#cac4c1` sand (mission, product, journal), `#1c1c1c`
next-page panel, white cart. Menu words hover `#fe4909`, `#fdcb3e`, `#fa0505`, `#fdcb3e`.

## Layout
- 12 columns, 20px gutters, 35px margins; under 1024px 6 columns, 10px, 20px. Square corners.
- Home, 12548px: pinned video hero, four 900px car panels on one pinned canvas, each with a small turning 3D car, three
  word steps.
- Product: 675px photo column scrolls between name (bottom left) and 328px buying column (bottom right), both pinned.

## Components
- **Torn frame:** fixed paper sheet with a `clip-path` hole, 14px deep; 36 points each moved up to 7px, new per load.
- **Dashed button:** SVG `rect`, 8px dashes, 1370 × 74px, stuck to the bottom on home. On hover the dashes march
  (`stroke-dashoffset` 8→100, .75s) and paper fills in (.45s), `cubic-bezier(.55,0,.1,1)`.
- **Logo, desktop:** 3× on arrival, 1× after a tenth of a screen (mission, product, journal); the shop keeps 3×.
- **Journal title:** an invisible real `<select>` over it filters by tag; dropped cards fade .2s, kept ones glide 1s
  `cubic-bezier(.215,.61,.355,1)`.
- **Cart:** `max(35vw, 500px)` panel.

## Motion
| What | How |
|---|---|
| Wipe | 23-point hole morphs through six ragged shapes, easing hard between; shut in .52s, reversed to open |
| Hero | letters turn 360° while rising on load, 2s, .05–.075s apart; tilt up to 1 random radian per axis on scroll |
| Letter touched | full turn, .85s power4.out: sideways near a left or right edge, else head over heels |
| Body words | rise .5rem and fade in once at 80% of the screen, .25s `cubic-bezier(.55,0,.1,1)`, .01s apart |
| Photos arrive | shader shifts pixels up to 10% by a grain map; 0 once the top reaches 25% of the screen |
| Mission words | at each mid-screen step letters fold 90° out, then in, .4s, .03s apart |
| Shop row | 6620px of 569 × 412px photos, moved sideways 1:1 by vertical scroll |
| Shop card | after .15s hover a 3D car pops up .3s, turning in from 90° .6s |
| Menu | words rise 4rem, .5s back.out(2), .1s apart; cars on springs, pushed by an unseen 50px-radius ball at the pointer |
| Next-page ring | fills over one screen of scroll, then opens the page itself |
| Photo zoom | 675→1440px, 1s power4.inOut; mouse pans; click or Escape closes |

## Tech
Nuxt, GSAP ScrollTrigger, three.js, Matter.js (menu), Lottie (wipe), Prismic, Shopify, Vimeo. Home: 182 requests, 3.9
MB.

## Mobile
Below 1024px, tablets included: no frame, one-column cards, plain photos for shader panels, swipe gallery, accordions.

## Corners explored
All page types, 404, menu, cart, zoom, filter, French, phone, tablet, keyboard, reduced motion.

## Steal this
1. **Torn frame and paper wipe.** Paste before `</body>`; same-site links then shut and open pages.
   ```html
   <div class="paper frame"></div><div class="paper wipe"></div>
   <style>
     .paper { position:fixed; inset:0; z-index:50; background:#f6f2ea; pointer-events:none; clip-path:circle(0) }
     @media (max-width:1023px) { .frame { display:none } }
   </style>
   <script>
     // 24-point hole: size 1 = whole screen, 0 = shut
     const paper = (size, edge, wobble) => {
       const at = k => `calc(50% + ${k * 50 * size}% + ${(Math.random() - .5) * wobble - k * edge}px)`;
       const hole = Array.from({ length: 24 }, (_, i) => [Math.cos, Math.sin]
         .map(f => at(Math.max(-1, Math.min(1, 1.415 * f(i * Math.PI / 12))))).join(' '));
       return `polygon(evenodd, 0 0, 100% 0, 100% 100%, 0 100%, 0 0, ${hole}, ${hole[0]})`;
     };
     document.querySelector('.frame').style.clipPath = paper(1, 14, 14);

     const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
     const shapes = [1.5, .9, .75, .55, .35, 0].map(size =>
       ({ clipPath: paper(size, 0, 100 * size), easing: 'cubic-bezier(.74,0,.2,1)' }));
     const wipe = open => document.querySelector('.wipe').animate(shapes,
       { duration: calm ? 0 : 520, fill: 'both', direction: open ? 'reverse' : 'normal' }).finished;
     wipe(true);
     addEventListener('pageshow', e => e.persisted && wipe(true));   // Back button
     document.addEventListener('click', async e => {
       const a = e.target.closest('a[href]:not([target], [download], [href*="#"])');
       if (a?.origin !== location.origin || e.metaKey || e.ctrlKey || e.shiftKey) return;
       e.preventDefault(); await wipe(false); location = a.href;
     });
   </script>
   ```
2. **Somersaulting letters** for any plain-text `<h1 class="flip">`; the curve is power4.out.
   ```html
   <style> .flip b { font-weight:inherit; white-space:nowrap } .flip span { display:inline-block } </style>
   <script>
     document.querySelectorAll('.flip').forEach(word => {
       word.ariaLabel = word.textContent;
       word.innerHTML = word.textContent.replace(/\S+/g, w => `<b>${w.replace(/./gu, '<span>$&</span>')}</b>`);
     });
     document.querySelectorAll('.flip span').forEach(s => s.onpointerenter = e => {
       if (s.getAnimations().length || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
       const b = s.getBoundingClientRect();
       const x = (e.clientX - b.x) / b.width - .5, y = (e.clientY - b.y) / b.height - .5;
       const turn = Math.abs(x) > Math.abs(y) ? `rotateY(${x < 0 ? 360 : -360}deg)` : `rotateX(${y < 0 ? -360 : 360}deg)`;
       s.animate({ transform: ['perspective(900px)', 'perspective(900px) ' + turn] }, { duration: 850, easing: 'cubic-bezier(.22,1,.36,1)' });
     });
   </script>
   ```
3. **Next-page ring**, last on the page. A click opens the link; the site opens it by itself when full.
   ```html
   <style>
     .next { height:200svh } .next a { position:sticky; top:0; display:grid; place-content:center;
       justify-items:center; gap:20px; height:100svh;
       background:#1c1c1c; color:#f6f2ea }
     .next circle { fill:none; stroke:currentColor; stroke-width:2; stroke-dasharray:141.4; stroke-dashoffset:141.4 }
   </style>
   <section class="next"><a href="/shop">Next page: Shop
     <svg width="48" height="48" style="rotate:-90deg"><circle cx="24" cy="24" r="22.5"/></svg></a></section>
   <script>
     addEventListener('scroll', () => {
       const p = -document.querySelector('.next').getBoundingClientRect().top / innerHeight;
       document.querySelector('.next circle').style.strokeDashoffset = 141.4 * (1 - Math.min(1, Math.max(0, p)));
     });
   </script>
   ```
4. **One unit for all type.** `--u: min(100vw / 1512, 100svh / 982)`, then `font-size: max(16px, calc(20 * var(--u)))`
   is the site's 18.3px body; 210 units, its 192px.

## Watch out
- About 7s of plain beige first (test browser).
- Reduced motion stops only CSS transitions; wipe, letters, cars carry on.
- The near-black header vanishes over dark panels; 404 text lies on a dark car; English pages keep French copy.

## Not verified
Filled cart, checkout, real phones, Safari, Firefox. Times and curves come from the scripts.
