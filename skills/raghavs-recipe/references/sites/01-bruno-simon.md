# 01 · Bruno Simon — creative developer portfolio
https://bruno-simon.com/ · captured 2026-12-22 · a portfolio you drive through: a red 4x4 in a stylised 3D world.

## Concept & art direction
- The portfolio *is* a game. Content is placed in the world (billboards, road timeline, statues, signs) instead of pages.
- Toy-diorama look: flat saturated colours, tinted purple shadows, grass as crossed cards, foliage as clusters of tiny squares, soft bloom on edges and lamps.
- Live day/night cycle: seen as orange day, pink dusk and blue night on different loads.
- Playful voice; hand-lettered annotations.

## Typography (all free)
| Role | Font | Desktop | Mobile |
|---|---|---|---|
| Big UI title | Amatic SC 700 (OFL) | 50px | 40px |
| Section h2 | Amatic SC 700 | 40px | 32px |
| Floating messages/achievement names | Amatic SC 700 | 34px | 27px |
| Body | Nunito 400/700 (OFL, variable 400–900) | 20px (root 20px) | 16px |
| Small/labels | Nunito 400/700 | 16px / 13px | – |
| Lap timer | Nunito 900 | 30px | 30px |
Pally Medium (Indian Type Foundry) is also loaded. 3D lettering ("name" blocks) is geometry, not text.
Pairing logic: tall condensed handwritten caps for personality + rounded sans for reading.

## Colour
- Panel: radial plum #251f2b → #1d1721. Text #fff. Accent peach #ffceca, pink #ff87a2, coral #ff6a7c, success lime #d5ff95.
- Red fill for map, menu and close buttons: radial #c21515 (top right) → #46123b.
- Borders 1px white at 20% / 35% / 80% alpha: three emphasis levels. Panels and red buttons wear the 35% line 3px *inside* their edge.
- World: warm orange ground, pink/yellow/red trees, teal water.

## Layout
Full-viewport canvas; almost no DOM chrome: two 44px square buttons on the right edge (menu, map), toast top-centre ("Server connected"; a thin bar on top shows the time left).

## Components
- **Menu** = centred 2-column card, at most 1000×600px: left a rendered vignette that changes per tab, right the content. Icon tab row sits on the card's top edge; red square close button.
  Tabs: Home · Options · Controls · Achievements · Circuit · Whispers · Behind the scene.
- Options: label left, outlined button right, 58px high, radius 8px (Audio, Quality, Respawn, Reset, Renderer, Server).
- Controls: device switch (mouse+keyboard / touch / gamepad), then right-aligned keycaps + left-aligned action.
- Achievements: counter "0 / 38", reward swatches (locked icons), list with progress bars.
- Circuit: leaderboard table (rank, flag, 3-letter tag, time), "resets in" countdown.
- Whispers: visitor messages (30 chars, choose a flag) that appear floating in the world.
- **Map**: dark square with 12 diamond pins and a small car for your position; hover a pin for its name, click to teleport.

## Motion
- Loader: black → plum → a glowing ring draws itself as load progresses over a floor grid of "×" marks → ring turns blue when ready → diorama appears with handwritten "Click to start" + speaker icon (also unlocks audio). ~20 s first load here.
- UI transitions: 0.15s / 0.3s `ease`, chained with 0.15s / 0.3s delays.
- GSAP eases found in the code (power2 = cubic; which move uses which was not traced): power2.inOut, power2.in, power2.out, back.out(2), back.in(4.5), elastic.out(1.3,0.4); durations mostly 1, 0.3, 0.6, 1.5, 2 s.
- Map labels pop on hover: scale 0 → 1 in .3s, `cubic-bezier(.49,2.2,.53,.75)` in, `cubic-bezier(.65,-1,.45,1)` out.
  They stop at .8 on windows up to 1100px and .65 up to 520px; in touch mode they are always visible.
- Toast drops in with .6s `cubic-bezier(.4,1.6,.65,1)`, which also overshoots.
- Hover: white border + white text on buttons; menu and map buttons slide 4px left; the menu's tabs and close buttons lift 4px. All hover styles gated behind `html:not(.is-mode-touch)`.

## Tech
Three.js r187 with WebGPU renderer (WebGL fallback) and TSL, post-processing, Draco + KTX2 compressed glTF split per object type,
Rapier physics (1.5 MB wasm), GSAP 3.15, Howler audio. 128 requests, ~7.4 MB.

## Mobile
Same world, portrait camera. Menu becomes a full-screen sheet (vignette on top, content below, tab icons across the top). Touch: one finger drives, two move/zoom, tap car to jump (from the Controls tab, not tried).
At 390px "Click to start" is cut off at the right edge.

## Corners explored
Loader, start gate, all 7 menu tabs, map, all 12 areas (Landing, Projects, Lab, Career, Social, Time machine, Cookie counter,
Altar counter, Bowling, Circuit, Achievements, Behind the scene), driving, mobile.

## Steal this (make your own art and world)
1. **Loading ring that becomes the start button**: the arc grows from the far side, turns blue, then asks for a click.
   Put the page in `<main>` without `loading="lazy"` images, the script at the end, and load Amatic SC 700 from Google Fonts.
   ```html
   <div class="gate">
     <svg viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="96" pathLength="1"/></svg>
     <button hidden>↙ Click to start</button>
   </div>
   <main>…</main>
   ```
   ```css
   .gate { position:fixed; inset:0; z-index:9; display:grid; place-items:center; background:#1d1721; transition:opacity .6s, visibility .6s }
   .gate > * { grid-area:1/1 }
   .gate svg { width:min(80vw,420px); overflow:visible; transform:rotateX(55deg) rotate(-90deg); filter:drop-shadow(0 0 8px #c9a0ff) }
   .gate circle { fill:none; stroke:#f3ddff; stroke-width:2; stroke-dasharray:0 1; transition:stroke-dasharray .4s, stroke-dashoffset .4s, stroke .6s }
   .gate button { font:700 34px "Amatic SC",cursive; color:#fff; background:none; border:0; cursor:pointer; rotate:6deg;
     translate:min(190px, 50vw - 50% - 16px) -120px } /* the min() keeps it on a phone screen */
   .gate.ready circle { stroke:#7da2ff }
   .gate.open { opacity:0; visibility:hidden }
   html:has(.gate:not(.open)) { overflow:hidden }
   @media (prefers-reduced-motion:reduce) { .gate, .gate circle { transition:none } }
   ```
   ```js
   const gate=document.querySelector('.gate'), ring=gate.querySelector('circle');
   const start=gate.querySelector('button'), page=document.querySelector('main');
   page.inert=true; // no keyboard focus behind the gate
   const ignore=()=>{}; // a missing file must not stop the ring
   const jobs=[document.fonts.load('700 34px "Amatic SC"').catch(ignore), ...[...document.images].map(img=>img.decode().catch(ignore))];
   let done=0;
   jobs.forEach(job=>job.then(()=>{
     const p=++done/jobs.length;
     ring.style.strokeDasharray=`${p} ${1-p}`;
     ring.style.strokeDashoffset=p/2; // grows to both sides
     if(p===1){ gate.classList.add('ready'); start.hidden=false; start.focus() }
   }));
   start.onclick=()=>{ gate.classList.add('open'); page.inert=false }; // start sound here: browsers want a click first
   ```
2. **Labels that pop**: `<a class="pin" href="#lab"><span>Lab</span></a>`, placed by you with `left` and `top` inside a `position:relative` box.
   ```css
   .pin { position:absolute; width:20px; height:20px }
   .pin::before { content:""; position:absolute; inset:0; background:#fff; rotate:45deg }
   .pin span { position:absolute; left:50%; bottom:calc(100% + 8px); translate:-50%; transform-origin:50% 80%; background:#000; color:#fff;
     padding:2px 6px; white-space:nowrap; pointer-events:none; scale:0; transition:scale .3s cubic-bezier(.65,-1,.45,1) }
   .pin:is(:hover,:focus-visible) span { scale:1; transition-timing-function:cubic-bezier(.49,2.2,.53,.75) }
   @media (hover:none) { .pin span { scale:1 } }
   @media (prefers-reduced-motion:reduce) { .pin span { transition:none } }
   ```
3. **Inset hairline**: the panel gets `position:relative`, its `::after` gets
   `content:""; position:absolute; inset:3px; border:1px solid #fff; opacity:.35; pointer-events:none`.
4. **One mode class on `<html>`** (here `input-filter-intro`, `-wandering`, `-racing`, `-cinematic`, `-modal`, `-menu`): CSS hides
   what does not belong, and one keydown handler knows the context.
5. **Tabbed modal with a picture per tab**: keeps utility screens as rich as the world.
6. **Exploration achievements** to reward visiting every section.

## Watch out
Heavy and slow to first interaction; content in canvas is invisible to search and screen readers; visitors in a hurry get no list of work.
Recipe 1 hides the page until every image is there: use it for a small showpiece, not for a page people need quickly.

## Not verified
The in-world project viewer (park on the diamond, press Enter) did not open under automation. Audio not heard (muted).
Menu tab switching on the phone size did not change content under touch emulation. Source code is linked from "Behind the scene"; not read.
