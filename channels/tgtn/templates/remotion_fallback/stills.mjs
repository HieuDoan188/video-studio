// node stills.mjs Short 0,90,300 outdir  -> ảnh PNG từng frame (một lần bundle)
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import path from "path";
const [id, frames, out] = process.argv.slice(2);
const exe = process.env.CHROME || "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const serveUrl = await bundle({ entryPoint: path.resolve("src/index.ts") });
const comp = await selectComposition({ serveUrl, id, browserExecutable: exe });
for (const fr of frames.split(",").map(Number)) {
  await renderStill({ composition: comp, serveUrl, frame: fr, output: `${out}/${id}_${String(fr).padStart(5, "0")}.png`, browserExecutable: exe, scale: 0.5 });
  console.log("still", fr);
}
