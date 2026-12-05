import type { ReactNode } from "react";

type GridLinesProps = {
  /** the drawing's size in its own units; the frame scales it to the width of the column */
  width: number;
  height: number;
  /** the distance between grid lines, in the drawing's units */
  cell?: number;
  /**
   * a point the grid lines pass through, so they can line up with the drawing (a number line's
   * ticks, a graph's origin). Defaults to the top left corner
   */
  origin?: { x: number; y: number };
  /**
   * draw every nth line darker, for drawings that are measured against the grid. Leave it out for
   * a plain grid of one colour
   */
  major?: number;
  /** what the drawing shows, read out by screen readers */
  label: string;
  className?: string;
  /** the drawing itself, in SVG, using the same units as width and height */
  children: ReactNode;
};

/** the positions of the lines from 0 to size that pass through `at`, a whole number of cells apart */
function lines(size: number, cell: number, at: number) {
  const first = at - Math.floor(at / cell) * cell;
  const out: { pos: number; index: number }[] = [];
  for (let pos = first, i = 0; pos <= size + 0.001; pos += cell, i++) {
    // count from `at`, so the darker lines fall on it and every `major` cells either side
    out.push({ pos, index: Math.round((pos - at) / cell) });
  }
  return out;
}

/**
 * The canvas every diagram is drawn on: a window onto an endless squared plane, with a thin border
 * round it. Its children are drawn on top of the grid in the same coordinates, so a drawing can
 * line its marks up with the squares and run off the edge as if the plane went on.
 */
export function GridLines({
  width,
  height,
  cell = 20,
  origin = { x: 0, y: 0 },
  major,
  label,
  className,
  children,
}: GridLinesProps) {
  const columns = lines(width, cell, origin.x);
  const rows = lines(height, cell, origin.y);
  const isMajor = (index: number) => major !== undefined && index % major === 0;
  const path = (heavy: boolean) =>
    [
      ...columns
        .filter((c) => isMajor(c.index) === heavy)
        .map((c) => `M${c.pos} 0V${height}`),
      ...rows
        .filter((r) => isMajor(r.index) === heavy)
        .map((r) => `M0 ${r.pos}H${width}`),
    ].join("");

  return (
    <div className={`lkb-plane ${className ?? ""}`}>
      <svg
        viewBox={`0 0 ${width} ${height}`}
        className="block w-full h-auto"
        role="img"
        aria-label={label}
      >
        {/* the grid stays a hairline however far the drawing is scaled. The svg clips to its own
            box, so a mark drawn past the edge is cut off there, as if the plane went on */}
        <path
          d={path(false)}
          className="lkb-plane-grid"
          data-minor={major !== undefined ? "" : undefined}
          vectorEffect="non-scaling-stroke"
        />
        {major !== undefined && (
          <path
            d={path(true)}
            className="lkb-plane-grid"
            data-major=""
            vectorEffect="non-scaling-stroke"
          />
        )}
        {children}
      </svg>
    </div>
  );
}
