import opentype from 'opentype.js';
import fs from 'fs';
const buf = fs.readFileSync('node_modules/@fontsource/inter-tight/files/inter-tight-latin-400-normal.woff');
const font = opentype.parse(buf.buffer.slice(buf.byteOffset, buf.byteOffset + buf.byteLength));
const size = 200, text = 'Architecture Lines';
const paths = font.getPaths(text, 0, 200, size, { kerning: true });
let minX=1e9,minY=1e9,maxX=-1e9,maxY=-1e9;
const out = [];
for (const p of paths) {
  const bb = p.getBoundingBox(); const d = p.toPathData(2);
  if (!d) continue;
  minX=Math.min(minX,bb.x1);minY=Math.min(minY,bb.y1);maxX=Math.max(maxX,bb.x2);maxY=Math.max(maxY,bb.y2);
  out.push({ d, x: bb.x1 });
}
fs.writeFileSync('glyphs.json', JSON.stringify({ vb: [Math.floor(minX-6), Math.floor(minY-6), Math.ceil(maxX-minX+12), Math.ceil(maxY-minY+12)], glyphs: out }));
console.log(out.length, minX, minY, maxX, maxY);
