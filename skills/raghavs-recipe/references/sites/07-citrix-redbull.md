# 07 · Citrix × Red Bull Racing — "This is how the future works"
https://thenewmobileworkforce.imm-g-prod.com/ (studio staging copy) · analysed 2026-12-22.

**Never run live.** The HTTPS certificate is wrong (name mismatch) and Chrome also blocks the plain-HTTP page;
neither warning was bypassed. Numbers below come from reading its HTML, CSS, JS and font name tables; visuals from
Immersive Garden's case study: https://immersive-g.com/projects/citrix-new-mobile-workforce-experience

## Concept & art direction
Two layers of one story. **Race day**: bright photography and video, speed-blur transitions. **How it works**: a
dark navy 3D world underneath (wireframe car, telemetry graphs, gearbox, globe). Chapters: Home, Trackside,
Back at HQ, On race day, All season, Beyond the podium; each pairs a moment with one Citrix product.

## Typography
| Role | Font | Size (desktop → ≤770px) |
|---|---|---|
| H1 | Netto by its look in the screenshots; the CSS also names Theinhardt Medium | `calc(34px + 41 * ((80vw + 30vh) - 320px) / 1600)` ≈ 62px at 1440×900 → 30px |
| Menu labels | same family | `calc(30px + 40 * ((80vw + 30vh) - 320px) / 1600)` ≈ 58px → 25px |
| H4 | Theinhardt Medium | 55 → 35px |
| Loader percent | — | 118px |
| Chapter index "02" | — | 37 → 25px |
| Body | Theinhardt Regular | 20 / 18 / 16px, line-height 1.6; small 12 and 11px |
| Tracked labels | | .08em and .2em |
Licences: Theinhardt (Optimo) and Netto (Daniel Utz, FontFont) are paid. Free stand-ins: Inter or Work Sans for
Theinhardt, Barlow for Netto. The fluid formula mixes width **and height** so type fits short laptop screens; it has no
upper limit (89px at 2560×1440) and phones override it.

## Colour
Navy `#080D19` · off-white curtain `#F4F4F4` · white · greys `#B2B2B2 #747474 #525252` · Citrix red
`#E62541` / `#FF395A`.

## Layout
Logo top-left, sound + three-dot menu top-right on both layers; the middle differs.
- **Race day**: full-bleed photo. Lower left: small "How it works" kicker, chapter name, round "play video" button with a
  thin red ring; a short fact on the right. Bottom edge: prev · section link · next.
- **How it works**: 3D object centred on navy. Upper left: kicker, headline, two grey lines, play button, red "Learn about"
  link. Right edge: small index "02" over two thin vertical progress lines. Bottom: caption label + explainer. Top-centre: a
  small label with a ×, probably the way back up (too small to read).

## Components
- **Menu button**: three 6px dots; on hover the outer two slide into the middle (±11px, scale .5) and a ring grows
  (scale .2→1); the word "menu" rolls in letter-groups from -10px.
- **Prev / next**: label over a line; hover retracts the old line and draws a new one (recipe 3).
- **Keypoint**: 70px ring that "breathes" (scale .9, 2.4s), label fades in .3s.
- Sound toggle = five equaliser bars. 404 has a 13vw headline.

## Motion
| What | Values |
|---|---|
| House ease (98 uses in the CSS) | `cubic-bezier(.23,1,.32,1)` (ease-out-quint), .8–1s |
| Line/wipe ease | `cubic-bezier(.835,-.005,.06,1)`, .4–1s |
| Menu items | slide from `translateX(-27vw)`, .8s, delays .5s + 30ms each; idle opacity .2, active 1 |
| Loader | percent counts, then a tall off-white panel skewed -10° drops away: 1.45s `cubic-bezier(.36,.68,.135,1.01)` |
| "Discover" panel | two masks cross in opposite directions, 2.8s loop |

## Tech
Vue, Three.js + post-processing, custom GLSL (matcap, cursor trail, texture-to-texture transitions, "boing"),
GSAP; ambient audio per layer plus tick and slide sounds. CSS 65 KB, JS 1.1 MB.

## Mobile (from screenshots)
Logo and "•••", chapter title over a full-bleed photo, play button, prev · section · next along the bottom.

## Corners explored
Stylesheet, script signatures and strings, four font files (names only), studio case study and backstage view.

## Steal this
1. **Menu that slides in, item by item.** The site's distances and curve; items dim to .5, not .2 (see Watch out).
   `<dialog>` brings Escape and keyboard focus for free.
   ```html
   <button class="open">Menu</button>
   <dialog class="menu" aria-label="Menu">
     <button class="close">Close</button>
     <nav><a href="#home" aria-current="page">Home</a> <a href="#track">Trackside</a> <a href="#hq">Back at HQ</a></nav>
   </dialog>
   <style>
   .menu { box-sizing:border-box; width:100%; height:100%; max-width:none; max-height:none; border:0; padding:8vw;
     background:#080D19; color:#fff; overflow:hidden auto }
   .menu nav a { display:block; width:fit-content; margin:.3em 0; color:inherit; text-decoration:none; opacity:.5;
     font:500 clamp(25px, 30px + 40 * (80vw + 30vh - 320px) / 1600, 80px)/1.1 Barlow, sans-serif; transition:opacity .3s;
     animation:slide .8s calc(.5s + 30ms * var(--i)) backwards cubic-bezier(.23,1,.32,1) }
   .menu nav a:is(:hover, :focus-visible, [aria-current]) { opacity:1 }
   @keyframes slide { from { transform:translateX(-27vw); opacity:0 } }
   @media (prefers-reduced-motion:reduce) { .menu nav a { animation:none } }
   </style>
   <script type="module">
   const menu = document.querySelector('.menu');
   menu.querySelectorAll('nav a').forEach((a, i) => a.style.setProperty('--i', i));
   document.querySelector('.open').onclick = () => menu.showModal();
   menu.onclick = e => { if (e.target.closest('.close, a')) menu.close() };
   </script>
   ```
2. **Skewed curtain.** Put `<div class="curtain"></div>` first in `<body>`. The extra 10vw above and below hides the slanted
   edges until it falls. The skew axis is my guess; there is no percent counter here.
   ```css
   .curtain { position:fixed; z-index:99; inset:-10vw 0; background:#F4F4F4; pointer-events:none;
     animation:drop 1.45s .3s both cubic-bezier(.36,.68,.135,1.01) }
   @keyframes drop { from { transform:skewY(-10deg) } to { transform:translateY(100%) skewY(-10deg); visibility:hidden } }
   @media (prefers-reduced-motion:reduce) { .curtain { display:none } }
   ```
3. **Line that leaves and returns**, for a link with class `next`.
   ```css
   .next { position:relative; display:inline-block; padding-bottom:10px; text-decoration:none }
   .next::before, .next::after { content:''; position:absolute; left:0; bottom:0; width:100%; height:2px; background:currentColor;
     transform-origin:right; transition:transform .6s cubic-bezier(.835,-.005,.06,1) }
   .next::after { transform:scaleX(0); transform-origin:left }
   .next:is(:hover, :focus-visible)::before { transform:scaleX(0) }
   .next:is(:hover, :focus-visible)::after { transform:none; transition-delay:.2s }
   @media (prefers-reduced-motion:reduce) { .next::before, .next::after { transition:none } }
   ```
4. **Headline that knows the height too**: `font-size: clamp(30px, 34px + 41 * (80vw + 30vh - 320px) / 1600, 90px)`. The limits
   are mine; below 770px the site simply sets 30px.
5. One strong ease-out everywhere, one strong ease-in-out for lines. Consistency reads as polish.
6. "Surface story / engine underneath" as a two-layer structure for product tech.

## Watch out
- This address is a studio test copy with a certificate that does not match, so browsers show a security warning. Use the
  case study as your visual reference instead.
- White at opacity .2 on the navy has a contrast of only 1.8; menu items need .5 (5.3) to be readable.

## Not verified
Anything that needs the page running: real timings, hover states on screen, 3D transitions, sound, mobile. The CSS was read once
and not kept, so its numbers could not be measured a second time.
