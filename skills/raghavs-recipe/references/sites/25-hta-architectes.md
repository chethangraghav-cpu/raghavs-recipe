# 25 · HTA Architectes — architecture firm portfolio, Montréal
https://htarchitecte.com/ · captured 2026-12-22 · Héloïse Thibodeau Architecte's schools and pools on one sideways page.
Site credits: art direction and design Louis Paquet (site 2), development Quentin Hocdé.

## Concept & art direction
H, T and A stand like a building in three corners of a full-screen photo; the small logo keeps the same spacing. The rest
is off-white with two sans fonts; colour comes from the photos. Projects slide over the gallery like sheets of paper.

## Typography
| Use | Font | Desktop → phone |
|---|---|---|
| Page and project titles | Neue Haas Grotesk Display | 75px/1 → 34 |
| Info panel, article titles | same | 50px/1 → 32 |
| Project names; panel text | same | 22px/1, both; 22px/1.2 → 20.6 |
| Nav links | Maison Neue 400 | 20px/1 → 22 |
| Career text | same | 18px/1.2, both |
| Buttons, pills, tags | same, active 500 | 16px/1.2 → 15 |
| Grid captions | same | 14px/1, desktop only |

Sentence case, no tracking. Headings ask for 500, but only the Regular file loads. Sizes are rem on a stepped root: 15px,
16px from 1200px wide, up to 20px from 2400px. Both fonts are commercial (Linotype; Milieu Grotesque). Stand-ins: Inter
Tight 400, Hanken Grotesk.

## Colour
Page `#F7F8F9` · ink `#212122` · white `#FFFFFF` (sheets, menu, pills) · Team page `#282829` · labels `#AAAAAA`. White type
sits on a 40% `#3E4348` veil; panels dim the page with 60% ink.

## Layout
Home at 1440 is one 17409px row, moved by the normal wheel: 28 photos, 497px tall, 274–835px wide, 20px apart, at the
bottom; the top 43% stays empty. Logo and Menu: 30px inset. Projects: one 940px column, 120px gaps.

## Components
- **Menu**: white 200px bar; "About" reveals Team and Career.
- **Filter pill**: 170×50px, opens upwards; also the sub-navigation on Team, Career and News. Beside it, a black 50px
  List/Grid button whose label slides out on hover.
- **Grid view**: endless draggable wall, 84 photos, 14 columns.
- **Project sheet**: full-screen photo, photo column, 5px progress bar, round "i".
- **Info panel**: 864px, slides from the right in 1s while the page blurs 5px; own URL; sticky picture and specs beside
  the text.
- **Team**: two big founders, then 45 black-and-white portraits in rows of four and three, scaling up in .8s, .05s apart.
- **Contact**: photo with only the building in colour.

## Motion
| What | How |
|---|---|
| House curves | `cubic-bezier(.215,.61,.355,1)` .6s; reveals `cubic-bezier(.645,.045,.355,1)` 1s; sheets `cubic-bezier(.77,0,.175,1)` 1s |
| Intro | five shuffled photos stack up .2s apart at 60, 56… 44% size, growing 2s (power3.out); the last fills the screen in 1.4s (power4.inOut); 2s later the page glides half a screen in 3s |
| Hero leaving | H and T hold still for 70vw, middle name at half speed, A with the photo; blur 0→15px |
| Row photos | page-coloured cover drops away, grey to colour, 1s, delays 1.2/1.4/1.6s; hover zooms 1.1, name rises, .6s |
| Grid | drag ×3, smoothing .065 per frame, columns at .8–1.2× speed; hover greys other projects, .3s |
| Project sheet | 1.5–3.8s wait, then rises 100vh in 1s, content from -30vh; a see-through footer shows the gallery, its end closes the sheet |
| Page change | old page fades and lifts 25vh, .7s; new one rises 1s; about 2.3s in all |
| Menu | bar drops .6s, page moves 120px; links .05s apart, last first |

## Tech
WordPress (Timber), GSAP 3.12 + ScrollTrigger, Lenis, Three.js r147 for the wall, Swiper on phones. 132 requests, 8 MB,
mostly photos.

## Mobile
Phones get their own build, chosen by user agent, so narrow desktop windows look broken. Vertical page, full studio name
on top, swipeable photos per project, no grid, two-column team.

## Corners explored
Home and a project to their ends, both views, filters, info panel, menu, Team, credits strip, Career, News, Contact,
policy, French, 404 (shows home, no message), keyboard, reduced motion, phone.

## Steal this
1–4 tested in Chrome.
1. **Pinned initials.** A 30vw sticky box holds for 70vw, then leaves with the photo. Wheel to sideways:
   `addEventListener('wheel', e => scrollBy(e.deltaY, 0))`.
   ```css
   body{display:flex;width:max-content;height:100vh;margin:0;overflow-y:hidden}
   .hero{flex:none;position:relative;width:100vw}
   .pin{position:sticky;left:0;width:30vw;height:100%}
   ```
2. **Curtain.** Number the figures with `--i`; add `ready` to the body.
   ```css
   figure{position:relative;overflow:hidden}
   figure::after{content:"";position:absolute;inset:0;background:#f7f8f9;transform-origin:bottom}
   figure::after,figure img{transition:1s cubic-bezier(.645,.045,.355,1) calc(1.2s + var(--i)*.2s)}
   figure img{filter:grayscale(1)}
   .ready figure::after{transform:scaleY(0)}
   .ready figure img{filter:none}
   ```
3. **Sheet you scroll out of.** To open: `history.pushState(0,'',url)`, then class `open` on `<html>`.
   ```css
   .sheet{position:fixed;inset:0;overflow-y:auto;transform:translateY(100vh)}
   .sheet article{background:#fff;transform:translateY(-30vh)}
   .sheet,.sheet article{transition:transform 1s cubic-bezier(.77,0,.175,1)}
   .open .sheet,.open article{transform:none}
   .sheet::after{content:"";display:block;height:100vh;background:#21212299}
   ```
   ```js
   const sheet=document.querySelector('.sheet'), html=document.documentElement.classList;
   const close=()=>{ if(html.contains('open')){ html.remove('open'); history.back() } };
   sheet.onscroll=()=>{ if(sheet.scrollTop+innerHeight>sheet.scrollHeight-2) close() };
   onkeydown=e=>{ if(e.key==='Escape') close() };
   onpopstate=()=>html.remove('open');
   ```
4. **Endless wall.** A fixed box (`overflow:hidden;touch-action:none`) holds `position:absolute` columns, enough to overfill
   the screen, each with its photos twice. Images need `draggable="false"`, or dragging stalls.
   ```js
   const wall=document.querySelector('.wall'), cols=[...wall.children], W=324;
   const half=cols.map(c=>c.offsetHeight/2), wrap=(v,n)=>(v%n+n)%n;
   let x=0, y=0, tx=0, ty=0;
   wall.onpointermove=e=>{ if(e.buttons){ tx+=e.movementX*3; ty+=e.movementY*3 } };
   (function tick(){
     x+=(tx-x)*.065; y+=(ty-y)*.065;
     cols.forEach((c,i)=>c.style.translate=`${wrap(i*W+x,cols.length*W)-W}px
       ${wrap(y*(1+Math.sin(i)*.2),half[i])-half[i]}px`);
     requestAnimationFrame(tick);
   })();
   ```
5. **Drop 200, push 120.** Menu bar and page move different distances in .6s: depth.

## Watch out
- Reduced motion is ignored: intro and auto-scroll still run.
- Escape does not close a project; Tab enters the closed filter list.
- Logo and Menu vanish, ink on ink, at the end of Career and Contact.
- Dragging only starts between photos.
- `#AAAAAA` on white is 2.3:1 (calculated).

## Not verified
Job popup (no openings listed), real iPhone or Safari (emulated only), outside links, the stencil font (declared, never
loaded).
