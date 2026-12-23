# 09 · Cossette — Canadian creative agency
https://www.cossette.com/en (+ French) · captured 2026-12-22 · video-first, black/white/yellow, loud type.

## Concept & art direction
The work is the interface: full-bleed video, square thumbnails, huge condensed capitals, small grey UI that stays
out of the way. Playful 3D objects (chrome ∞ logo, spiky star, glossy toys).

## Typography — two of the agency's own faces
**Titre**: condensed capitals, two plain files (400, 700). **Texte**: one variable file, axes `wght` 400–700 and `LARG` (width)
0–1000.
| Role | Face / settings | Desktop | Mobile |
|---|---|---|---|
| "GIVE A SH*T" | Cossette Titre 700, UPPER | 286px / .9 | 94px |
| Hero "BUILD YOUR LEGACY" | Titre 700 | 214px / .9 | 73px |
| Archive client names (Work) | Titre 700 | 167px / 1 | chips instead |
| Services manifesto | Titre 700, UPPER | 76px / 1.05 | |
| Statements | Cossette Texte, wght 700 | 30px / 1.15, -.011em | 25px |
| Card titles | Texte, `LARG` 800, wght 425 | 21px / 1.13 | 19px |
| UI / body | Texte, `LARG` 0, wght 400 | 17px / 1.4, -.02em | 15px |
| Date on the hero news card | Texte, `LARG` 0, wght 400 | 13px / 1.4 | |
The Titre files declare the SIL Open Font License, but this is the agency's identity face; free alternatives:
Archivo (variable width) or Big Shoulders.

**Scaling trick:** `:root { font-size: calc(1 / var(--max-vw) * 100vw) }` with `--max-vw: 1512` (375 on phones), so 1rem is one pixel
of the design file and the whole layout scales with the window. The sizes above are at 1440 and 390 wide; the hero is 225rem.

## Colour
`#000` `#FFF` · greys `#F0F0F0 #DFDFDF #767676 #424242 #262626 #171717` · yellow `#FFEE00` · red `#D90000`.

## Layout
3 columns, 10px gutters and margins, radius 5px; spacing 5/10/20/30/40; nav height 100px. Case studies are
full-width video slabs; news 3-up on home, 4-up on the blog; work grid 3-up, 467×533px pictures.

## Components
- **Header**: floating grey bar (logo + links), FR circles, two 50px square buttons (accessibility, search). On scroll the logo
  shrinks to ∞ and FR goes. Pointing at Work drops a panel with "See all" and project pictures.
- **Cursor-following PLAY** disc (yellow) on the hero; glass news card (pill, `blur(15px)`).
- Case chips centred on video: number · title · tags · arrow, 2px white outline pills; on hover all fill white with black text.
- **Archive** (end of Work): client names stacked at 167px over a full-screen picture. The one in the middle is white, the others 20%;
  picture and year badge change with it.
- **Search**: hundreds of thumbnails arranged in the ∞ logo shape ("50 years of legacies"); lightbox with
  prev/next and "More like this".
- **Accessibility button = pause all motion**: every video stops, the icon turns into ▷.
- Scroll-spy service list (grey → black); office list that swaps photo and team; award pills.
- Footer: black, offices with addresses, slowly turning silver ∞. It waits behind the page, dimmed, and lights up as the page lifts.
- 404: yellow, giant "PAGE NOT FOUND", floating 3D toys.

## Motion
- Intro (~4 s): 15 thumbnails form an ∞, draw together, the centre one grows to full screen.
- Hero: film clips melt into each other; the moving pointer smears the next clip into the current one (shader).
- Showreel: frames spin into a 3D tunnel, then a player with a hairline timeline and "(00:04)".
- Page change: the old page shrinks to .9, gets 10px corners and fades to 25% on near-black; once loaded, the new one rises from
  `translateY(100%)`. Each 1s, `expo.out` ≈ `cubic-bezier(.16,1,.3,1)`; no bounce. The header stays put.
- UI: .25s ease on colour and opacity; menu panel from `scale(.98)`. Lenis smooth scroll; video parallax.

## Tech
Svelte, Craft CMS (judged from its SEOmatic plug-in), Lenis 1.3.32, anime.js, custom GLSL, glTF/Draco, HLS video. 48 MB, 287 requests
(36 MB video).

## Mobile
Logo bar + menu + search; menu is a grey panel under the header with big bold links; chips stack vertically over
portrait video, the title chip filled white. News scrolls sideways. The archive shows each
picture full screen with its year and name as chips.

## Corners explored
Intro, home, Work, About, Services, Media service, Blog, 404, search + lightbox, motion toggle, showreel,
footer, mobile + menu.

## Steal this
1. **Page change: old sinks, new rises.** Put this in every page. Needs a web server (not a double-clicked file) and Chrome or
   Safari; elsewhere the page just changes. Both halves run together here; the site sinks first and rises after loading.
   ```css
   @media (prefers-reduced-motion:no-preference) { @view-transition { navigation:auto } }
   body > header { view-transition-name:header }
   ::view-transition { background:#171717 }
   ::view-transition-old(root), ::view-transition-new(root) { mix-blend-mode:normal; animation:1s both cubic-bezier(.16,1,.3,1) }
   ::view-transition-old(root) { animation-name:sink; overflow:clip }
   ::view-transition-new(root) { animation-name:rise }
   @keyframes sink { to { transform:scale(.9); border-radius:10px; opacity:.25 } }
   @keyframes rise { from { transform:translateY(100%) } }
   ```
2. **Archive of giant names.** One picture per link, same order. No parent may have `overflow:hidden`, or the picture will not stick.
   ```html
   <section class="archive">
     <div class="stage"><img src="1.jpg" alt=""><img src="2.jpg" alt=""><img src="3.jpg" alt=""></div>
     <nav aria-label="Archive"><a href="#a">Bakery</a> <a href="#b">Railway</a> <a href="#c">Museum</a></nav>
   </section>
   <style>
   .archive { background:#171717 }
   .stage { position:sticky; top:0; height:100svh }
   .stage img { position:absolute; width:100%; height:100%; object-fit:cover; opacity:0; transition:opacity .25s }
   .stage .on { opacity:1 }
   .archive nav { position:relative; display:grid; margin-top:-100svh; padding:50svh 10px; text-align:center }
   .archive a { color:rgb(255 255 255 / .2); font:700 max(42px, 11.6vw)/1 Archivo, sans-serif; font-stretch:62%;
     text-decoration:none; overflow-wrap:anywhere; transition:color .25s }
   .archive a.on { color:#fff }
   </style>
   <script type="module">
   const names = [...document.querySelectorAll('.archive a')], pics = [...document.querySelectorAll('.stage img')];
   function pick() {
     const n = Math.max(0, names.findLastIndex(a => a.getBoundingClientRect().top <= innerHeight / 2));
     [names, pics].forEach(list => list.forEach((el, i) => el.classList.toggle('on', i === n)));
   }
   addEventListener('scroll', pick, { passive:true }); pick();
   </script>
   ```
3. **Pause button in the header.** It starts pressed for people who ask their system for less motion.
   ```html
   <button class="pause">Pause motion</button>
   <style>.still *, .still *::before, .still *::after { animation:none !important; transition:none !important }</style>
   <script type="module">
   const pause = document.querySelector('.pause');
   const still = on => {
     document.documentElement.classList.toggle('still', on);
     pause.setAttribute('aria-pressed', on);
     document.querySelectorAll('video[autoplay]').forEach(v => on ? v.pause() : v.play().catch(() => {}));
   };
   pause.onclick = () => still(pause.getAttribute('aria-pressed') !== 'true');
   still(matchMedia('(prefers-reduced-motion:reduce)').matches);
   </script>
   ```
4. **Poster scaling.** 1rem = one pixel of a 1512px design. `max()` keeps reading text from shrinking and lets zoom work on it.
   ```css
   :root { font-size:calc(100vw / 1512) }
   body { font-size:max(16px, 18rem) }
   h1 { font-size:225rem; line-height:.9 }
   @media (max-width:768px) { :root { font-size:calc(100vw / 375) } h1 { font-size:70rem } }
   ```
5. **One free face for shouting and reading.** Load Archivo with both axes:
   `https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&display=swap`. Headline: `font-weight:700;
   font-stretch:62%`; text: `font-weight:425; font-stretch:110%`. Recipe 2 uses it too.
6. **Pictures in the shape of your logo.** For an ∞, place picture `i` of `n` with `t = 2 * Math.PI * i / n` at
   `x = Math.cos(t)`, `y = Math.sin(2 * t) / 2`, times half the width; add a little random offset.
7. A 404 with throwable-looking 3D props.

## Watch out
- Very video-heavy; text over busy footage can drop in contrast.
- With `prefers-reduced-motion` the home page broke in two tries: the header stayed above the screen and the headline hung half outside
  on the left. Test that setting on your own page.
- Type sized only in `vw` ignores browser zoom.

## Not verified
Typing into search (my input did not register), dragging the 404 toys, sound, Safari and Firefox.
