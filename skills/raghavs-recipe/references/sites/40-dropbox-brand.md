# 40 · Dropbox Brand — brand guidelines you can play with
https://brand.dropbox.com/ · captured 2026-12-24, controls and hovers tested again the same day · nine pages that teach a brand by letting you try it. Made by Daybreak Studio (Toronto) with Dropbox Brand Studio, 2025.

Seven effects from it with full code: `../effects/40-dropbox-brand.md`. "From the code" means read in the page's own scripts or styles, not seen happening. "Tested" means the control was used and the change recorded.

## Concept & art direction
- The site looks like a design file left open: thin blue guide lines, small blue labels, name tags like colleagues' cursors, objects with handles.
- One blue square links everything. It is the opening card on Home, the centre of the menu, and the menu button on every chapter.
- Calm base, loud bursts: about two thirds white or near-black, then flat colour in pairs.
- Every chapter runs dark opening, white explanation, dark "try it" section, legal links.
- Rules are shown, not listed: no "do and don't" lists. Headings are claims, such as "How we all work today is messy".

## Typography
| Role | Font | Desktop | Phone | Line | Weight | Spacing |
|---|---|---|---|---|---|---|
| Opening title | DB Sharp Grotesk | about 134px (estimate) | about 50px (estimate) | 0.8 | 500 | -.02em |
| Scroll statement | DB Sharp Grotesk | 75px | 35.2px | 1.2 | 483 | -.02em |
| Statement (H1) | DB Sharp Grotesk | 60px | 36px | 1.2 | 520 | -.02em |
| Heading (H2) | DB Sharp Grotesk | 40px | 28px | 1.2 | 520 | -.02em |
| Small heading (H3) | DB Sharp Grotesk | 30px | 24px | 1.2 | 520 | -.02em |
| Tile title | DB Sharp Grotesk | 33.6px | 20px | 0.8 | 500 | -.02em |
| Body | Atlas Grotesk | 16 / 14px | 16 / 14px | 24 / 22px | 400 | 0 |
| Label | Atlas Grotesk | 12px | 12px | 20px | 500 | 0 |
| Clock | Noto Sans Mono | 14px | 14px | 1.2 | 500 | 0 |

- DB Sharp Grotesk is a variable font (one file with a range of styles: weight 250–900, width 20–130, slant). Headings use width 106, slightly wide. Custom to Dropbox by Sharp Type. Free alternatives: Bricolage Grotesque or Archivo.
- Atlas Grotesk is sold by Commercial Type. Free alternatives: Work Sans or Schibsted Grotesk. Noto Sans Mono is free.
- Sentence case everywhere. Headings do not grow with the window: they drop one step at 991px. Only the scroll statements and tile titles are fluid.

## Colour
- White, near-black #1e1919, off-white #f7f5f2, Dropbox blue #0061fe. Text greys are warm: #736c64 on white, #bbb5ae on dark.
- Blue helpers: labels #5f9dff, guide lines #c5dbff.
- Chapter pairs (background, drawing): Framework #283750 #b4c8e1 · Voice & Tone #fad24b #684505 · Logo #3dd3ee #055463 · Typography #fa551e #4e0119 · Iconography #b4dc19 #175641 · Color #ff8c19 #6d2e09 · Imagery #892055 #ffafa5 · Motion #c8aff0 #682760. Used in the menu only.
- The published palette has 3 core colours, 16 accents and 20 greys.

## Layout
- 12 columns at every size: 78px columns, 24px gaps, 120px margins at 1440; 12px gaps on phone and tablet.
- No top bar. A 60px rail on the left holds the chapter name, menu button and Partner Info, with a 3px progress line. From 991px down it becomes a bottom bar.
- Sections are sized in screens: openings are one, scroll scenes two or three.
- Page heights on desktop run from 2700px (Home) to 8883px (Imagery).

## Components
- **Tile menu**: eight tiles, 10px gaps, only the wall's outer corners rounded (8px). Hover: tile turns #1a1918, title white, drawing becomes an outline.
- **Pillar set**: a sentence whose four key words are buttons, four numbered circles, a card. Moves on every 4 s until you choose. One click changes the number, the word, the paragraph and the card together (seen).
- **Overlapping swatches** that rise near the pointer; a click copies the code and says "Copied!" (tested) for 2 s (from the code).
- **Partner Info panel**: covers all but the 60px strip, and the strip itself moves from the left edge to the right edge. The same button or Escape closes it.
- **Folder tabs** on Motion: the chosen tab takes the colour of the panel below it; the video swaps at once.
- **404 page**: heading, one blue button "Take Me Home", thin blue lines, and the eight menu tiles lying in a pile. A different pile on each visit.
- **Applied example**: dark section, a switch or folder tabs, a mock-up with numbered markers.
- **Label pill** 12px text; **name tag** 14px text, radius 10px; **New Stack** button 106px square, radius 20px, dashed edge; a click adds a card and the button moves right with the pile (seen).
- **Recolouring squares** on the Color opening: four small squares. One click turns background, guide lines and all other squares into shades of that colour; only the title stays white (seen for three of four).
- **Type toolbar**: bold, italic, width. One is on at a time, marked by a black square; all sample tiles change together (seen).
- **Resizable pictures** on Imagery: a thin blue frame with eight handles. The proportions are not kept, so contents get squashed (seen).

## Motion
- **Home opening**: lines slide in over 3 s, `cubic-bezier(.5,0,0,1)`; the logo outline is drawn and moves into the card. Scrolling unlocks after 1800ms.
- **Home scroll** (1800px): card 800 → 500 → 90px, tiles 2x → 1x. Progress runs through `cubic-bezier(1,.25,.85,1)`, so 50% scrolled is only 22% done. Scroll-tied, except the first card change (0.6 s, `cubic-bezier(.5,0,.2,1)`).
- **Chapter opening**: lines 0.7 s `cubic-bezier(.6,0,.6,1)`, 200ms apart; objects fade up from 90% size, 80ms apart.
- **Menu**: tiles and button 0.5 s `cubic-bezier(.6,0,0,1)`; the button stretches to 2 wide by 0.7 tall on the way. Tile hover 0.35 s `cubic-bezier(.4,0,.2,1)`. Partner Info 0.7 s `cubic-bezier(.4,0,.1,1)`.
- **404**: tiles fall from above at random angles and settle fast, worked out live by a physics library.
- **Generate options**: 0.4 s wait, then a new line word by word, 30 to 180 ms each, while the button shrinks to three hopping blue dots and widens again (seen).
- **Swatches**: first rise 1.1 s `cubic-bezier(.29,1.59,.1,1)` (overshoots), then 0.4 s `cubic-bezier(.15,.5,.05,1)` with the pointer.
- **Color**: an outlined sentence fills word by word while the background steps through #061e16, #2d1202 and #2b0e28.
- **Imagery**: a photo wipes in behind a pinned heading, which turns white at its edge. Sideways on desktop and tablet, from the bottom up on phone.
- **Logo**: the outline shrinks from 1702px to 190px and fills, then strict scroll snapping (each step locks into the window).
- **Page change**: the code enlarges the clicked tile and loads after 600ms; a check by hand saw the page open at once.
- Three curves (`1,.25,.85,1`, `.5,0,.2,1`, `.29,1.59,.1,1`) and the colours #061e16 and #2b0e28 were read in the scripts of Home and Color, not measured on screen.
- Reduced motion is respected by the page change, the icon rows, two of three photo rotators and one type card. The Home scene, carousels, videos and falling 404 tiles ignore it.

## Tech
Webflow, jQuery 3.5.1, plain JavaScript inside each page, Rive (canvas 2.25.0, plus a second copy, 2.1.0, on two pages), Lottie. Matter.js (imitates gravity) on the 404 page only. No GSAP, no smooth-scroll library, no 3D scene.
Home: 56 requests, 3654 KB, of which one TTF font is 1814 KB; 38 requests belong to the cookie panel. Imagery: 24701 KB, layout shift 0.695 (how much things jump while loading; aim for 0.1 or less). Rough figures, measured on a fast Mac while other tests ran.

## Mobile
- Bottom bar with the menu button in the middle; the tile wall becomes two columns. The tablet mostly follows the phone.
- Fewer objects in the openings: three instead of five on Imagery, six type tiles instead of nine, four files instead of eight on Framework.
- Swatches become a swipe row with three buttons. Outlined words become words at 30% strength.
- Separate phone versions of the Rive demos, but the desktop visit downloads both.
- The curve handles and picture resizing listen for a mouse only (from the code).

## Corners explored
All nine pages and the 404 page on desktop and phone, plus tablet and 1920 px views of the nine, reduced motion, first Tab stops, the open menu, the Partner Info panel, tile hovers, the page scripts, and a click test of 74 controls on the eight chapters (63 could be used, 11 were covered by something else at that moment). On Home, clicking a tile opens its page at once. The cookie banner (bottom left, three choices) was hidden for the screenshots.

## Steal this (use your own words, shapes and colours)
Complete, tested pages for seven effects are in `../effects/40-dropbox-brand.md`. The short forms:
1. **Sticky scene with late movement**: a 300vh section, a `position:sticky` stage, one number from 0 to 1. Square it so little happens at first.
   ```js
   const scene=document.querySelector('.scene'), calm=matchMedia('(prefers-reduced-motion: reduce)');
   const draw=()=>{
     const raw=Math.min(1,Math.max(0,-scene.getBoundingClientRect().top/(scene.offsetHeight-innerHeight)));
     scene.style.setProperty('--p', calm.matches ? 1 : raw*raw);
   };
   addEventListener('scroll',()=>requestAnimationFrame(draw),{passive:true}); draw();
   ```
   ```css
   .scene { height:300vh } .stage { position:sticky; top:0; height:100vh; overflow:hidden }
   .tile { transform:translate(calc((1 - var(--p))*var(--x)*70vw), calc((1 - var(--p))*var(--y)*70vh)) scale(calc(2 - var(--p))) }
   @media (prefers-reduced-motion:reduce) { .scene { height:100vh } }
   ```
   Give each tile its direction: `style="--x:-1; --y:0"` comes from the left.
2. **Guide lines that draw in**, bright first, then quiet:
   ```css
   .line { position:absolute; left:0; width:100%; height:1px; background:#4d6b5f; transform-origin:left;
     animation:grow .7s cubic-bezier(.6,0,.6,1) var(--wait) backwards, settle .3s ease-in-out calc(var(--wait) + .4s) backwards }
   @keyframes grow { from { transform:scaleX(0) } } @keyframes settle { from { background:#fff } }
   @media (prefers-reduced-motion:reduce) { .line { animation:none } }
   ```
3. **Text that changes colour at a picture's edge**: two identical layers, dark on white and white on the picture. Clip the top one with
   `clip-path:inset(0 calc(100% - var(--cut)) 0 0)` and raise `--cut` with scroll. Hide the copy with `aria-hidden="true"`.
4. **A button that squashes as it travels**: move it with `transform`, squash it with the separate `scale` property, so they do not clash.
   `button.animate({scale:['1 1','1.9 .7','1.2 .9','1 1'],offset:[0,.25,.6,1]},{duration:500,easing:'ease-out'})`, skipped for reduced motion.
5. **Raised cards that stay clickable**: when a card lifts by half its height, the pointer can end up below it. Give it
   `::after { content:""; position:absolute; inset:0 0 -60% }` so the old area still counts.
6. **Teach the menu on the home page**: let the first scroll build the same tile wall that the menu button opens later.

## Watch out
Seen on 24 December 2026; the site may have changed since.

- Small blue labels (#5f9dff on white) reach 2.71 to 1; small text needs 4.5. Use the darker brand blue instead.
- Home has no H1 and nothing for the Tab key until the scene ends. Color splits one sentence into 31 H1 elements.
- A swatch can show one colour's name and copy another: the label follows the pointer, the copy follows the card that was hit. Take both from the same card.
- Swatches, pillar words, picture and curve handles and the Motion tabs only work with a mouse, and no control reports its state to screen readers. Use real buttons with `aria-expanded` or `aria-selected`.
- Convert big fonts to WOFF2, load only the demo file the screen needs, and reserve space for pictures.
- Escape closes Partner Info (tested). On the tile menu two tests could not confirm it, although the code allows it. Check every way out by hand.
- A hover rule that moves or scales an element does nothing once a script writes `transform` on the same element ("New Stack"). Use the separate `scale` property.
- Opening the menu when someone scrolls past the end, and hidden Escape shortcuts, are surprises: tell people or leave them out.
- A colour that changes only while the visitor is inside a scroll range can be skipped by a fast scroll. Set the end state too.

## Not verified
What the tabs, pickers and markers inside the Rive demos do: a click in the middle of each gave no clear change. Whether Escape closes the tile menu as the code says. The fourth, green square on Color, the italic and width sliders, the face button on Iconography and dragging the icon rows were not tried. Partner Info on phones, and why no falling tiles were seen on the 404 page at phone width. The true size of the opening titles. Some hover times. The time until the largest element of Home appears could not be measured. Real phones, Safari, Firefox and screen readers were not tested.
