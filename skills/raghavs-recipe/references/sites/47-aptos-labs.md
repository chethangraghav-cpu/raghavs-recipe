# 47 · Aptos Labs — company site drawn as a workspace you can rearrange
https://aptoslabs.com · captured 2026-12-23 · near-black pages of small cards over grey 3D line drawings. Made by OFF+BRAND. for a blockchain company, launched spring 2024.

Eight effects from it with full code: `../effects/47-aptos-labs.md`.

## Concept & art direction
- The page is an engineering workspace. Cards can be dragged, folded and sent home with one "reset" ring.
- Square brackets, codes (P01, V000), dot-pattern handles and "V1.01" make it read as software.
- Almost no colour. Very wide capitals, thin outlined cards and wire drawings do the work.
- Coloured arrows labelled "USER 249" drift about like other people's cursors. The site draws them; nobody is there.
- White cards are rare, so they mark what matters.

## Typography
| Role | Font | Desktop | Tablet | Phone | Line / tracking / case |
|---|---|---|---|---|---|
| Home headline | F37 Zagma Wide ExtraBold | 40px | 17.4px | 16.6px | 1 / -0.03em / caps |
| Page title | same | 32px | 26.1px | 25px | 1 / -0.03em / caps |
| Card title (Home) | same | 32px | 34.8px | 33.3px | 1 / -0.03em / caps |
| Section heading | same | 24px | 26.1px | 25px | 1 / -0.03em / caps |
| Card text | F37 Zagma Light | 24px | 19.5 or 26.1px | 18.7 or 25px | 1 / -0.03em |
| Body | F37 Zagma Light | 16px | 17.4px | 16.6px | 1.2 / 0.1em |
| Button, menu | F37 Zagma Expanded Light | 12px | 13px | 12.5px | 1.1 / 0.15em / caps |
| Chip, date | DM Mono Light | 10px | 10.9px | 10.4px | 1 / 0.05em / caps |

- Pairing logic: contrast comes from width, not size. Large text is tight, small light text is spaced out.
- Zagma is paid (F37 Foundry). Free alternatives: Archivo at its widest, or Unbounded, with Hanken Grotesk for text. DM Mono is free (OFL).
- All sizes follow the window width through one master size, and stop growing at 1920px.

## Colour
- Page #121212, cards #0f0f0f at 80%, text and lines #f7f7f7, grey buttons 10% white.
- Card border: 1px, fading from mid grey at the top left to black.
- Light mode swaps the two ends: white or pale grey page, near-black text, thin dark outlines.
- Lime, green and orange accents exist in the code but were not seen in use.

## Layout
- 8 columns on desktop with 15px gaps and margins; 5 on tablet and phone. A normal card spans two columns, 341px.
- Home cards sit at different heights and overlap. Research leaves places in its 3 columns empty, for the same loose feel.
- Section padding 70px. Inside cards nearly always 10px.
- The 3D canvas is fixed behind everything; the cards scroll over it.

## Components
- **Card**: chip top left (with a double arrow, a click folds the card to a strip; without it, nothing happens), handle top right (drag), title, one full-width button. Square corners, 20px blur behind.
- **Button**: a bracket at each end, 40 to 48px high, 2px corners.
- **Drag handle**: "[ ⣿⣿⣿ ]" scrambles into "Drag" under the mouse. Pressing it lifts the card to the front; it stays where it is dropped until the ring sends it home in .8s.
- **Product card**: a dark cover pulls back to the left half and shows a pale panel with details.
- **Menu**: a dark panel from the top, 176px high, five links in a row; the page behind is dimmed and blurred.
- **Theme list**: Light, Dark, System. It exists only on Home, though the choice carries to other pages.

## Motion
- Opening: brackets travel from the centre to the edges while the headline scrambles into words, both 1.5s, starting at 1.6s. No loading screen.
- The company name shrinks to a fifth over the first 200px of scroll.
- Hero window (1372 x 520px) opens until the 3D drawing fills the screen.
- Between chapters the backdrop turns like a box: spiral, dots, standing slabs.
- Cards enter 30px low, tilted 18°, and leave 40px high, tilted 20°. In between they are flat.
- Hover: chips .25s `cubic-bezier(.48,.04,.52,.96)`; buttons .3s `cubic-bezier(.34,1.02,.68,1)`.
- Page change: a cut to an empty page, then the normal page opening.
- Nothing responds to the reduced motion setting.

## Tech
Next.js 16, React canary, Three.js r184 with React Three Fiber, GSAP 3.15, Lenis 1.3, Embla, Rive (logo), DatoCMS, Vercel.
Home: 101 requests, about 2.2 MB. Under 55 frames a second the 3D lowers its own sharpness.

## Mobile
- Name on a solid bar, menu beneath it. Picture first, headline under it, cards in one column.
- Tipping, dragging and the reset ring are off below 1024px. The turning box stays.
- Hover panels on Products become a [READ MORE] button.
- The headline (16.6px) is half the size of the card titles (33.3px).

## Corners explored
All 7 content pages, 9 legal pages, the 404 page and 3 test pages, at phone and desktop size; content and test pages also on tablet and wide screens. Menu, theme list, card dragging, folding, reset, job filters, keyboard focus, reduced motion, one page change.

## Steal this (make your own cards and drawing)
Eight tested examples with full code are in `../effects/47-aptos-labs.md`. The three to start with:
1. **Window that grows into the background.** Fix the picture behind the page at full size and hide its edges. Scrolling removes the hiding, so nothing is ever stretched.
   ```html
   <div class="scene" aria-hidden="true"></div>
   <main><section class="hero"><h1>Your headline</h1></section><section class="next">…</section></main>
   ```
   ```css
   .scene { position:fixed; inset:0; z-index:0; background:url(yours.jpg) center/cover; --p:0;
     clip-path:inset(calc(42vh*(1 - var(--p))) calc(24px*(1 - var(--p))) calc(24px*(1 - var(--p)))) }
   .hero { position:relative; z-index:1; height:100vh }
   .next { position:relative; z-index:1; min-height:120vh }
   ```
   ```js
   const scene=document.querySelector('.scene'), hero=document.querySelector('.hero');
   const calm=matchMedia('(prefers-reduced-motion:reduce)');
   const draw=()=>{ let p=Math.min(1,Math.max(0,scrollY/hero.offsetHeight));
     if(calm.matches) p=p<.5?0:1; // two states, no travel
     scene.style.setProperty('--p',p) };
   addEventListener('scroll',draw,{passive:true}); addEventListener('resize',draw); draw();
   ```
2. **Cards you can move, with a way back.** Two layers per card: the outer one holds the dragged position, the inner one the scroll tilt. Drag only from the handle, add arrow keys, and reset with a .8s transition (effect 7).
3. **Headline out of noise between two brackets.** Keep the real words in an `aria-label`, lock the line width, settle letters from left to right, and move the brackets over the same time (effect 1).

Two more ideas, without code:

4. **One card for every kind of content.** Fix the places of label, title and button once, then change only the fields.
5. **Rare white cards.** On a dark page, reverse one card per screen at most.

## Watch out
- Seen on the live site on 23 and 24 December 2026: the product pages printed the address of each picture as text instead of the picture, every blog date read "INVALID DATE", and the Careers photo strip did not move, because its animation is not defined in the code.
- Grey buttons turn their text dark on dark under the mouse, so it nearly disappears.
- Chips on the inner pages are buttons without an action. They look like the folding chips on Home.
- The closed menu still takes keyboard focus, and Escape does not close it.
- Text runs through the company name on inner pages, because the header has no background.
- Text of 7px and 10px. On a phone the Japanese document titles fall to 10.4px.
- The 3D code loads on every page, even plain legal text.

## Not verified
- Light mode on Products, Team, Blog, the Japanese page and the legal pages; the moment of switching.
- Five more test pages; the accent colours in use; whether one declared font (Zagma Light Wide) ever loads.
- Speed is rough: a fast Mac, a good connection, other tests running at the same time.
- Contrast over the 3D scene and see-through cards. No screen reader was used.
- No wallet was connected and no form was filled in.
