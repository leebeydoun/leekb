/**
 * The Basic Mathematics guide's directives and fences:
 *
 * Block:      :::area-model{row-sizes="3 2" col-sizes="3 2"} with a table inside, see areaModel
 * One line:   ::number-line{from=-4 to=6 points="-2, 4" jumps="-2>4" intervals="(-2, 3]; [5, oo)"}
 *             ::graph{lines="2x + y = 1; 3x - 2y = 4" points="6/7, -5/7" x="-4 4" y="-4 4"}
 *             ::diagonal-square     (the tilted square of area 2 inside a 2 by 2 square)
 * Fence:      ```plane ... ``` draws a static geometry figure, see lib/plane.ts
 */

import type { Node, Table } from "mdast";
import type { ContainerDirective, LeafDirective } from "mdast-util-directive";
import type { MdxJsxFlowElement } from "mdast-util-mdx-jsx";
import { toString } from "mdast-util-to-string";
import {
  element,
  fail,
  parseList,
  parseNumber,
  splitOnce,
  type ContentExtensions,
  type File,
} from "../../site/lib/directive-kit";
import { parsePlane } from "./lib/plane";

function numberLine(node: LeafDirective, file: File): MdxJsxFlowElement {
  const a = node.attributes ?? {};
  const num = (text: string) => parseNumber(text, file, node);
  if (!a.from || !a.to) fail(file, node, "::number-line needs from and to");

  const points = parseList(a.points);
  // "4>0" is a jump from 4 to 0, and "4>0: +(−4)" also gives it a label
  const jumps = parseList(a.jumps).map((jump) => {
    const [path, label] = splitOnce(jump, ":");
    const [from, to] = splitOnce(path, ">");
    if (to === undefined)
      fail(file, node, `jump "${jump}" should look like "from>to"`);
    return label
      ? { from: num(from), to: num(to), label }
      : { from: num(from), to: num(to) };
  });
  // "1/2" labels the point 1/2 with its own text, and "1/2: 1/2 = 2/4" gives the text explicitly;
  // the bare `labelled` flag labels every point
  const labelTexts = "labelled" in a ? points : parseList(a.labels);
  // "(-2, 3]" shades the numbers from -2 to 3, leaving out -2 and including 3; "[1, oo)" runs on
  // forever to the right and "(-oo, 0)" to the left. Several are separated by ";"
  const intervals = (a.intervals ?? "")
    .split(";")
    .map((item) => item.trim())
    .filter(Boolean)
    .map((item) => {
      const match = /^([[(])\s*([^,]+?)\s*,\s*([^\])]+?)\s*([\])])$/.exec(item);
      if (!match)
        fail(file, node, `interval "${item}" should look like "(-2, 3]"`);
      const [, open, lo, hi, close] = match as unknown as string[];
      const start = lo === "-oo" ? null : num(lo!);
      const end = hi === "oo" ? null : num(hi!);
      if ((start === null && open === "[") || (end === null && close === "]"))
        fail(file, node, `interval "${item}" can't include an endless end`);
      if (start !== null && end !== null && start >= end)
        fail(file, node, `interval "${item}" should go from smaller to larger`);
      return {
        start,
        end,
        startClosed: open === "[",
        endClosed: close === "]",
      };
    });
  const labels = labelTexts.map((item) => {
    const [at, text] = splitOnce(item, ":");
    return { at: num(at), text: text ?? at };
  });

  return element(
    "mdxJsxFlowElement",
    "NumberLine",
    {
      from: num(a.from),
      to: num(a.to),
      unit: a.unit ? num(a.unit) : undefined,
      divisions: a.divisions ? num(a.divisions) : undefined,
      points: points.length ? points.map(num) : undefined,
      jumps: jumps.length ? jumps : undefined,
      labels: labels.length ? labels : undefined,
      intervals: intervals.length ? intervals : undefined,
      caption: a.caption ?? undefined,
    },
    [],
  );
}

// the table's header row labels the columns, its first column labels the rows, and the rest of the
// cells are the areas
function areaModel(node: ContainerDirective, file: File): MdxJsxFlowElement {
  const table = node.children.find(
    (child): child is Table => child.type === "table",
  );
  if (!table) fail(file, node, ":::area-model needs a table inside");
  const [header = [], ...body] = table.children.map((row) =>
    row.children.map((cell) => toString(cell)),
  );
  const a = node.attributes ?? {};
  const sizes = (text?: string | null) =>
    text
      ? text
          .trim()
          .split(/\s+/)
          .map((size) => parseNumber(size, file, node))
      : undefined;

  return element(
    "mdxJsxFlowElement",
    "AreaModel",
    {
      cols: header.slice(1),
      rows: body.map((row) => row[0] ?? ""),
      cells: body.map((row) => row.slice(1)),
      rowSizes: sizes(a["row-sizes"]),
      colSizes: sizes(a["col-sizes"]),
      caption: a.caption ?? undefined,
    },
    [],
  );
}

// "2x - 3y = 4" -> ax + by = c with a = 2, b = -3, c = 4; terms may sit on either side and use
// fractions, e.g. "y = 1/2x + 1"
function parseLinear(text: string, file: File, node: Node) {
  const sides = text.replace(/−/g, "-").replace(/\s+/g, "").split("=");
  if (sides.length !== 2) fail(file, node, `"${text}" needs exactly one "="`);
  const totals = { x: 0, y: 0, c: 0 };
  sides.forEach((side, i) => {
    const sign = i === 0 ? 1 : -1;
    const terms = side.match(/[+-]?[^+-]+/g);
    if (!terms) fail(file, node, `"${text}" has an empty side`);
    for (const term of terms) {
      const match = /^([+-]?)(\d+(?:\.\d+)?(?:\/\d+)?)?([xy])?$/.exec(term);
      if (!match || (!match[2] && !match[3]))
        fail(file, node, `Can't read "${term}" in "${text}"`);
      const size = match[2] ? parseNumber(match[2], file, node) : 1;
      const value = (match[1] === "-" ? -1 : 1) * size * sign;
      totals[(match[3] as "x" | "y" | undefined) ?? "c"] += value;
    }
  });
  // the constant moves to the right-hand side
  const { x: a, y: b, c } = totals;
  if (a === 0 && b === 0) fail(file, node, `"${text}" has no x or y`);
  return { a, b, c: -c, label: text.trim() };
}

function graph(node: LeafDirective, file: File): MdxJsxFlowElement {
  const a = node.attributes ?? {};
  if (!a.lines)
    fail(file, node, '::graph needs lines, e.g. lines="x + y = 2; x - y = 0"');
  const list = (text?: string | null) =>
    (text ?? "")
      .split(";")
      .map((item) => item.trim())
      .filter(Boolean);
  const range = (text: string | null | undefined, name: string) => {
    if (!text) return undefined;
    const [min, max] = text
      .trim()
      .split(/\s+/)
      .map((n) => parseNumber(n, file, node));
    if (min === undefined || max === undefined || min >= max)
      fail(
        file,
        node,
        `${name} should be two numbers, smallest first, e.g. ${name}="-4 4"`,
      );
    return [min, max];
  };
  // "6/7, -5/7" marks the point (6/7, -5/7), labelled as written
  const points = list(a.points).map((point) => {
    const [x, y] = splitOnce(point, ",");
    if (y === undefined)
      fail(file, node, `Point "${point}" needs an x and a y`);
    return {
      x: parseNumber(x, file, node),
      y: parseNumber(y, file, node),
      label: `(${x}, ${y})`.replace(/-/g, "−"),
    };
  });
  return element(
    "mdxJsxFlowElement",
    "Graph",
    {
      lines: list(a.lines).map((line) => parseLinear(line, file, node)),
      points,
      x: range(a.x, "x"),
      y: range(a.y, "y"),
      caption: a.caption ?? undefined,
    },
    [],
  );
}

export const mathsDirectives: ContentExtensions = {
  directives: {
    "number-line": (node, file) =>
      node.type === "leafDirective" ? numberLine(node, file) : undefined,
    graph: (node, file) =>
      node.type === "leafDirective" ? graph(node, file) : undefined,
    "diagonal-square": (node) =>
      node.type === "leafDirective"
        ? element("mdxJsxFlowElement", "DiagonalSquare", {}, [])
        : undefined,
    "area-model": (node, file) =>
      node.type === "containerDirective" ? areaModel(node, file) : undefined,
  },
  fences: {
    plane: (code, file) => {
      try {
        return element(
          "mdxJsxFlowElement",
          "PlaneFigure",
          { ...parsePlane(code.value) },
          [],
        );
      } catch (error) {
        fail(file, code, (error as Error).message);
      }
    },
  },
};
