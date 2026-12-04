/**
 * Turns markdown directives (from remark-directive) into the site's components, so content files
 * need no JSX or imports. Runs before remark-statements, which numbers the statements it creates.
 *
 * Blocks:     :::definition[Title]{#id} ... :::     (any statement kind, also proof and solution)
 *             :::proof{source="https://en.wikipedia.org/wiki/..."} ... :::     (source required)
 *             :::accordion[Title] ... :::
 * One line:   ::download{src="python-exercises.zip" label="..."}     (a file in public/downloads)
 *             ::quiz{src="numbers"}     (questions from public/quizzes/numbers.json, checked here)
 *             ::see-also{src="https://en.wikipedia.org/wiki/..."}     (a source for an unproved
 *             statement, placed inside it)
 * Inline:     :ref{#id} or :ref[custom text]{#id}, or :ref{#numbers/id} for another guide
 *
 * Guides add their own directives and fences (src/guides/<guide>/directives.ts), passed in as
 * ContentExtensions; a guide's handler is tried before the site's own.
 *
 * A block must have blank lines after its opening line and before its closing `:::`, otherwise
 * Prettier joins the lines and breaks it. A block nested inside another needs one colon fewer than
 * its parent, e.g. `:::solution` inside `::::exercise`.
 */

import type { Node, Parent, RootContent } from "mdast";
import { readFileSync } from "node:fs";
import { join } from "node:path";
import katex from "katex";
import { STATEMENT_KINDS } from "./remark-statements";
import {
  element,
  fail,
  splitLabel,
  type ContentExtensions,
  type Directive,
  type File,
} from "./directive-kit";

// container directive name -> component name, e.g. definition -> Definition
const blocks = new Map<string, string>([
  ...STATEMENT_KINDS.map((kind) => [kind.toLowerCase(), kind] as const),
  ["proof", "Proof"],
  ["solution", "Solution"],
]);

const MAX_STARS = 4;
const REF = /:ref(?:\[[^\]]*\])?\{#([\w/-]+)\}/g;
const MATH = /\$\$([\s\S]+?)\$\$/g;

// read a quiz file and check it, so a mistake fails the build rather than showing up in the browser;
// returns the statement ids its text links to, for remark-statements to check and label
function checkQuiz(src: string, file: File, node: Node) {
  const path = join(process.cwd(), "public", "quizzes", `${src}.json`);
  let data: unknown;
  try {
    data = JSON.parse(readFileSync(path, "utf8"));
  } catch (error) {
    fail(
      file,
      node,
      `Could not read quiz ${path}: ${(error as Error).message}`,
    );
  }
  const quiz = data as { title?: unknown; questions?: unknown };
  if (typeof quiz.title !== "string")
    fail(file, node, `${path} needs a "title"`);
  if (!Array.isArray(quiz.questions) || quiz.questions.length === 0)
    fail(file, node, `${path} needs a non-empty "questions" list`);

  const ids = new Set<string>();
  const refs = new Set<string>();
  for (const [i, raw] of quiz.questions.entries()) {
    const q = raw as Record<string, unknown>;
    const where = `${path}, question ${i + 1}${typeof q.id === "string" ? ` (${q.id})` : ""}`;
    const problem: (message: string) => never = (message) =>
      fail(file, node, `${where}: ${message}`);

    if (typeof q.id !== "string" || !/^[a-z0-9-]+$/.test(q.id))
      problem(`"id" must be lowercase letters, digits and dashes`);
    if (ids.has(q.id)) problem(`duplicate id`);
    ids.add(q.id);
    if (
      !Number.isInteger(q.stars) ||
      (q.stars as number) < 1 ||
      (q.stars as number) > MAX_STARS
    )
      problem(`"stars" must be a whole number from 1 to ${MAX_STARS}`);
    if (
      !Array.isArray(q.options) ||
      q.options.length < 2 ||
      q.options.some((o) => typeof o !== "string")
    )
      problem(`"options" must be a list of at least two strings`);
    if (
      !Number.isInteger(q.answer) ||
      (q.answer as number) < 0 ||
      (q.answer as number) >= q.options.length
    )
      problem(`"answer" must be the index (from 0) of the correct option`);

    if (typeof q.question !== "string") problem(`"question" must be text`);
    if (typeof q.explanation !== "string")
      problem(`"explanation" must be text`);
    if (q.topic !== undefined && typeof q.topic !== "string")
      problem(`"topic" must be text`);

    // options are buttons, and a link inside a button is not allowed
    if (
      q.options.some(
        (option) => option.includes(":ref") || option.includes("](#"),
      )
    )
      problem(
        `options cannot contain links; put them in the explanation instead`,
      );

    for (const text of [
      q.question,
      q.explanation,
      q.topic ?? "",
      ...q.options,
    ]) {
      for (const [, tex] of text.matchAll(MATH)) {
        try {
          katex.renderToString(tex!, { throwOnError: true });
        } catch (error) {
          problem(`bad maths $$${tex}$$: ${(error as Error).message}`);
        }
      }
      for (const [, id] of text.matchAll(REF)) refs.add(id!);
    }
  }
  return [...refs];
}

// sites a proof can cite, by host, so the link reads e.g. "Wikipedia: Euclidean division"
const SOURCE_SITES: Record<string, string> = {
  "en.wikipedia.org": "Wikipedia",
  "proofwiki.org": "ProofWiki",
  "mathworld.wolfram.com": "MathWorld",
  "brilliant.org": "Brilliant",
  "www.khanacademy.org": "Khan Academy",
  "math.libretexts.org": "LibreTexts",
  "artofproblemsolving.com": "Art of Problem Solving",
  "www.mathsisfun.com": "Maths Is Fun",
  "www.cut-the-knot.org": "Cut the Knot",
  "nrich.maths.org": "NRICH",
  "www.bbc.co.uk": "BBC Bitesize",
  "openstax.org": "OpenStax",
  "en.wikibooks.org": "Wikibooks",
  "www.purplemath.com": "Purplemath",
  "betterexplained.com": "BetterExplained",
  "math.stackexchange.com": "Math Stack Exchange",
  "www.cuemath.com": "Cuemath",
  "docs.python.org": "Python documentation",
  "peps.python.org": "Python Enhancement Proposals",
  "docs.astral.sh": "uv documentation",
  "docs.pytest.org": "pytest documentation",
};

// every proof links to an outside source a reader can check it against
function proofSource(url: string | null | undefined, file: File, node: Node) {
  if (!url)
    fail(
      file,
      node,
      ':::proof needs a source, e.g. :::proof{source="https://en.wikipedia.org/..."}',
    );
  let parsed: URL;
  try {
    parsed = new URL(url);
  } catch {
    fail(file, node, `"${url}" is not a valid source URL`);
  }
  if (parsed.protocol !== "https:")
    fail(file, node, `Source "${url}" must use https`);
  const site = SOURCE_SITES[parsed.hostname];
  if (!site)
    fail(file, node, `Add ${parsed.hostname} to SOURCE_SITES to cite it`);
  // the page name is the last part of the path, e.g. /wiki/Euclidean_division -> "Euclidean
  // division", or /questions/123/why-is-it-true -> "Why is it true"
  const page = decodeURIComponent(
    parsed.pathname.split("/").filter(Boolean).pop() ?? "",
  )
    .replace(/\.(html?|php|asp|shtml)$/, "")
    // wiki titles use _ for spaces and keep real hyphens; other sites use - for spaces
    .replace(parsed.hostname.includes("wiki") ? /_+/g : /[_-]+/g, " ")
    .trim();
  const name = page.charAt(0).toUpperCase() + page.slice(1);
  return name ? `${site}: ${name}` : site;
}

function convert(
  node: Directive,
  file: File,
  extensions: ContentExtensions,
): RootContent {
  const a = node.attributes ?? {};
  const fromGuide = extensions.directives?.[node.name]?.(node, file);
  if (fromGuide) return fromGuide;

  if (node.type === "textDirective") {
    if (node.name === "ref") {
      if (!a.id) fail(file, node, ":ref needs an id, e.g. :ref{#even-odd}");
      return element("mdxJsxTextElement", "Ref", { id: a.id }, node.children);
    }
    // not meant as a directive, e.g. the ":30" in "3:30", so put the original text back
    const start = node.position?.start.offset;
    const end = node.position?.end.offset;
    const source =
      typeof file.value === "string" ? file.value : String(file.value ?? "");
    if (start === undefined || end === undefined)
      fail(file, node, `Unknown directive :${node.name}`);
    return { type: "text", value: source.slice(start, end) };
  }

  if (node.type === "leafDirective") {
    // a source for a statement taken without proof, e.g. a remark
    if (node.name === "see-also") {
      if (!a.src)
        fail(
          file,
          node,
          '::see-also needs a src, e.g. ::see-also{src="https://..."}',
        );
      return element(
        "mdxJsxFlowElement",
        "SeeAlso",
        {
          source: a.src ?? undefined,
          sourceTitle: proofSource(a.src, file, node),
        },
        [],
      );
    }
    if (node.name === "download") {
      if (!a.src || !/^[\w.-]+$/.test(a.src))
        fail(
          file,
          node,
          '::download needs a file name, e.g. ::download{src="python-exercises.zip"}',
        );
      return element(
        "mdxJsxFlowElement",
        "Download",
        { src: a.src, label: a.label ?? undefined },
        [],
      );
    }
    if (node.name === "quiz") {
      if (!a.src)
        fail(file, node, '::quiz needs a src, e.g. ::quiz{src="numbers"}');
      const refs = checkQuiz(a.src, file, node);
      return element(
        "mdxJsxFlowElement",
        "Quiz",
        { src: a.src, refs: refs.join(",") },
        [],
      );
    }
    fail(file, node, `Unknown directive ::${node.name}`);
  }

  const { label, children } = splitLabel(node);
  if (node.name === "accordion") {
    const accordion = element(
      "mdxJsxFlowElement",
      "Accordion",
      { title: label },
      children,
    );
    return element("mdxJsxFlowElement", "Accordions", {}, [accordion]);
  }

  if (node.name === "proof")
    return element(
      "mdxJsxFlowElement",
      "Proof",
      {
        source: a.source ?? undefined,
        sourceTitle: proofSource(a.source, file, node),
      },
      children,
    );

  const name = blocks.get(node.name);
  if (!name) fail(file, node, `Unknown directive :::${node.name}`);
  return element(
    "mdxJsxFlowElement",
    name,
    { id: a.id ?? undefined, title: label },
    children,
  );
}

function isDirective(node: Node): node is Directive {
  return (
    node.type === "containerDirective" ||
    node.type === "leafDirective" ||
    node.type === "textDirective"
  );
}

export function remarkComponents(extensions: ContentExtensions = {}) {
  return (tree: Parent, file: File) => {
    // depth first, so nested directives are converted before their parents
    const walk = (parent: Parent) => {
      parent.children = parent.children.map((child) => {
        if ("children" in child) walk(child as Parent);
        if (child.type === "code" && child.lang) {
          const fence = extensions.fences?.[child.lang];
          if (fence) return fence(child, file);
        }
        return isDirective(child) ? convert(child, file, extensions) : child;
      }) as Parent["children"];
    };
    walk(tree);
  };
}
