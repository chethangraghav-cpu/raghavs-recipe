# 50 · Sovrun — web3 gaming company, one long page as a game screen
https://www.sovrun.org · captured 2026-12-24, controls and hovers tested again the same day · presents a gaming company's products, token, partners and advisers, by OFF+BRAND.
Seven effects from it with full code: `../effects/50-sovrun.md`.
Statements about tokens and funds are the site's own claims. No wallet was connected, no form was sent.

## Concept & art direction
- The page is dressed as a game interface: corner brackets, a status line, tiny code fragments and numbered labels over a dark 3D scene.
- One shape does everything. The logo is the loader, a window for four pictures, the coin and the closing image.
- No section boxes. Soft coloured light with grain changes behind the text, so one page feels like several rooms.
- Small things blink like a bad signal, large things glide.
- No case study, individual credits or award found for this site. The 2023 awards belong to the company's earlier site, under its former name BreederDAO.

## Typography
| Role | Font | Desktop (1440) | Mobile (390) |
|---|---|---|---|
| Closing line | Big Shoulders Display 900, capitals | 136px / 1.0 | 64px |
| Main heading | Big Shoulders Display 900, capitals | 48px / 1.0 to 1.2 | 30px |
| Legal title | Big Shoulders Display 900, capitals | 64px / 1.0 | 35px |
| Hero words, 404 | Archivo Expanded 700 | 48px on the 404 page | 30px |
| Body | IBM Plex Sans 400 | 16px / 1.25 | not listed |
| Button | IBM Plex Mono 500 | 14px / 1.0 | 16px |
| Footer link | IBM Plex Mono 500, capitals | 10px / 1.0 | 12.8px |
| Decorative code | Fira Mono 500 | 4.8px | not listed |
- Tracking is 0 everywhere except form labels (0.8px at 16px).
- Hero words are drawn in the canvas, so their size was not measured.
- All loaded fonts are free (SIL Open Font License). To avoid the same look: Anton or League Gothic for headings, JetBrains Mono for labels.

## Colour
- Black #0d0d0d (home, terms) · #0a0c0f (privacy) · white #ffffff · light grey #dcdcdc for active tabs.
- Pink #fe2c7f for links and legal headings · red #ff2a21 for the pointer and tab dot · blue #1922fb for a button on hover · light blue #02cefe for the adviser line · lime #c5ef2e for "coming soon".
- Greys: #cacdd1 legal text, #9499a3 date, #616773 unavailable items (3.42:1 on black, at 10px).
- Light by section: pink and purple, then purple to teal, magenta, the colour of the current card, khaki, and dark red to rose at the end.

## Layout
- 12 columns, 20px between them, 16px between rows, 100px side margins at 1440. Phone margin 11.7px.
- Headings left, content right. Only the hero, the cards and the coin are centred.
- Roughly 320px of empty space between blocks, so one light can fade into the next.
- From 992px up a script sets the base size to window width / 1440. At 1920 all is a third larger.
- Home is 10634px tall on desktop, 10079px on a phone.

## Components
- **Main button**: 68px high, 8px corners, lower right corner cut. Label and arrow are two touching parts.
- **Tabs**: 32px high with number, square and label; sub-buttons 28px high in a short stack. The open tab moves up and its stack hangs below it, so the panel never moves (seen).
- **Cut-corner panel**: a mask, used for the intro scene, film, article pictures and advisers.
- **Vision cards**: eight upright 9:16 cards. The neighbours shrink to 90, 80, 70 and 60%. The middle one turns over on hover. Only dragging moves the row: a click on a neighbour and the arrow keys do nothing (tested).
- **Partner tiles**: 19 linked and 15 unlinked logos in outlined tiles at least 6em high (stylesheet).
- **Adviser list**: five names; a light-blue line runs from the chosen one to its panel. Five slanted bars do the same job; name, line, bar and panel change together (seen).
- **Form**: fields 80px high, white at 5%, label inside. It is a newsletter sign-up, according to the script.
- **No menu**, only a fixed logo mark that is not a link.

## Motion
- **Loader**: the counter closes 2% of the gap per frame. It took 24.5s in a recording on a busy Mac, most of it standing at 0. A normal visit may be faster.
- **Hero**: four pictures inside the logo, words change every 2s and take 1s.
- **Text**: each word starts 4rem away, blinks 3 to 5 times at 0.1s, then jumps into place.
- **Lift doors**: open in 0.5s after a 0.5s delay, and close on the way back.
- **Page light**: changes colour in 0.6s, for example from gold to rose when the next card is dragged to the middle (seen).
- **Tab change**: the old panel vanishes at once; the new one waits 0.2 to 0.5s, blinks 3 to 5 times out of place, then jumps in.
- **Partners**: a sticky section turns scrolling into sideways movement, with 1s of catch-up. Desktop only.
- **Coin**: two lights flicker on when 70% of it is visible. Drag to spin.
- **Footer logo**: eight slices rise, tilted by 100 degrees, 1.5s each, 0.1s apart, power3.out. Leaving plays it backwards.
- **Hover**: button parts move apart in 0.3s, labels roll in 0.4s. Cards turn in 0.6s.
- **Pointer**: two broken red rings of 48px, 0.2s behind the mouse. They close over links.
- **Scrolling**: Lenis is installed, but on desktop another script takes over the mouse wheel.

## Tech
Webflow, GSAP 3.12.5 (ScrollTrigger, ScrambleText), Three.js r160, Troika text, a physics library for the coin, Lenis 1.0.42, Swiper.
Home: 152 requests, 20.1 MB. Videos are 9.4 MB of that and load even if no tab is opened. Fonts are mostly uncompressed TTF, 1.7 MB.

## Mobile
- Hero words move under the logo. Tabs stack vertically. Partners become a two-column list.
- The footer logo stands still. A dark band made of dots, where words run past like on a stadium display, was seen without its words.
- The fixed logo mark covers headings as they pass.
- 14 of 84 touch targets on home are small. The 404 sentence measures 4.3px and cannot be read.

## Corners explored
Home with tabs, cards, advisers and form fields; both legal pages; the 404 page; loader, scrolling, hover, pointer, keyboard focus, reduced motion, four window widths.
A test used 22 controls. The form was not sent.

## Steal this (your own words, pictures and colours)
Seven effects as full pages, tested in Chrome, are in `../effects/50-sovrun.md`. The short version:
1. **Bad-signal heading**: wrap each word in an inline-block `<span>`, then run this once when the heading enters the window. Short headings only.
   ```js
   if (!matchMedia('(prefers-reduced-motion: reduce)').matches)
     words.forEach(w => {
       const far = (Math.random() < .5 ? -1 : 1) * 64;
       const t = Math.random() < .5 ? `translateX(${far}px)` : `translateY(${far}px)`;
       w.animate([{ opacity:.2, transform:t }, { opacity:.7, transform:t }],
         { duration:100, iterations:3 + Math.floor(Math.random()*3), delay:Math.random()*300, fill:'backwards' });
     });
   ```
2. **Light instead of section boxes**: one page colour that is allowed to animate. Change `--glow` when a new block reaches the middle.
   ```css
   @property --glow { syntax:'<color>'; inherits:true; initial-value:#c98a2b }
   body { transition:--glow .6s ease;
     background:radial-gradient(circle at 50% 45%, var(--glow), #0e0e10 70%) #0e0e10 }
   @media (prefers-reduced-motion:reduce) { body { transition:none } }
   ```
3. **Sideways section**: section height = window height + (row width − window width), inner part `position:sticky; top:0; height:100vh`, and move the row by the distance scrolled. Use it from 992px up; below that, let the tiles wrap.
4. **Sliced closing shape**: eight copies of one simple shape, each cut to its own strip with `clip-path`. Start at `translateY(100vh) rotateX(-100deg) rotateY(-100deg)`, 1.5s, `cubic-bezier(.215,.61,.355,1)`, 0.1s apart.
5. **Splitting button**: two touching parts. On hover move the arrow part by 8px and round the inner corners in .3s, while a second copy of the label rolls up in .4s.
6. **One shape, many jobs**: pick one form from the brand and use it as mask, loader and ending.

## Watch out
- The script reads the setting for reduced motion and never uses it, on a page full of blinking.
- A counter that stands at 0 is worse than none. Show the page when the first screen is ready.
- Text at 8 and 10px on desktop, and text fields without a focus outline.
- The adviser names and the card row need a mouse or a finger. Arrow keys are switched on in the script, but the slider's keyboard part was never loaded. Try the keys yourself before you rely on a setting.
- One "chosen" mark is shared by all tab groups, so a newly opened group shows no chosen line. Keep one per group.
- The 404 page has no way back. The form gives no visible answer, according to its script.
- Hidden sections still carried the former company name in December 2026, and their video was still loaded.

## Not verified
Real loading time, frame rate, real phones, Safari and Firefox. The status messages, coin lights and door timing were read in the script. Spinning the coin and dragging the adviser panel were not tried. Contrast on the coloured light was not measured.
