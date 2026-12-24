# 45 · Aether 1 — launch site for earbuds that do not exist
https://aether1.ai · captured 2026-12-24 · one 3D scene, scrolled in an endless loop, with very few words. Made by OFF+BRAND as its own internal project.

Eight effects from it with full code: `../effects/45-aether1.md`.
The product, its £399 price and all specifications are invented, and the preorder page says so. The website, the studio and its awards are real.

## Concept & art direction
- Everything is dark blue. The earbuds are the only bright thing, and light leaves them in rings, the way sound does.
- Five chapters on home (Hero, Sound, Craft, Controls, Power) use 70 words in total. The object does the explaining.
- Words stay small and at the edges: large quiet headings, one plain sentence, tiny technical labels in square brackets.
- The joke is the last page: "Preorder" leads to a panel that admits there is nothing to order and sells the studio.

## Typography
Manrope (Mikhail Sharanda) and Azeret Mono (Displaay), both free under the SIL Open Font License. No letter spacing anywhere.

| Role | Font | Desktop | Phone | Line | Weight |
|---|---|---|---|---|---|
| Table title (specs) | Manrope | 140px | 50px | 1.2 | 300 |
| Preorder heading | Manrope | 64px | 30px | 1.2 / 1.4 | 500 |
| Chapter heading | Manrope | 54px | 22px | 1.2 | 500 |
| Data value | Manrope | 54px | 22px | 1.2 | 200 |
| Menu link | Manrope | 42px | 42px | 1.3 | 400 |
| Sentence | Manrope | 14px | 14px | 1.4 | 500 |
| Logo, MENU (capitals) | Manrope | 12px | 12px | 1–1.2 | 500 |
| Button | Manrope | 10px | 10px | 1.2 | 400–500 |
| Data note (capitals) | Azeret Mono | 10px | 10px | 1.2 | 300 |
| Bracket label (capitals) | Azeret Mono | 8px | 8px | 1.2 | 300 |

- The largest type is the thinnest, so size never turns into weight.
- All sizes grow with the window: at 1920 across, the chapter heading is 72px.

## Colour
- Background `#050d15`, text white, titles and earbud shell `#2274ca`.
- Pale cyan `#8affff` means "on": icon hover, the glow around the chat pill. Loader dots `#41a5ff`.
- Chat pill fill `#0a1a29`; background inside the 3D scenes `#133153`.
- Panels are white at 2%, the menu bar white at 8%, lines white at 10%.
- No light mode. Mood comes from the scene: bright blue ring in the hero, dark grid in the middle, one white glowing core in Power.

## Layout
- Two frames: tools (logo, Sound, menu, corner links) sit 20px from the edge, words start at 100px.
- Home is one fixed window. The page is 9900px tall only to give the scroll room: exactly 11 windows, ten of them the loop.
- Specs and preorder put a 929px panel on the right, two columns of 464.5px, no gap, thin lines between.
- Header grid: 917, 65 and 386px with 16px gaps. Sections have 120px on top.
- Layout changes at 991px, 767px and 479px.

## Components
- **Menu**: a 386px glass bar with six dots grows down into a panel. The scene stays visible. Links rest at 10% opacity; chapters that do not work on the current page are struck through and blurred by 2px.
- **Ask Aether pill** (opens a chat): 160×42px, 60px corners, light turning around its edge. A click grows it upwards into a card with a text field; the label row closes it again.
- **Outline buttons**: 42px tall, 60px corners, 1px line, 40px side padding, 10px text. Hover: white fill at 80%, dark text (seen on preorder; the specs button does not react).
- **Glass panel**: 5px background blur, square corners, one large faint circle drawn inside.
- **Data cell**: bracket label top left, thin value in the centre, small note below.
- **Object labels**: dot, thin bent line, dot, small capitals. Eleven of them, tied to points on the 3D model.
- **Pointer label**: "[ CLICK TO ENABLE SOUND ]" trails the mouse until the first click.
- **Grain**: one small picture repeated every 300px at 80% opacity, hiding steps in the dark gradients.

## Motion
| What | Time | Curve |
|---|---|---|
| Menu opening† | .6s | `cubic-bezier(.25,.1,.25,1)` |
| Chat card growing† | .4s | `cubic-bezier(.38,.005,.215,1.1)` |
| Menu link brightness | .55s | `cubic-bezier(.23,1,.32,1)` |
| Menu link colour | .45s | `cubic-bezier(.23,1,.32,1)` |
| Chat icon colour | .8s | `cubic-bezier(.24,.34,0,1)` |
| Sound button arriving | .5s | `cubic-bezier(.165,.84,.44,1)` |
| Outline button | .2s text, .35s fill | `ease` |
| Object labels fading | .3s | `ease-in-out` |

† Read in the main script, as are the scroll settings below. The menu closes 1.75 times as fast as it opens.

- **Loader**: six flat discs grow, tilt like orbits and flatten again, with a counter from 000 to 100. It took over six seconds even with stored files; the animation alone needs about 5.75s (calculated from the script).
- **First seconds**: heading and sentence wipe in while the closed case is still dark. Then a blue ring expands behind it, the lid opens, and the ring becomes a very bright wave that shows a grid where it passes.
- **Scroll**: camera, parts, labels and words all follow the scroll. In the Power chapter the earbud comes apart and closes again about three times. A ring about two thirds of the window height draws itself as progress.
- **Heavy scroll**: a wheel push moves the page a quarter of the usual distance (`wheelMultiplier: 0.25`, 3s glide). When scrolling stops, home glides to the nearest of eight hidden stops.
- **Text**: headings and sentences appear behind a soft mask that moves from left to right.
- **Page change**: text out, the scene blends into the next one, text in. About three seconds, no loader.
- **Reduced motion**: almost no visible effect. The script checks a property that is never set.

## Tech
- Webflow for content, one custom script (1862KB sent) on Vercel, model and sounds on a third host.
- Three.js r175, GSAP 3.15.0, Lenis 1.2.3, Taxi.js for page changes. The model is a 572KB glTF file packed with Draco.
- Three copies of the main scene make the loop and the page changes possible. Light is painted into textures; reflections and glow are pictures.
- Home: 43 requests, 5832KB, of which about 40% is sound. Speed was measured on a fast Mac while other tests ran, so treat it as rough.

## Mobile
- Same scene, larger and often cut off by the edge. Text is centred: heading on top, sentence below the object.
- The logo moves into the menu bar. The Sound button and the pointer label are gone.
- Labels use straight lines, and some run off the right edge.
- On specs, the price and the small feature text lie on top of the earbud and are hard to read.
- Preorder shows a different heading on phones than on desktop.

## Corners explored
Home, Specs, Preorder and the 404 page. Loader, menu, page change, pointer, hovers, clicks on Ask Aether and Sound, the main script, keyboard focus, phone, tablet, a wide window (1920 across) and reduced motion.

## Steal this (make your own object and words)
Eight complete, tested files are in `../effects/45-aether1.md`. The short versions:

1. **Soft wipe.** The edge is as wide as the text, so it reads as light and not as a curtain.
   ```css
   @property --wipe { syntax:'<percentage>'; inherits:false; initial-value:0% }
   .wipe { mask-image:linear-gradient(90deg,#000 calc(var(--wipe) - 100%),transparent var(--wipe)); transition:--wipe 1.2s cubic-bezier(.215,.61,.355,1) }
   .wipe.in { --wipe:200% }
   ```
   With reduced motion, drop the mask completely.
2. **Object that follows the scroll.** Fix a canvas, list four to seven poses with a position from 0 to 1, blend between the two nearest, and glide towards the target (`THREE.MathUtils.damp(shown, target, 5, dt)`, where `dt` is the time since the last frame in seconds). Check the widest pose on a low window.
3. **Endless page.** Copy the first section to the end. When the scroll passes the copy, subtract one loop. Give the ring's circle `pathLength="1"` so its progress is a number from 0 to 1. Never do this on a page with a footer.
4. **Glass sheet.** Fixed object, panel with `backdrop-filter:blur(5px)` and thin lines. White at 2% only works over a dark object; otherwise use a dark fill of about 60%.
5. **Labels on a 3D object.** Put empty markers on the model, convert them to screen positions each frame, draw the line in SVG and keep the text as HTML. Hide a label when its point faces away, and stop it at the screen edge.
6. **Shockwave.** One number moves a circular gradient outwards and also masks a line pattern, so the grid shows only under the ring. Play it once.
7. **Bigger means thinner.** 500 at 14px, 300 at 140px, 200 for figures.
8. **Sound on request.** Create the audio only after a press on the sound button, and load the music then, not before.

## Watch out
Seen on 24 December 2026; the site may have changed since.

- The 404 page is blank: the shared script looks for an element that page does not have, and stops.
- All sound is downloaded before the visitor asks for it, and any first click, even on the menu or chat, switches it on.
- Escape moves keyboard focus to the menu button even when the menu is closed (from the code).
- Text scales down with no limit. Just above phone width it becomes far too small to read. Set a minimum.
- Labels are 8px and menu links rest at 10% opacity.
- Five main headings on home, no page language, no text version of the 3D story.
- A space is missing between sentences on phone and tablet, caused most likely by a hidden line break.
- The fixed Preorder button covers specs values as they pass.

## Not verified
- The chat's answers and its pop-up (no question was sent); closing the chat with Escape; the scroll arrows.
- Hover on the 3D earbuds and the spotlight on specs titles (both in the code); frame rate (the studio claims 60 per second).
- The Power chapter and the open menu on a phone; window widths from 480 to 833px.
- The sounds were not listened to. Contrast over the 3D scene was not tested.
