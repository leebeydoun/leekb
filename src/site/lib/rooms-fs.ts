import { existsSync, readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { stripOrder } from "./content-order";

// Each room stays hidden (no routes, no links) until content/ holds a page for it: Guides
// until there is a guide, Blog and Projects until their folder has a page. Read once at build
// or dev-server start, so adding the first post or guide needs a restart.
// (from the project root: once bundled, this file no longer sits next to content/)
const contentDir = join(process.cwd(), "content");

function hasPages(folder: string) {
  try {
    return readdirSync(join(contentDir, folder), { recursive: true }).some(
      (file) => String(file).endsWith(".mdx"),
    );
  } catch {
    return false;
  }
}

/** a folder's entries in reading order: its meta.json "pages", else its files sorted by name */
function entries(dir: string): string[] {
  const meta = join(dir, "meta.json");
  if (existsSync(meta)) {
    const pages = (
      JSON.parse(readFileSync(meta, "utf8")) as { pages?: string[] }
    ).pages;
    if (pages) return pages.filter((page) => !page.startsWith("---"));
  }
  return readdirSync(dir)
    .filter((name) => name !== "meta.json")
    .map((name) => name.replace(/\.mdx$/, ""))
    .sort();
}

const isDir = (path: string) =>
  existsSync(path) && statSync(path).isDirectory();

/**
 * Where the Guides room starts: the first lesson of the first guide (its first page, going
 * into folders), as a URL without the order prefixes; null while there is no guide yet.
 */
function firstLesson(): string | null {
  if (!isDir(contentDir)) return null;
  const guide = entries(contentDir).find(
    (name) =>
      !["blog", "projects"].includes(name) && isDir(join(contentDir, name)),
  );
  if (!guide) return null;
  const path = [guide];
  for (;;) {
    const dir = join(contentDir, ...path);
    const next = entries(dir).find(
      (name) => isDir(join(dir, name)) || existsSync(join(dir, `${name}.mdx`)),
    );
    if (!next) return null;
    path.push(next);
    if (!isDir(join(dir, next))) break;
  }
  return "/" + path.map(stripOrder).join("/");
}

export const rooms = {
  guides: firstLesson(),
  blog: hasPages("blog"),
  projects: hasPages("projects"),
};
