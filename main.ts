// Entry program for the make.fun news-image-20261204 bounty (full-day edition).
// The frontpage itself is rendered deterministically by tools/make_image.py
// into entry.png; this program verifies the PNG and copies it to the output
// directory (/output, or $MAKEFUN_OUTPUT_DIR when set). No network access.
import { copyFileSync, readFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");

const bytes = readFileSync(src);
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < PNG_MAGIC.length; i++) {
  if (bytes[i] !== PNG_MAGIC[i]) {
    throw new Error("entry.png is not a PNG file");
  }
}
if (bytes.length > 1024 * 1024) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log(`entry.png (${bytes.length} bytes) written to ${outDir}`);
