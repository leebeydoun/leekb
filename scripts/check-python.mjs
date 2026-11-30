// Checks the Python guide's code before the site builds, so a wrong answer fails the build instead
// of reaching a reader. Run with `pnpm check:python`; `pnpm build` runs it first.
//
// 1. Every exercise in exercises/python/chapters and exercises/python/projects has a page that uses
//    it, a solution and a test, and every `file=` on a page points at a real exercise.
// 2. Every starter file is valid Python, except debugging exercises (marked in their docstring),
//    which are broken on purpose.
// 3. Every solution passes its tests.
// 4. Every ```python run``` example on a page prints exactly what the ```text title="Output"``` block
//    after it says. Add title="hello.py" to name the file: it heads the block on the page and shows in error messages.
//    Add input="Ada\n36" to type answers to input(): they show in the output after each question, as
//    in a terminal.
//
// Pass folder names to check only those, as in `node scripts/check-python.mjs functions 09-functions`:
// pages and exercises whose path contains one of the names. The build always checks everything.

import { spawnSync } from "node:child_process";
import { existsSync, mkdtempSync, readFileSync, readdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, relative } from "node:path";

const ROOT = process.cwd();
const PROJECT = join(ROOT, "exercises", "python");
const CHAPTERS = join(PROJECT, "chapters");
const PROJECTS = join(PROJECT, "projects");
const SUPPORT = join(PROJECT, ".support");
const CONTENT = join(ROOT, "content", "python");

/** @type {string[]} */
const problems = [];
const problem = (/** @type {string} */ message) => problems.push(message);

/**
 * @param {string} dir
 * @param {(name: string) => boolean} test
 */
function files(dir, test) {
  if (!existsSync(dir)) return [];
  return readdirSync(dir, { recursive: true, withFileTypes: true })
    .filter((entry) => entry.isFile() && test(entry.name))
    .map((entry) => join(entry.parentPath, entry.name));
}

// run Python 3.15 through uv, from the exercises project so the version matches what readers use
/**
 * @param {string[]} args
 * @param {import("node:child_process").SpawnSyncOptions} options
 */
function python(args, options = {}) {
  return spawnSync("uv", ["run", "--quiet", "--project", PROJECT, "python", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHON_COLORS: "0", NO_COLOR: "1" },
    ...options,
  });
}

const only = process.argv.slice(2);
const wanted = (/** @type {string} */ path) => !only.length || only.some((name) => path.includes(name));

// 1. pages and exercise files match up
const pages = files(CONTENT, (name) => name.endsWith(".mdx")).filter((page) =>
  wanted(relative(ROOT, page)),
);
const used = new Map();
for (const page of pages) {
  for (const [, path] of readFileSync(page, "utf8").matchAll(/::::exercise\{[^}]*file="([^"]+)"/g)) {
    if (used.has(path)) problem(`${path} is used on two pages: ${used.get(path)} and ${page}`);
    used.set(path, relative(ROOT, page));
  }
}
// <chapter>/exercises/<name>.py, the starters readers edit, in chapters/ and projects/. A chapter
// exercise's key is "01-getting-started/ex01_greeting"; a project's is "projects/<project>/<name>".
/** @type {{ starter: string, key: string, folder: string, base: string }[]} */
const exercises = [];
for (const [root, prefix] of /** @type {[string, string][]} */ ([[CHAPTERS, ""], [PROJECTS, "projects/"]])) {
  for (const starter of files(root, (name) => name.endsWith(".py"))) {
    const [group = "", kind, base = "", ...rest] = relative(root, starter).split("/");
    // exercises are exNN_name.py in a chapter and stageN_name.py in a project; any other file
    // there is a helper module the exercises import
    if (kind !== "exercises" || rest.length || !/^(ex\d+|stage\d+)_\w+\.py$/.test(base)) continue;
    exercises.push({
      starter,
      key: `${prefix}${group}/${base.replace(/\.py$/, "")}`,
      folder: join(root, group),
      base,
    });
  }
}
const allExercises = exercises.slice();
exercises.splice(0, exercises.length, ...exercises.filter((exercise) => wanted(exercise.key)));
for (const { starter, key, folder, base } of exercises) {
  if (!used.has(key)) problem(`${key} has no ::::exercise{file="${key}"} on any page`);
  if (!existsSync(join(folder, "solutions", base))) problem(`${key} has no solution`);
  if (!existsSync(join(folder, "tests", `test_${base}`))) problem(`${key} has no test`);

  // 2. starters are valid Python unless broken on purpose
  if (!/^"""[^\n]*\(debugging exercise\)/.test(readFileSync(starter, "utf8"))) {
    const compiled = python(["-m", "py_compile", starter]);
    if (compiled.status !== 0) problem(`${key} starter is not valid Python:\n${compiled.stderr}`);
  }
}
for (const [key, page] of used) {
  if (!allExercises.some((exercise) => exercise.key === key))
    problem(`${page} uses file="${key}", but there is no such exercise`);
}

// 3. every solution passes its tests
if (exercises.length) {
  const tests = spawnSync(
    "uv",
    [
      "run",
      "--quiet",
      "--project",
      PROJECT,
      "pytest",
      "--solutions",
      "-q",
      "--no-header",
      ...new Set(exercises.map((exercise) => relative(PROJECT, join(exercise.folder, "tests")))),
    ],
    { cwd: PROJECT, encoding: "utf8" },
  );
  if (tests.status !== 0) problem(`Some solutions fail their tests:\n${tests.stdout}${tests.stderr}`);
}

// 4. page examples print what the page says. Paths in error messages depend on where the file is,
// so only the file name is compared: File "/Users/sam/hello.py" and File "/tmp/x/hello.py" match.
// A frame inside Python's own library (a path through lib/python3.x) is compared as a placeholder,
// because its line numbers and code change between releases of the same Python version.
const sameFileNames = (/** @type {string} */ text) =>
  text
    .replace(/^ {2}File "[^"]*[/\\]lib[/\\]python[^"]*", line \d+, in .*\n(?: {4}.*\n)*/gm, "  (library frame)\n")
    .replace(/File "[^"]*?([^/\\"]+\.py)"/g, 'File "$1"')
    .replace(/[ \t]+$/gm, "")
    .trimEnd();
// a "predict the output" exercise shows the code in the exercise and the output in its solution, so
// a :::solution line may sit between the two blocks
const EXAMPLE =
  /```python run(?: title="([^"]+)")?(?: input="([^"]*)")?\n([\s\S]*?)```\s*(?::::solution\s*)?```text title="Output"\n([\s\S]*?)```/g;
let examples = 0;
for (const page of pages) {
  const text = readFileSync(page, "utf8");
  for (const match of text.matchAll(EXAMPLE)) {
    const [, name = "example.py", typed = "", code, expected] = match;
    const line = text.slice(0, match.index).split("\n").length;
    const dir = mkdtempSync(join(tmpdir(), "python-example-"));
    writeFileSync(join(dir, name), code ?? "");
    // the reader's terminal shows printed lines and error messages together, in order
    const result = spawnSync("sh", ["-c", `uv run --quiet --project "${PROJECT}" python "${name}" 2>&1`], {
      cwd: dir,
      encoding: "utf8",
      input: typed ? `${typed.replaceAll("\\n", "\n")}\n` : "",
      env: {
        ...process.env,
        PYTHON_COLORS: "0",
        NO_COLOR: "1",
        PYTHON_EXERCISES_ECHO: "1",
        PYTHONPATH: SUPPORT,
      },
    });
    rmSync(dir, { recursive: true, force: true });
    examples++;
    if (sameFileNames(result.stdout) !== sameFileNames(expected ?? ""))
      problem(
        `${relative(ROOT, page)}:${line}: the example prints\n${result.stdout}\nbut the page says\n${expected}`,
      );
  }
  // a run block with no output block after it would silently go unchecked
  const runs = text.match(/```python run/g)?.length ?? 0;
  const checked = [...text.matchAll(EXAMPLE)].length;
  if (runs !== checked)
    problem(`${relative(ROOT, page)}: every \`\`\`python run block needs a \`\`\`text title="Output" block right after it`);
}

if (problems.length) {
  console.error(`Python check failed:\n\n${problems.join("\n\n")}`);
  process.exit(1);
}
console.log(
  `Python check passed: ${exercises.length} exercises, ${examples} page examples.`,
);
