# 03 · Zhenya Rynzhuk — art director portfolio
https://zhenyary.com/ · captured 2026-12-22 · editorial fashion-magazine portfolio; type is the layout.

## Concept & art direction
Magazine spread on the web: huge high-contrast serif, roman/italic alternation, big empty margins, warm greige,
one hot vermilion, fashion photography, small playful marks (8-point star, smiley, line arrows).

## Typography (both commercial)
| Role | Font | Size at 1440 (vw) | Mobile 390 |
|---|---|---|---|
| Hero name | Schnyder L 600 | 100.8px / 1.25 (7vw) | 39px |
| Statement lines | Schnyder L 600 + italic | 86.4px / 1.11 (6vw) | – |
| Footer sentence | Schnyder L 600 + italic | 119.5px / 1.1 (8.3vw) | 32px |
| Big link "All cases" | GT Walsheim 400 | 158px / 1.1 (11vw) | 47px |
| Work list | Schnyder L 600 + italic | 125px / 1 (8.7vw) | – |
| Process page | Schnyder sentence / Walsheim chapters | 112px / 153–177px | – |
| Nav item | GT Walsheim 400 | 31.7px (2.2vw) | 40px (menu) |
| Nav caption | GT Walsheim 300 UPPER | 12px / 1 | 12px (menu) |
| Tracked labels | GT Walsheim UPPER | 11px, ls .545em; numbers 14px, ls .429em | – |
| Body | GT Walsheim 400 | 14px / 1.6 | – |
Licence: **Schnyder** (Commercial Type) and **GT Walsheim** (Grilli Type) are paid. Free stand-ins: Instrument Serif
or Bodoni Moda for Schnyder; Outfit or Figtree for Walsheim.
Large type is in `vw`, small text (10–20px) in fixed px. Main breakpoints 1050px and 600px; there the `vw` numbers go up (name 10vw).

## Colour
Greige `#DBD5C9` · off-white `#F2F2F2` · white · ink `#191919` · vermilion `#F93700` · muted `#5E5B55` · blush `#F9DDDD` for Work.
Sections change background colour as you go (greige → off-white → white → vermilion blocks).

## Layout
- Hero: portrait centred, first and last name on either side overlapping the photo in white. Faint big circle,
  crosshair hairlines, numbers 01–09 across, showreel trigger left, services right, theme toggle and socials along the bottom.
- Nav: two links far left, two far right, each with a caption underneath; middle kept empty ("Go home" on subpages).
  It is fixed; once you scroll it slides up 9vh (.4s) and the captions fade, so only the four words stay.
- Services: 3 justified rows of 2 items, joined by a star, a red underline, a ruled "&". "Product design" is deliberately out of focus.
- Selected work: 50/50 checkerboard of photo and flat-colour blocks; giant initial "C." / "R." sits on the seam.
- Footer: one sentence justified to full width, mixing words, orange email, three arrows and a star.

## Components
Underlined inline links; oval outline button ("Reach out"); 100px circle that follows the pointer in places; 4px scroll progress line
on the left edge; client-name marquee; awards list (name + small grey detail).

## Motion
- **Loader** (~8 s): black → "Hey!" with a pink and a red circle → dozens of greige circles pop and grow until they
  paint the whole page, revealing the hero.
- Letters slide sideways into place and fade in one by one on scroll (each in its own span).
- Smooth scroll is custom: a fixed wrapper translated on Y.
- Nav hover: colour → vermilion (.5s ease-in-out-quad) and the caption's tracking opens to .07vw.
- Link hover: the underline leaves to the right, then draws again from the left (1s in all).
- Hero photo swaps to a black-and-white shot on hover.
- **Work list hover**: a 25vw photo (360×514px) appears in the middle of the window, the other names drop to 30% opacity,
  the pointed name stays strong and lies over the photo.
- Loops: star spins with a 1.2× pulse (8s linear); smiley wiggles then does a full turn (5s); three arrows
  turn red one after another, .2s each, then a .2s pause; on `/contact` the last word keeps changing ("new projects.", "expeeeeriences.", "collaborations."); ring of the word "idea" turns on the process page.
- Easing: mostly `(.25,.46,.45,.94)`; also `(.55,.085,.68,.53)`, `(.215,.61,.355,1)`, `(.455,.03,.515,.955)`.
  Durations 300 / 500 / 700 / 1500 ms.

## Pages
`/about` giant initials, B&W portrait, awards, client marquee · `/work` blush page, 125px serif project names in
justified rows with tiny index numbers, italic alternation · `/workflow` numbered process story (Learn, Think,
Create) with 153–177px chapter words · `/contact` sentence layout with changing word · `/work/<case>` centred title, giant
initial, down arrow, then full-bleed and small centred images with generous gaps (12,000px long).

## Tech
Nuxt/Vue, no animation library detected, WebP images, MP4 showreel. 43 requests, ~1 MB before the video.

## Mobile
With a phone's browser: initials left, showreel centre, "Menu" right; the menu is a full-screen greige sheet with 40px links and captions.
(A narrow desktop window gets four tiny links in a row instead.) First name on the photo's top edge, last name on its bottom edge.
Same sentence-layouts at 32px; display type drops to 31–47px; no horizontal overflow.

## Corners explored
Loader, hero, hover swap, theme toggle, showreel overlay (full screen, pointer-following play/pause, close X),
all scroll, About, Work with hover, Workflow, Contact, one case study, 404, mobile, phone menu.

## Steal this
Free fonts here: Bodoni Moda 600 and Instrument Serif, from Google Fonts.
1. **Name split around a photo**: beside it on wide windows, on its top and bottom edge on phones.
   At this size each side holds about eight letters; make a longer name smaller.
   ```html
   <h1 class="cover"><span>First</span> <img src="1.jpg" alt=""> <span>Lastname</span></h1>
   ```
   ```css
   .cover { display:grid; grid-template-columns:1fr 30vw 1fr; align-items:center; margin:0; padding:10vh 0; background:#dbd5c9;
     color:#191919; /* white on the site: only 1.5:1 on greige */ font:600 7vw/1.25 "Bodoni Moda",serif }
   .cover img { width:100%; aspect-ratio:9/10; object-fit:cover }
   .cover span { position:relative; z-index:1 }
   .cover span:first-child { justify-self:end; margin-right:-3.5vw }
   .cover span:last-child { margin-left:-3.5vw }
   @media (max-width:600px) {
     .cover { grid-template-columns:90vw; justify-content:center; justify-items:center; font-size:10vw }
     .cover span:nth-child(n) { justify-self:center; margin:-.625em 0 }
   }
   ```
2. **Footer as a justified sentence**: every line is its own flex row. Three arrows light up in turn.
   Keep the longest line narrower than the window: 8.3vw suits a narrow serif, a wide one needs about 6vw.
   ```html
   <footer class="sentence">
     <p><span>Let’s make</span> <em>something</em> <span>great!</span></p>
     <p><a href="mailto:you@example.com">you@example.com</a> <em>for</em></p>
     <p><i class="cue" aria-hidden="true"><b>→</b> <b>→</b> <b>→</b></i> <span>projects.</span></p>
   </footer>
   ```
   ```css
   .sentence { padding:10vh 6vw; background:#dbd5c9; color:#191919; font:400 8.3vw/1.25 "Instrument Serif",serif }
   .sentence p { display:flex; justify-content:space-between; margin:0; white-space:nowrap }
   .sentence a { color:inherit; text-decoration-color:#f93700; text-decoration-thickness:2px }
   .cue { font-style:normal }
   .cue b { font-weight:400; animation:cue .8s step-end infinite }
   .cue b:nth-child(2) { animation-delay:.2s }
   .cue b:nth-child(3) { animation-delay:.4s }
   @keyframes cue { 0% { color:#f93700 } 25%, 100% { color:inherit } }
   @media (prefers-reduced-motion:reduce) { .cue b { animation:none } }
   ```
3. **Work list with a photo in the middle**: no script. The photo is inside its link, so it appears on keyboard focus too.
   ```html
   <ul class="works">
     <li><a href="#">Project one<img src="1.jpg" alt=""></a></li>
     <li><a href="#"><em>Project two</em><img src="2.jpg" alt=""></a></li>
   </ul>
   ```
   ```css
   .works { list-style:none; margin:0; padding:12vh 6vw; background:#f9dddd; font:400 8vw/1.2 "Instrument Serif",serif }
   .works a { color:#f93700; text-decoration:none; transition:opacity .3s }
   .works img { position:fixed; z-index:-1; left:50%; top:50%; translate:-50% -50%; width:25vw; aspect-ratio:7/10; object-fit:cover;
     opacity:0; pointer-events:none; transition:opacity .3s }
   .works a:is(:hover,:focus-visible) { position:relative; z-index:1 }
   .works a:is(:hover,:focus-visible) img { opacity:1 }
   .works:has(a:is(:hover,:focus-visible)) a:not(:hover,:focus-visible) { opacity:.3 }
   @media (hover:none) { .works img { display:none } }
   ```
4. **Roman/italic alternation** inside a list to create rhythm with one family.
5. **Nav captions** whose letter-spacing opens on hover (0 → .07vw, .5s).
6. **Circle-blob page reveal**: circles in an SVG `<mask>` over the page, scaled up from random points. Remove the mask at
   the end, or a corner may stay hidden; skip it for reduced motion.

## Watch out
~10 s before content on a first visit. Low contrast: white on greige 1.5:1, vermilion on greige 2.6:1, on blush 2.9:1.
Type in pure `vw` does not grow when a visitor zooms. The nav has no background and runs over photos and headings while scrolling.

## Not verified
The "In Red" theme switched text to light, but the red background never painted in my browser (tried in two sessions).
Which part of the work-list photo change is animated; reduced motion; Safari, Firefox, real phones.
