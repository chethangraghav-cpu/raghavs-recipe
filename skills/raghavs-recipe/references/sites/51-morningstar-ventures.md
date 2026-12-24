# 51 · Morningstar Ventures — investment firm with a bursting 3D ball
https://morningstar.ventures/ · captured 2026-12-23/24 · one long home page about a blockchain investment firm in Dubai, with one 3D scene behind it. By OFF+BRAND, live since May 2022.
Eight effects from it with full code: `../effects/51-morningstar-ventures.md`.

## Concept & art direction
- The logo is a four-pointed star. The hero is a cracked stone ball with that star shining inside.
- Scrolling bursts the ball. The pieces drift behind the reading part, then close around the star again at the newsletter form.
- Everything on top is thin: light white type, hairlines, corner brackets, cut corners, a dotted track, a round dial. It reads as a camera or game overlay.
- Brand and portfolio pages reuse the scene as a still, blurred backdrop.

## Typography
| Role | Font | Desktop | Mobile |
|---|---|---|---|
| Menu links | Punta 400 | 79.2px / 1 | 39.6px |
| Hero H1 | Punta 700 | 57.6px / 1 | 62.4px (16% of the width) |
| Section H3 | Punta 300 | 43.2px / 1, spacing 1px | 30px |
| Statement H2 | Punta 300 | 36px / 1.2, spacing 1px | 30px |
| Paragraphs | Simplon 400 | 17.3px / 1.6 | 13px |
| Text links | Punta 400 | 17.3px / 1.6 | 15.6px |
| Card text | Simplon 400 | 14.4px / 1.6 | 12px |
| Status pill | Punta 400, lowercase | 11.5px / 1 | 9.6px |

- Punta: designer Tuna Ekici, licence not stated. Free alternative (my suggestion): Urbanist.
- Simplon Norm: Swiss Typefaces, commercial. Free alternative (my suggestion): Barlow.
- Only Light and Bold files exist for Punta, so "400" is really the Light file.
- Sizes are in `em` from a base of 1vw: 14.4px at 1440, still 14.4px at 1920, a fixed 12px from 991px down.

## Colour
- Dark #171f27 (page, cards), white #ffffff (text, lines), blue #1b46c2 (pills, thin lines, newsletter band at 89%).
- Slate #303840 at 45% for logo tiles, deep navy #1c2230 for the phone header band and button text, error red #ff4245.
- Blue is held back: about 12% of the picture at the newsletter, almost nothing elsewhere.

## Layout
- Home is 10043px tall, 11.2 screens. The hero section is 1800px with its text held in place.
- Side margin 201.6px for portfolio and projects, which leaves a channel for the track (left) and the dial (right). Header and footer use 108px.
- Logo grid 6 columns, gap 16px (tablet 4, phone 2). Project cards 3 columns, gaps 28.8px and 57.6px (tablet 2, phone 1).
- Wide screens gain space, not size. The newsletter band stays 864px wide.

## Components
- **Bracket link:** text, thin arrow, four corner marks around the first part of the text.
- **Logo tile:** 57.6px high, two opposite corners cut. Hover turns it white and the logo dark.
- **Project card:** dark fill, pale 1px outline, cut corners, glowing dot top left, blue pill top right. Hover turns the outline blue.
- **Section track:** circles joined by thin lines that fill as each section passes. Names appear on hover.
- **Scroll dial:** a ring that fills with the page. At the end it becomes "back to top".
- **Pointer:** a dot inside four corner marks, inverted colours. It closes around links.
- **Portfolio filter:** six chips, eight more behind "More Filters", "Reset". A chosen chip turns white. A second chip adds companies, it does not narrow. "Load More" adds 30 logos and disappears when a filter leaves fewer than one page.
- **Full-screen menu:** five numbered links over the scene, a large star outline, a sign-up field.
- **Portfolio page (109 of one type, three captured):** logo, round, date, one paragraph, icons, related articles.

## Motion
- Intro: the star draws itself in thin lines, holds 0.8s, fades in 0.6s, then header, title and line sharpen one after another (0.5s each).
- Scroll: one GSAP timeline of 10 equal steps, mostly sine in and out. Each frame closes 10% of the gap to the real scroll position. No smooth-scroll library.
- Burst in the first screen: pieces fly 4 to 7 units (distances inside the 3D scene), 400 chips spread, the star grows. The camera moves from 4 units away to 2 and back.
- Text rises from a mask in 1s (curve 0.15,0.85,0.45,1) with opacity in 0.6s, steps of 0.05s. Cards grow from 80% and sharpen in 2s, `outExpo` (very fast start, long soft stop).
- Hover 0.35s in, 0.3s out, `outExpo`. Pointer shape 0.2s.
- Menu: the 3D camera widens from 45 to 90 degrees in 2s, `Expo.easeOut`. Closing takes 0.35s. The links come one by one: after 1.2s only the first is in place.
- Page change: 0.7s wait with a 0.5s fade to the page colour, then an ordinary page load.

## Tech
- Webflow with its own interactions, Three.js r138, GSAP 3.9.1, jQuery 3.5.1, Lottie, Finsweet filter and load more.
- Home: 81 requests, 2,378 KB. Two background pictures are 1,038 KB of that.
- The canvas draws at 1 pixel per screen pixel. Beams, depth blur, glow, lens dirt and grain are added after the scene.

## Mobile
- Same scene with the camera twice as far away. Pointer, track and header icons are gone; the dial stays and covers text.
- 14 logos instead of 30 before "Load More". The hero text blurs and fades but does not grow.
- Fault: article cards show a grey strip on the right, because the inner panel has a maximum width and its backing does not.

## Corners explored
Home in full (desktop, phone, tablet, wide), Brand, three portfolio pages (Ctrl, Olive, y8u), a `/test` page, five product
addresses (all lead home), 404, menu on desktop and phone, hovers, keyboard focus, More Filters, Load More, one page change, reduced motion.

## Steal this
1. **Cut-corner card with a real outline.** `clip-path` also cuts a border, so the outline is a second layer 1px larger.
   Both layers share one shape and one size, which avoids the grey strip described above.
   ```html
   <a class="cut" href="#"><h3>Harbour study</h3><p>Three walls and a window.</p></a>
   ```
   ```css
   .cut { --c:28px; --line:#8fa3a0; position:relative; isolation:isolate; display:block; max-width:300px; padding:32px; color:#f3f1ea; text-decoration:none }
   .cut::before, .cut::after { content:""; position:absolute; inset:0; z-index:-1;
     clip-path:polygon(0 0, calc(100% - var(--c)) 0, 100% var(--c), 100% 100%, var(--c) 100%, 0 calc(100% - var(--c))) }
   .cut::before { background:var(--line); transition:background-color .3s }
   .cut::after { inset:1px; background:#1d2b29 }
   .cut:is(:hover,:focus-visible) { --line:#ffb454 }
   ```
2. **Bracket link.** Eight short gradients make four corners. On hover the square slides along the text and turns a quarter.
   ```html
   <a class="aim" href="#">See the plans</a>
   ```
   ```css
   .aim { --l:linear-gradient(currentColor 0 0); position:relative; display:inline-block; padding:16px 20px; color:#f3f1ea; text-decoration:none }
   .aim::before { content:""; position:absolute; left:0; top:50%; width:52px; height:52px; margin-top:-26px; transition:transform .5s cubic-bezier(.16,1,.3,1);
     background:var(--l) 0 0/5px 1px, var(--l) 0 0/1px 5px, var(--l) 100% 0/5px 1px, var(--l) 100% 0/1px 5px,
       var(--l) 0 100%/5px 1px, var(--l) 0 100%/1px 5px, var(--l) 100% 100%/5px 1px, var(--l) 100% 100%/1px 5px; background-repeat:no-repeat }
   .aim:is(:hover,:focus-visible)::before { transform:translateX(70px) rotate(90deg) }
   @media (prefers-reduced-motion:reduce) { .aim::before { transition:none } }
   ```
3. **Scroll as a clock.** One smoothed number from 0 to 1 drives any scene. This version glides equally fast on 60 and 120 Hz screens, and rests when it has arrived.
   ```js
   const still=matchMedia('(prefers-reduced-motion: reduce)');
   const part=(p,a,b)=>{ const x=Math.min(1,Math.max(0,(p-a)/(b-a))); return .5-Math.cos(Math.PI*x)/2 }; // one stretch of the scroll, eased
   let p=0, last=0, busy=false;
   const goal=()=>scrollY/Math.max(1,document.documentElement.scrollHeight-innerHeight);
   function step(now){
     p+=(goal()-p)*(1-Math.exp(-6*Math.min(.05,(now-last)/1000))); last=now;
     if(Math.abs(goal()-p)<.0005) p=goal();
     draw(p); // yours, for example: const open=part(p,0,.2)*(1-part(p,.7,.9))
     busy=p!==goal(); if(busy) requestAnimationFrame(step);
   }
   function wake(){ if(still.matches) return draw(0); if(!busy){ busy=true; last=performance.now(); requestAnimationFrame(step) } }
   addEventListener('scroll',wake,{passive:true}); wake();
   ```
4. **Burst, read, close**: spend the big moment in the first screen, keep the pieces quiet behind the text, and close them at the one thing you want people to do.
5. **Step back for the menu**: move the scene away instead of covering it (effect 8).

## Watch out
- The reduced motion setting changes nothing here. Show a still scene instead.
- Social links have no names, the menu button shows no focus ring, and Escape does not close the menu.
- Small light text sits on a moving picture. Contrast there was not tested.
- Transparent header: logos and text slide visibly under the icons.
- Two menu links do not match the home page: "Products" has no section of that name, "Our Team" leads to "Our Mission".
- In December 2026 the site's 3D script was loaded from a GitHub folder without a fixed version, so a change there goes live at once. Use a fixed version for your own site.

## Not verified
Portfolio search, form messages, 106 of the 109 portfolio pages beyond a quick look on desktop, the exact opening times of the menu links, a click on
"Products" in the menu, sizes between 992 and 1439px, frame rate. Speed figures are rough. No individual designers or developers are credited anywhere that was checked.
