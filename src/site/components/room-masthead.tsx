import type { ReactNode } from "react";
import { ChapterFigure } from "./masthead";

/**
 * The gridded masthead for blog and project pages: a short path, the title set large and a
 * flat figure in the room colour. The same parts as a lesson's masthead.
 */
export function RoomMasthead({
  path,
  title,
  seed,
}: {
  path: ReactNode[];
  title: ReactNode;
  /** picks the figure, so a page keeps the same one */
  seed: number;
}) {
  return (
    <div className="lkb-masthead">
      <div className="lkb-masthead-text">
        <p className="lkb-path">
          {path.map((part, i) => (
            <span key={i} className={i > 0 ? "lkb-path-muted" : undefined}>
              {part}
            </span>
          ))}
        </p>
        <h1 className="lkb-title">{title}</h1>
      </div>
      <ChapterFigure seed={seed} />
    </div>
  );
}

/** A small stable number from a string, to pick a figure. */
export function seedOf(text: string) {
  let hash = 0;
  for (const char of text) hash = (hash * 31 + char.charCodeAt(0)) >>> 0;
  return (hash % 97) + 1;
}
