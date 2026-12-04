/**
 * Helpers for turning markdown directives into components, shared by the site's own directives
 * (remark-components.ts) and the ones guides add (src/guides/<guide>/directives.ts).
 */

import type { Node, PhrasingContent, RootContent } from "mdast";
import type {
  ContainerDirective,
  LeafDirective,
  TextDirective,
} from "mdast-util-directive";
import type {
  MdxJsxAttribute,
  MdxJsxFlowElement,
  MdxJsxTextElement,
} from "mdast-util-mdx-jsx";
import type { Code } from "mdast";
import { toString } from "mdast-util-to-string";
import { valueToEstree } from "estree-util-value-to-estree";

export type File = { path?: string; value?: unknown };
export type Directive = ContainerDirective | LeafDirective | TextDirective;
export type Value = string | number | boolean | object;

export function fail(file: File, node: Node, message: string): never {
  const line = node.position?.start.line;
  throw new Error(`${message} in ${file.path}${line ? `:${line}` : ""}`);
}

// a prop value, as a plain string or as a JS expression for numbers, arrays and objects
export function attribute(name: string, value: Value): MdxJsxAttribute {
  if (typeof value === "string")
    return { type: "mdxJsxAttribute", name, value };
  const expression = valueToEstree(value);
  return {
    type: "mdxJsxAttribute",
    name,
    value: {
      type: "mdxJsxAttributeValueExpression",
      value: JSON.stringify(value),
      data: {
        estree: {
          type: "Program",
          sourceType: "module",
          body: [{ type: "ExpressionStatement", expression }],
        },
      },
    },
  };
}

export function element(
  type: "mdxJsxFlowElement",
  name: string,
  props: Record<string, Value | undefined>,
  children: RootContent[],
): MdxJsxFlowElement;
export function element(
  type: "mdxJsxTextElement",
  name: string,
  props: Record<string, Value | undefined>,
  children: PhrasingContent[],
): MdxJsxTextElement;
export function element(
  type: "mdxJsxFlowElement" | "mdxJsxTextElement",
  name: string,
  props: Record<string, Value | undefined>,
  children: RootContent[],
) {
  const attributes = Object.entries(props)
    .filter((entry): entry is [string, Value] => entry[1] !== undefined)
    .map(([key, value]) => attribute(key, value));
  return { type, name, attributes, children } as
    MdxJsxFlowElement | MdxJsxTextElement;
}

// a block's [label] arrives as its first child, a paragraph marked as the directive label
export function splitLabel(node: ContainerDirective) {
  const [first, ...rest] = node.children;
  if (first?.type === "paragraph" && first.data?.directiveLabel) {
    return { label: toString(first), children: rest };
  }
  return { label: undefined, children: node.children };
}

// "3/2" -> 1.5, "-2" -> -2
export function parseNumber(text: string, file: File, node: Node) {
  const [top, bottom = "1"] = text.trim().split("/");
  const value = Number(top) / Number(bottom);
  if (!Number.isFinite(value)) fail(file, node, `"${text}" is not a number`);
  return value;
}

// "4>0: label" split at the first ":" -> ["4>0", "label"]
export function splitOnce(
  text: string,
  separator: string,
): [string, string | undefined] {
  const i = text.indexOf(separator);
  if (i === -1) return [text.trim(), undefined];
  return [text.slice(0, i).trim(), text.slice(i + 1).trim()];
}

export function parseList(text: string | null | undefined) {
  return (text ?? "")
    .split(",")
    .map((item) => item.trim())
    .filter(Boolean);
}

/**
 * A guide's own directive: given the directive, return what replaces it, or undefined to leave
 * it to the site (e.g. Python handles `:::exercise` only when it has a `file`).
 */
export type DirectiveHandler = (
  node: Directive,
  file: File,
) => RootContent | undefined;

/** A guide's own fenced code block, e.g. ```plane, turned into a component. */
export type FenceHandler = (code: Code, file: File) => RootContent;

/** What a guide adds to the content language: directives by name, and fences by language. */
export type ContentExtensions = {
  directives?: Record<string, DirectiveHandler>;
  fences?: Record<string, FenceHandler>;
};

/**
 * Several guides' extensions as one. Directives with the same name are tried in order until
 * one returns something; for a fence language, the first guide to define it wins.
 */
export function combineExtensions(
  ...all: ContentExtensions[]
): ContentExtensions {
  const handlers = new Map<string, DirectiveHandler[]>();
  const fences: Record<string, FenceHandler> = {};
  for (const extension of all) {
    for (const [name, handler] of Object.entries(extension.directives ?? {}))
      handlers.set(name, [...(handlers.get(name) ?? []), handler]);
    for (const [lang, fence] of Object.entries(extension.fences ?? {}))
      fences[lang] ??= fence;
  }
  const directives: Record<string, DirectiveHandler> = {};
  for (const [name, list] of handlers)
    directives[name] = (node, file) => {
      for (const handler of list) {
        const result = handler(node, file);
        if (result) return result;
      }
      return undefined;
    };
  return { directives, fences };
}
