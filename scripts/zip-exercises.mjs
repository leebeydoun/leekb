// Packs exercises/python into public/downloads/python-exercises.zip, the folder readers download.
// The zip holds one folder, python-exercises/, without the virtual environment or caches that uv
// and Python create while the exercises are being checked.

import { spawnSync } from "node:child_process";
import { cpSync, mkdirSync, mkdtempSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { basename, join } from "node:path";

const ROOT = process.cwd();
const SOURCE = join(ROOT, "exercises", "python");
const OUT = join(ROOT, "public", "downloads", "python-exercises.zip");
const SKIP = new Set([".venv", "__pycache__", ".pytest_cache", ".DS_Store"]);

const staging = mkdtempSync(join(tmpdir(), "python-exercises-"));
cpSync(SOURCE, join(staging, "python-exercises"), {
  recursive: true,
  filter: (path) => !SKIP.has(basename(path)),
});
mkdirSync(join(ROOT, "public", "downloads"), { recursive: true });
rmSync(OUT, { force: true });
// -X leaves out file owners and extra timestamps, so the zip doesn't depend on this machine
const zipped = spawnSync("zip", ["-r", "-q", "-X", OUT, "python-exercises"], {
  cwd: staging,
  stdio: "inherit",
});
rmSync(staging, { recursive: true, force: true });
if (zipped.status !== 0) process.exit(zipped.status ?? 1);
console.log(`Wrote ${OUT}`);
