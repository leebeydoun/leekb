"use client";

/**
 * The maths guide's diagram kit: everything in the site's kit (src/site/components/kit.tsx), plus
 * the parts of a number line.
 */

export * from "../../../../site/components/kit";
import { format } from "../../../../site/components/kit";

/** the horizontal layout of a number line from `from` to `to` drawn `width` pixels wide */
export function lineScale(from: number, to: number, width = 600, pad = 28) {
  const unit = (width - pad * 2) / (to - from);
  return { x: (n: number) => pad + (n - from) * unit, unit, width };
}

/**
 * A number line axis: the line with arrowheads, a tick and number at each integer (every `every`
 * integers), 0 in bold. Draw it inside an <svg> and put points and arrows on top. With `plane`, it
 * is drawn for a <GridLines> canvas instead, in the diagram colours: the line runs off both edges
 * without arrowheads, and 0's tick is the same as the others.
 */
export function Axis({
  from,
  to,
  y,
  width = 600,
  every = 1,
  plane = false,
}: {
  from: number;
  to: number;
  y: number;
  width?: number;
  every?: number;
  plane?: boolean;
}) {
  const { x } = lineScale(from, to, width);
  const ticks: number[] = [];
  for (let n = Math.ceil(from / every) * every; n <= to; n += every)
    ticks.push(n);
  const big = (n: number) => n === 0 && !plane;
  return (
    <g
      className="text-fd-foreground"
      color={plane ? "var(--lkb-d-ink)" : undefined}
    >
      <line
        x1={plane ? 0 : 6}
        x2={plane ? width : width - 6}
        y1={y}
        y2={y}
        stroke="currentColor"
        strokeWidth={1.5}
      />
      {!plane && (
        <>
          <polygon
            points={`2,${y} 12,${y - 5} 12,${y + 5}`}
            fill="currentColor"
          />
          <polygon
            points={`${width - 2},${y} ${width - 12},${y - 5} ${width - 12},${y + 5}`}
            fill="currentColor"
          />
        </>
      )}
      {ticks.map((n) => (
        <g key={n}>
          <line
            x1={x(n)}
            x2={x(n)}
            y1={y - (big(n) ? 9 : 6)}
            y2={y + (big(n) ? 9 : 6)}
            stroke="currentColor"
            strokeWidth={big(n) ? 2 : 1.5}
          />
          <text
            x={x(n)}
            y={y + 26}
            textAnchor="middle"
            fontSize={14}
            fontWeight={n === 0 ? 700 : 400}
            fill={
              plane
                ? n === 0
                  ? "var(--lkb-ink)"
                  : "var(--lkb-ink-2)"
                : "currentColor"
            }
            className={
              n === 0 || plane ? undefined : "fill-fd-muted-foreground"
            }
          >
            {format(n)}
          </text>
        </g>
      ))}
    </g>
  );
}

/** an arrow along a horizontal line at height y, from x1 to x2, in the given colour */
export function HArrow({
  x1,
  x2,
  y,
  color,
  label,
}: {
  x1: number;
  x2: number;
  y: number;
  color: string;
  label?: string;
}) {
  const dir = x2 >= x1 ? 1 : -1;
  const long = Math.abs(x2 - x1) > 10;
  return (
    <g>
      {long && (
        <>
          <line
            x1={x1}
            x2={x2 - dir * 8}
            y1={y}
            y2={y}
            stroke={color}
            strokeWidth={2.5}
          />
          <polygon
            points={`${x2},${y} ${x2 - dir * 10},${y - 5} ${x2 - dir * 10},${y + 5}`}
            fill={color}
          />
        </>
      )}
      {label && (
        <text
          x={(x1 + x2) / 2}
          y={y - 8}
          textAnchor="middle"
          fontSize={13}
          fontWeight={600}
          fill={color}
        >
          {label}
        </text>
      )}
    </g>
  );
}

/** a labelled dot on a number line */
export function Dot({
  cx,
  cy,
  color,
  label,
  below = false,
  hollow = false,
}: {
  cx: number;
  cy: number;
  color: string;
  label?: string;
  below?: boolean;
  hollow?: boolean;
}) {
  return (
    <g>
      <circle
        cx={cx}
        cy={cy}
        r={6}
        fill={hollow ? "var(--lkb-d-paper)" : color}
        stroke={color}
        strokeWidth={2.5}
      />
      {label && (
        <text
          x={cx}
          y={below ? cy + 44 : cy - 14}
          textAnchor="middle"
          fontSize={14}
          fontWeight={600}
          fill={color}
        >
          {label}
        </text>
      )}
    </g>
  );
}
