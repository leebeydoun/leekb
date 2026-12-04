/**
 * The Python guide's directives:
 *
 * Block:      ::::exercise{#id file="01-getting-started/ex01_greeting"}     (an exercise whose code
 *             is in exercises/python/chapters, see exerciseFromFolder; an exercise without a file
 *             is the site's ordinary exercise block)
 */

import type { Node, PhrasingContent, RootContent } from "mdast";
import type { MdxJsxFlowElement } from "mdast-util-mdx-jsx";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import {
  element,
  fail,
  splitLabel,
  type ContentExtensions,
  type File,
} from "../../site/lib/directive-kit";

const EXERCISES = join(process.cwd(), "exercises", "python");

// an exercise whose code lives in the downloadable folder, e.g. file="01-getting-started/ex01_greeting":
// the page says which file to open and how to check it, and the solution shows the solution file,
// read here so the code on the page is never a hand-made copy. scripts/check-python.mjs runs it.
function exerciseFromFolder(
  path: string,
  children: RootContent[],
  file: File,
  node: Node,
): RootContent[] {
  // a chapter exercise is "01-getting-started/ex01_greeting"; a project stage is
  // "projects/budget-calculator/stage1_totals"
  const parts = path.split("/");
  const isProject = parts[0] === "projects";
  const [chapter, name, ...rest] = isProject ? parts.slice(1) : parts;
  if (!chapter || !name || rest.length)
    fail(
      file,
      node,
      `file="${path}" should look like "01-getting-started/ex01_greeting" or "projects/budget-calculator/stage1_totals"`,
    );
  const base = isProject ? `projects/${chapter}` : `chapters/${chapter}`;
  const read = (folder: string, fileName: string) => {
    try {
      return readFileSync(join(EXERCISES, base, folder, fileName), "utf8");
    } catch {
      fail(
        file,
        node,
        `Missing ${join("exercises/python", base, folder, fileName)}`,
      );
    }
  };
  read("exercises", `${name}.py`);
  read("tests", `test_${name}.py`);
  // the solution file's opening docstring repeats the task, so the page leaves it out
  const solution = read("solutions", `${name}.py`)
    .replace(/^"""[\s\S]*?"""\s*/, "")
    .trimEnd();

  // the checker takes a chapter's number, or a project's folder name
  const target = isProject ? chapter : chapter.split("-")[0];
  const code = (value: string): PhrasingContent => ({
    type: "inlineCode",
    value,
  });
  const where: RootContent = {
    type: "paragraph",
    children: [
      { type: "text", value: "Open " },
      code(`${base}/exercises/${name}.py`),
      {
        type: "text",
        value: " in the exercises folder. When you're done, check it with ",
      },
      code(`uv run check.py ${target}`),
      { type: "text", value: "." },
    ],
  };
  const listing: RootContent = {
    type: "code",
    lang: "python",
    meta: `title="solutions/${name}.py"`,
    value: solution,
  };

  // put the solution file at the top of the :::solution block, before its explanation
  const solutionBlock = children.find(
    (child): child is MdxJsxFlowElement =>
      child.type === "mdxJsxFlowElement" && child.name === "Solution",
  );
  if (!solutionBlock)
    fail(
      file,
      node,
      "An exercise with a file needs a :::solution explaining it",
    );
  solutionBlock.children = [listing, ...solutionBlock.children];
  // the task, then where to find the file, then the solution
  const task = children.filter((child) => child !== solutionBlock);
  return [...task, where, solutionBlock];
}

export const pythonDirectives: ContentExtensions = {
  directives: {
    exercise: (node, file) => {
      const a = node.attributes ?? {};
      if (node.type !== "containerDirective" || !a.file) return undefined;
      const { label, children } = splitLabel(node);
      return element(
        "mdxJsxFlowElement",
        "Exercise",
        { id: a.id ?? undefined, title: label },
        exerciseFromFolder(a.file, children, file, node),
      );
    },
  },
};
