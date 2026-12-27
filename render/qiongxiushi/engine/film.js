// The film as a function of its frame number: frame -> shot -> picture. The same number always gives the same picture.
import { fonts } from './yazi.js';
import { Renderer } from './render.js';
import { SHOTS, FRAMES } from './zaman.js';

export { FRAMES };
export const FPS = 24;
const shotAt = i => SHOTS.find(s => i >= s.f0 && i < s.f1) || SHOTS[SHOTS.length - 1];

// ss: how much larger the picture is drawn before it is brought down to w x h
export async function open(canvas, w, h, ss = 1) {
  canvas.width = w; canvas.height = h;
  await fonts();
  const R = new Renderer(canvas, w, h, ss), scenes = new Map(), err = R.gl.getError();
  if (err) throw new Error('WebGL error ' + err);

  // a scene is built the first time one of its frames is asked for, then kept
  async function scene(name) {
    if (!scenes.has(name)) { const s = await (await import('./sahne/' + name + '.js')).build(R); R.loadAtlas(); scenes.set(name, s); }
    return scenes.get(name);
  }
  async function draw(i) {
    const s = shotAt(i), sc = await scene(s.scene);
    let shot = s, l = i - s.f0;
    // eski: the length the shot was drawn for; its time is stretched to the length it has in the film
    if (s.eski) { const m = s.eski / (s.f1 - s.f0); l *= m; shot = { ...s, f1: s.f0 + s.eski, toks: s.toks.map(x => x * m), tokF: s.tokF.map(x => x * m) }; }
    R.frame({ seed: Math.floor(i / 2) + 1, ...sc.shot(l / FPS, l, shot, i) });
  }
  return { draw, gl: R.gl };
}
