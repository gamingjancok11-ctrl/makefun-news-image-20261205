// news-image-20261205 entry (Node 22, standard library only).
// The picture is entry.png beside this file, rendered deterministically by
// render.py; this program copies it to /output/entry.png and warns on
// stderr if it ever drifts past the gate limits (1 MiB, 1024x1024).
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const dest = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(source, dest);

const bytes = statSync(source).size;
const head = readFileSync(source).subarray(0, 24);
const isPng = head.length >= 24 && head[0] === 0x89 && head[1] === 0x50;
if (!isPng) {
  console.error('main.ts: entry.png is not a PNG');
} else {
  const width = head.readUInt32BE(16);
  const height = head.readUInt32BE(20);
  if (bytes > 1048576) console.error(`main.ts: entry.png is ${bytes} bytes (max 1048576)`);
  if (width > 1024 || height > 1024) {
    console.error(`main.ts: entry.png is ${width}x${height} pixels (max 1024x1024)`);
  }
}
