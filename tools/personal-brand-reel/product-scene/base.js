// shared helpers for the hook gags. Each page defines window.render(t) and window.EV = [[t, sfxType], ...]
const cl = (x, a, b) => Math.max(a, Math.min(b, x)), pr = (t, a, b) => cl((t - a) / (b - a), 0, 1);
const back = x => { const c = 1.9; return x <= 0 ? 0 : 1 + (c + 1) * Math.pow(x - 1, 3) + c * Math.pow(x - 1, 2); };
const easeOut = x => 1 - Math.pow(1 - x, 3);
const $ = id => document.getElementById(id);
// pop-in: scale from 0 with overshoot, returns [scale, opacity]
const popIn = (t, at, d = 0.32) => { const k = pr(t, at, at + d); return [back(k), Math.min(1, k * 3)]; };
// drop from above with a bounce landing
const drop = (t, at, h = 260, d = 0.38) => { const k = pr(t, at, at + d); const y = k < 1 ? -h * Math.pow(1 - easeOut(k), 1) : 0; const sq = k >= 1 ? Math.exp(-(t - at - d) * 14) * Math.sin((t - at - d) * 40) * 0.06 : 0; return { y, sx: 1 + sq, sy: 1 - sq, o: Math.min(1, k * 4) }; };
const fadeOut = (t, a, b) => 1 - pr(t, a, b);
const shake = (t, a, b, amp = 10) => (t >= a && t < b) ? [Math.sin(t * 90) * amp * (1 - pr(t, a, b)), Math.cos(t * 77) * amp * 0.6 * (1 - pr(t, a, b))] : [0, 0];
