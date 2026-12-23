# 31 · Tux Creative House — branding and campaign agency, Los Angeles and Montréal
https://tux.co/ · captured 2026-12-23
The studio's own site; its case studies include sites 16, 21, 23 and 27–30. Listed in Louis Paquet's portfolio (site 2);
no web credits found.

## Concept & art direction
The work is the wallpaper: films and photos fill the screen, the interface shrinks to 14px mono capitals, one orange is
kept for menu, contact and footer. Words arrive scrambled, as if being decoded. The team rolls by like film credits; jobs
are dealt like cards.

## Typography
| Use | Font, tracking | Size/line, desktop → phone |
|---|---|---|
| Footer wordmark; menu links (caps) | Denim 400 | 262px/.9 → 72; 223px/.9 → 60/1.22 |
| Project title (caps), two or three lines | Denim 400 | 209px or 176px/.9 → 57 or 48 |
| Hero; statement | Denim 500; 400 + 600, -0.02em | 130px/.95 → 56, `clamp(56px,9vw,160px)`; 35px/1.15 → 22 |
| Contact line; names in work list | Neue Montreal 500* | 62px/1.1 → 35; 21px/1.35 → 18 |
| Section titles; news; body | Neue Montreal 500, about -0.02em | 26px/1.45 → 22; 18px/1.2; 17px/1.45 → 16 |
| Interface (caps) | NB Akademie Mono 400, -0.08em | 14px/1.35, both |

*The stylesheet says 400, but only the Medium file (500) is loaded, so Medium is what you see.
Foundries: Displaay, Pangram Pangram, Neubau. Free stand-ins: Hanken Grotesk, Inter Tight, Geist Mono.

## Colour
Orange `#ff4426`, ink `#121212`, white; pills `#eaeaea`, news strip `#c5c5c5`; quiet text is ink at 45%. Header glass
`rgba(61,61,61,.4)`, blur 30px. Classes on `<html>` turn the interface light or dark per section.

## Layout
12 columns, 15px gutters, breakpoints 768, 1024, 1280px. Side margins: 15px on the home page,
2vw (29px) on the work page. The header floats 15px from the top, 6 columns wide, 8 below 1280, full below 1024.
Radius 15 on cards and sheets, 10 header, 4 thumbnails. Articles and drawers take 10 columns; the blurred page shows
beside them.

## Components
- **Menu**: five giant words, taller than the screen; the list slides up and down with the pointer. The word under it
  fades and gets a count on its left, a running line of text on its right.
- **Work page**: one set of pictures, three layouts. List: name, services, 2–6 thumbnails of 101px; hover turns the row
  ink. Editorial: one large picture per project. Grid: 6 squares per row, with holes; hover empties the others
  to 1px outlines.
- **Hold to listen**: pressing on the hero unmutes the film; nine services replace the title.
- **Contact form**: one sentence with the fields inside it.
- **Case studies**: 14 block types make 67. In uneven columns the shorter ones slide down until all end level.
- **Team**: credits roll at 83px/s; hover brakes them in .8s and shows a portrait, sharp and, behind it, blurred.
- **Careers**: 14 fanned cards; pointing at a job pulls out its card.
- **404**: the number, drawn in text characters.

## Motion
| What | How |
|---|---|
| Decoding | last letter first, one per frame; two wrong letters for .2s, then the right one; title .45s |
| Menu | sheet uncovered from below, 1s `cubic-bezier(.9,0,.1,1)`; links rise 2s power3.out, .1s apart |
| Page change | blur 15px in .4s; ink panel rises .8s after .2s, leaves upwards 1s, `cubic-bezier(.645,.045,.355,1)` |
| List to grid | each picture flies to its new box, 1s power4.inOut, .05s apart |
| Photos in passing | home: -30% to 30%, under fixed labels; case studies: 6vw either way |
| Pointer preview | 334px square, closes 16% of the gap per frame; next picture every 400px sideways |
| Page end | wheeling on fills a 60px ring to 100, then the next page opens |
| Smooth scroll | 14% of the gap per frame |

## Tech
Nuxt 2, GSAP 3.10.4 (ScrollTrigger, Flip), three.js r141, WordPress, Vimeo, Netlify. Home: 62 MB in 20s, unscrolled.
Shared with its client sites: GSAP and power4.inOut (21, 23, 27–30, 34), Nuxt (21, 23, 27, 30, 34), labels cut at
section edges (23), the menu curve (29).

## Mobile
Header: name and dots. Work: names above sideways strips; the first nudges 60px to show it swipes. Home projects: square
cards, white name pill. Project previews change every 3s. Careers cards form a pile.

## Corners explored
Home, work views, archives, two projects, culture, article, team, careers, job, contact (not filled in), privacy, French,
404, menu, phone, keyboard, reduced motion.

## Steal this
1. **Pictures fly between layouts**: measure, switch the class, play the difference.
   ```html
   <button onclick="view('list')">List</button> <button onclick="view('grid')">Grid</button>
   <div id="work" class="list"><img src="1.jpg" alt=""> …</div>
   ```
   ```css
   #work { display:grid; gap:15px }
   #work img { width:100%; aspect-ratio:1; object-fit:cover; transform-origin:0 0 }
   .list { grid-template-columns:repeat(auto-fill,101px) }
   .grid { grid-template-columns:repeat(6,1fr) }
   .grid :nth-child(5n+3) { grid-column-start:5 }
   ```
   ```js
   const work=document.querySelector('#work'), pics=[...work.children];
   const boxes=()=>pics.map(p=>p.getBoundingClientRect());
   function view(name){
     const from=boxes();
     work.getAnimations({subtree:true}).forEach(a=>a.cancel());
     work.className=name;
     if(matchMedia('(prefers-reduced-motion:reduce)').matches) return;
     boxes().forEach((to,i)=>pics[i].animate([
       {transform:`translate(${from[i].x-to.x}px,${from[i].y-to.y}px) scale(${from[i].width/to.width})`},
       {transform:'none'}
     ], {duration:1000, delay:i*25, easing:'cubic-bezier(.83,0,.17,1)', fill:'backwards'}));
   }
   ```
2. **Decoding text** for any `class="decode"` that holds only text. A mono font stays still; others wobble, as here.
   ```js
   function decode(el){
     const text=el.dataset.text??=el.textContent;
     el.innerHTML=text.replace(/\S/g,'<span style="visibility:hidden">$&</span>');
     el.style.opacity=1;
     const letters=[...el.children];
     letters.reverse().forEach((s,k)=>{
       const right=s.textContent, at=(ms,f)=>setTimeout(f,k*16+ms);
       const wrong=()=>{ s.style=''; s.textContent=String.fromCharCode(97+Math.random()*26) };
       at(0,wrong); at(100,wrong); at(200,()=>s.textContent=right);
     });
     setTimeout(()=>el.textContent=text, letters.length*16+300);
   }
   const seen=new IntersectionObserver(list=>list.forEach(e=>e.isIntersecting&&decode(e.target)));
   if(!matchMedia('(prefers-reduced-motion:reduce)').matches)
     document.querySelectorAll('.decode').forEach(el=>{ el.style.opacity=0; seen.observe(el) });
   ```
3. **Uncovered menu**: the content stands still while the edge rises. `<main>` is your page.
   ```html
   <main><button onclick="document.body.classList.add('open')">Menu</button></main>
   <nav class="menu"><button onclick="document.body.classList.remove('open')">Close</button> <a href="#">Work</a></nav>
   ```
   ```css
   .menu { position:fixed; inset:0; z-index:9; background:#ff4426; clip-path:inset(100% 0 0 round 15px); visibility:hidden;
     transition:clip-path 1s cubic-bezier(.9,0,.1,1), visibility 1s }
   .open .menu { clip-path:inset(0 round 15px); visibility:visible }
   ```
4. **Labels cut at the edge**: repeat `<section class="project"><img src="1.jpg" alt=""><p>Name</p></section>`.
   The drift needs scroll-driven animations; browsers without them show a still photo.
   ```css
   .project { position:relative; height:calc(100vh + 200px); clip-path:inset(0) }
   .project p { position:fixed; left:15px; bottom:15px; color:#fff }
   .project img { position:absolute; width:100%; height:100%; object-fit:cover }
   @supports (animation-timeline:view()) {
     .project img { animation:drift linear both; animation-timeline:view() }
   }
   @keyframes drift { from { translate:0 -30% } to { translate:0 30% } }
   ```
5. **Preview behind the pointer**, pulled 26.5% toward the middle, so on windows from
   1260px it never leaves the screen sideways. Links carry
   `data-peek="1.jpg"`; `<img class="peek" alt="">` waits at the end of the page.
   ```css
   .peek { position:fixed; left:-167px; top:-367px; width:334px; height:334px; object-fit:cover; border-radius:15px;
     pointer-events:none; scale:0; transition:scale .5s cubic-bezier(.65,0,.35,1) }
   .peek.on { scale:1 }
   @media (hover:none) { .peek { display:none } }
   ```
   ```js
   const peek=document.querySelector('.peek');
   let mx=0, my=0, x=0, y=0;
   addEventListener('pointermove',e=>{ mx=e.clientX; my=e.clientY });
   addEventListener('pointerover',e=>{
     const link=e.target.closest('[data-peek]');
     if(link) peek.src=link.dataset.peek;
     peek.classList.toggle('on',!!link);
   });
   (function frame(){
     x+=(mx-(mx-innerWidth/2)*.265-x)*.16;
     y+=(my-y)*.16;
     peek.style.translate=`${x}px ${y}px`;
     requestAnimationFrame(frame);
   })();
   ```

## Watch out
- Reduced motion is ignored (measured). Recipes 1 and 2 respect it; for 3 and 4 add
  `@media (prefers-reduced-motion:reduce) { .menu { transition:none } .project img { animation:none } }`.
- Wheeling past the end changes the page without a click; by touch the ring does nothing (read in the code). Offer a link.
- 3 of 70 projects open empty when loaded directly.
- White header text over white pages: 2.1:1. Quiet text: 3:1.
- The news card covers a corner of every page, a third of a phone screen.

## Not verified
Sound, later form steps, newsletter, confetti and liquid smear (seen only in code), Safari, Firefox, real phones.
