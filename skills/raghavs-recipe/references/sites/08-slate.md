# 08 · Slate — AI editing platform for marketing teams
https://slateteams.com/ · captured 2026-12-22 · SaaS marketing site; the product performs itself on the page.

## Concept & art direction
Off-white canvas, deep forest ink, big rounded colour blocks, and editor objects as decoration: fake collaborator
cursors, a timeline, layer lists, colour swatches, a prompt bar. One friendly geometric sans.

## Typography — Outfit variable (OFL, free), tracking **-0.02em** on all but the 12px labels
| Token | clamp() | 1440 / 390 | Weight, leading |
|---|---|---|---|
| heading-3xl | `clamp(3.75rem, 1.8064rem + 7.9739vw, 11.375rem)` | 144 / 60 | 500, 1.05 |
| heading-2xl | `clamp(1.875rem, 1.0784rem + 3.268vw, 5rem)` | 64 / 30 | 600, 1.05 (the H1) |
| heading-xl | `clamp(1.8125rem, 1.2071rem + 2.4837vw, 4.1875rem)` | 55 / 29 | 700, 1.05 |
| heading-lg | `clamp(1.75rem, 1.3676rem + 1.5686vw, 3.25rem)` | 44 / 28 | 600, 1.05 |
| heading-md | `clamp(1.5625rem, 1.3076rem + 1.0458vw, 2.5625rem)` | 36 / 25 | 600, 1.05 |
| heading-sm | `clamp(1.25rem, 1.0907rem + .6536vw, 1.875rem)` | 27 / 20 | 450–600, 1.25 |
| heading-xs | `clamp(1.1875rem, 1.1078rem + .3268vw, 1.5rem)` | 22 / 19 | 500, 1.05; as text 400, 1.35 |
| text-lg | `clamp(1.125rem, 1.0772rem + .1961vw, 1.3125rem)` | 20 / 18 | 500, 1.35 |
| text-md | `clamp(1rem, .9363rem + .2614vw, 1.25rem)` | 19 / 16 | 400–500, 1.15 |
| text-sm | `clamp(.75rem, .7022rem + .1961vw, .9375rem)` | 14 / 12 | 400–500, 1.15 |

## Colour
Ink `#0D2E30` · secondary `#627778` · page `#F5F5F4` · panel `#E6E6E3` · brand green `#00B72B` · blocks: yellow
`#F5D451`, lavender `#C88AFA`, navy `#0C324F`, orange `#FA5D1E`, aqua `#9DE6EC`, purple `#A3349B`, blue `#2796F1`. (`#F8ED34
#22FFB5 #FF91FB` are only sample swatches in a demo.)

## Layout
16-column grid (also 14 and 8), 20px gutters, ~108px side padding at 1440, max 2200. Radii 15px (cards), 35px
(sections), full pills. Almost no shadows (`0 8px 50px rgba(0,0,0,.05)`).

## Components
- **Header**: logo, segmented pill nav (current page = white pill, open menu = ink pill), Log in, CTA. Scrolling down shrinks it to
  a round menu button + CTA; scrolling up or pointing at the button brings it back. Both turn green over dark sections.
- **Mega menus**: white panel, page dims; icon-tile + title + one-line rows, a preview or coloured promo cards.
- **Island**: one fixed pill at the bottom. In the hero it is a white prompt bar ("Create always on brand" + swatches); below, it turns
  into a dark timeline "Define ||| Create ||| Collaborate", 510px wide. Its green playhead moves with the scroll, the active word gets
  a white pill, a click jumps to that chapter. Gone after the last chapter.
- Feature block: copy + round "expand" button → centred sheet (orange ×, image, text, pill).
- Brand-chip marquee (drifts right, about 36px/s) · quote cards carousel · use-case rows (thumb, label, arrow) · product cards carousel.
- Pricing: Monthly/Annual segmented toggle (-11% in green), two cards, tick lists, dark comparison table. A fake cursor drags the
  words "Start free." into the gap at the start of the headline.
- Product and solution pages sit as a **card deck**: neighbours peek at both sides with ‹ › arrows; on hover the tab widens and
  shows its name sideways.
- Product index: sticky cards (`top: 150px`) that shrink and fade as the next slides over them.
- Footer: white rounded card floating on huge diagonal gradient stripes.
- Headline with pictures inside: "One [clip] home [layers] for all things [likes] social". On the 404 the word "not" arrives late,
  into a gap left for it.
- Forms: label above, borderless white input, 15px radius.

## Motion
| What | Values |
|---|---|
| Fades / colour | .2–.3s `cubic-bezier(.645,.045,.355,1)` |
| Hover pop | .3–.5s `cubic-bezier(.17,.67,.3,1.33)` (overshoot); also `(.34,1.45,.45,1)` |
| GSAP | `power2.out`, `power3.out`, `back.out(.7)`, `elastic.out(1,.75)`; mostly 1s and .34s |
| Intro (~3 s) | navy screen, a cursor pulls a patterned wipe from left to right that uncovers the page; seen on home and pricing |
| Scroll | Lenis smooth scroll; headlines rise line by line; `clip-path` opens sections from `inset(12% 8% 0 round 35px)`; parallax |
| Page change | View Transitions: the card leaves left, the next one comes in from the right |

## Tech
Astro 7 + View Transitions, GSAP 3.15 (ScrollTrigger, SplitText), Lenis 1.3.17, **Rive** (~900 KB runtime, .riv
files to 360 KB) for interactive art, DatoCMS, Mux video. With `prefers-reduced-motion` the intro is skipped; the hero demo still
plays.

## Mobile
One column; hero = one big card with its neighbours cut off at the edges; no timeline, only the menu button stays; menu = white
top sheet, 28px/600 links with chevrons, two pill buttons; no sideways overflow.

## Corners explored
Full home scroll, three mega menus, compact header, a feature sheet, Products, Solutions, Solutions/Media,
Customers, Resources, Pricing, Rio, 404, mobile, mobile menu, contact form (looked, not sent).

## Steal this
1. **Scroll progress as your product's own object.** One link per chapter; the playhead travels from word to word at the speed of
   that chapter. Add more links and sections in pairs.
   ```html
   <nav class="island" aria-label="Chapters">
     <a href="#define">Define</a> <a href="#create">Create</a> <a href="#share">Share</a> <i></i>
   </nav>
   <section id="define">…</section> <section id="create">…</section> <section id="share">…</section>
   <style>
   .island { position:fixed; z-index:9; left:50%; bottom:40px; translate:-50%; display:flex; gap:clamp(12px, 5vw, 70px);
     padding:5px; border-radius:99px; background:#0D2E30; transition:opacity .3s, visibility .3s }
   .island:not(.on) { opacity:0; visibility:hidden }
   .island a { padding:7px 14px; border-radius:99px; color:#fff; font:500 14px/1.4 Outfit, sans-serif; text-decoration:none }
   .island a[aria-current=true] { background:#fff; color:#0D2E30 }
   .island i { position:absolute; left:0; top:-14px; bottom:-14px; width:2px; background:#00B72B; pointer-events:none }
   .island i::before { content:''; position:absolute; left:-5px; width:12px; height:14px; border-radius:3px 3px 6px 6px;
     background:inherit }
   @media (prefers-reduced-motion:no-preference) { html { scroll-behavior:smooth } }
   </style>
   <script type="module">
   const bar = document.querySelector('.island'), head = bar.querySelector('i'), tabs = [...bar.querySelectorAll('a')];
   const parts = tabs.map(a => document.querySelector(a.hash));
   function follow() {
     const mid = innerHeight / 2, box = parts.map(p => p.getBoundingClientRect());
     const n = Math.max(0, box.findLastIndex(b => b.top <= mid));
     const done = Math.min(1, Math.max(0, (mid - box[n].top) / box[n].height));
     const from = tabs[n].offsetLeft, to = tabs[n + 1]?.offsetLeft ?? from + tabs[n].offsetWidth;
     head.style.transform = `translateX(${from + (to - from) * done}px)`;
     tabs.forEach((a, i) => a.setAttribute('aria-current', i === n));
     bar.classList.toggle('on', box[0].top < mid && box.at(-1).bottom > mid);
   }
   addEventListener('scroll', follow, { passive:true }); addEventListener('resize', follow); follow();
   </script>
   ```
2. **Small pictures inside a giant headline.** Size them in `em` so they scale with the type. Empty `alt`, so a screen reader hears
   one clean sentence.
   ```html
   <h2 class="pic">One <img src="clip.jpg" alt=""> home for all things social</h2>
   <style>
   .pic { font:500 clamp(3.75rem, 1.8064rem + 7.9739vw, 11.375rem)/1.05 Outfit, sans-serif; letter-spacing:-.02em; text-align:center }
   .pic img { width:.95em; height:.75em; object-fit:cover; border-radius:.12em; vertical-align:-.06em }
   </style>
   ```
3. **Card deck between pages.** Put this in every page of the deck, each with one `<main class="card">`. Needs a web server
   (not a double-clicked file) and Chrome or Safari; elsewhere the page just changes. Both arrows slide the same way. Time and
   curve are mine.
   ```css
   @media (prefers-reduced-motion:no-preference) { @view-transition { navigation:auto } }
   .card { view-transition-name:card }
   ::view-transition-old(card), ::view-transition-new(card) { mix-blend-mode:normal; animation:.6s both cubic-bezier(.76,0,.24,1) }
   ::view-transition-old(card) { animation-name:leave }
   ::view-transition-new(card) { animation-name:arrive }
   @keyframes leave { to { transform:translateX(-110vw) } }
   @keyframes arrive { from { transform:translateX(110vw) } }
   ```
4. Fluid type as named `clamp()` tokens (copy them from the table: ten here) with one tracking value.
5. A hero that shows one action of the product on loop, done by a fake cursor.

## Watch out
- Heavy: about 83 MB in a full pass, mostly video.
- Content waits on reveals; subpages looked blank for a moment.
- White on the green button has a contrast of 2.7, the green "-11%" 2.2; both need 4.5. Use the ink colour on green.

## Not verified
Dragging the Rive pieces, swiping the hero on a phone, any sound.
