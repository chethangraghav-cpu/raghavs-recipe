# 29 · 2 Authenticators — vintage luxury bags, verified and sold on to shops
https://2authenticators.co/ · captured 2026-12-23
You look through a keyhole at a bag, scroll, and end up inside the picture. By TUX (site 31); digital creative
direction by Louis Paquet (site 2).

## Concept & art direction
The logo's keyhole is the camera: home opens it three times, for three bags. Films are slow 3D close-ups on one flat colour
each; inner pages turn to warm paper and photos lit orange and teal. Leather runs through the interface: cut corners on
buttons, dark scenes framed like a stretched hide.

## Typography
| Use | Font | Size/line, desktop → phone |
|---|---|---|
| Hero | Area 400 | 160px/normal → 50, `clamp(50px,11.11vw,213px)` |
| Page title | Area 400, last word Icone Light 300 | 160px/1 + 195px/.86 → 50 + 60 |
| Giant title | same pair, -0.02em | 235px/1.02 + 275px/.92 → 60 + 71 |
| Section heading | same pair | 62px/1.1 + 75px/.83 → 29 + 36 |
| Lead | Icone 300 | 34px/1 → 26 |
| Centred scene text | Area 600 + Icone 300, -0.02em | 30px/1.25 + 38px/1.25 → 22 + 28 |
| Labels | Area 600 | 20px/1.3 → 18 |
| Body; buttons (caps) | Area 600; 700 | 16px/1.63 → 13/1.54; 15px/60px → 13/52px |

Sentence case, tracking 0 unless noted. Icone is set about 1.2 times larger than the Area beside it, so both look
equally tall. Free stand-ins: Albert Sans for Area (Blaze Type), Marcellus for Icone (Linotype).

## Colour
Oxblood `#1f0808` (home ground, dark type), warm paper `#f9f4f1`, white; one accent, bottle green `#306a5c`, for buttons and
labels. Hairlines `rgba(31,8,8,.2)`. Film grounds, sampled from screenshots: terracotta `#c19379`, emerald `#066b61`, grey
`#635f60`, near-black `#141311`.

## Layout
12 columns in 94.6vw, 2.7vw gutters; below 767px 6 in 90vw, 5vw. Text blocks: three columns (311px), heading left,
paragraph far lower right. Inner pages split: sticky photo left, paper panel right, which narrows the photo from half to a
quarter of the window over 1350px of scroll.

## Components
- **Button** (60px, 38px sides): corners cut 4px with `clip-path`. Hover bounces the cuts to 6px, .3s
  `cubic-bezier(.5,.01,.1,1.89)`; a dark ellipse rises from below, .6s `cubic-bezier(.5,0,0,1)`.
- **Menu**: white sheet, 586px, drops .8s power4.inOut over a page darkened by 20%.
- **Tab bar**: a 1px line grows along it as you read.
- **Bag flip-book**: eleven cut-outs over a giant title; every 118px of scroll shows the next, popping from scale 1.08, .2s.

## Motion
| What | How |
|---|---|
| Page load | white .6s; dark dome rises 1.6s; hero letters 1.0–2.6s; keyhole widens from a slit 1.4–2.6s, power4.inOut |
| Hero letters | from 130% down, scale .4, transparent; power4.out. Middle letter 1.6s; each step outwards starts .08s later, lasts .08s less: all land together |
| Keyhole | pinned one screen of scroll, linear: outline morphs to a rectangle, 221×326px → 1440×900px; film inside scales .7 → 1 |
| Word in front | film covers the headline but passes behind "details", which then shrinks to .2 and fades |
| Headings | letters scale .4 → 1, .8s, .04s apart; giant titles slide from -10%, 1s, .05s apart; power4.out. Leads rise 60px, 1s power2.inOut |
| Strap film | pinches at half height with scroll speed: 1.4% after ten quick wheel notches (measured), 9% at most |
| Text ring (mission, 404) | 1.5 screens wide, turns 8.6° a second, faster as you scroll |

## Tech
Own router (page fades .3s, dome repeats). GSAP 3.8 with ScrollTrigger and MorphSVG; Lenis (mouse only: 2s
glide, 48px per wheel notch); Lottie for the dome; three.js only for the bending films. Home: 35 requests, 9.6MB (film 7.6).

## Mobile
White 60px header bar (below 900px); keyhole 40% of the width; tab bar becomes a sideways-scrolling strip.

## Corners explored
All pages, log-in, 404, menu, hovers, keyboard, reduced motion, phone, tablet.

## Steal this
1. **Keyhole to full screen**:
   `<section class="scene"><video class="film" src="film.mp4" autoplay muted loop playsinline></video></section>`.
   The end shape is larger than the screen. Older browsers just show the film. Phones: multiply the `vw` values in `from`
   by 2.6.
   ```css
   .scene { height:200vh; view-timeline:--open; background:#1f0808 }
   .film { position:sticky; top:0; width:100%; height:100vh; object-fit:cover;
     animation:open linear both; animation-timeline:--open; animation-range:contain }
   @keyframes open {
     from { clip-path:shape(from calc(50% - 5.5vw) 50%, arc by 11vw 0 of 7vw 7vw cw large, line by 2.2vw 11.3vw, hline by -15.4vw, close) }
     to { clip-path:shape(from -5% 50%, arc by 110% 0 of 58vw 62vh cw large, line by 5% 55%, hline by -120%, close) } }
   ```
2. **Word in front**: inside `.scene`, the headline stands behind the film and again before it, where only its `<b>` shows.
   ```html
   <div class="stage"><h2>Mind the <b>stitching</b></h2><video class="film" …></video>
     <h2 class="front" aria-hidden="true">Mind the <b>stitching</b></h2></div>
   ```
   ```css
   .stage { position:sticky; top:0; display:grid; color:#fff }
   .stage > * { grid-area:1/1 }
   .front { z-index:1; color:#0000 }
   .front b { color:#fff }
   ```
3. **Dome and landing letters**, one span per line, script last in `<body>`:
   `<section class="hero"><h1 aria-label="Look closely"><span aria-hidden="true">Look closely</span></h1></section>`.
   ```css
   .hero { height:100vh; background:#1f0808; color:#fff; animation:dome 1.6s cubic-bezier(.5,0,0,1) .6s backwards }
   @keyframes dome { from { clip-path:ellipse(80% 100% at 50% 200%) } to { clip-path:ellipse(160% 212% at 50% 200%) } }
   h1 span { display:block; white-space:nowrap }
   h1 i { display:inline-block; white-space:pre; font-style:normal; animation:land calc(1.6s - var(--d)*.08s)
     cubic-bezier(.22,1,.36,1) calc(1s + var(--d)*.08s) backwards }
   @keyframes land { from { opacity:0; transform:translateY(130%) scale(.4) } }
   ```
   ```js
   for (const line of document.querySelectorAll('h1 span')) {
     const text = [...line.textContent], mid = (text.length-1)/2;
     line.innerHTML = text.map((ch, i) => `<i style="--d:${Math.round(Math.abs(i-mid))}">${ch}</i>`).join('');
   }
   ```
4. **Hide frame** over any film: 16px at the corners, 52px at half height.
   ```css
   .hide { position:relative }
   .hide::after { content:""; position:absolute; inset:0; pointer-events:none; border:solid #f9f4f1; border-width:2.8vh 16px;
     background:radial-gradient(36px 50% at 0 50%,#f9f4f1 99%,#0000), radial-gradient(36px 50% at 100% 50%,#f9f4f1 99%,#0000) }
   ```
5. **Logo as a window**: `<footer class="end"><img src="photo.jpg" alt=""><p>LOGO</p></footer>`. `lighten` keeps the lighter
   colour: paper hides the photo, black lets it through.
   ```css
   .end { clip-path:inset(0); padding-bottom:550px }
   .end img { position:fixed; inset:0; z-index:-1; width:100%; height:100%; object-fit:cover }
   .end p { margin:0; font-size:20vw; text-align:center; color:#000; background:#f9f4f1; outline:1px solid #f9f4f1; mix-blend-mode:lighten }
   ```

## Watch out
- Focus is invisible; Escape does not close the menu; FAQ rows are unreachable by keyboard.
- No reduced-motion version. Add `@media (prefers-reduced-motion:reduce) { .film, .hero, h1 i { animation:none } }`.
- White on terracotta: 2.7:1. Logo and buttons cover titles.

## Not verified
Launch year, real phones, Safari, Firefox, log-in.
