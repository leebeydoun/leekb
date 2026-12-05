import { Figure } from "../../../site/components/figure";
import { GridLines } from "../../../site/components/grid-lines";

type Jump = {
  from: number;
  to: number;
  label?: string;
};

type Label = {
  at: number;
  text: string;
};

/** a stretch of the line to shade; a missing end runs on forever */
type Interval = {
  start: number | null;
  end: number | null;
  /** whether the endpoint itself is included, drawn as a filled dot rather than a hollow one */
  startClosed: boolean;
  endClosed: boolean;
};

type NumberLineProps = {
  from: number;
  to: number;
  /**
   * pixels per whole number; defaults to 48, or with divisions to whatever makes the line 600px
   * wide, so fractions are easy to see and text stays the same size as on other lines
   */
  unit?: number;
  /** number of equal pieces to split each whole step into, drawn as small ticks */
  divisions?: number;
  /** text shown above the line at any point, e.g. a fraction */
  labels?: Label[];
  /** points to mark with a filled dot */
  points?: number[];
  /** arcs drawn above the line, e.g. to show addition as movement */
  jumps?: Jump[];
  /** stretches of the line to shade, e.g. the numbers solving an inequality */
  intervals?: Interval[];
  /** optional caption shown under the line */
  caption?: string;
};

const PAD_X = 28;
// the plane is at least the column's width, so text is the same size on every line however few
// numbers it shows, and a short line sits in the middle with the line running on either side
const MIN_WIDTH = 600;
// space between the plane's edge and the highest arc or label, and below the numbers
const PAD_Y = 16;
// the grid's squares are about this size, fitted so their lines fall on the whole numbers
const CELL = 20;
// the diagram colours: warm ink for the line, terracotta for what is marked on it, and teal for
// shaded intervals, each with a lighter version in dark mode
const INK = "var(--lkb-d-ink)";
const MARK = "var(--lkb-d-terracotta)";
const SHADE = "var(--lkb-d-teal)";
// how far the curve control point sits above the line; wider jumps arc higher so nested jumps never cross
function arcLift(jump: Jump) {
  return 24 + 14 * Math.abs(jump.to - jump.from);
}

function formatNumber(n: number) {
  // proper minus sign instead of a hyphen
  return n < 0 ? `−${Math.abs(n)}` : String(n);
}

function defaultJumpLabel({ from, to }: Jump) {
  const d = to - from;
  return d >= 0 ? `+${d}` : formatNumber(d);
}

export function NumberLine({
  from,
  to,
  points = [],
  jumps = [],
  divisions = 1,
  unit = divisions > 1 ? 600 / (to - from) : 48,
  labels = [],
  intervals = [],
  caption,
}: NumberLineProps) {
  const count = to - from;
  const width = Math.max(MIN_WIDTH, count * unit + PAD_X * 2);
  const left = (width - count * unit) / 2;
  const cell = unit / Math.max(1, Math.round(unit / CELL));
  // leave room above the line for any labels and the tallest arc, and below it for the numbers,
  // with the line itself on a grid line
  const above = Math.max(
    labels.length ? 36 : 16,
    ...jumps.map((j) => arcLift(j) / 2 + 16),
  );
  const LINE_Y = Math.ceil((above + PAD_Y) / cell) * cell;
  // the numbers sit 26 below the line; the bottom edge is the nearest grid line to PAD_Y under them
  const height = LINE_Y + Math.max(1, Math.round((30 + PAD_Y) / cell)) * cell;
  const x = (n: number) => left + (n - from) * unit;
  const ticks = Array.from({ length: count + 1 }, (_, i) => from + i);
  const minorTicks = Array.from(
    { length: count * divisions + 1 },
    (_, i) => from + i / divisions,
  );

  return (
    <Figure caption={caption}>
      <GridLines
        width={width}
        height={height}
        cell={cell}
        origin={{ x: x(from), y: LINE_Y }}
        label={`Number line from ${from} to ${to}`}
      >
        {/* the line runs off both edges of the plane, which shows it goes on forever */}
        <line
          x1={0}
          x2={width}
          y1={LINE_Y}
          y2={LINE_Y}
          stroke={INK}
          strokeWidth={1.5}
        />

        {divisions > 1 &&
          minorTicks.map((n, i) => (
            <line
              key={`minor-${i}`}
              x1={x(n)}
              x2={x(n)}
              y1={LINE_Y - 4}
              y2={LINE_Y + 4}
              stroke="var(--lkb-d-muted)"
              strokeWidth={1}
            />
          ))}

        {ticks.map((n) => (
          <g key={n}>
            <line
              x1={x(n)}
              x2={x(n)}
              y1={LINE_Y - 6}
              y2={LINE_Y + 6}
              stroke={INK}
              strokeWidth={1.5}
            />
            <text
              x={x(n)}
              y={LINE_Y + 26}
              textAnchor="middle"
              fontSize={14}
              fontWeight={n === 0 ? 700 : 400}
              fill={n === 0 ? "var(--lkb-ink)" : "var(--lkb-ink-2)"}
            >
              {formatNumber(n)}
            </text>
          </g>
        ))}

        {jumps.map((jump, i) => {
          const x1 = x(jump.from);
          const x2 = x(jump.to);
          const mid = (x1 + x2) / 2;
          const baseY = LINE_Y - 4;
          const control = baseY - arcLift(jump);
          // arrowhead points along the curve's tangent at its end (control point -> end point)
          const dx = x2 - mid;
          const dy = baseY - control;
          const len = Math.hypot(dx, dy);
          const ux = dx / len;
          const uy = dy / len;
          const backX = x2 - ux * 10;
          const backY = baseY - uy * 10;
          const head = `${x2},${baseY} ${backX - uy * 5},${backY + ux * 5} ${backX + uy * 5},${backY - ux * 5}`;
          return (
            <g key={i} color={MARK}>
              <path
                d={`M ${x1} ${baseY} Q ${mid} ${control} ${x2 - ux * 6} ${baseY - uy * 6}`}
                fill="none"
                stroke="currentColor"
                strokeWidth={2.5}
              />
              <polygon points={head} fill="currentColor" />
              <text
                x={mid}
                y={(baseY + control) / 2 + 16}
                textAnchor="middle"
                fontSize={13}
                fontWeight={600}
                fill="currentColor"
              >
                {jump.label ?? defaultJumpLabel(jump)}
              </text>
            </g>
          );
        })}

        {intervals.map((interval, i) => {
          // an endless interval runs off the edge of the plane, like the line
          const x1 = interval.start === null ? -8 : x(interval.start);
          const x2 = interval.end === null ? width + 8 : x(interval.end);
          const ends = [
            { at: interval.start, closed: interval.startClosed },
            { at: interval.end, closed: interval.endClosed },
          ];
          return (
            <g key={`interval-${i}`}>
              <line
                x1={x1}
                x2={x2}
                y1={LINE_Y}
                y2={LINE_Y}
                stroke={SHADE}
                strokeWidth={5}
                strokeLinecap="round"
              />
              {ends.map(
                ({ at, closed }, j) =>
                  at !== null && (
                    // a hollow dot is filled with the card colour, so the line doesn't show through
                    <circle
                      key={j}
                      cx={x(at)}
                      cy={LINE_Y}
                      r={6}
                      stroke={SHADE}
                      strokeWidth={2.5}
                      fill={closed ? SHADE : "var(--lkb-d-paper)"}
                    />
                  ),
              )}
            </g>
          );
        })}

        {labels.map((label, i) => (
          <text
            key={`label-${i}`}
            x={x(label.at)}
            y={LINE_Y - 14}
            textAnchor="middle"
            fontSize={14}
            fontWeight={600}
            fill={MARK}
          >
            {label.text.replace("-", "−")}
          </text>
        ))}

        {points.map((n) => (
          <circle key={n} cx={x(n)} cy={LINE_Y} r={5} fill={MARK} />
        ))}
      </GridLines>
    </Figure>
  );
}
