# Autopilot: eight effects rebuilt

Eight effects from launch.joinautopilot.com, rebuilt from scratch. The code, shapes and words below are new. Nothing is copied from the site.

**How to use them.** Each example is one complete file. Save it as `.html` and open it. No library is needed.

**Tested.** All were run in headless Chrome at 1280 px and at 390 px wide, and with reduced motion on, without script errors or sideways scrolling. Safari, Firefox and real phones were not tested.

**Words used below**
- **Easing curve**: how a movement speeds up and slows down.
- **Shader**: a small program on the graphics card that works out the colour of each pixel.
- **Reduced motion**: a system setting for people who are made unwell or distracted by movement.

| # | Effect | Difficulty | Best for |
|---|---|---|---|
| 1 | Scroll starts a scene, the scene finishes itself | Medium | One short story on a landing page |
| 2 | Film on scroll, sharp picture at rest | Medium | Product or character sequences |
| 3 | Dot wipe that follows depth | Hard | One strong change between two pictures |
| 4 | Light that follows the pointer | Hard | A single hero picture |
| 5 | Letters rise with one shared blur | Easy | Headings |
| 6 | Page change with a frame and a cover | Medium | Small sites with few pages |
| 7 | Column that holds, then steps | Easy | App screens, quotes |
| 8 | Loader that becomes the page | Medium | Pages with a real wait |

Numbers under "On the site" come from the site's code unless marked as measured.

---

## 1. Scroll starts a scene, the scene finishes itself

**What it does.** One turn of the wheel plays a whole scene. The picture stops only at chosen resting points, so nobody sees a half-finished frame.

**How it works**

1. A tall section holds a stage with `position: sticky`, so the stage stays in the window while the page moves.
2. Everything on the stage depends on one number, the scroll position.
3. On the first wheel movement the script takes over and scrolls the page to the next resting point at a constant speed.
4. The leftover movement of a trackpad swipe is ignored, so one swipe does not play two scenes.
5. At the first and last resting point the wheel works normally again.

**Key numbers**

- On the site: 1.25 to 2.5s per scene, constant speed, input locked while it plays.
- Here: 2s per scene, a new gesture is one that starts 120ms after the last wheel event.
- Changed on purpose: the opposite wheel direction, any key, a click or a touch stops the scene. The site does not offer this.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Scenes that play themselves</title>
<style>
  body{margin:0;font:18px/1.5 system-ui;background:#f4f1ea;color:#1c2420}
  .plain{min-height:80vh;padding:15vh 8vw;box-sizing:border-box}
  .film{height:400vh}                      /* 4 resting points, one screen apart */
  .stage{position:sticky;top:0;height:100vh;overflow:hidden;background:#17312b;color:#f4f1ea}
  .sun{position:absolute;left:50%;top:50%;width:30vmin;height:30vmin;margin:-15vmin;border-radius:50%;background:#e9b44c;
    transform:translate(calc((var(--p,0) - 1.5)*22vw),calc(sin(var(--p,0)*1.05)*-14vh)) scale(calc(.6 + var(--p,0)*.5))}
  .hill{position:absolute;inset:auto -10% 0;height:38vh;background:#2f5d50;clip-path:polygon(0 60%,30% 10%,55% 55%,80% 0,100% 50%,100% 100%,0 100%);transform:translateX(calc(var(--p,0)*-2.5%))}   /* 3 x 2.5% stays inside the 10% overhang */
  .stage p{position:absolute;left:8vw;bottom:8vh;margin:0;font-size:32px}
</style>
<div class="plain"><h1>Scroll down</h1><p>One turn of the wheel plays one scene.</p></div>
<section class="film"><div class="stage"><div class="sun"></div><div class="hill"></div><p>Scene 1</p></div></section>
<div class="plain"><h2>Normal scrolling again</h2></div>
<script>
const film = document.querySelector('.film'), stage = film.firstElementChild, label = stage.querySelector('p');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const STOPS = 4, TIME = 2000;
let play = 0, dir = 0, lastWheel = 0, arrived = 0;

const top0 = () => film.getBoundingClientRect().top + scrollY;
const stopAt = i => top0() + i * innerHeight;

function draw() {                                   // the picture only ever depends on scroll position
  const p = Math.min(STOPS - 1, Math.max(0, (scrollY - top0()) / innerHeight));
  stage.style.setProperty('--p', calm.matches ? Math.round(p) : p);
  label.textContent = 'Scene ' + (Math.round(p) + 1);
}
function stop() { cancelAnimationFrame(play); play = 0; }
function goTo(y) {
  const from = scrollY, start = performance.now();
  const step = now => {
    const t = Math.min(1, (now - start) / TIME);
    scrollTo(0, from + (y - from) * t);             // constant speed, like a film
    if (t < 1) play = requestAnimationFrame(step); else { play = 0; arrived = now; }
  };
  play = requestAnimationFrame(step);
}
addEventListener('wheel', e => {
  if (calm.matches || e.ctrlKey || !e.deltaY) return;
  const now = performance.now(), d = Math.sign(e.deltaY);
  const fresh = now - lastWheel > 120 || now - arrived > 700;   // not the tail of the last swipe
  lastWheel = now;
  if (play) {                                       // same direction: let it run. Other way: hand control back
    if (d === dir) e.preventDefault(); else stop();
    return;
  }
  const y = scrollY, first = stopAt(0), last = stopAt(STOPS - 1);
  if (y < first - 2 || y > last + 2) return;        // outside the film
  const list = Array.from({ length: STOPS }, (_, i) => stopAt(i));
  const next = d > 0 ? list.find(s => s > y + 2) : list.reverse().find(s => s < y - 2);
  if (next === undefined) return;                   // at either end: scroll out normally
  e.preventDefault();
  if (fresh) { dir = d; goTo(next); }
}, { passive: false });
['keydown', 'pointerdown', 'touchstart'].forEach(n => addEventListener(n, stop, { passive: true }));
addEventListener('scroll', draw, { passive: true }); addEventListener('resize', draw); draw();
</script></html>
```

**Reduced motion (built into the example).** The script leaves the wheel alone and the picture switches between the four resting views. No in-between movement.

**When not to use it.** Long reading pages, forms, shops, or more than about five scenes. Phones in this example keep normal touch scrolling, which is the safer choice.

---

## 2. Film on scroll, sharp picture at rest

**What it does.** A light, slightly soft film plays while the visitor scrolls. When they stop at a resting point, a sharp still fades in over it. People look closely only when nothing moves, so the film can be small.

**How it works**

1. Scroll position gives a target time.
2. The shown time glides toward the target, which hides uneven wheel steps.
3. 180ms after the last scroll event, the script looks for a nearby resting point.
4. If there is one, the still for that point fades in. The next scroll hides it at once.

**Key numbers**

- On the site: a 7,019KB film at 720p and 48 frames a second, plus four stills of 105 to 177KB (measured).
- Its file name contains "g4". That probably means a complete picture every 4 frames, which makes jumping to any moment quick. This was not confirmed.
- Here: the shown time covers .18 of the gap in each frame, and the still fades in over .25s.
- For a real film, encode with few frames between complete pictures, for example `ffmpeg -i in.mp4 -an -vf scale=1280:-2 -c:v libx264 -crf 24 -g 4 -movflags +faststart out.mp4`. The file gets larger.
- The example draws its own low-resolution film on a canvas, so it runs without a video file. The comment in the code shows the line to use with a `<video>`.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Film on scroll, sharp at rest</title>
<style>
  body{margin:0;font:18px/1.5 system-ui;background:#101418;color:#eef}
  .film{height:400vh}
  .stage{position:sticky;top:0;height:100vh;overflow:hidden}
  canvas{position:absolute;inset:0;width:100%;height:100%}
  .still{opacity:0}
  .still.on{opacity:1;transition:opacity .25s}
  .note{position:absolute;left:6vw;bottom:6vh;margin:0}
</style>
<section class="film"><div class="stage" role="img" aria-label="A disc crosses a striped field">
  <canvas class="moving"></canvas><canvas class="still"></canvas><p class="note">Moving: soft</p></div></section>
<p style="padding:20vh 6vw">End of the film.</p>
<script>
const film = document.querySelector('.film'), moving = document.querySelector('.moving'),
      still = document.querySelector('.still'), note = document.querySelector('.note');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const RESTS = [0, 1/3, 2/3, 1];                     // where a sharp picture exists
let now = 0, target = 0, frame = 0, timer = 0;

// Stand-in for the film. With a real one: if (!video.seeking) video.currentTime = t * video.duration
function paint(canvas, t, width) {
  const w = canvas.width = width, h = canvas.height = Math.round(width * innerHeight / innerWidth), c = canvas.getContext('2d');
  c.fillStyle = '#1d2a33'; c.fillRect(0, 0, w, h);
  c.strokeStyle = '#3f5a66'; c.lineWidth = w / 400;
  for (let i = -10; i < 40; i++) { c.beginPath(); c.moveTo(i * w / 24 - t * w / 5, 0); c.lineTo(i * w / 24 + h / 3 - t * w / 5, h); c.stroke(); }
  c.fillStyle = '#ff8a5c'; c.beginPath(); c.arc(w * (.2 + .6 * t), h * (.5 - .2 * Math.sin(t * 3.14)), h * (.12 + .12 * t), 0, 7); c.fill();
}
function showStill() {
  const r = RESTS.reduce((a, b) => Math.abs(b - target) < Math.abs(a - target) ? b : a);
  if (!calm.matches && Math.abs(r - target) > .02) return;      // only at a resting point
  paint(still, r, Math.min(2400, innerWidth * devicePixelRatio));
  still.classList.add('on'); note.textContent = 'Resting: sharp';
}
function tick() {
  now += (target - now) * .18;                      // small glide hides uneven wheel steps
  if (Math.abs(target - now) < .0005) now = target;
  paint(moving, now, 320);
  frame = now === target ? 0 : requestAnimationFrame(tick);
}
function onScroll() {
  target = Math.min(1, Math.max(0, -film.getBoundingClientRect().top / (film.offsetHeight - innerHeight)));
  clearTimeout(timer);
  if (calm.matches) { showStill(); return; }        // stills only, no film
  still.classList.remove('on'); note.textContent = 'Moving: soft';
  timer = setTimeout(showStill, 180);
  if (!frame) frame = requestAnimationFrame(tick);
}
addEventListener('scroll', onScroll, { passive: true }); addEventListener('resize', onScroll); onScroll();
</script></html>
```

**Reduced motion (built into the example).** Only the stills are shown, one per resting point. The film never runs, so you can also skip downloading it.

**When not to use it.** When a few still pictures tell the same story, or when the film would be more than a few megabytes on phones. Load it only on the page that uses it.

---

## 3. Dot wipe that follows depth

**What it does.** One picture turns into another behind a wave of growing dots. The wave touches near things first and far things last, so a flat picture seems to have space in it.

**How it works**

1. A depth picture says how near each point is: white is near, black is far.
2. The screen is divided into a grid. Every cell reads one depth value.
3. A front moves from near to far. Cells close to the front grow a dot.
4. At the front the dot fills its whole cell. The old picture is swapped for the new one underneath, where nobody can see it.
5. The dots shrink again and the new picture is left.

**Key numbers**

- Depth is a number from 0 (far) to 1 (near).
- On the site: grid 50 cells high, dots within .25 of the front, front moves from 1.5 to -.5. The loader version takes 1s.
- Here: the same grid and reach; front from 1.3 to -.3; full dot radius .75 of a cell, because a circle needs at least .71 to cover a square.
- Drawing sharpness is capped at 1.5, as on the site.
- Each dot reads one depth value, so outlines look like small steps while the front passes. The site shows the same blocky edges.
- To use your own pictures, load two photos and a depth picture as textures and replace the `scene` and `depth` functions.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Dot wipe by depth</title>
<style>
  body{margin:0;background:#111;color:#fff;font:18px system-ui}
  canvas{display:block;width:100%;height:100vh;background:#26424d}
  label{position:fixed;left:24px;bottom:24px;display:flex;gap:12px;align-items:center;background:#111c;padding:12px 16px;border-radius:12px}
</style>
<canvas role="img" aria-label="Two spheres on a floor; dots change the scene from day to night"></canvas>
<label>Wipe <input type="range" min="0" max="1" step=".001" value="0"></label>
<script>
const canvas = document.querySelector('canvas'), slider = document.querySelector('input');
const gl = canvas.getContext('webgl'), calm = matchMedia('(prefers-reduced-motion: reduce)');
const vertex = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const fragment = `precision highp float;
uniform vec2 size; uniform float p, calm;
float ball(vec2 q, vec2 c, float r){ float d = length(q-c)/r; return d<1. ? sqrt(1.-d*d) : 0.; }
// 1 = near, 0 = far. With real pictures: texture2D(depthMap, uv).r
float depth(vec2 q){
  float d = max(0., .45 - q.y)*1.1;                       // floor comes toward us
  float a = ball(q, vec2(-.35,.5), .26), b = ball(q, vec2(.35,.42), .34);
  if (a>0.) d = .35 + .2*a;
  if (b>0.) d = .7 + .3*b;
  return clamp(d, 0., 1.);
}
vec3 scene(vec2 q, float night){
  vec3 day = mix(vec3(.95,.86,.7), vec3(.45,.68,.75), q.y), dark = mix(vec3(.09,.14,.2), vec3(.03,.04,.08), q.y);
  float d = depth(q); vec3 c = mix(day, dark, night);
  if (d>0.) c = mix(vec3(.2,.42,.4), vec3(.1,.2,.32), night)*(.45+d);
  return c;
}
void main(){
  vec2 uv = gl_FragCoord.xy/size; float wide = size.x/size.y;
  vec2 q = vec2((uv.x-.5)*wide, uv.y);
  if (calm>.5) { gl_FragColor = vec4(mix(scene(q,0.), scene(q,1.), p), 1.); return; }
  float cells = 50.;                                      // dots from top to bottom
  vec2 cell = floor(q*cells), inside = fract(q*cells)-.5;
  float d = depth((cell+.5)/cells);                       // one depth for the whole dot
  float front = mix(1.3, -.3, p);                         // travels from near to far
  float grow = 1. - clamp(abs(d-front)/.25, 0., 1.);      // 1 at the front, 0 further away
  vec3 c = scene(q, step(front, d));                      // the swap hides under a full dot
  float dot_ = 1. - smoothstep(grow*.75-.06, grow*.75, length(inside));
  c = mix(c, mix(vec3(.98,.45,.25), vec3(1.,.82,.68), grow), dot_*step(.001, grow));
  gl_FragColor = vec4(c, 1.);
}`;
if (gl) {
  const program = gl.createProgram();
  [[gl.VERTEX_SHADER, vertex], [gl.FRAGMENT_SHADER, fragment]].forEach(([type, code]) => {
    const s = gl.createShader(type); gl.shaderSource(s, code); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(s));
    gl.attachShader(program, s);
  });
  gl.linkProgram(program); gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 3,-1, -1,3]), gl.STATIC_DRAW);  // one big triangle
  const a = gl.getAttribLocation(program, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
  const u = n => gl.getUniformLocation(program, n), size = u('size'), p = u('p'), still = u('calm');
  const draw = () => {                                    // draws only when something changed
    const r = Math.min(devicePixelRatio, 1.5);
    const w = Math.round(canvas.clientWidth*r), h = Math.round(canvas.clientHeight*r);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    gl.viewport(0, 0, w, h); gl.uniform2f(size, w, h);
    gl.uniform1f(p, slider.value); gl.uniform1f(still, calm.matches ? 1 : 0);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  slider.addEventListener('input', draw); addEventListener('resize', draw); calm.addEventListener('change', draw); draw();
}
</script></html>
```

**Reduced motion (built into the example).** The dots are left out and the two pictures cross-fade.

**When not to use it.** Small pictures, text, or changes that happen often. If the picture has no clear near and far, a plain fade looks better. The slider is only there so you can study it; connect `p` to scroll or a click.

---

## 4. Light that follows the pointer

**What it does.** A still picture reacts to the pointer as if a lamp were moving over it. Near parts also shift a little against far parts.

**How it works**

1. A normal picture stores which way each point of the surface faces.
2. The pointer gives the direction of the lamp.
3. Points that face the lamp get brighter; others get darker.
4. The picture is also shifted by a tiny amount that depends on depth.
5. The pointer value is eased, so the light trails slightly behind.

**Key numbers**

- On the site: pointer covers .1 of the gap per frame; shift .0075 of the picture width for the person, .005 for the car; face light is squared and halved.
- Here: the same easing and shift; lamp at rest at upper left.
- Keep the shift under 1%. Larger values tear the edges of a flat picture.
- The example makes its own relief from a formula. For a photo you need a depth and a normal picture, exported from a 3D program or estimated with a tool.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Light that follows the pointer</title>
<style>body{margin:0;background:#141210}canvas{display:block;width:100%;height:100vh;background:#3a2f28}</style>
<canvas role="img" aria-label="A clay relief of a ring and a dome, lit from one side"></canvas>
<script>
const canvas = document.querySelector('canvas'), gl = canvas.getContext('webgl');
const calm = matchMedia('(prefers-reduced-motion: reduce)'), hover = matchMedia('(hover: hover) and (pointer: fine)');
const vertex = 'attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const fragment = `precision highp float;
uniform vec2 size, mouse;                                  // mouse: -1 to 1
// Height of the relief. With a real picture: read depth and normal from two textures instead.
float height(vec2 q){
  float r = length(q), ring = smoothstep(.1, 0., abs(r-.36)), dome = sqrt(max(0., .05-r*r))*3.;
  return ring*.55 + dome + .015*sin(q.x*60.)*smoothstep(.45,.6,r);
}
vec3 paint(vec2 q){ return mix(vec3(.62,.36,.24), vec3(.86,.66,.45), smoothstep(.0,.7,height(q))); }
void main(){
  vec2 q = (gl_FragCoord.xy-.5*size)/size.y;
  q += mouse*.0075*(height(q)*2.-1.);                      // near parts move one way, far parts the other
  float e = .003, h = height(q);
  vec3 n = normalize(vec3(h-height(q+vec2(e,0.)), h-height(q+vec2(0.,e)), e*6.));   // which way the surface faces
  vec3 toLight = normalize(vec3(mouse*.9, .7));
  float lit = max(dot(n, toLight), 0.);
  gl_FragColor = vec4(paint(q)*(.28 + .5*lit*lit + .45*lit), 1.);   // squared part gives a tighter highlight
}`;
if (gl) {
  const program = gl.createProgram();
  [[gl.VERTEX_SHADER, vertex], [gl.FRAGMENT_SHADER, fragment]].forEach(([type, code]) => {
    const s = gl.createShader(type); gl.shaderSource(s, code); gl.compileShader(s);
    if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) console.error(gl.getShaderInfoLog(s));
    gl.attachShader(program, s);
  });
  gl.linkProgram(program); gl.useProgram(program);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1,-1, 3,-1, -1,3]), gl.STATIC_DRAW);
  const a = gl.getAttribLocation(program, 'a'); gl.enableVertexAttribArray(a); gl.vertexAttribPointer(a, 2, gl.FLOAT, false, 0, 0);
  const size = gl.getUniformLocation(program, 'size'), mouse = gl.getUniformLocation(program, 'mouse');
  const REST = [-.6, .6]; let now = [...REST], goal = [...REST], frame = 0;
  const draw = () => {
    const r = Math.min(devicePixelRatio, 1.5), w = Math.round(canvas.clientWidth*r), h = Math.round(canvas.clientHeight*r);
    if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
    gl.viewport(0, 0, w, h); gl.uniform2f(size, w, h); gl.uniform2f(mouse, ...now); gl.drawArrays(gl.TRIANGLES, 0, 3);
  };
  const tick = () => {
    now = now.map((v, i) => v + (goal[i]-v)*.1);           // covers a tenth of the gap each frame
    const moving = Math.hypot(goal[0]-now[0], goal[1]-now[1]) > .001;
    draw(); frame = moving ? requestAnimationFrame(tick) : 0;   // sleeps when it has caught up
  };
  const aim = (x, y) => { goal = [x, y]; if (!frame) frame = requestAnimationFrame(tick); };
  addEventListener('pointermove', e => { if (hover.matches && !calm.matches) aim(e.clientX/innerWidth*2-1, 1-e.clientY/innerHeight*2); });
  document.documentElement.addEventListener('pointerleave', () => aim(...REST));
  calm.addEventListener('change', () => aim(...REST));
  addEventListener('resize', draw); draw();
}
</script></html>
```

**Reduced motion (built into the example).** The lamp stays at its resting place. Touch screens get the same still version.

**When not to use it.** Pictures that carry information, such as charts or screenshots, and pages where several pictures would react at once.

---

## 5. Letters rise with one shared blur

**What it does.** A heading arrives letter by letter from below its own line while the whole heading comes into focus.

**How it works**

1. The heading is split into words and letters. Every word is a mask.
2. Letters start below the mask and slide up, each a little later than the last.
3. The blur sits on the whole heading. Blurring each letter would cost far more work.
4. A plain copy of the sentence stays in the page for screen readers, and the animated copy is hidden from them.

**Key numbers**

- On the site (measured): letters from 130%, .55s, curve `.16,1,.3,1`; blur .08em, clearing in .35s at constant speed.
- Gap between letters 8 to 30ms, and about .26s for the whole heading however long it is.
- Here: the same values.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Letters rise, one shared blur</title>
<style>
  body{margin:0;font:18px/1.5 system-ui;background:#fbfaf7;color:#16181d}
  section{min-height:100vh;display:grid;align-content:center;padding:0 8vw}
  h2{font-size:clamp(36px,6vw,80px);line-height:1.1;letter-spacing:-.03em;font-weight:500;margin:0;max-width:14ch}
  .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
  .word{display:inline-block;overflow:hidden;padding:.12em .04em;margin:-.12em -.04em;vertical-align:top}  /* room for g, y, p */
  .ch{display:inline-block;transform:translateY(130%)}
  .split{filter:blur(.08em)}
  .in .split{animation:clear .35s linear both}
  .in .ch{animation:rise .55s cubic-bezier(.16,1,.3,1) both;animation-delay:calc(var(--i)*var(--gap))}
  @keyframes rise{to{transform:none}}
  @keyframes clear{to{filter:none}}
</style>
<section><h2 data-rise>Quiet tools for long mornings</h2></section>
<section><h2 data-rise>The second heading waits until you reach it</h2></section>
<script>
if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {     // calm: headings are simply left alone
  const seen = new IntersectionObserver(list => list.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); seen.unobserve(e.target); }
  }), { threshold: .3 });
  document.fonts.ready.then(() => document.querySelectorAll('[data-rise]').forEach(h => {
    const text = h.textContent.trim(), words = text.split(/\s+/);
    const letters = w => 'Segmenter' in Intl ? [...new Intl.Segmenter().segment(w)].map(s => s.segment) : [...w];
    const total = words.reduce((n, w) => n + letters(w).length, 0);
    const gap = Math.min(30, Math.max(8, 260 / total));            // whole spread stays near .26s
    const copy = Object.assign(document.createElement('span'), { className: 'sr', textContent: text });
    const show = Object.assign(document.createElement('span'), { className: 'split' });
    show.setAttribute('aria-hidden', 'true'); show.style.setProperty('--gap', gap + 'ms');
    let i = 0;
    words.forEach((w, n) => {
      const word = Object.assign(document.createElement('span'), { className: 'word' });
      letters(w).forEach(c => {
        const ch = Object.assign(document.createElement('span'), { className: 'ch', textContent: c });
        ch.style.setProperty('--i', i++); word.append(ch);
      });
      show.append(...(n ? [' ', word] : [word]));
    });
    h.replaceChildren(copy, show); seen.observe(h);
  }));
}
</script></html>
```

**Reduced motion (built into the example).** The heading is not split at all. It is ordinary text.

**When not to use it.** Body text, long headings over about three lines, headings with links inside, and scripts with joined letters such as Arabic. For those, reveal whole lines.

---

## 6. Page change with a frame and a cover

**What it does.** The page steps back into a rounded frame, a dark cover rises over it, and the new page is shown inside the same frame before it fills the window.

**How it works**

1. The page shrinks to 96% while a frame closes in around it.
2. A cover rises from the bottom with `clip-path`, which cuts an element without moving it.
3. While the cover hides everything, the content is swapped and focus moves to the new heading.
4. The cover leaves through the top and the frame opens.
5. If the visitor clicked Back meanwhile, the script checks the address again and goes there.

**Key numbers**

- On the site: scale .96 in .45s; frame .65s with a 2rem margin and 2.94rem corners; cover .85s up and .85s away.
- Here: the same times. The whole change is about 2.3s, which is long. Shorten it for a site people use daily.
- The frame is one element with a very large `box-shadow`, so only the hole is clear.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Page change with a frame and a cover</title>
<style>
  body{margin:0;font:18px/1.5 system-ui;background:#0e1512}
  #page{min-height:100vh;box-sizing:border-box;padding:14vh 8vw;background:#e8efe9;color:#12211b}
  #page.b{background:#f6d9c4;color:#3a1c10}
  h1{font-size:clamp(40px,8vw,110px);line-height:1;margin:0 0 .5em;outline:0}
  a{color:inherit}
  .frame,.cover{position:fixed;inset:0;pointer-events:none}
  .frame{box-shadow:0 0 0 100vmax #0e1512;z-index:2;visibility:hidden}      /* dark everywhere except the hole */
  .cover{z-index:3;display:grid;place-items:center;clip-path:inset(100% 0 0);
    background:radial-gradient(#2c4a3d 1.5px,transparent 2px) 0 0/16px 16px,#13201a}
  .cover i{width:72px;height:72px;border-radius:22px;background:#9fe0b8}
</style>
<main id="page"></main><div class="frame"></div><div class="cover" aria-hidden="true"><i></i></div>
<script>
const views = {
  '#one': { cls: '', html: '<h1 tabindex="-1">First page</h1><p>Some text. <a href="#two">Go to the second page</a></p>' },
  '#two': { cls: 'b', html: '<h1 tabindex="-1">Second page</h1><p>Other text. <a href="#one">Go back</a></p>' }
};
const page = document.querySelector('#page'), frame = document.querySelector('.frame'), cover = document.querySelector('.cover');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const SOFT = 'cubic-bezier(.215,.61,.355,1)', OUT = 'cubic-bezier(.19,1,.22,1)', IN = 'cubic-bezier(.95,.05,.795,.035)';
const run = (el, from, to, duration, easing) => el.animate([from, to], { duration, easing, fill: 'both' });
let busy = false, shown;

function put(id, focus) {
  const v = views[id]; page.className = v.cls; page.innerHTML = v.html; shown = id;
  document.title = page.querySelector('h1').textContent;
  scrollTo(0, 0); if (focus) page.querySelector('h1').focus();     // screen readers hear the new page
}
async function change() {
  const id = views[location.hash] ? location.hash : '#one';
  if (busy || id === shown) return;
  if (calm.matches) return put(id, true);
  busy = true;
  try {
    const full = { inset: '0px', borderRadius: '0px' }, small = { inset: '32px', borderRadius: '47px' };
    page.style.transformOrigin = `50% ${scrollY + innerHeight / 2}px`;
    frame.style.visibility = 'visible';
    const zoom = run(page, { transform: 'none' }, { transform: 'scale(.96)' }, 450, OUT);
    const hole = run(frame, full, small, 650, SOFT);
    await run(cover, { clipPath: 'inset(100% 0 0 0)' }, { clipPath: 'inset(0 0 0 0)' }, 850, OUT).finished;
    zoom.cancel(); put(id, true);                                  // swap while nothing can be seen
    page.style.transformOrigin = '50% 50vh';
    const back = run(page, { transform: 'scale(.96)' }, { transform: 'none' }, 1500, SOFT);
    await run(cover, { clipPath: 'inset(0 0 0 0)' }, { clipPath: 'inset(0 0 100% 0)' }, 850, IN).finished;
    await run(frame, small, full, 650, SOFT).finished;
    back.cancel(); hole.cancel();
  } finally {
    [page, frame, cover].forEach(el => el.getAnimations().forEach(a => a.cancel()));
    frame.style.visibility = 'hidden'; busy = false; change();     // catches a click made meanwhile
  }
}
put(views[location.hash] ? location.hash : '#one'); addEventListener('hashchange', change);
</script></html>
```

**Reduced motion (built into the example).** The content changes at once and focus still moves to the heading.

**When not to use it.** Shops, dashboards, documentation, or any site where people open many pages in a row. The example keeps both pages in one file; on a real site every page should have its own address and also work without the script.

---

## 7. Column that holds, then steps

**What it does.** A column of cards rests long enough to be read, then moves one place with a small pull-back. Only the centre card is sharp.

**How it works**

1. Each card gets a place from -2 to 2 around the active one.
2. A timer changes the active card, and CSS moves all cards.
3. The card that wraps from top to bottom jumps while it is outside the mask, so no copies are needed.
4. The timer stops when the column is off screen or paused.

**Key numbers**

- On the site: hold 1.8s, move .6s, curve `.8,-.4,.5,1`, side cards blurred .5rem and scaled to .95.
- Here: the same values, so one step every 2.4s.
- Use at least five cards. With fewer, the wrapped card would be seen.
- Added: a pause button. Movement that starts by itself and lasts over 5s should be possible to stop.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hold and step column</title>
<style>
  body{margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:20px;font:18px/1.4 system-ui;background:#eceae4;color:#20242c}
  .col{--step:236px;position:relative;width:280px;height:560px;overflow:hidden;margin:0;padding:0;list-style:none;
    mask:linear-gradient(transparent,#000 22%,#000 78%,transparent)}
  .col li{position:absolute;left:0;right:0;top:170px;height:220px;box-sizing:border-box;padding:24px;border-radius:28px;background:var(--c);
    transform:translateY(calc(var(--at)*var(--step))) scale(.95);filter:blur(8px);
    transition:transform .6s cubic-bezier(.8,-.4,.5,1),filter .6s}
  .col li.on{transform:none;filter:none}
  .col li.jump{transition:none}
  button{font:inherit;padding:12px 20px;border:1px solid;border-radius:99px;background:none;color:inherit}
  @media (prefers-reduced-motion:reduce){
    body{padding:24px 0}
    .col{height:auto;mask:none;display:grid;gap:16px}
    .col li,.col li.on{position:static;transform:none;filter:none;transition:none}
    button{display:none}
  }
</style>
<ul class="col"><li style="--c:#f3b27a">Plan the week</li><li style="--c:#9cc7b5">Share a list</li><li style="--c:#b9b4e6">Set a reminder</li><li style="--c:#f0d774">Add a photo</li><li style="--c:#e79a9a">Close the day</li></ul>
<button type="button">Pause</button>
<script>
const col = document.querySelector('.col'), cards = [...col.children], button = document.querySelector('button');
const calm = matchMedia('(prefers-reduced-motion: reduce)'), n = cards.length;
let active = 0, paused = false, visible = false, timer = 0;

function place() {
  cards.forEach((card, i) => {
    const at = (i - active + n + 2) % n - 2;                 // -2, -1, 0, 1, 2 around the active card
    card.classList.toggle('jump', at === 2);                 // the wrapped card moves while out of sight
    card.classList.toggle('on', at === 0);
    card.style.setProperty('--at', at);
  });
}
function plan() {                                            // one timer, only while it can be seen
  clearInterval(timer);
  if (visible && !paused && !calm.matches) timer = setInterval(() => { active = (active + 1) % n; place(); }, 2400);
}
new IntersectionObserver(([e]) => { visible = e.isIntersecting; plan(); }).observe(col);
button.addEventListener('click', () => { paused = !paused; button.textContent = paused ? 'Play' : 'Pause'; plan(); });
calm.addEventListener('change', plan); place();
</script></html>
```

**Reduced motion (built into the example).** The cards become a normal list, all sharp and readable.

**When not to use it.** When the visitor needs to compare the cards or read more than a few words on each.

---

## 8. Loader that becomes the page

**What it does.** The words shown while loading are the page headline. When loading ends, the headline flies to its final place and the loader fades around it.

**How it works**

1. A tiny script at the top decides whether a loader is needed at all.
2. The real headline is measured in its final place, then moved to its loading place with a transform.
3. The bar follows real work, but never runs faster than a set minimum time.
4. After a maximum time the page opens anyway.
5. The transform is animated back to nothing. There is no second headline to line up.

**Key numbers**

- On the site: at least 2.4s, tagline flight 1.4s with a strong slow-fast-slow curve. Its code can also limit the loader to once per tab; whether that is switched on is not verified.
- Here: at least 1.2s, at most 6s, the same flight time, and once per tab. Below 700px the headline waits above the ring, because beside it the two overlap.
- Shares of the bar are up to you. The site gives 60 to graphics, 25 to page load and 15 to fonts.

**Example**

```html
<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Loader that becomes the page</title>
<script>
  // Runs before anything is drawn. Without JavaScript, or on a repeat visit in this tab, there is no loader.
  try { if (!sessionStorage.getItem('seen') && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.className = 'loading'; } catch {}
</script>
<style>
  body{margin:0;font:18px/1.5 system-ui;background:#dfe7f2;color:#12203a}
  .hero{min-height:100vh;box-sizing:border-box;padding:12vh 7vw;background:radial-gradient(circle at 75% 60%,#ffb38a 0 18vmin,transparent 18.2vmin)}
  h1{position:relative;z-index:11;width:max-content;max-width:86vw;margin:0;font-size:clamp(36px,6vw,84px);line-height:1.05;transform-origin:0 0}
  .loader{display:none}
  .loading{overflow:hidden}
  .loading .loader{display:grid;place-items:center;position:fixed;inset:0;z-index:10;background:#12203a;color:#fff}
  .loading h1{color:#fff;visibility:hidden}
  .hero p{transition:opacity .4s}
  .loading .hero p{opacity:0}                /* the headline flies over this spot */
  .loader svg{width:96px;fill:none;stroke:#fff;stroke-width:3}
  .loader .track{opacity:.2}
  .loader output{position:absolute;bottom:32px;font-variant-numeric:tabular-nums}
</style>
<div class="loader" role="status" aria-label="Loading"><svg viewBox="0 0 100 100" aria-hidden="true">
  <rect class="track" x="4" y="4" width="92" height="92" rx="28"/>
  <rect class="ring" x="4" y="4" width="92" height="92" rx="28" pathLength="100" stroke-dasharray="0 100"/></svg><output aria-hidden="true">0%</output></div>
<main class="hero"><h1>Maps for slow walks</h1><p>The page was here all along.</p></main>
<script>
const root = document.documentElement;
if (root.classList.contains('loading')) (async () => {
  const loader = document.querySelector('.loader'), ring = loader.querySelector('.ring'), out = loader.querySelector('output'), title = document.querySelector('h1');
  const wait = ms => new Promise(r => setTimeout(r, ms)), MIN = 1200, MAX = 6000, start = performance.now();
  await Promise.race([document.fonts.ready, wait(800)]);

  // Put the real headline where the loader wants it: left side, middle height, smaller.
  // On a narrow window it goes above the ring instead, or the two would overlap.
  const end = title.getBoundingClientRect(), narrow = innerWidth < 700, scale = narrow ? .6 : .4;
  const x = narrow ? (innerWidth - end.width * scale) / 2 : 32, y = innerHeight / 2 - (narrow ? 110 : 0) - end.height * scale / 2;
  const away = `translate(${x - end.left}px, ${y - end.top}px) scale(${scale})`;
  title.style.transform = away; title.style.visibility = 'visible';

  // Real work, each with a share of the bar. Add your own files here.
  const jobs = [[60, new Promise(r => document.readyState === 'complete' ? r() : addEventListener('load', r, { once: true }))], [40, document.fonts.ready]];
  let real = 0, shown = 0, done = false;
  jobs.forEach(([share, job]) => job.catch(() => {}).then(() => real += share));
  await new Promise(finish => (function tick() {
    const t = performance.now() - start;
    if (t > MAX) real = 100;                                   // never trap the visitor
    const goal = Math.min(real, t / MIN * 100, 100);           // neither faster than MIN nor ahead of the work
    shown += (goal - shown) * .12; if (goal === 100 && shown > 99.5) { shown = 100; done = true; }
    ring.setAttribute('stroke-dasharray', `${shown} 100`); out.textContent = Math.round(shown) + '%';
    done ? finish() : requestAnimationFrame(tick);
  })());

  out.animate({ opacity: 0 }, { duration: 400, fill: 'forwards' });
  ring.parentNode.animate({ transform: 'scale(0)' }, { duration: 450, easing: 'cubic-bezier(.7,0,.84,0)', fill: 'forwards' });
  loader.animate({ backgroundColor: 'transparent' }, { duration: 500, delay: 450, fill: 'forwards' });
  await title.animate([{ transform: away, color: '#fff' }, { transform: 'none', color: '#12203a' }],
    { duration: 1400, easing: 'cubic-bezier(.87,0,.13,1)', fill: 'forwards' }).finished;
  title.style.transform = title.style.visibility = ''; root.className = '';
  title.getAnimations().forEach(a => a.cancel());
  try { sessionStorage.setItem('seen', '1'); } catch {}
})();
</script></html>
```

**Reduced motion (built into the example).** No loader is shown. The page is simply there.

**When not to use it.** Pages that are ready within about a second. A loader then only adds waiting. Never hide a page behind a loader without a maximum time.

---

## Using them together

- Pick one large effect (1, 2, 3 or 4) for a page. Add 5 for headings. That is usually enough.
- Effects 1, 2 and 3 fit together: 1 moves the scroll, 2 shows the film, 3 covers the joins. This is close to how the site's home page is put together.
- Test with the reduced-motion setting on, with only a keyboard, and on a mid-range phone before adding a second large effect.
