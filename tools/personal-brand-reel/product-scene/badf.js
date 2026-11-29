const { execFileSync } = require('child_process'); const dir = process.argv[2];
const b = execFileSync('ffmpeg', ['-v', 'error', '-framerate', '30', '-i', dir + '/f%04d.png', '-vf', 'scale=36:64:flags=area,format=gray', '-f', 'rawvideo', '-'], { maxBuffer: 1e9 });
const S = 36 * 64, N = b.length / S, d = (i, j) => { let s = 0; for (let k = 0; k < S; k++) s += Math.abs(b[i * S + k] - b[j * S + k]); return s / S; };
const bad = []; for (let i = 1; i < N - 1; i++) { const a = d(i, i - 1), c = d(i, i + 1), n = d(i - 1, i + 1); if (a > 6 && c > 6 && a > 2.5 * n + 2 && c > 2.5 * n + 2) bad.push(i); }
console.log(bad.join(','));
