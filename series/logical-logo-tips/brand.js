// @logical_logo_ · Logo Design Tips series — shared brand layer (watermark + episode label).
// Every episode imports this file, so the watermark and numbering stay identical across the series.
// Import from a film page:  import { brandLayer, episodeLabel } from '/series/logical-logo-tips/brand.js';

export const SERIES = await (await fetch('/series/logical-logo-tips/series.json')).json();

// Instagram multicolour glyph (gradient rounded square, outlined camera, lens, flash dot), drawn at size s with top-left x,y
export function igIcon(ctx, x, y, s) {
  ctx.save();
  const r = s * .28;
  const g = ctx.createRadialGradient(x + s * .28, y + s * 1.08, 0, x + s * .28, y + s * 1.08, s * 1.35);
  g.addColorStop(0, '#FFD776'); g.addColorStop(.18, '#F9B04B'); g.addColorStop(.42, '#F1484F');
  g.addColorStop(.68, '#D3207E'); g.addColorStop(1, '#8A3AB9');
  ctx.fillStyle = g; ctx.beginPath(); ctx.roundRect(x, y, s, s, r); ctx.fill();
  const g2 = ctx.createLinearGradient(x, y, x + s * .5, y + s * .5);       // blue-violet glow, top-left corner
  g2.addColorStop(0, 'rgba(79,91,213,.85)'); g2.addColorStop(1, 'rgba(79,91,213,0)');
  ctx.fillStyle = g2; ctx.beginPath(); ctx.roundRect(x, y, s, s, r); ctx.fill();
  ctx.strokeStyle = '#FFFFFF'; ctx.lineWidth = s * .085;
  const p = s * .2, q = s - 2 * p;
  ctx.beginPath(); ctx.roundRect(x + p, y + p, q, q, q * .3); ctx.stroke();
  ctx.beginPath(); ctx.arc(x + s / 2, y + s / 2, q * .26, 0, Math.PI * 2); ctx.stroke();
  ctx.fillStyle = '#FFFFFF'; ctx.beginPath(); ctx.arc(x + s * .7, y + s * .3, s * .055, 0, Math.PI * 2); ctx.fill();
  ctx.restore();
}

// Watermark: icon + handle, top centre, constant through the whole film (no animation), inside the 1080×1920 safe area
export function brandLayer(ctx, W, opts = {}) {
  const wm = SERIES.watermark, cy = wm.center_y, s = 38;
  ctx.save();
  ctx.globalAlpha = wm.opacity;
  ctx.font = '600 27px "Inter"'; ctx.letterSpacing = '-0.3px';
  const tw = ctx.measureText(wm.text).width, gap = 11, total = s + gap + tw, x0 = Math.round(W / 2 - total / 2);
  igIcon(ctx, x0, cy - s / 2, s);
  ctx.fillStyle = opts.theme === 'dark' ? '#F5F4F0' : '#151515'; ctx.textBaseline = 'middle'; ctx.fillText(wm.text, x0 + s + gap, cy + 1);
  ctx.restore();
}

// Episode label text for this film, e.g. "LOGO DESIGN TIPS · 01/10" (from the film's episode.json)
export async function episodeLabel(filmBase = '') {
  const e = await (await fetch(filmBase + 'episode.json')).json();
  return e.label;
}
