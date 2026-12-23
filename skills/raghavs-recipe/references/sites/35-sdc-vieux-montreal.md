# 35 · SDC Vieux-Montréal — website of Old Montréal's business association
https://sdcvieuxmontreal.com/ · captured 2026-12-23
News, events and a mapped directory for 2,400 member businesses. Built by TUX (site 31); creative direction and UX/UI by
Louis Paquet (site 2), lead developer Adrien Vanderpotte (source: TUX case study).

## Concept & art direction
A public-service site that behaves like paper. Beige, grey and black sheets with rounded top corners overlap; each tilts
up as you reach it, and so do menus and whole pages. Street photos carry the colour, a big quiet serif the heritage. The
wordmark shrinks to a beating heart.

## Typography
| Use | Font | Size/line, desktop → phone |
|---|---|---|
| Statement sentence | Berlingske Serif | 119px/1 → 45 |
| Event title | Berlingske Serif | 81px/1 → 45 |
| Page titles, words on grey | PP Neue Montreal | 55px/1 → 35 |
| Section headings, home intro | PP Neue Montreal | 41px/1 → 30 |
| Text-page subheads | Berlingske Serif | 32px/1.2 → 27 |
| Footer links; card texts | Berlingske Serif | 27.5px; 26px/1.2 → 25.5 |
| Article titles; category list | PP Neue Montreal | 26px/1.1; 24px/1 → 24 |
| Nav, buttons; body | PP Neue Montreal | 17.4px/1; 17.4px/1.6 → 17 |
| Tags, top links | Roboto, uppercase | 12px/1 |
| Counts beside categories | PP Neue Montreal | 11.3px, raised |

One weight (400), tracking 0: hierarchy is size and typeface only. Sizes follow width *and* height:
`max(45px, min(8.6vw, 13.24svh))`. So does the root (17.4px here,
minimum 17), and spacing is in rem. Berlingske is by Playtype, Neue Montreal by Pangram Pangram. Free stand-ins: Source
Serif 4 (light, display size) and Hanken Grotesk; Roboto is free.

## Colour
Paper `#F2F0EA`, header and cards `#FFFFFF`, text `#191919`, grey sheet `#72706B` with a paper-grain
image multiplied in, active card `#E2DFD6`, footer `#000000`. Dark red `#A62C37` marks the small top links, the
one highlighted tag beside them and link hovers (other tags are white or black); it is a CMS field, so the client can
re-tint the site. The holiday page gives every sheet its own colour: sand `#EFE3CC`, espresso
`#26221F`, sage `#6E8A7E`, powder blue `#97ACC8`, red.

## Layout
12 columns from 1024px, 17.4px gutters and margins; 6 columns with .6rem gutters below. Mostly halves: 6/6 for hero,
listing, directory and event pages, then rows of three. Radii: 4px photos, 9px sheets, 13px drawers, 43.5px pills.
Home hero: the left photo (694×805) sticks while three articles scroll past on the right.

## Components
- **Header**: 115px in two rows; scrolled, 60px with the heart.
- **Hero search**: white pill on the photo; its placeholder word rolls every 3s.
- **Statement**: 125×100 photos stand between words, each cycling three pictures on its own random clock (3–6s).
- **Category row**: on hover a dark line draws; the arrow leaves right while a twin enters from the left.
- **Window card**: white card on a photo, with a round hole showing that photo behind a logo.
- **Card pair**: hovering one covers the *other* with a photo.
- **Directory**: white cards left, sticky beige Google map right, black count bubbles. Hovering a card leaves only its pin
  on the map; clicking a pin scrolls the list to its card.
- **Menu**: white drawer, 35vw (504px), page dimmed 25%.
- **Event filters**: category pill and two-month calendar on the photo's lower edge.

## Motion
House curve: `cubic-bezier(.215,.61,.355,1)`, used unless noted. Reveals start when the block enters the screen and
replay only after you scroll back above it.

| What | How |
|---|---|
| Sheet unfolds | `perspective(2000px) rotateX(5deg)` and 1rem side inset → flat, .5s, origin `50% 100svh` |
| Articles beside hero | from 100px lower, 100px back, `rotateX(25deg)`: .75s, fade .65s; photo scale 1.25 → 1 |
| Rows of three | 1rem inset, 2rem lower → 0, .75s, .08s apart |
| Statement words | in a mask, from 130% down and 5° turned, .6s, .02s apart |
| Category list | hairlines draw .5s, .05s apart; names rise 1rem .1s later |
| Drawer | `rotateY(-15deg)`, 10% to the right → flat, .5s; lists rise 2rem after .15s |
| Page change | new page rises 100svh from `rotateX(15deg)`, .9s, GSAP `power4.out`; old one darkens 15% in .7s |
| Header shrink | .6s `cubic-bezier(.23,1,.32,1)`; heart pops .3s `cubic-bezier(.17,1.38,.35,.96)`, beats every 3s |
| Hero slides | every 5s, fade and scale 1.1 → 1, .5s |
| Rolling word | 3rem up, .75s `cubic-bezier(.55,0,.1,1)` |
| Hover | underline .3s from left; arrow .4s `cubic-bezier(.19,1,.22,1)`; button pill scale 1.05, .3s |
| Photo parallax | photo 10svh taller than its frame, shifted by scroll, no smoothing |

## Tech
Nuxt (Vue), GSAP 3.13 with ScrollTrigger, native scrolling; most reveals are CSS transitions switched by one class.
Algolia search, Google Maps, Craft CMS (inferred from its SEOmatic plugin), Netlify behind Cloudflare. 246 requests, 45 MB,
43 of it photos.

## Mobile
Under 1024px: 85px header (50 scrolled), burger, one column, nothing sticky in the hero. The menu is a full sheet from the
right with plus/minus groups. The statement loses its photos, arrows are always visible, sheets still unfold. The
directory shows the list, with a black "Voir la carte" bar at the bottom.

## Corners explored
Home, directory, filters, business, events, calendar, event, publications, article, contact, team, text and holiday
pages, menu, search, cookie settings, English, 404, phone, tablet, keyboard, reduced motion.

## Steal this
1. **Sheets that unfold.** Tilt only a background layer, so the text stays still and the trigger never moves.
   Per section: `<section class="sheet" style="--prev:#f2f0ea; --bg:#72706b">`; `--prev` is the colour of the section
   above, seen behind the round corners. Set a light text `color` on dark sheets. Load the scripts at the end of `<body>`.
   ```css
   .sheet { position:relative; isolation:isolate; padding:6rem 1rem; background:var(--prev);
     overflow-x:clip } /* a tilted tall sheet is wider than the page */
   .sheet::after { content:""; position:absolute; inset:0; z-index:-1; background:var(--bg);
     clip-path:inset(0 round .5rem .5rem 0 0); transform-origin:50% 100svh;
     transition:transform .5s cubic-bezier(.215,.61,.355,1), clip-path .5s cubic-bezier(.215,.61,.355,1) }
   @media (prefers-reduced-motion:no-preference) {
     .sheet:not(.in)::after { transform:perspective(2000px) rotateX(5deg);
       clip-path:inset(0 1rem round .5rem .5rem 0 0) }
   }
   ```
   ```js
   const io = new IntersectionObserver(list => list.forEach(e => {
     if (e.isIntersecting) e.target.classList.add('in');
     else if (e.boundingClientRect.top > 0) e.target.classList.remove('in');
   }));
   document.querySelectorAll('.sheet, .say').forEach(el => io.observe(el));
   ```
2. **Sentence with photos as words.** Write `<h2 class="say">Meet <img src="a.jpg" alt=""> the shops</h2>`; the script
   masks each word. It needs the observer from recipe 1.
   ```js
   document.querySelectorAll('.say').forEach(h => {
     h.setAttribute('aria-label', h.textContent.replace(/\s+/g, ' ').trim());
     let i = 0;
     const wrap = x => {
       const mask = document.createElement('span'), word = document.createElement('span');
       mask.className = 'mask'; mask.setAttribute('aria-hidden', 'true');
       word.style.setProperty('--i', i++); word.append(x); mask.append(word);
       return [mask, ' '];
     };
     h.replaceChildren(...[...h.childNodes].flatMap(n =>
       n.nodeType === 3 ? n.data.split(/\s+/).filter(Boolean).flatMap(wrap) : wrap(n)));
   });
   ```
   ```css
   .say { font-size:max(45px, min(8.6vw, 13.24svh)); line-height:1; font-weight:400 }
   .say img { width:1.05em; height:.84em; object-fit:cover; border-radius:4px; vertical-align:-.1em }
   .mask { display:inline-block; overflow:hidden; padding:0 .1em .2em 0; margin:0 -.1em -.2em 0 }
   .mask span { display:inline-block; transition:transform .6s calc(var(--i)*.02s) cubic-bezier(.215,.61,.355,1) }
   @media (prefers-reduced-motion:no-preference) {
     .say:not(.in) .mask span { transform:translateY(130%) rotate(5deg) }
   }
   ```
3. **Hover one card, change the other.** Each link holds a plate that lies over its neighbour:
   `<div class="pair"><a href="#">News<span><img src="a.jpg" alt=""></span></a>…</div>`, exactly two links. On phones the
   cards stack and nothing swaps, as on the site.
   ```css
   .pair { display:grid; grid-template-columns:1fr 1fr; gap:1rem }
   .pair a { position:relative; min-height:30rem; padding:1.4rem; background:#fff }
   .pair span { position:absolute; inset:0; left:calc(100% + 1rem); width:100%; overflow:hidden;
     background:#fff; opacity:0; pointer-events:none; transition:opacity .2s .1s }
   .pair a:last-child span { left:calc(-100% - 1rem) }
   .pair img { width:100%; height:100%; object-fit:cover; scale:1.1;
     transition:scale .5s cubic-bezier(.25,.46,.45,.94) }
   .pair a:is(:hover, :focus-visible) { z-index:1 }
   .pair a:is(:hover, :focus-visible) span { opacity:1 }
   .pair a:is(:hover, :focus-visible) img { scale:1 }
   @media (max-width:1023px) { .pair { grid-template-columns:1fr } .pair span { display:none } }
   ```
4. **Pages as sheets.** Only for apps that swap pages without a reload (Nuxt, Next). Keep the old page in place and darken
   it 15%. Fix the new one on top, start it at `perspective(2000px) translateY(100svh) rotateX(15deg)`, origin
   `50% 100svh`, and flatten it in .9s with `cubic-bezier(.23,1,.32,1)`. Mark the new nav item at once, with a 3px line.
5. **Two-row header.** Fixed, 55px + 60px. Past 115px of scroll, move the top row up by its own height, shift the main row
   up 55px, scale the wordmark to .35 while fading it, then pop in the small icon.

## Watch out
- `sizes="100vw, (min-width:1024px) 50vw"` is in the wrong order: the first match wins, so half-width photos load
  full-width files. Put the condition first. Several photos weigh 3–5 MB and paint in slowly.
- Reduced motion is half done: words, hero articles and page changes stop, but sheets, rows of three, the heart
  and the hero slides keep moving.
- Leaving a page from halfway down shows a white gap until the new sheet covers it.
- The first cookie panel has no "refuse"; it is one step further.

## Not verified
The phone map (the button changed, but no map appeared in our emulated phone), forms, newsletter, Safari. The share list
and video window were read in the code, not seen.
