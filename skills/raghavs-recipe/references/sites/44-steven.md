# 44 · Steven.com — a creator company with one 3D ring as its menu
https://steven.com/ · captured 2026-12-23 and 24 · by OFF+BRAND · eight effects from it with full code: `../effects/44-steven.md`.

## Concept & art direction
- One object explains the business: a dark metal ring (based on an armillary sphere, an old astronomy model of nested rings) with four parts. The ring *is* the home page and its navigation.
- Machined ring against human hand: people drawn as chalk outlines in dark 3D rooms, one loose pen stroke across every title.
- After the first screen the drama stops: photos, thin lines, outlined buttons. The studio's case study says this layout had to pass a "granny test".
- Voice: short, certain, abstract. Proof comes from faces and logos.

## Typography
| Role | Font | Desktop 1440 | Mobile 390 | Notes |
|---|---|---|---|---|
| Pillar and legal titles | Field Gothic No.36 XBold XCond | 91.9px | 52.6px | line 0.73, -0.02em, capitals |
| Menu items | Field Gothic | 61.8px | 41.4px | line 0.75, -0.02em, capitals |
| Home headline | Field Gothic | 51px | 31.3px | line 1.0, capitals |
| Statement | Host Grotesk 300 | 79.6px | 35px | line 1.0 |
| Article title | Host Grotesk 400 | 54px | 40.9px | line 1.0, typed in capitals |
| Lead paragraph | Host Grotesk 400 | 25.5px | 16.6px | line 1.5 |
| Article text | Host Grotesk 400 | 17.4px | 16.1px | line 1.5 |
| Labels, header, small buttons | Host Grotesk 600 | 13.4px | 12.1px | line 1.0 |
| Pills, dates | Host Grotesk 600 / 400 | 10.6px | 10px | too small on phone |
Field Gothic (Signal Type Foundry) needs a licence; free stand-ins: Anton, League Gothic. Host Grotesk is free (OFL).
Pairing logic: very heavy condensed capitals against light, wide sentences; hardly any middle weight. Sizes use `clamp()` from 320 to 1920px, so there are no jumps.

## Colour
- Dark by default: page #121212, text #ffffff, quiet text 62.8% white, lines 25.6% white. About 94% of the solid background area is #121212.
- One accent per pillar (this note's word for the four parts of the business, each with its own page): red #ff5541 (Media), green #51b75a (Communities), blue #5595ff (Products), yellow #ffdd4b (Tech). Used in three small places per page: title stroke, key phrase, ring badge.
- Light theme by a switch, remembered between visits: page #eef1f3, text #2b2b2b, a darker yellow #e4bd10. The system setting is not followed. The 3D changes too: a pale silver ring, and a white room with dark pencil lines instead of chalk on black.
- Panels reverse the page: white on dark, #2b2b2b on light.

## Layout
- 12 columns, 15px gaps, 58px side margins at 1440; content stops growing at 1920px. Text sits in the middle 10 columns, photos run wider.
- One base gap (16 to 20px, 18.8px at 1440) feeds nearly every space. Sections are 169px apart on pillar pages, 94px on posts.
- Pillar template: 3D scene → statement → photos → numbered list → "Next". The four pages loop.
- Portraits: 3 columns, heights staggered by a gap or two. Event photos: 876px wide beside 429px, then swapped.
- Breakpoints at 991, 767 and 479px.

## Components
- **Header**: 60px, fixed, no background; logo, a clock that changes city (Los Angeles, London, New York), MENU. It collides with text while scrolling.
- **Menu / About panel**: right half of the window (720px for About), page behind dims. There is no footer; legal links sit in the menu.
- **Buttons**: outlined, 30px radius. Small 113×44px darkens to 11.7% grey; large 176×55px fills white.
- **Portrait card**: red layer at 80% with up to six social icons on hover; on phone the icons are always there.
- **List row**: bracketed number, name or logo, "Visit Site". On Tech the rows fold open and several can stay open.
- **Press index**: 21 cards packed in columns, four category pills that combine, search as you type, a sort icon that turns the date order round while the cards fly to new places.
- **Cookie box**: 16px radius, two equal text buttons, already on screen during the loader.

## Motion
- Curves: `cubic-bezier(.65,.05,0,1)` for arrows and colours, `cubic-bezier(.65,0,.35,1)` for letters and lines. CSS times 0.3s / 0.735s / 1s / 1.5s. Script: mostly `power2.inOut` and `power2.out` (names of GSAP curves: slow at both ends, and slow at the end only).
- Loader: a pen stroke fills red with real file progress and a two-digit counter; the logo leaves, its dot becomes the glass ball of the scene. It plays on every page opened directly.
- Home: rings tumble for 4.5s and settle into a dial. The ball plays a 256-frame film stored as one picture, 24 frames a second.
- Ring hover: 200ms wait, others to 0.33 opacity in under 0.4s, ball doubles in just under a second and shows a still of that room.
- Text: letters from 2rem away, 0.5s each, 0.05s apart, from the centre outwards. Statements light up from 0.1 opacity with the scroll. No pinned scene was found.
- Menu: panel in with `power4.out` in under a second, out in 0.55s; labels roll letter by letter, 0.03s apart.
- Click on a ring segment: the camera dives into the ball while rings streak, a 3s timeline at 1.5× speed, so about 2s. Back plays it in reverse.
- "Next" title: rest on it for 5s and the page changes without a click; leaving rewinds the line in 0.5s.
- Reduced motion is mostly ignored (only the clock and a slider that was on no captured page check it).

## Tech
Webflow + one 1,879 KB custom script (482 KB sent): Three.js r182 (WebGL2), GSAP 3.13.0, Lenis 1.3.4, Taxi.js, Rive 2.32.2, jQuery 3.5.1. Draco models, KTX2 textures.
Home: 92 requests, 13,628 KB, about 90% 3D files; all four rooms' photos (6,713 KB) load before a room is chosen. The script sits on a Vercel address and the 3D files on the studio's domain, those without a caching rule.
Measured on a busy Mac: home first paint 252ms, loaded 1395ms. Layout shift 0 on every page.

## Mobile
- Headline on top, smaller ring, and a row with arrows that names the pillar and opens it. First visit under 480px: a dimmed layer with a hole shows where to tap.
- One column; Creator Media grows from 6.1 to 9.9 screens. No sideways scroll. The clock and colour switch move into the menu (from the CSS).
- **Sketch Mode** (pencil button, phone and tablet): scrolling stops and a white ribbon follows the pointer, then fades. Nothing is kept; the button turns into a cross to leave.
- Two-finger zoom is blocked. Many small tap targets: 191 of 236 links and buttons on Creator Media are under 40px wide or high.

## Corners explored
Loader, home at rest, ring hover, the change into Creator Media, menu, About panel, all four pillar pages, fold-out rows, press index with pills, search and empty result, all 21 posts (three in depth), Join Us, four legal pages, 404, light theme on an article, home and Creator Media, a click on the ring and back, Sketch Mode, sorting and filtering the press list, keyboard focus, reduced motion, phone, tablet and wide.

## Steal this (your own shapes, words and pictures)
Whole test pages for eight effects are in `../effects/44-steven.md`. The short versions:
1. **Hover that waits 200 ms**, so sweeping past sets nothing off. Works on any group of links; keyboard focus reacts at once.
   ```html
   <nav class="group"><a href="#a">Garden</a> <a href="#b">Kitchen</a> <a href="#c">Library</a></nav>
   ```
   ```css
   .group a { transition:opacity .375s ease-in-out }
   .group.active a:not(.on) { opacity:.33 }
   @media (prefers-reduced-motion:reduce) { .group a { transition:none } }
   ```
   ```js
   const group=document.querySelector('.group'); let wait;
   const show=a=>{ group.classList.add('active'); group.querySelectorAll('a').forEach(x=>x.classList.toggle('on',x===a)) };
   const hide=()=>{ clearTimeout(wait); group.classList.remove('active') };
   group.querySelectorAll('a').forEach(a=>{
     a.onpointerenter=()=>{ clearTimeout(wait); wait=setTimeout(()=>show(a),200) };
     a.onpointerleave=hide; a.onfocus=()=>show(a); a.onblur=hide;
   });
   ```
2. **Title from the centre outwards**, with a readable copy for screen readers.
   ```css
   .reveal b { display:inline-block; white-space:pre; font-weight:inherit }
   .sr { position:absolute; width:1px; height:1px; overflow:hidden; clip-path:inset(50%) }
   ```
   ```js
   const title=document.querySelector('.reveal'), text=title.textContent, mid=(text.length-1)/2;
   title.innerHTML='<span class="sr"></span><span aria-hidden="true"></span>';
   title.firstChild.textContent=text;
   [...text].forEach((c,i)=>{
     const b=document.createElement('b'); b.textContent=c; title.lastChild.append(b);
     if(matchMedia('(prefers-reduced-motion:reduce)').matches) return;
     b.animate([{opacity:0,transform:`translateX(${Math.sign(i-mid)*2}rem)`},{opacity:1,transform:'none'}],
       {duration:500,delay:Math.abs(i-mid)*50,easing:'cubic-bezier(.2,.7,.2,1)',fill:'backwards'});
   });
   ```
3. **Sentence lit by scroll**: wrap each word in a `<span>`, turn the position into 0 to 1 (top at 90% of the screen → centre at 40%), then
   `opacity = .1 + .9 * clamp(progress * (count + 2) - index)`. One sentence a page; nothing people must read.
4. **"Next" link that fills**: `stroke-dashoffset` 1 → 0 in 5 s linear on hover, back in 0.5 s. Safer than the original: fill the line but still wait for the click.
5. **Film in one picture**: 16 × 16 frames, `frame = floor(seconds * 24) % 256`, copy that square to a canvas. Only for 3D surfaces; otherwise use `<video>`.
6. **One accent per section, one base gap for all spaces**: `--gap: clamp(1rem, .95rem + .25vw, 1.25rem)` and `calc(var(--gap) * 9)` between sections.

## Watch out
Seen on 23 and 24 December 2026; the site may have changed since.

- Heavy: load each room's photos when its link is hovered or focused, not all on home. Text-only pages still load the 3D script.
- Add what is missing: Escape closes panels, visible focus on every control, names on icon links, reduced motion, zoom allowed.
- A page that changes after 5 seconds of resting the pointer can surprise people.
- Print under 12px on phone is hard to read, and inactive menu grey on white is only about 2.6 to 1.
- On Press the sort icon works only with a mouse or finger, and the Tech filter always ends in "No results". On tablet the pencil button lies over the light/dark switch.
- Content slips: on Creator Products the link on the PerfectTed row opened another brand's site, and placeholder text was left in the code.
- Valuation and audience figures on the site are its own claims.

## Not verified
- The "Cookies" button: read in the script, not tried.
- The phone menu and the light version of the Communities, Products and Tech rooms: no pictures. Sketch Mode was tried with a simulated pointer, not a finger.
- The settled ring on tablet and wide screens. Real waiting time, frame rate, Safari, Firefox and real phones.
