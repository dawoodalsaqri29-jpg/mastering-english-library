// An Omani man in a white dishdasha and kumma walks down a souq lane.
// The camera follows him: the street slides by at exactly gait speed, so his feet stay planted.
import { el, pen, shape, blot, paint, limb, shoe, place, inkDefs, run, f, pt, PEN, PAPER, type Vec } from '../../lib/ink.ts';
import { gait } from '../../lib/gait.ts';
import { spring, pendulum } from '../../lib/motion.ts';

const W = 270, H = 480, GROUND = 372, SCALE = 2.3, FX = 110;
const svg = el('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': 'Line drawing of an Omani man walking' });
const { filter } = inkDefs(svg, 'g');
document.querySelector('#stage')!.appendChild(svg);
const scene = el('g', { filter }, svg);

// --- street layer, two tiles wide so it can wrap
const TILE = 300;
const street = el('g', {}, scene);
function drawTile(ox: number) {
  const g = el('g', {}, street);
  // wall with an arched doorway and a small window
  shape(g, 0.9).setAttribute('d', `M${ox} ${GROUND} L${ox} 190 L${ox + 150} 190 L${ox + 150} ${GROUND}Z`);
  pen(g, 0.5).setAttribute('d', `M${ox} 198 L${ox + 150} 198 M${ox} 204 L${ox + 150} 204`);
  shape(g, 0.9).setAttribute('d', `M${ox + 45} ${GROUND} L${ox + 45} 290 Q${ox + 45} 252 ${ox + 75} 248 Q${ox + 105} 252 ${ox + 105} 290 L${ox + 105} ${GROUND}Z`);
  paint(g, '#2f6f73', 0.9).setAttribute('d', `M${ox + 52} ${GROUND} L${ox + 52} 292 Q${ox + 52} 262 ${ox + 75} 258 Q${ox + 98} 262 ${ox + 98} 292 L${ox + 98} ${GROUND}Z`);
  pen(g, 0.5).setAttribute('d', Array.from({ length: 6 }, (_, i) => `M${ox + 58 + i * 7.5} 300 L${ox + 58 + i * 7.5} ${GROUND - 4}`).join(' '));
  shape(g, 0.8).setAttribute('d', `M${ox + 118} 232 L${ox + 140} 232 L${ox + 140} 262 L${ox + 118} 262Z`);
  pen(g, 0.5).setAttribute('d', `M${ox + 129} 232 L${ox + 129} 262 M${ox + 118} 247 L${ox + 140} 247`);
  // crenellations on top
  pen(g, 0.8).setAttribute('d', Array.from({ length: 6 }, (_, i) => `M${ox + 6 + i * 25} 190 L${ox + 6 + i * 25} 178 L${ox + 18 + i * 25} 178 L${ox + 18 + i * 25} 190`).join(' '));
  // a palm tree behind the gap
  const px = ox + 205;
  pen(g, 0.9).setAttribute('d', `M${px} ${GROUND} Q${px - 6} 260 ${px + 4} 150 M${px + 7} ${GROUND} Q${px + 1} 260 ${px + 10} 151`);
  pen(g, 0.45).setAttribute('d', Array.from({ length: 14 }, (_, i) => `M${px - 3 + i * 0.4} ${GROUND - 14 - i * 15} l7 -2`).join(' '));
  const fronds = [[-48, 20], [-40, -10], [-15, -30], [20, -28], [46, -6], [52, 22]];
  pen(g, 0.9).setAttribute('d', fronds.map(([dx, dy]) => `M${px + 7} 150 Q${px + 7 + dx * 0.5} ${150 + dy - 18} ${px + 7 + dx} ${150 + dy + 14}`).join(' '));
  pen(g, 0.4).setAttribute('d', fronds.map(([dx, dy]) => Array.from({ length: 6 }, (_, k) => { const u = (k + 1) / 7; const x = px + 7 + dx * u, y = 150 + (dy - 18) * u * (1 - u) * 2 + (dy + 14) * u * u; return `M${f(x)} ${f(y)} l${dx > 0 ? 3 : -3} 7`; }).join(' ')).join(' '));
  // a lamp post
  pen(g, 0.9).setAttribute('d', `M${ox + 270} ${GROUND} L${ox + 270} 230 Q${ox + 270} 220 ${ox + 280} 220`);
  paint(g, '#e3a33b', 0.8).setAttribute('d', `M${ox + 276} 222 L${ox + 288} 222 L${ox + 285} 236 L${ox + 279} 236Z`);
}
drawTile(0); drawTile(TILE);
const ground = el('g', {}, scene);
pen(ground, 0.9).setAttribute('d', `M0 ${GROUND} L${W} ${GROUND} M0 ${GROUND + 16} L${W} ${GROUND + 16}`);
const ticks = pen(ground, 0.5);

// --- the figure (figure space: feet on y 120, facing +x)
const fig = el('g', {}, scene);
const farArm = limb(fig, 3.4);
const legs = [limb(fig, 4.0), limb(fig, 4.0)];
const shoes = [blot(fig), blot(fig)];
const robe = shape(fig);
const robeFold = pen(fig, PEN * 0.55);
const tassel = pen(fig, PEN * 0.7);
const tasselEnd = blot(fig);
const head = el('ellipse', { rx: 3.7, ry: 4.6, fill: PAPER, stroke: 'currentColor', 'stroke-width': PEN }, fig);
const kumma = paint(fig, '#fdfcf8', PEN);
const kummaPattern = paint(fig, '#2f6f73', PEN * 0.5);
const nearArm = limb(fig, 3.4);
const sleeve = shape(fig);

const walk = gait({ kind: 'walk' });
const armSwing = [spring(60, 9), spring(60, 9)];
const swing = pendulum(16, 2.2);
const hem = spring(40, 7);
let phase = 0, dist = 0;

run((t, dt) => {
  phase += dt / walk.period;
  dist += walk.speed * SCALE * dt;
  street.setAttribute('transform', `translate(${f(-(dist % TILE))} 0)`);
  ticks.setAttribute('d', Array.from({ length: 12 }, (_, i) => { const x = ((i * 28 - dist) % 336 + 336) % 336 - 20; return `M${f(x)} ${GROUND} l0 16`; }).join(' '));
  place(fig, FX, GROUND, 1, SCALE);

  const p = walk.pose(phase, 1);
  const b = p.bob;
  p.feet.forEach((fo, i) => { legs[i].draw([p.hip, fo.knee, fo.ankle], [0.3, 0.8]); shoe(shoes[i], fo.ankle, fo.pitch); });
  fig.insertBefore(legs[p.front].g, robe); fig.insertBefore(shoes[p.front], robe);

  // dishdasha: shoulder to just above the ankles; the hem follows the two ankles so it swings with the stride
  const a0 = p.feet[0].ankle, a1 = p.feet[1].ankle;
  const fwd = Math.max(a0[0], a1[0]), back = Math.min(a0[0], a1[0]);
  const sway = hem.step((fwd + back) / 2 - 40, dt);
  const hemY = 113 + b * 0.3;
  const sh: Vec = [41, 41 + b];
  robe.setAttribute('d', `M${f(sh[0] - 6.5)} ${f(sh[1] + 1)} Q${f(sh[0] - 0.5)} ${f(sh[1] - 2.6)} ${f(sh[0] + 5.5)} ${f(sh[1] + 1)} L${f(47 + Math.max(0, fwd - 46) * 0.25)} ${f(78 + b)} Q${f(fwd - 1)} ${f(100 + b * 0.5)} ${f(fwd + 2.5)} ${f(hemY)} L${f(back - 2.5 + sway * 0.2)} ${f(hemY + 0.6)} Q${f(31 + sway * 0.3)} ${f(96 + b * 0.5)} ${f(33.6)} ${f(70 + b)}Z`);
  robeFold.setAttribute('d', `M${f(40 + sway * 0.15)} ${f(82 + b)} Q${f(40.5 + sway * 0.4)} ${f(98 + b * 0.5)} ${f((fwd + back) / 2 + sway * 0.3)} ${f(hemY - 1)}`);
  // the tassel (furakha) hangs from the collar and swings with the walk
  const acc = Math.cos(2 * Math.PI * phase * 2) * 2;
  const ta = swing.step(-acc, dt);
  const tc: Vec = [sh[0] + 3.4, sh[1] + 3.2];
  const te: Vec = [tc[0] + Math.sin(ta) * 13, tc[1] + Math.cos(ta) * 13];
  tassel.setAttribute('d', `M${pt(tc)} Q${f(tc[0] + Math.sin(ta) * 5 + 0.6)} ${f(tc[1] + 7)} ${pt(te)}`);
  tasselEnd.setAttribute('d', `M${f(te[0] - 1.1)} ${f(te[1] - 0.6)} L${f(te[0] + 1.1)} ${f(te[1] - 0.6)} L${f(te[0] + 0.6)} ${f(te[1] + 3.4)} L${f(te[0] - 0.6)} ${f(te[1] + 3.4)}Z`);

  // head and kumma (embroidered cap)
  const hc: Vec = [42.4, 31.4 + b];
  head.setAttribute('cx', f(hc[0])); head.setAttribute('cy', f(hc[1]));
  kumma.setAttribute('d', `M${f(hc[0] - 4.1)} ${f(hc[1] - 1.6)} Q${f(hc[0] - 4.3)} ${f(hc[1] - 6.8)} ${f(hc[0])} ${f(hc[1] - 7.2)} Q${f(hc[0] + 4.3)} ${f(hc[1] - 6.8)} ${f(hc[0] + 4.1)} ${f(hc[1] - 1.6)}Z`);
  kummaPattern.setAttribute('d', `M${f(hc[0] - 3.4)} ${f(hc[1] - 3)} L${f(hc[0] + 3.4)} ${f(hc[1] - 3)} M${f(hc[0] - 2)} ${f(hc[1] - 5.4)} l1 1.2 l1 -1.2 l1 1.2 l1 -1.2`);

  // arms swing opposite the legs inside wide sleeves
  const legSwing = (p.feet[0].ankle[0] - 40) / (walk.stride / 2);
  const farA = armSwing[0].step(-legSwing * 15, dt) * Math.PI / 180;
  const nearA = armSwing[1].step(legSwing * 13, dt) * Math.PI / 180;
  const shF: Vec = [sh[0] - 1, sh[1] + 2], shN: Vec = [sh[0] + 1.4, sh[1] + 2.4];
  const eF: Vec = [shF[0] + 17 * Math.sin(farA), shF[1] + 17 * Math.cos(farA)];
  farArm.draw([shF, eF, [eF[0] + 15.5 * Math.sin(farA + 0.25), eF[1] + 15.5 * Math.cos(farA + 0.25)]], [0.2, 0.5]);
  const eN: Vec = [shN[0] + 17 * Math.sin(nearA), shN[1] + 17 * Math.cos(nearA)];
  const hN: Vec = [eN[0] + 15.5 * Math.sin(nearA + 0.15), eN[1] + 15.5 * Math.cos(nearA + 0.15)];
  nearArm.draw([shN, eN, hN], [0.2, 0.4]);
  const cuff: Vec = [eN[0] + 9 * Math.sin(nearA + 0.15), eN[1] + 9 * Math.cos(nearA + 0.15)];
  sleeve.setAttribute('d', `M${f(shN[0] - 3)} ${f(shN[1] - 1)} Q${f(shN[0] + 3.5)} ${f(shN[1] - 1.5)} ${f(shN[0] + 3.6)} ${f(shN[1] + 4)} L${f(cuff[0] + 3.2)} ${f(cuff[1])} L${f(cuff[0] - 3.2)} ${f(cuff[1] + 0.8)}Z`);
});
