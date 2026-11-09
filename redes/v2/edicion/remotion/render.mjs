import {bundle} from "@remotion/bundler";
import {renderMedia, selectComposition} from "@remotion/renderer";
import path from "path";
const ids = process.argv.slice(2);
const entry = path.resolve("src/index.ts");
const serveUrl = await bundle({entryPoint: entry, publicDir: path.resolve("public")});
for (const id of ids) {
  const composition = await selectComposition({serveUrl, id, browserExecutable: "/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell"});
  await renderMedia({composition, serveUrl, codec: "h264", crf: 22, outputLocation: `out/${id}.mp4`, browserExecutable: "/opt/pw-browsers/chromium_headless_shell-1194/chrome-linux/headless_shell", chromiumOptions: {gl: "swiftshader", args: ["--no-sandbox"]}, concurrency: 4});
  console.log("ok", id);
}
