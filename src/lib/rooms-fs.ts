import { readdirSync } from "node:fs";
import { join } from "node:path";

// Blog and Projects stay hidden (no routes, no links) until their folder in content/ holds a
// page. Read once at build or dev-server start, so adding the first post needs a restart.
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

export const rooms = {
  blog: hasPages("blog"),
  projects: hasPages("projects"),
};
