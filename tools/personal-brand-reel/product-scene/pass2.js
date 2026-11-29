// pass 2: full-frame PNG scene over pass1 (no captions), its SFX into the audio, then captions on top
const fs = require('fs'); const { execFileSync } = require('child_process');
const [, , NAME, scene, A, OUT] = process.argv; const at = +A;
const SFX = 'D:/why habibi/_style_kit/sfx/', CLICK = 'D:/codebyabdullah_assets/workspace/edit_paper/click.wav';
const SFX2 = { whoosh2: [SFX + 'whoosh_fast.wav', -21], swoosh: [SFX + 'swoosh_in.wav', -21], pop: [SFX + 'pop.wav', -19], bell: [SFX + 'bell.wav', -23], click: [CLICK, -16] };
const M = JSON.parse(fs.readFileSync(`anim/f_${scene}/events.json`, 'utf8'));
const args = ['-y', '-i', `${NAME}/qyas_pass1.mp4`, '-itsoffset', at.toFixed(3), '-i', `anim/${scene}.mov`]  // qtrle mov + itsoffset: the PNG-sequence/setpts route dropped the tail;
const fc = [`[1:v]format=rgba[sc]`, `[0:v][sc]overlay=0:0:eof_action=pass:enable='between(t,${at.toFixed(3)},${(at + M.d).toFixed(3)})'[ov]`, `[ov]ass=${NAME}/captions.ass:fontsdir=D\\\\:/codebyabdullah_assets/workspace/edit/fonts:shaping=complex,format=yuv420p[vout]`];
const lab = ['[0:a]']; M.ev.forEach(([t, ty], i) => { const [f, g] = SFX2[ty]; args.push('-i', f);
  fc.push(`[${i + 2}:a]aformat=sample_fmts=fltp:sample_rates=48000:channel_layouts=stereo,volume=${g + 2}dB,adelay=${Math.round((at + t) * 1000)}:all=1[f${i}]`); lab.push(`[f${i}]`); });
fc.push(`${lab.join('')}amix=inputs=${lab.length}:normalize=0:duration=first,alimiter=limit=0.89:level=false[aout]`);
fs.writeFileSync(`${NAME}/filter2.txt`, fc.join(';\n'));
args.push('-filter_complex_script', `${NAME}/filter2.txt`, '-map', '[vout]', '-map', '[aout]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', '30', '-movflags', '+faststart', '-c:a', 'aac', '-b:a', '192k', OUT);
execFileSync('ffmpeg', args, { stdio: 'inherit' }); console.log('done', OUT);
