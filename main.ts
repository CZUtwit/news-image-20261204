// Entry program for make.fun news-image-20261204.
// Copies the pre-rendered frontpage image to the output directory.
// The image itself is generated deterministically by tools/make_image.py
// (Pillow, no network); this program only delivers the finished file.

const outDir = Deno.env.get("MAKEFUN_OUTPUT_DIR") ?? "/output";
const here = new URL(".", import.meta.url).pathname;

async function main(): Promise<void> {
  const src = `${here}entry.png`;
  const dst = `${outDir}/entry.png`;
  try {
    await Deno.mkdir(outDir, { recursive: true });
  } catch {
    // Output directory already exists or is provided by the harness.
  }
  const bytes = await Deno.readFile(src);
  if (bytes.length === 0) {
    throw new Error("entry.png is empty");
  }
  const isPng = bytes[0] === 0x89 && bytes[1] === 0x50 && bytes[2] === 0x4e;
  if (!isPng) {
    throw new Error("entry.png does not start with PNG magic bytes");
  }
  await Deno.writeFile(dst, bytes);
  console.log(`wrote ${dst} (${bytes.length} bytes)`);
}

await main();
