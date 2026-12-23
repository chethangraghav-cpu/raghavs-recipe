# Real subjects: photos and 3D models that blend into the page

Read this whenever the site shows a physical object (a bean, cup, shoe, bottle, watch, fruit, car) as its hero, as a product,
or as something that turns or changes while you scroll.

## The rule
1. **Use the real thing.** A real photograph cut out of its background, or a real 3D model (scanned or properly modelled,
   with photographic textures). Never an object drawn in CSS, SVG, canvas shapes or shader code: it always looks fake.
2. **Make it part of the page.** No box around it. It shares the page's light, colour, shadow and movement.
3. **Changes must flow.** No jump, swap, flash, pause or freeze when one picture becomes the next.

## Choose the source
| The subject has to | Use |
|---|---|
| Sit still, float, tilt a little | One cut-out photo |
| Change state (raw to roasted, closed to open, empty to full) | Two to five photos reshaped to match, then cross-faded |
| Turn all the way round | A real GLB model, or a sequence of 60 to 120 frames of the real object |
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
for 133 ms; one reshaped bean ran at a steady 16.7 ms a frame in Chrome. The photo method is tested there. The 3D model and
frame sequence notes are standard practice and were not tested on that site.
