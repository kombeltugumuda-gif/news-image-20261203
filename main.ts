// news-image-20261203 v2 entry program.
// The front page is rendered at build time (compose.py) into entry.png;
// this program only places that exact file at $MAKEFUN_OUTPUT_DIR/entry.png
// and verifies it against the competition gate: PNG or JPEG, at most
// 1 MiB, at most 1024x1024. Node 22, standard library only. It runs
// twice in grading, so the two runs must be byte-identical: a plain copy
// of a fixed file always is, and we check it rather than assume it.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const srcBytes = readFileSync(source);
const outBytes = readFileSync(target);
if (!srcBytes.equals(outBytes)) {
  console.error("entry.png FAIL: copied bytes differ from entry.png");
  process.exit(1);
}

const size = statSync(target).size;
const head = readFileSync(target);
const png = head.length > 24 && head[0] === 0x89 && head[1] === 0x50 &&
  head[2] === 0x4e && head[3] === 0x47;
const jpeg = head.length > 2 && head[0] === 0xff && head[1] === 0xd8;
const width = png ? head.readUInt32BE(16) : 0;
const height = png ? head.readUInt32BE(20) : 0;
const kind = png ? "PNG" : jpeg ? "JPEG" : "unknown";
const fitsSize = size <= 1048576;
const fitsDims = width > 0 && width <= 1024 && height > 0 && height <= 1024;
const knownType = png || jpeg;

if (fitsSize && fitsDims && knownType) {
  console.log(`entry.png OK: ${size} bytes, ${width}x${height}, ${kind}`);
} else {
  console.error(
    `entry.png FAIL: ${size} bytes, ${width}x${height}, type=${kind} ` +
    `(size<=1048576: ${fitsSize}, dims<=1024x1024: ${fitsDims}, ` +
    `known type: ${knownType})`,
  );
  process.exit(1);
}
