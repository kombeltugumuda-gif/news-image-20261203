// Entry program for news-image-20261203: copies the pre-built front page
// (entry.png, 1024x1024, under 1 MiB) to $MAKEFUN_OUTPUT_DIR/entry.png
// and prints a gate-limit check. Node 22, standard library only.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const out = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, out);

// The two runs the grader performs must produce identical bytes, so the
// program itself refuses to report success if the copy differs at all.
const srcBytes = readFileSync(src);
const outBytes = readFileSync(out);
if (!srcBytes.equals(outBytes)) {
  console.error("entry.png FAIL: output copy differs from source");
  process.exit(1);
}

const bytes = statSync(out).size;
const buf = readFileSync(out);
const isPng = buf.length > 24 && buf[0] === 0x89 && buf[1] === 0x50 &&
  buf[2] === 0x4e && buf[3] === 0x47;
const isJpeg = buf.length > 2 && buf[0] === 0xff && buf[1] === 0xd8;
let width = 0;
let height = 0;
if (isPng) {
  width = buf.readUInt32BE(16);
  height = buf.readUInt32BE(20);
}
const okSize = bytes <= 1048576;
const okDims = width > 0 && width <= 1024 && height > 0 && height <= 1024;
const okType = isPng || isJpeg;
if (okSize && okDims && okType) {
  console.log(
    `entry.png OK: ${bytes} bytes, ${width}x${height}, ` +
    `${isPng ? "PNG" : "JPEG"}, within the gate limits`,
  );
} else {
  console.error(
    `entry.png FAIL: ${bytes} bytes, ${width}x${height}, ` +
    `type=${isPng ? "PNG" : isJpeg ? "JPEG" : "unknown"} ` +
    `(size<=1048576: ${okSize}, dims<=1024x1024: ${okDims}, known type: ${okType})`,
  );
  process.exit(1);
}
