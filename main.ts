// Entry program for make.fun news-image-20261204 (v3).
// Copies the pre-rendered frontpage image to the output directory.
// The image itself is generated deterministically by tools/make_image.py
// (Pillow, no network); this program only delivers the finished file.
// Runs under Node 22 (the runtime main.ts selects in this kit).

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

if (!existsSync(src)) {
  throw new Error("entry.png not found next to main.ts");
}
const head = readFileSync(src).subarray(0, 4);
const isPng = head[0] === 0x89 && head[1] === 0x50 && head[2] === 0x4e && head[3] === 0x47;
if (!isPng) {
  throw new Error("entry.png does not start with PNG magic bytes");
}
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);
const size = statSync(dst).size;
if (size === 0) {
  throw new Error("copied entry.png is empty");
}
console.log(`wrote ${dst} (${size} bytes)`);
