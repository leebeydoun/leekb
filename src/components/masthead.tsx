"use client";
import type { ReactNode } from "react";
import { useTreeContext, useTreePath } from "fumadocs-ui/contexts/tree";
import type * as PageTree from "fumadocs-core/page-tree";
import { useMarkReadAtEnd } from "../lib/progress";

/**
 * The gridded masthead under the top bar: where you are (guide, chapter, lesson), the page
 * title set large, and the chapter's geometric figure. Everything is read from the page
 * tree, so a new lesson or chapter needs no extra setup.
 */
export function Masthead() {
  const path = useTreePath();
  const { full } = useTreeContext();
  const page = path.findLast(
    (node): node is PageTree.Item => node.type === "page",
  );
  // reaching the end of a lesson marks it as read in the contents
  useMarkReadAtEnd(page?.url);
  if (!page) return null;

  const folders = path.filter(
    (node): node is PageTree.Folder => node.type === "folder",
  );
  const guide = folders[0];
  const chapter = folders.length > 1 ? folders[folders.length - 1] : undefined;

  // chapter number: its place among the guide's chapter folders
  const chapterNumber =
    guide && chapter
      ? guide.children
          .filter((node) => node.type === "folder")
          .indexOf(chapter) + 1
      : undefined;

  // lesson position: the page's place among the chapter's pages
  const lessons =
    (chapter ?? guide)?.children.filter((node) => node.type === "page") ?? [];
  const lessonIndex = lessons.findIndex((node) => node.url === page.url);

  // each chapter keeps its own figure; pages outside a guide use one from the root
  const figureSeed =
    chapterNumber ?? (guide ? full.children.indexOf(guide) + 1 : 0);

  return (
    <div className="lkb-masthead">
      <div className="lkb-masthead-text">
        {(guide || chapter || lessonIndex >= 0) && (
          <p className="lkb-path">
            {guide && <span className="lkb-path-guide">{guide.name}</span>}
            {chapter && (
              <span>
                {chapterNumber}
                {" "}
                {chapter.name}
              </span>
            )}
            {chapter && lessonIndex >= 0 && (
              <span className="lkb-path-muted">
                Lesson {lessonIndex + 1} of {lessons.length}
              </span>
            )}
          </p>
        )}
        <h1 className="lkb-title">{page.name}</h1>
      </div>
      <ChapterFigure seed={figureSeed} />
    </div>
  );
}

/* ---------- chapter figures ---------- */

// Flat compositions on a 300 x 210 box, in the room colour and ink. Each chapter picks one
// by its number, so the figure stays the same every time you come back.
const A = "var(--lkb-accent)";
const I = "var(--lkb-ink)";

const compositions: (() => ReactNode)[] = [
  // two bars and a quarter circle
  () => (
    <>
      <rect x="0" y="0" width="28" height="210" fill={I} />
      <rect x="50" y="0" width="28" height="210" fill={I} />
      <path d="M100 210 A200 200 0 0 1 300 10 L300 210 Z" fill={A} />
    </>
  ),
  // a square and a half circle
  () => (
    <>
      <rect x="0" y="0" width="140" height="140" fill={A} />
      <path d="M140 210 A80 80 0 0 1 300 210 Z" fill={I} />
      <rect x="0" y="182" width="120" height="28" fill={I} />
    </>
  ),
  // a triangle and a circle
  () => (
    <>
      <path d="M0 210 L120 0 L240 210 Z" fill={I} />
      <circle cx="240" cy="70" r="60" fill={A} />
    </>
  ),
  // a staircase of bars
  () => (
    <>
      <rect x="0" y="140" width="70" height="70" fill={I} />
      <rect x="76" y="90" width="70" height="120" fill={I} />
      <rect x="152" y="40" width="70" height="170" fill={I} />
      <rect x="228" y="0" width="72" height="210" fill={A} />
    </>
  ),
  // a large circle over a rule
  () => (
    <>
      <circle cx="150" cy="90" r="90" fill={A} />
      <rect x="0" y="194" width="300" height="16" fill={I} />
    </>
  ),
  // four squares, one in colour
  () => (
    <>
      <rect x="45" y="0" width="100" height="100" fill={I} />
      <rect x="155" y="0" width="100" height="100" fill={I} />
      <rect x="45" y="110" width="100" height="100" fill={I} />
      <rect x="155" y="110" width="100" height="100" fill={A} />
    </>
  ),
  // a square cut by a quarter circle
  () => (
    <>
      <rect x="90" y="0" width="210" height="210" fill={I} />
      <path d="M90 0 L300 0 A210 210 0 0 1 90 210 Z" fill={A} />
      <rect x="0" y="0" width="28" height="210" fill={I} />
    </>
  ),
  // a triangle and two bars
  () => (
    <>
      <path d="M90 210 L300 210 L300 0 Z" fill={A} />
      <rect x="0" y="0" width="28" height="210" fill={I} />
      <rect x="44" y="70" width="28" height="140" fill={I} />
    </>
  ),
];

export function ChapterFigure({ seed }: { seed: number }) {
  const n = compositions.length;
  const draw = compositions[(((seed - 1) % n) + n) % n];
  return (
    <svg
      className="lkb-figure"
      viewBox="0 0 300 210"
      aria-hidden
      focusable="false"
    >
      {draw?.()}
    </svg>
  );
}
