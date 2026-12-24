# 39 · Lando Norris — racing driver's official site
https://landonorris.com/ · captured 2026-12-24 · career, life off the track, race calendar and shop links for a Formula 1 driver, by OFF+BRAND.
Eight effects from it with full code: `../effects/39-lando-norris.md`.

## Concept & art direction
- Everything comes in pairs: On Track (black) and Off Track (off-white), helmet and face, heavy sans and sharp serif.
- One very bright lime for actions, marks and movement. The wavy pattern of the helmet returns as thin contour lines behind the pages.
- His signature and a few brush words run across the neat type like pen on a poster.
- Data is shown as spectacle: a podium count taller than the window, a countdown, glowing 3D circuits.
- Awwwards Site of the Year 2025. WebGL by Adrián Gubrica.

## Typography
| Role | Font | Desktop (1440) | Mobile (390) |
|---|---|---|---|
| Podium figure | Mona Sans, width 75, weight 700 | 1520px / .85 | 420.3px |
| Page title | Brier 700 + Mona Sans | 309.3 + 297.3px / .89 | 82.3 + 83.4px |
| Stats, countdown | Mona Sans, width 75 | 233.3px / .8 | 108.3px |
| Statement | Brier + Mona Sans, width 93, weight 660 | 110 + 105.8px / .83 and .91 | 37.9px |
| Section heading | Mona Sans 750 + Brier | 60 + 62.5px / .89, -.028em | 28.2px |
| Table row | Mona Sans, width 75 | 58.3px / .93 | 23.8px |
| Introduction | Mona Sans 500 | 30px / 1.1 | 24.4px |
| Quote | Brier | 20px / .95, +.033em | 16.3px |
| Body | Mona Sans 500 | 16.7px / 1.25 | 14.1px |
| Button | Mona Sans, width 86, weight 800 | 13.3px | 13.5px |
| Tiny label | Mona Sans 700 | 8.3px | 8.7px |
- Numbers after the slash are the line height; em values are the letter spacing. "Width" is a setting of the variable font: 100 is normal, less is narrower.
- Nearly all large text is capitals, so lines can almost touch.
- Pairing: the serif is about 4% larger than the sans beside it, which evens out their apparent size.
- Mona Sans is free (SIL Open Font License). Brier says "all rights reserved": buy or ask. Free alternatives, not compared side by side: Bodoni Moda, Gloock, Playfair Display.

## Colour
- Lime #d2ff00 · muted lime #b2c73a (serif words on dark green) · dark green #282c20 · black #111112 · off-white #f4f4ed.
- Greys with a green tint: #dde1d2 statements, #b9bbad serif words on black, #b4b8a5 serif words on off-white, #535450 quotes, #3b3c38 thin lines.
- Contrast: off-white on black 17.08 to 1, dark green on lime 12.26 to 1. The pale serif words on Off Track reach only 1.84 to 1; large text needs 3.
- Home fades from dark green to off-white during its photo story. On Track and Calendar stay black.

## Layout
- Four columns of 331.3px at 1440, gap and side margin both 16.7px. Phone: two columns, 13.5px.
- Heading in the first two columns, text in the third, the rest left empty.
- The base text size follows the window: width / 1728 × 16 between 992 and 1920px, so 13.33px at 1440.
- Breakpoints at 991, 767 and 479px. The large change is at 991px.
- Home is 13583px tall on desktop, 10081px on a phone.

## Components
- **Button**: lime, 40px high, radius 7.2px, small curved arrow. Letters roll on hover, the colour stays.
- **Header**: name left, LN4 logo centre, Store button and 60px menu button right. The buttons shrink to 50px after scrolling. The menu button turns lime when pointed at.
- **Menu**: full-screen dark green panel, four pictures left, four large links right, a bent lime line through the current page. The current page's picture is half in colour, except on Calendar.
- **Notched panel**: a cut-corner outline used for the race card, helmet cards, circuit frame and footer.
- **Result row**: about 70px high, thin line below. Turns fully lime on hover while a photo follows the pointer. In the upcoming schedule it turns dark green with lime text and a lime circuit card.
- **Circuit panel**: a 3D track that can be dragged round. Two arrows or a click on a race in the list change the track, dates, figures and session times. A dark green row marks the race shown.
- **Helmet wall**: 16 cards in four staggered columns, name and year in the notch.
- **Social fan**: seven rounded cards spread to about 21°.
- **Footer**: a dark panel with a raised tab on a lime glow, helmet cut-out in front of a sliding row of partner logos.

## Motion
- **Loader**: lime screen, the logo draws itself, shrinks and returns as a hole through which the page shows. It waits for every 3D and vector file.
- **Smooth scroll**: Lenis, easing amount .1, touch included.
- **Text reveal**: a block opens over each line in 0.6s and starts leaving after 0.3s. Lines 0.15s apart.
- **Curved reveal**: centred headings grow out of an ellipse in 1.5s.
- **Home**: the portrait shrinks to a small picture over one screen, a sideways gallery with 1s of catch-up, helmet and face sliding in from both sides.
- **On Track**: a 3D helmet leaves the hero, turns nearly twice and lands inside a laurel.
- **Pointer**: moving over the portrait paints the helmet onto the face with a hard-edged liquid trail. Pointing at the small race card drops the whole helmet on in 1.5s and off in 1s.
- **Hover**: letters roll in 0.6s, 0.02s apart. Cards spring in 0.5s.
- **Menu**: opens in 0.8s behind a curved edge, closes 1.5 times faster.
- **Circuit change**: the old track breaks up in 1s, the next builds up in 1s. Text is wiped and reopened, 0.5s each. A click in the list first scrolls the page to the panel in 1.2s.
- **Page change**: a giant lime figure covers the screen, about 1s of flat colour, then the new page opens.
- **CSS default**: `cubic-bezier(0.65, 0.05, 0, 1)`, 0.75s.

## Tech
Webflow, GSAP 3.13.0 (ScrollTrigger, SplitText), Lenis 1.1.20, Three.js r174, Rive canvas-lite 2.26.4, Taxi.js for page changes.
Home with an empty cache: 128 requests, about 7.0 MB. The same 35 studio files load on every page, legal pages included.

## Mobile
- Store moves to the left. Both header buttons stay on screen and cover headings.
- Sideways galleries become a zigzag column. Text appears without the block reveal, but tables and some pictures keep it.
- Painting works by touch. A "Tap to lock" button stops the scroll so a finger can paint.
- Tables lose columns. The countdown breaks into two rows.
- Tablet has faults: on Calendar the countdown and one button are cut off at the edge.

## Corners explored
Home, On Track, Off Track, Calendar with its years opened, both legal pages, the 404 page, menu, loader, one page change, hover, the buttons and draggable parts used on desktop, keyboard focus, reduced motion, four window widths.
The shop sits behind a bot check and was not studied.

## Steal this (your own words, pictures and colours)
Full versions of eight effects, tested, are in `../effects/39-lando-norris.md`. Three short ones:
1. **Block reveal** for one-line headings and labels: `<h2 class="wipe"><span>Your heading</span></h2>`. For longer text, wrap each line and give it `--i:1`, `--i:2` and so on.
   ```css
   .wipe { position:relative; width:fit-content }
   .wipe::after { content:""; position:absolute; inset:0; background:#ff7a59; transform-origin:right }
   .js .wipe > span { display:block }
   .js .wipe > span, .wipe::after { clip-path:inset(0 100% -.2em 0) }
   .wipe.on > span { animation:open .6s cubic-bezier(.215,.61,.355,1) calc(var(--i,0)*.15s) forwards }
   .wipe.on::after { animation:open .6s cubic-bezier(.215,.61,.355,1) calc(var(--i,0)*.15s) forwards,
     leave .6s cubic-bezier(.645,.045,.355,1) calc(var(--i,0)*.15s + .3s) forwards }
   @keyframes open { to { clip-path:inset(0 0 -.2em) } } /* -.2em leaves room for g and y */
   @keyframes leave { to { transform:scaleX(0) } }
   ```
   ```js
   if (!matchMedia('(prefers-reduced-motion:reduce)').matches) {
     document.documentElement.classList.add('js'); // without script the text is simply there
     const io = new IntersectionObserver(es => es.forEach(e => {
       if (e.isIntersecting) { e.target.classList.add('on'); io.unobserve(e.target) }
     }), { rootMargin:'0px 0px -10% 0px' });
     document.querySelectorAll('.wipe').forEach(el => io.observe(el));
   }
   ```
2. **Curved menu**: the clip grows from a flat ellipse. Toggle `open` on `<html>` with a real `<button aria-expanded>`, close on Escape, and set `inert` on the page behind.
   ```css
   nav { position:fixed; inset:0; background:#1d2b26; visibility:hidden; clip-path:ellipse(120% 0% at 50% 0%);
     transition:clip-path .53s cubic-bezier(.895,.03,.685,.22), visibility 0s .53s }
   .open nav { visibility:visible; clip-path:ellipse(120% 100% at 50% 20%);
     transition:clip-path .8s cubic-bezier(.165,.84,.44,1), visibility 0s }
   @media (prefers-reduced-motion:reduce) { nav, .open nav { transition:none } }
   ```
3. **Layout that scales as one picture**: set sizes in rem and tie the base to the window.
   ```css
   @media (min-width:992px) { html { font-size:clamp(57.4%, 100vw/1728*16, 111.1%) } }
   ```
   The cost: between those widths browser zoom hardly enlarges the text, so give reading text its own size in px.
   Check tablet widths separately, and keep small text at 12px or more: this site drops to 8.3px.
Two more ideas, without a full example:

4. **Pair by size**: put the serif in a `<span>` at `font-size:1.04em` beside the sans.
5. **One reveal, repeated**: use the same block for headings, labels and tables (cells 0.05s apart). It makes different pages feel related.

## Watch out
Seen on 24 December 2026; the site may have changed since.

- The setting for reduced motion is ignored (only two jump buttons on Calendar follow it), and the menu button shows no keyboard focus.
- Escape does not close the menu, although it covers the whole window.
- Races in the upcoming schedule can be clicked but not reached by keyboard. Nothing shows that the circuit can be dragged.
- "Calendar list" stops at the end of the list, on a nearly empty window.
- Old content shows: the calendar says the season is under way after its last race, and the privacy policy says it is no longer active.
- 3D on every page, even legal ones, makes each first visit wait.
- Lime on off-white cannot be read as text.

## Not verified
Hover clips, the helmet card hover, the menu photo turning to full colour and the hidden mirror-ball helmet were read in the script, not seen. Loader and page-change times are estimated from series of screenshots.
Phone speed, frame rate and screen readers were not tested. By its script, Enter on the menu button may open and close it at once; not tried. By the script, a quick second press on a circuit arrow changes the text but not the track; not tried.
