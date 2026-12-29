# Real subjects: photos, films and 3D models that blend into the page

Read this whenever the site shows a physical object (a bean, cup, shoe, bottle, watch, fruit, car) as its hero, as a product,
or as something that turns or changes while you scroll.

## The rule
1. **Use the real thing.** A real photograph cut out of its background, a film of it, or a real 3D model (scanned or properly
   modelled, with photographic textures). Never an object drawn in CSS, SVG, canvas shapes or shader code: it always looks fake.
2. **Make it part of the page.** No box around it. It shares the page's light, colour, shadow and movement.
3. **Changes must flow.** No jump, swap, flash, pause or freeze when one picture becomes the next.

## Choose the source
| The subject has to | Use |
|---|---|
| Sit still, float, tilt a little | One cut-out photo |
| Change state (raw to roasted, closed to open, empty to full) | Two to five photos reshaped to match, then cross-faded |
| Turn all the way round | A real GLB model, or a sequence of 60 to 120 frames of the real object |
| Open, turn or come apart in one filmed or rendered take | A film that follows the scroll |
| Be configured or handled by the visitor | A real GLB model |

- Ask the user for their own product photos or model first. Otherwise use free-licence sources (Unsplash, Pexels, Poly Haven,
  models marked CC0 or CC BY), check each licence, and credit where it is required.
- Pick sharp, large photos (3000px or more) shot from the same angle with similar light. That saves most of the blending work.
- If nothing real can be found, tell the user and ask. Do not quietly draw a substitute.
- Say so if a photo stands in for something else, such as another product or a recoloured one.

## Blend the pictures into one subject
Cross-fading photos of different objects shows two outlines at once, and swapping them fast looks like a jump. Fix the
pictures first, before writing any animation:

1. **Cut out** each subject, turn them all the same way, and put them on the same canvas size.
2. **Pick one master**, the sharpest photo. The others take its shape.
3. **Match the outline.** For every angle around the centre, stretch the photo so its edge lands on the master's edge.
4. **Match the inner landmarks.** Move the main feature (a crease, a rim, a logo, a seam) onto the master's, fading the shift
   to nothing at the edge.
5. **Give all of them the master's transparency**, so the outline is identical in every picture.
6. **Carry over a little surface detail** from the master (15 to 25%) where the states should share a texture.
7. **Look at the halfway mixes** at 33% and 66% before building the page. If you can see two objects, fix the shapes.
   More fading will not hide it.

Do this once in a build script (Node with `sharp` works well), never in the visitor's browser.

## Make the change flow
```html
<div class="subject"><img src="1.webp" alt="Describe it"><img src="2.webp" alt=""><img src="3.webp" alt=""></div>
```
```css
.subject{position:relative;will-change:transform}
.subject img{width:100%;height:auto;will-change:opacity}
.subject img+img{position:absolute;inset:0;opacity:.002} /* not 0: keeps the picture loaded and ready to show */
```
```js
const imgs=[...document.querySelectorAll('.subject img')], n=imgs.length-1;
const track=document.querySelector('.track'); // the tall section that holds the sticky stage
const calm=matchMedia('(prefers-reduced-motion:reduce)');
let room=1,goal=0,p=0,then=0,run=0;
const paint=()=>{for(let k=1;k<=n;k++)imgs[k].style.opacity=Math.min(1,Math.max(.002,p*n-(k-1)))}; // the picture below stays at 1
const read=()=>{goal=Math.min(1,Math.max(0,(scrollY-track.offsetTop)/room));if(calm.matches){p=goal;paint()}else run||=(then=0,requestAnimationFrame(frame))};
function frame(t){const dt=Math.min(50,t-then||16);then=t;p+=(goal-p)*(1-Math.exp(-dt/90)); // same speed on 60 and 120 Hz
  if(Math.abs(goal-p)<.0005)p=goal;paint();run=p===goal?0:requestAnimationFrame(frame)}
const fit=()=>{room=Math.max(1,track.offsetHeight-innerHeight);read()};
addEventListener('scroll',read,{passive:true});addEventListener('resize',fit);fit();
imgs.forEach(i=>i.decode().catch(()=>{}));
```

What makes it feel stuck, and the fix:

| Cause | Fix |
|---|---|
| Easing in and out at every stop, so scrolling does nothing there | One curve through all the stops that never goes flat. Measure it: the slowest part must still move |
| A change squeezed into a few percent of the scroll | Spread each fade over the whole distance between two stops |
| Fading the lower picture out while the next fades in | Keep the lower one at full opacity, or the page shows through |
| CSS filters, blurs or shadows changing every frame | Bake the look into the pictures. Animate only opacity and transform |
| CSS variables set on `html` every frame | Set the style on the one element that uses it |
| Reading `offsetHeight` every frame | Measure once, and again on resize |
| Pictures decoding in mid-scroll | `decode()` early, and start hidden layers at opacity .002 |
| Background colour jumping at a stop | Fade the background along the same curve as the subject |
| Shakes, flashes or particles at the change | Leave them out |

## If you use a 3D model
- Load a GLB compressed with Draco or Meshopt and KTX2 textures; aim for under about 3 MB. Light it with an environment map
  that suits the page, on a transparent canvas, with a soft contact shadow.
- Show a still picture of the model at the same size and angle until its first frame is drawn, then fade across. Keep the
  still for reduced motion, slow connections and browsers without WebGL.
- Compile materials and upload textures before the model is needed (`renderer.compileAsync`, `renderer.initTexture`).
- Change state by blending materials or morph targets, never by swapping one model for another.
- Cap the pixel ratio at 2, and stop drawing when the model is off screen or still.

## If you use a frame sequence
- Draw to one canvas. Load every eighth frame first, then fill the gaps, and show the nearest loaded frame.
- Blend the two nearest frames so slow scrolling does not step. Send fewer, smaller frames to phones.

## If you use a film that follows the scroll
The scroll moves the film forwards and backwards. Large product sites work this way today (site 52), and it is simpler than a
frame sequence. The film has to be prepared for it:

```bash
ffmpeg -i take.mov -an -vf scale=1280:-2 -c:v libx264 -crf 23 -pix_fmt yuv420p -g 5 -movflags +faststart film.mp4
ffmpeg -i film.mp4 -frames:v 1 -q:v 3 first.jpg
```

`-g 5` stores a complete picture every five frames, so the browser can jump anywhere quickly. Measured in Chrome with a
5-second film at 1920 x 1080: a typical jump took 7 ms instead of 21, the slowest 13 instead of 82, and the same scroll showed
148 pictures instead of 76. The file grew by a quarter; at 1280px wide it grew by half.

```html
<section class="film-track"><div class="stage">
  <img src="first.jpg" alt="Say in one sentence what the film shows">
  <video data-src="film.mp4" muted playsinline aria-hidden="true"></video>
</div></section>
```
```css
.film-track{height:350vh}
.film-track .stage{position:sticky;top:0;height:100vh;height:100svh;overflow:hidden}
.film-track img,.film-track video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.film-track video{opacity:0;transition:opacity .3s}
.film-track.ready video{opacity:1}
.film-track.plain{height:auto} /* no film: an ordinary section with one picture */
.film-track.plain .stage{position:relative}
```
```js
const track=document.querySelector('.film-track'), film=track.querySelector('video');
const plain=()=>{if(track.getBoundingClientRect().top>=0)track.classList.add('plain');else addEventListener('scroll',plain,{passive:true,once:true})}; // not while someone is in it: the page would jump
if(matchMedia('(prefers-reduced-motion:reduce)').matches||navigator.connection?.saveData)plain();
else new IntersectionObserver((seen,eye)=>{if(seen.some(s=>s.isIntersecting)){eye.disconnect();load()}},{rootMargin:'200% 0px'}).observe(track); // two screens ahead
async function load(){
  const stop=new AbortController(), late=setTimeout(()=>stop.abort(),5000); // after five seconds the picture stays
  try{
    const file=await fetch(film.dataset.src,{signal:stop.signal}).then(r=>r.ok?r.blob():Promise.reject());
    clearTimeout(late);film.src=URL.createObjectURL(file); // the whole film is here, so every position shows at once
    await new Promise((ok,no)=>{film.onloadeddata=ok;film.onerror=no});follow();
  }catch{plain()}
}
function follow(){
  let top=0,room=1,goal=0,p=-1,then=0,run=0;const end=film.duration-.05;
  const read=()=>{goal=Math.min(1,Math.max(0,(scrollY-top)/room));run||=(then=0,requestAnimationFrame(frame))};
  function frame(t){const dt=Math.min(50,t-then||16);then=t;p=p<0?goal:p+(goal-p)*(1-Math.exp(-dt/90));if(Math.abs(goal-p)<.0005)p=goal;
    const off=Math.abs(film.currentTime-p*end)>.01;if(off&&!film.seeking)film.currentTime=p*end; // one jump at a time
    run=p!==goal||off?requestAnimationFrame(frame):0}
  const fit=()=>{top=track.getBoundingClientRect().top+scrollY;room=Math.max(1,track.offsetHeight-innerHeight);read()};
  addEventListener('scroll',read,{passive:true});addEventListener('resize',fit);fit();track.classList.add('ready');
}
```

- Films are the heaviest thing on a page: site 52 spends 8 to 11 MB on a single one. Use one per page, 3 to 5 seconds long,
  1280px wide, and aim for under about 3 MB. Send phones a smaller file.
- Shoot or render it on the page's own background colour and compare the two on screen: films often come out slightly lighter or
  darker. An MP4 cannot be see-through; that takes a WebM file, and a second format for Safari.
- Texts beside the film are ordinary HTML that fades in at its own place in the scroll, not part of the film.
- Try it on a real iPhone and a real Android phone. If it stutters there, use a frame sequence for phones.

## Blend it into the page
- Shadow on the ground that moves and softens with the subject. Same light direction as the rest of the page.
- Let it overlap big type or a section edge, with real text still readable at every size and at every stage.
- Background colours taken from the subject, changing along with it.

## Check before you call it done
- [ ] Screenshots at eight or more scroll positions, including halfway between stops: always one object.
- [ ] Frame times while scrolling, desktop and a phone slowed 4 times: typical 16.7 ms, nothing above about 50 ms.
- [ ] Every 1% of scroll changes something.
- [ ] Looks right at 390px wide, in a low window, and with reduced motion.
- [ ] Sources and licences noted, and the user told about any stand-in.

Worked out on a coffee site where one bean goes from green to dark roast. Swapping four different beans felt stuck and froze
for 133 ms; one reshaped bean ran at a steady 16.7 ms a frame in Chrome. The photo method is tested there. The film method was
tested in Chrome with a generated film: desktop and phone width, reduced motion, a missing file and a slow connection. Safari and
real phones were not tested. The 3D model and frame sequence notes are standard practice and were not tested on that site.
