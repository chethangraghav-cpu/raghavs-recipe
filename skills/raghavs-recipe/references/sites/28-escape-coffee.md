# 28 · Escape Coffee — specialty coffee roaster and shop, Montréal
https://escape.cafe/ · captured 2026-12-23
A coffee shop styled like an adventure magazine: huge caps on mountain photos, menu column on the right. By TUX (site 31);
creative direction and interface by Louis Paquet (site 2).

## Concept & art direction
The slogan "Go against the grain" steers it: a mountain road, a diver and a sunset lake instead of cups and beans; letters
arriving from different sides; a menu on the "wrong" side (my reading). GPS coordinates, outlined boxes and condensed
labels suggest travel documents. Photos and coffee bags bring the colour.

## Typography
| Font | Use, size/line at 1440x900 → phone |
|---|---|
| Molitor Bold | hero words 250px/.85 → 94, page titles 150px/.85 → 55, both -.02em; buttons, tile names 26px/1 → 22 |
| Molitor Regular | footer lines 75px/1 → 38; series, products 45px/.85 → 36 |
| Lausanne 200 | mission text 50px/1.06 → 22, -.01em |
| Lausanne 300 | section titles, menu 28px/1.05 → 22; body 18px/1.35 → 16; small text 16px/1.35 → 14 |
| Garaje 0703 Bold | labels 22px/1 → 18; fact tables 18px/1 → 15 |

Molitor and Garaje only in caps; all other tracking .96px. Commercial fonts: Molitor and Garaje (205TF), TWK Lausanne
(Weltkern). Free stand-ins: Staatliches (no round O), Barlow Condensed 500, Inter 400.

## Colour
Page `#F5F4F2`, text and footer `#151515`, tiles `#EBE9E6`, side bar and cards white, buttons `#000`. Photo grain:
noise over `#6E797E`, `mix-blend-mode:overlay`, opacity .25.

## Layout
- Fixed 90px column on the right; in the other 1350px, 12 columns of 85.5px, 20px gutters, 52px margins.
- Below 1024px, the one real breakpoint: 6 columns, 15px gutters, 20px margins.
- Hero 205vh (1845px); title from 20vh, button at 85vh.
- Shop: three 402x499px tiles per row; photo tiles fill 2x2 cells.

## Components
- **Side bar**: menu, shipping message turned 90°, bag, account, language. The logo stays top left.
- **Menu**: white 432px panel beside the bar (recipe 4): large shop links, then rows of caps.
- **Button**: 36px high; hover inverts it in .6s (recipe 3).
- **Outlined boxes**: 10px radius, `box-shadow:0 0 0 1.5px` instead of borders: neighbours share one line.
- **Product tile**: notes, bag, name, price. On hover the bag grows to 1.1 and a dark panel fades in (.4s after .2s, out
  .3s): notes at 45px, fact table.
- **Buy card**: `position:sticky; bottom:52px` at the foot of its grid row (`align-items:flex-end`, or it never sticks): a long
  text scrolls first, then the card waits.

## Motion
| What | How |
|---|---|
| Curves | fills, moves `cubic-bezier(.215,.61,.355,1)`; text `cubic-bezier(.37,.31,0,1)`; mostly .6s |
| Page entrance | white curtain lifts 1.4s `cubic-bezier(.4,0,0,1)`, photo shrinks 1.2→1; side bar slides in .6s after 1s |
| Titles | letters start at random .1–.6s, slide 1.4s, fade .8s, expo.out; once, when visible |
| Text | lines rise and fade in .8s, .15s apart, at 80% of the window |
| Scroll | Shop now is pinned for 585px, scale 1.3→1, then parks under the intro; hero photo sinks 25%, others drift ±10% |
| Bag strip | 400% wide, moves -75% while its box passes 70→30% of the window, 2s lag; phones: 15s loop |

## Tech
Shopify, own theme on Dawn; GSAP 3.11 ScrollTrigger, Splitting.js, Swiper, Lenis 1.0.15. No video or WebGL. 265–470
requests, 5.5–7.6 MB per page.

## Mobile
Below 1024px (upright tablets too): white 60px top bar, shipping message running in a black strip, menu from the right in
.5s, one tile per row. No curtain or pinned button; the hero loses its outlined boxes.

## Corners explored
All page types, menu, search, 404, empty cart, French, keyboard, phone, tablet, low window, reduced motion.

## Steal this
Scripts go last in `<body>`.
1. **Letters that lock in**, for one-line headings: `<h2 class="scatter">Never</h2>`. Of six letters, two come from the
   sides, two from above or below, two just fade.
   ```js
   const box = text => Object.assign(document.createElement('b'), { textContent:text });
   const seen = new IntersectionObserver(all => all.forEach(e => e.isIntersecting && e.target.classList.add('in')));
   document.querySelectorAll('.scatter').forEach(h => {
     const text = h.ariaLabel = h.textContent.trim();
     h.replaceChildren(...[...text].map(box));
     h.childNodes.forEach(b => b.style.setProperty('--t', `${.1 + Math.random()/2}s`));
     seen.observe(h);
   });
   ```
   ```css
   .scatter { white-space:pre }
   :is(.scatter,.lines) b { display:inline-block; font:inherit }
   @media (prefers-reduced-motion:no-preference) {
     :is(.scatter,.lines) b { opacity:0; translate:var(--x,0) var(--y,0);
       transition:translate 1.4s var(--t), opacity .8s var(--t); transition-timing-function:cubic-bezier(.16,1,.3,1) }
     .lines b { --y:50%; transition-duration:.8s; transition-timing-function:cubic-bezier(.37,.31,0,1) }
     .scatter b:nth-child(6n+1){--x:-50%}
     .scatter b:nth-child(6n+3){--y:70%}
     .scatter b:nth-child(6n+4){--x:50%}
     .scatter b:nth-child(6n+5){--y:-70%}
     .in b { opacity:1; translate:0 0 }
   }
   ```
2. **Lines that rise**, for `<p class="lines">`: plain text only, and recipe 1 must come first.
   ```js
   document.querySelectorAll('.lines').forEach(p => {
     const words = p.textContent.trim().split(/\s+/).map(box);
     p.replaceChildren(...words.flatMap(b => [b, ' ']));
     const line = b => (b.offsetTop - words[0].offsetTop) / b.offsetHeight;
     words.forEach(b => b.style.setProperty('--t', `${line(b)*.15}s`));
     seen.observe(p);
   });
   ```
3. **See-through button that parks itself**: `lighten` keeps the lighter colour, so black letters show the dark photo. First on
   the page: `<section class="hero"><div class="track"><a class="cut" href="/shop">Shop now</a></div></section>`.
   ```css
   .hero { position:relative; height:205vh; background:url(photo.jpg) 50%/cover }
   .track { position:absolute; left:62%; top:85vh; height:621px }
   .cut { position:sticky; top:85vh; display:block; padding:5px; border-radius:3px; scale:1.3; transform-origin:0 100%;
     font:700 26px/1 sans-serif; text-transform:uppercase; text-decoration:none;
     background:#F5F4F2; color:#000; mix-blend-mode:lighten; transition:background .6s, color .6s }
   .cut:is(:hover,:focus-visible) { mix-blend-mode:normal; background:#000; color:#fff }
   ```
   ```js
   const cut = document.querySelector('.cut');
   addEventListener('scroll', () => { const t = Math.min(scrollY/585, 1); cut.style.scale = 1.3 - .3*t*(2-t) });
   ```
   Pinned for 585px: the track minus the button's 36px. Phones: `left:20px`. If a wrapper has a transform or z-index, put
   both `mix-blend-mode` lines on it.
4. **Drawer in two beats**: the white grows first, then the links fade in, so text is never squeezed. Needs
   `<nav class="drawer">` with links and, outside it,
   `<button onclick="document.querySelector('.drawer').classList.toggle('open')">Menu</button>`.
   ```css
   .drawer { position:fixed; inset:0 0 0 auto; width:432px; visibility:hidden; transition:visibility 0s .6s }
   .drawer::before { content:""; position:absolute; inset:0; z-index:-1; background:#fff; scale:0 1;
     transform-origin:right; transition:scale .4s cubic-bezier(.645,.045,.355,1) .2s }
   .drawer > * { opacity:0; transition:opacity .1s }
   .drawer.open { visibility:visible; transition-delay:0s }
   .drawer.open::before { scale:1; transition:scale .6s cubic-bezier(.645,.045,.355,1) }
   .drawer.open > * { opacity:1; transition:opacity .6s .6s }
   ```
5. **Headlines that fit low windows**: divide the size in a 1440x810 drawing by 14.4 and 8.1: 75px becomes
   `font-size:min(5.21vw,9.26vh)`. Headlines only: such text ignores browser zoom.

## Watch out
- Reduced-motion rules exist but lose: the moving ones start with `.is-dom-ready`, so they are more specific.
- Thin white text and see-through letters on pale sky: about 2:1 contrast.
- The fixed logo crosses left-aligned text; tile facts need a mouse.

## Not verified
Safari, Firefox, real phones, smoothness, filled cart, checkout, forms. Recipes: tested in Chrome only.
