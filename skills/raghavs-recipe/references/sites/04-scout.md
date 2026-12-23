# 04 · Scout — product studio showcase
https://scout-omega.vercel.app/ · captured 2026-12-22 · six apps presented as 3D collector's boxes in a dark gallery.

## Concept & art direction
Each product = a physical blister/vinyl box: moulded 3D object inside, holographic smiley sticker, outline product
name printed on the front, a "version 1 of N" label, vertical logo tab. Everything else stays near-black and quiet.

## Typography
| Role | Font | Desktop | Mobile |
|---|---|---|---|
| Intro statement | Sequel 100 Wide 65 (paid, OGJ Type) | 54px / 1.25 (6vmin) | 23px |
| Detail headline | Sequel 100 Wide | 40px / 1.25 | 26px |
| Body | Inter 400 (OFL) | 20px / 1.6 | 13px |
| Tile captions | Inter | 17px / 1.4, white 73% | 11px |
| Buttons | Inter 700, tracking 1px ("Next product": 400, no tracking) | 20px | 13px |
Free stand-in for Sequel Wide: Unbounded or Syne (extended weights).

## Colour
Background `#0C0C0E`, tiles `#1A1A1A`, white. One accent per product via `--section-color`: Crew `#A48BFF`,
Private Key `#85A5FF`, is.online pink `#F2ACF2`, ideasby yellow `#F9D77F`, onscout and takeme.to white.

## Layout
- One full-screen stage, object centred. Logo top-left, pill CTA top-right. The "Next product" pill (bottom-centre) shows only
  on the first box and goes away after your first move.
- **Detail state**: box slides to the left third; right column = headline, 3–5 line paragraph, row of 3–4 square
  feature tiles (radius 16px, accent line icon, caption below), one accent pill button (Private Key has none).

## Components
Product box (shell, object, sticker, edition label) · pill buttons · feature tile · white dot as cursor, an accent "+" disc
over the box · scroll hint. The "build with us" pill stays top-right and links to the studio's main site.

## Motion
- **Intro**: the statement rises word by word out of masks, holds, leaves upward; the first box rises from below.
- **Section change**: wheel = one step; box tips and flies up while the next comes in from below (~2 s, input ignored for the
  first 1 s); loops after six.
- Click the box to open the detail, click it again to close; the wheel also leaves it, for the next product.
- Curves: intro words in `cubic-bezier(0,0,0,1)` .6s, out `cubic-bezier(.5,0,1,1)` .6s, 60 ms apart; tiles .3s ease-in, 50 ms
  apart; "+" disc pops with `cubic-bezier(.6,2.1,.8,1)` .3s; the scripts mostly use GSAP power2.inOut.
- Pill hover: the pill grows 12px on each side in .2s (two half-backgrounds slide outward, so the round ends never stretch).
- Loops: logo letters scroll (10s linear), sparkle in the phone button (2s), scroll-hint dot stretches (4s).

## Tech
Vite build on Vercel, Three.js r138 with post-processing, glTF + Draco models (one per product), custom
iridescence/fresnel shader, GSAP 3.9 + ScrollTrigger. ~1.9 MB, 110 requests.

## Mobile
Same boxes in portrait; a round accent button on the box's right edge opens the detail and becomes a "×". The box moves to
the top, with headline, text, tiles and a wide button below it.

## Corners explored
Intro, all six boxes, three detail views, 404 (Vercel default), all six boxes and two details on a phone.

## Steal this
1. **One wheel gesture = one object**, with a button for the same action. For a page that is only this stage:
   ```html
   <main class="stage">
     <section class="box on" style="--c:#a48bff"><h2>Crew</h2></section>
     <section class="box" style="--c:#85a5ff"><h2>Key</h2></section>
     <section class="box" style="--c:#f9d77f"><h2>Ideas</h2></section>
     <button class="next">Next product</button>
   </main>
   <style>
   body{margin:0}
   .stage{position:relative;height:100vh;overflow:clip;background:#0c0c0e;color:#fff;perspective:1200px}
   .box{position:absolute;inset:0;margin:auto;box-sizing:border-box;width:min(64vw,40vh);aspect-ratio:3/4;padding:20px;
     border:1px solid #555;border-bottom:12px solid var(--c);background:linear-gradient(#3a3d44,#16181d);
     visibility:hidden;transform:translateY(100vh) rotateX(-30deg);
     transition:transform 1s cubic-bezier(.65,0,.35,1),visibility 0s 1s}
   .box.up{transform:translateY(-100vh) rotateX(30deg)}
   .box.on{visibility:visible;transform:none;transition-delay:0s}
   .next{position:absolute;bottom:32px;left:50%;translate:-50%;padding:16px 28px;border:0;border-radius:35px;
     background:#1a1a1a;color:#fff;font:inherit}
   @media (prefers-reduced-motion:reduce){.box{transition:none}}
   </style>
   <script>
   const boxes=[...document.querySelectorAll('.box')];let now=0,busy=false,last=-999
   function go(d){
     if(busy)return;busy=true;setTimeout(()=>busy=false,1000)
     const old=boxes[now],box=boxes[now=(now+d+boxes.length)%boxes.length]
     box.style.transition='none';box.classList.toggle('up',d<0);box.offsetWidth;box.style.transition=''
     old.classList.toggle('up',d>0);old.classList.remove('on');box.classList.add('on')
   }
   document.querySelector('.next').onclick=()=>go(1)
   addEventListener('wheel',e=>{const fresh=e.timeStamp-last>150;last=e.timeStamp;if(fresh&&e.deltaY)go(Math.sign(e.deltaY))})
   </script>
   ```
   `box.offsetWidth` makes the browser jump the new box to its start before it moves. The 150 ms test ignores trackpad
   momentum. `overflow:clip`, not `hidden`: a hidden stage can still be scrolled when the button gets focus.
2. **One variable per section** (`--c` above) colours button, sticker, label and icons.
3. **Packaging metaphor** for features or projects: sticker, edition label, outline title (`-webkit-text-stroke:1px #fff` with
   `color:transparent`), spine text.
4. **Holographic sticker**: `background:conic-gradient(from var(--a,0deg),#f9a,#ff9,#9fc,#9cf,#c9f,#f9a)` on a circle (same first
   and last colour, or a seam shows); on `pointermove` set `--a` to `e.clientX/4+'deg'`.
5. Object-left / facts-right detail state instead of a new page.

## Watch out
Copy is hidden until you click a box; scroll is hijacked (one step per gesture); product list is not scannable. No keyboard
route: in our tests an arrow key or Escape left the scene stuck. At 1440×900 a two-line headline runs into the top-right pill.

## Not verified
Details of is.online, ideasby and takeme.to not opened; real touch swipes and scrolling inside the phone detail not tried;
the page behind "build with us" not studied. The recipes are ours, tested in Chrome only.
