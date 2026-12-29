// node render.mjs <folder> <"a-b" atau "1,2,3"> [langkah] [kualitas]   |   VW=540 uji cepat, RESUME=1 melanjutkan, GPU=1 bila mesin punya kartu grafis
import fs from 'fs'; import path from 'path'; import { buka } from './peramban.mjs';
const [, , luar = 'frames', spek = '0-3839', lk = '1', mutu = '0.95'] = process.argv, AKHIR = 3839; fs.mkdirSync(luar, { recursive: true });
const daftar = spek.split(',').flatMap(p => { if (!p.includes('-')) return [+p]; const [a, b] = p.split('-').map(Number), o = []; for (let f = a; f <= Math.min(b, AKHIR); f += +lk) o.push(f); return o; }), sisa = daftar.filter(f => !(process.env.RESUME && fs.existsSync(path.join(luar, `f${String(f).padStart(4, '0')}.jpg`))));
const { pg, tutup } = await buka(`w=${process.env.VW || 1080}`), t1 = Date.now(); let n = 0;
for (const f of sisa) { const p = path.join(luar, `f${String(f).padStart(4, '0')}.jpg`), d = await pg.evaluate(([f, q]) => { window.renderFrame(f); return document.getElementById('c').toDataURL('image/jpeg', q); }, [f, +mutu]); fs.writeFileSync(p + '.tmp', Buffer.from(d.split(',')[1], 'base64')); fs.renameSync(p + '.tmp', p); if (++n % 20 === 0) console.log(`${n}/${sisa.length} frame, ${((Date.now() - t1) / n / 1000).toFixed(2)} dtk/frame`); }
console.log(`selesai ${n} frame, ${((Date.now() - t1) / Math.max(1, n) / 1000).toFixed(2)} dtk/frame`); await tutup();
