# 48 · David Lee — abstract painter's portfolio and price list
https://davidlee.studio/ · captured 2026-12-24 · the artist's studio as a white 3D room that the scroll walks you through.
Eight effects from it with full code: `../effects/48-david-lee.md`. Values marked † were read in the site's own script or CSS, not in the page measurements.

## Concept & art direction
- By OFF+BRAND (3D lead: Danny). Awwwards Site of the Day, 1 August 2023.
- A blank studio: walls, furniture, buttons and text are white, grey or black. Only the paintings have full colour.
- Interface as stencilled labels: small mono capitals, arrows (↳ starts a line, → goes somewhere, ← goes back), round pills.
- First-person, short voice ("Welcome to my studio."); playful text only at the pointer ("CLICK ME").

## Typography
| Role | Font | Desktop | Mobile |
|---|---|---|---|
| Name top left | At Aero Regular, capitals | 52px/1 | 32px (gallery: still 52px) |
| Section heading | At Hauss Mono Retina, capitals | 49.5px/1.2 | 24px |
| Page opener | At Hauss Mono | 38.1px/1.3 | 24px |
| Body, buttons | At Hauss Mono | 15.2px | 12.8px |
| Captions, prices, clock | At Hauss Mono | 13px/1 | 9.6px |

Both by Pedro Arilla (Arillatype.Studio), commercial. Free alternatives (my suggestion): Hanken Grotesk + Geist Mono.
One weight (400) everywhere; size does all the work. Base size = window width / 1512 in rem, so the desktop layout grows like a picture, without an upper limit.

## Colour
- White page, black page in dark mode; the choice is remembered. Pills and fields #232323, hairlines #212121, large view on white at 95%.
- Header and buttons use `mix-blend-mode: exclusion`: white text shows black on white, and the #232323 pill shows as pale grey.
- An orange (#e74705) and a light grey (#ebebeb) sit unused in the CSS.

## Layout
- 12 columns, 19px gaps and side margins at 1440, no maximum width. Text blocks start right of centre.
- Home is 6.3 screens tall at 1440 × 900: Welcome, Statement, Featured, Exhibitions, Contact, with 450px gaps around the statement.
- Gallery: 35 paintings, each 2, 3 or 4 columns wide at random on every visit, 32px† gap, an empty 3 × 2 block after every third.
- Pages scroll inside a box, not the window.

## Components
- **Pill**: 38px tall, radius 95px. Folded MENU pill 80px wide, HOME 139px.
- **Button row** (bottom right): REARRANGE, WORKS, EXHIBITIONS, CONTACT fold into one MENU pill when scrolling down.
- **Painting card**: whole picture, no frame; title left, size right; black tag in the corner with status and price (€1900 to €6700 in December 2026). No hover change. A click makes the picture grow out of the grid (.6s†) and a close label appears top right.
- **Lamp button**: 38px circle, top right. Switches to dark; the paintings keep their colours.
- **Exhibition row**: place, gallery, dates, VISIT, 1px line below.
- **Email field**: 40px tall, round on the left, joined to SUBMIT.
- **Pointer ring**: 38px†, doubles when it carries a label, shrinks over links. Computer only.

## Motion
- Intro, first visit: "%" and a counter while a grey panel slides in; the marks become the name and fly to the corner; furniture drops and bounces. About 6.7 s† after loading; about 3.3 s† on later visits in the same tab.
- Scroll drives the camera in four eased moves; in Contact the 3D view shrinks to 1152 × 720px with round corners. Red and blue fringes appear while it moves.
- Text scrambles through a short character set. Pictures uncover from the top or bottom while shrinking from 120% (2 s, power2.out).
- Pill hover: fill from the right, .6s `cubic-bezier(.215,.61,.355,1)`; arrow moves .5em, .3s back, `cubic-bezier(.468,.17,.234,1.001)`. The name in the gallery scrambles into BACK HOME← on hover.
- Page change: text scrambles out and pictures close (.8 s), a normal page load, then the new page scrambles in.
- No reduced-motion version.

## Tech
Webflow; Three.js r148 (WebGL 2); GSAP 3.12.2 and 3.11.5; Lenis 1.0.11; Swiper 8; physics with Cannon.js (named in the makers' case study); Draco model of 150 KB.
Home 51 requests, 10.1 MB. Gallery 82 requests, 31.5 MB, fully loaded after 19645 ms (rough figure): large versions of every painting load although hidden.

## Mobile
Keeps the room, loader and camera; the painting is smaller. Buttons stack bottom right, the gallery has two columns, the pointer ring and shrinking card are gone.
Form messages and the 404 sentence shrink to 4.1px. The fixed HOME pill covers price tags.

## Corners explored
Home, gallery and 404 at desktop and phone, home and gallery at tablet and 1920; loader, dark mode, hovers, clicks (lamp, painting card), page change, keyboard focus, reduced motion, the site's script.

## Steal this (make your own art and room)
Complete tested pages for these and two more (3D camera walk, colour fringes): `../effects/48-david-lee.md`.
1. **One header for light and dark**
   ```css
   .bar { position:fixed; inset:20px 20px auto; z-index:9; display:flex; justify-content:space-between; color:#fff; mix-blend-mode:exclusion }
   .pill { position:relative; overflow:hidden; border:0; border-radius:99px; padding:10px 26px; font:inherit; color:#fff; background:#232323 }
   .pill::before { content:""; position:absolute; inset:0; background:#fff; transform:translateX(102%); transition:transform .6s cubic-bezier(.215,.61,.355,1) }
   .pill span { position:relative; mix-blend-mode:difference }
   .pill:is(:hover,:focus-visible)::before { transform:none }
   @media (prefers-reduced-motion:reduce) { .pill::before { transition:none } }
   ```
   Needs a plain white or black page behind it. HTML: `<button class="pill"><span>Label</span></button>`.
2. **Background that becomes a card** at the last section (`.stage` is `position:fixed; inset:0; z-index:-1`)
   ```js
   const stage=document.querySelector('.stage'), end=document.querySelector('#end');
   const wide=matchMedia('(min-width:992px)'), still=matchMedia('(prefers-reduced-motion:reduce)');
   function draw(){ const r=end.getBoundingClientRect();
     let p=wide.matches ? Math.min(1,Math.max(0,(innerHeight-r.top)/r.height)) : 0;
     if(still.matches) p=Math.round(p);
     stage.style.transform=`scale(${1-.2*p})`; stage.style.borderRadius=`${95*p}px` }
   addEventListener('scroll',draw,{passive:true}); addEventListener('resize',draw); draw();
   ```
3. **Loose gallery**: 12-column grid, `gap:32px`, `grid-auto-flow:row dense`; each item spans 2 to 4; after every third add an empty item spanning 3 columns and 2 rows. Two plain columns below 992px.
4. **Uncovering picture**: from `clip-path:inset(100% 0 0 0); scale:1.2` to `inset(0); scale:1` in 2s, alternating top and bottom.
5. **Scramble with a short alphabet**: pick 6 to 8 characters, use a mono font, and keep an untouched copy for screen readers.
6. **Loader into logo**, but once per tab (`sessionStorage`) and under 3s.

## Watch out
Exclusion text is weak over mid-tone pictures. Gallery cards cannot be opened with the keyboard and give no hint on hover. The "GLASGOW" clock shows the visitor's time.
Load large pictures only when opened. Set a minimum text size if everything scales with the window. Do not hide a price page behind a long intro.

## Not verified
From code only: the background and details of the large painting view (its opening was seen; whether Escape closes it is unclear), exhibition hover, form messages, the short return intro, and the menu's exact scroll rules. REARRANGE (tilt the room, furniture slides) gave an empty screen in our test; the reason is unclear.
Phone page heights and 3D frame rate were not measured. A cookie notice exists in the page but the stylesheet hides it. Effects not tested in Safari, Firefox or on real phones.
