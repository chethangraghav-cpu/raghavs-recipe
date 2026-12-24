# 49 · Totem.Earth (OFF+BRAND showcase) — one stone totem, directed by the scroll
https://totem.itsoffbrand.com/ · captured 2026-12-24 · a Web3 project's site from 2021, kept online by its studio. Two pages: Home and Citizen.
Eight effects from it with full code: `../effects/49-totem-earth.md`. Token, price and roadmap texts are the site's own old claims; its footer dates them to 4 January 2022.

## Concept & art direction
- An ancient stone object that turns out to be a machine: carvings light up, the shell breaks open, a soft core glows inside.
- Film-still mood: low white sun, drifting smoke, near-black, animated grain over everything. In Communication Arts the makers call it a "retro '80s-movie vibe".
- One idea per screen; the totem is the only thing that really moves. Citizen is the quiet sister: flat navy, one blurred glow, looping wireframe videos.
- Its own alphabet of bars and dots makes the logo, loader and titles.

## Typography
| Role | Font | Desktop | Phone |
|---|---|---|---|
| Page word (CITIZEN) | Kube Regular, caps | 84/84px | 36px |
| Biggest heading | Neue Machina Light + Ultrabold, caps, 1px tracking | 84/84px | 48px |
| Section heading | Neue Machina Light, some with a heavy last word, caps | 56/56px | 30px |
| Hero line | Neue Machina Light + Ultrabold, caps | 33.6px | 19.2px |
| Large paragraph | Neue Machina Light, line-height 1.6 | 21px | 14.4–18px |
| Lists, small text | GT America Extended Regular | 14px | 12px |
| Navigation | GT America Extended Regular, caps | 12.6px | 14.4px in the menu |
| Buttons | Neue Machina Ultrabold, caps | 11.2px | 7.2–9.6px |
| Job titles, disclaimer | GT America Extended Regular | 7px | 6px |

Licences: Neue Machina (Pangram Pangram) and GT America (Grilli Type) are commercial; Kube's licence is unclear.
Free alternatives: Space Grotesk Light with Unbounded Bold; Archivo at Expanded width. For Kube, draw your own letters.
Every size is a multiple of one base: 14px from 1440px up, 1% of the window width between, 12px at 991px and below.

## Colour
- Home and loader #121213 · Citizen and panels #1a2229 · text #f9faff · white #ffffff.
- One accent: turquoise #73cdbe for lines, glows and button hovers; button text turns #29271a.
- Greys #a7acb8 (link hover), #a4a9b5 (current link), #bec5cc (roadmap line). MORE list #080b0e (from the stylesheet).
- Rare pinks: #f0dcdd under the $CTZN hover picture, #e6247b in Citizen's glow.
- Card and button borders: #eeedf2 at 34%.

## Layout
- 1440px frame, 84px sides, three thin vertical lines at the left, centre and right of the content. They show the grid and carry small light pulses.
- Sections are at least 130% of the window: 1170px on a 900px screen. Home is 13034px tall, Citizen 7826px.
- Team: 8 columns of 145px. Partners: 3 of 272px, pushed right to leave room for the totem. All grid gaps 16px.

## Components
- **Header**: transparent and sticky, four links, $CTZN (the project's token) outlined, LAUNCH APP glowing. Page text slides behind it and overlaps.
- **Glowing button**: navy fill, thin border, 10.08px corners, turquoise glow with 5px blur.
- **Side-line paragraph**: a thin glowing vertical line as tall as the text, 28px to its left.
- **Cards**: see-through dark gradient, 20px corners, 1px border, so the glowing core shines through the team grid.
- **Roadmap**: four columns on one line; only the current one is bright, the others are at 53%.
- **Partner logos** all in white, which keeps 18 brands calm.

## Motion
- **Loader**: letters flash one by one (25 pictures per second), then after 0.8s the black lifts from the bottom up in 1.1s, a second panel in 1.3s.
- **Title**: the bars wipe away and each letter drifts off by its own random distance within about one screen of scrolling.
- **Scroll scene**: one timeline of 10 steps over the whole page, nearly all `sine.inOut`. Each frame the scene covers 5% of the distance still missing, so it lags behind the scroll. The eye lights, the carvings switch on part by part, the lens narrows from 45 to 30 degrees on the open core, then pulls back.
- **Text**: rises from behind an edge in 1s `cubic-bezier(0.15, 0.85, 0.45, 1)` and fades in 0.6s `cubic-bezier(0.32, 0.94, 0.6, 1)`, both after 0.2s. Plays once. (Curves read in Webflow's interaction data in the site script.)
- **Cursor**: rings of 60px and 40px cover 50% and 18% of the distance to the pointer per frame; over a link they turn into an eye (30px circle in a 60px wide ellipse) in 0.35s.
- **Button hovers** switch at once, without a transition.
- **Clicks**: MORE opens a small list; LAUNCH APP drops a box from 40% to full size in 0.3s and shuts the list. SEE ROADMAP travels 954px in about 1.3s, the 3D scene glides after it.
- **Page change**: none; the loader plays again.
- **Reduced motion**: ignored by the 3D scene and grain. Jumps become instant and videos stop.

## Tech
Webflow with its Interactions 2; Three.js r133 and GSAP 3.8.0 in one studio script; selective bloom (glow on chosen parts); Lottie loader and menu icon; no smooth-scroll library.
Home: 95 requests, 4367 KB. Citizen: 32 requests, 6358 KB, mostly four autoplaying videos.

## Mobile
- The title turns vertical, one letter under another, and scatters sideways. The 3D scene is the same, with no lighter version.
- Menu: nine small squares turn into an X; a full navy panel slides down from above.
- At 834px wide the 3D title is cut off at both edges and Citizen's header bunches towards the middle.
- No custom cursor, and the drag code listens to a mouse only.

## Corners explored
Both pages at four widths, the 404 page, loader, MORE list, "coming soon" box, phone menu, hovers, keyboard focus, reduced motion, page change, the studio's 3D script and Webflow's interaction data.

## Steal this (make your own object and letters)
Eight complete examples, each run in a browser: `../effects/49-totem-earth.md`. The three to start with:
1. **A scroll value with weight.** Drive anything from `--p` (0 at the top, 1 at the end).
   ```html
   <div class="thing" aria-hidden="true"></div>
   ```
   ```css
   body { min-height:400vh }
   .thing { position:fixed; left:10vw; top:40vh; width:120px; height:120px; border-radius:16px; background:#e8a33d;
     transform:translateX(calc(var(--p, 0) * 60vw)) rotate(calc(var(--p, 0) * 180deg)) }
   ```
   ```js
   const calm = matchMedia('(prefers-reduced-motion:reduce)');
   let shown = 0, last = 0, busy = false;
   const goal = () => scrollY / Math.max(document.documentElement.scrollHeight - innerHeight, 1);
   function step(now) {
     const dt = Math.min((now - last) / 1000, .1); last = now;
     shown += (goal() - shown) * (1 - Math.exp(-3.1 * dt)); // about 5% per frame at 60 Hz, same speed on any screen
     document.body.style.setProperty('--p', shown);
     busy = Math.abs(goal() - shown) > .0005;
     if (busy) requestAnimationFrame(step);
   }
   addEventListener('scroll', () => {
     if (calm.matches || busy) return; // reduced motion: the object stays where it is
     busy = true; last = performance.now(); requestAnimationFrame(step);
   }, { passive:true });
   ```
2. **Light film grain**: one 256px tile instead of ten full-window pictures.
   ```html
   <div class="grain" aria-hidden="true"></div>
   ```
   ```css
   .grain { position:fixed; inset:0; z-index:10; pointer-events:none; opacity:.5 }
   ```
   ```js
   const grain = document.querySelector('.grain'), tile = document.createElement('canvas');
   tile.width = tile.height = 256;
   const pen = tile.getContext('2d'), dots = pen.createImageData(256, 256);
   for (let i = 3; i < dots.data.length; i += 4) dots.data[i] = Math.random() < .1 ? 255 : 0; // 10% black
   pen.putImageData(dots, 0, 0);
   grain.style.backgroundImage = `url(${tile.toDataURL()})`;
   if (!matchMedia('(prefers-reduced-motion:reduce)').matches) setInterval(() => {
     grain.style.backgroundPosition = `${Math.random() * 256 | 0}px ${Math.random() * 256 | 0}px`;
   }, 40);
   ```
3. **Make room for the hero object**: sections of `min-height:130vh`, text on one side, the object crossing on the other. Hide any jump cut in the empty stretch.

Two more ideas:

4. **Two weights in one heading**: same size and colour, Light for the sentence, Ultrabold for the noun.
5. **Show the grid**: three lines at 20% opacity on the real column edges. Only do it if everything lines up with them.

## Watch out
- The scene draws twice per frame and never pauses; the grain alone keeps about 52 MB of pictures in memory.
- Text at 6 to 7px is too small to read. Two social buttons have no name for screen readers.
- LAUNCH APP, the brightest button, only opens a "coming soon" box, and that box does nothing when clicked. 8 of 20 partner cards (two of them say "+ More") lead nowhere but change on hover like the others. Seen in December 2026 on this archive copy, which the studio says it no longer supports.
- Near the end of Home the partner cards slide over the header and hide MORE.
- A 475 KB picture sits behind small buttons whose own fill hides it.
- Text crosses the bright sun and core and gets hard to read there.

## Not verified
- Frame rate and graphics load. Speed was measured once on a fast Mac while other tests ran.
- Dragging the totem: read in the code, not tried. Timeline steps come from the code and were compared with a screen recording.
- How long the phone menu takes to slide in; why one of three floating astronaut figures (the gold one) was missing at the end of Citizen on desktop.
- Header clicks on Home: something covered the header in our test. The same header worked on Citizen. According to the script, Escape and a click elsewhere close MORE but not the "coming soon" box; not tried.
- Clicks on partner cards without a website were not tested. According to the script they do nothing.
- Outside links were not opened. No wallet was connected.
