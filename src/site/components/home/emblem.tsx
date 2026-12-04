import type { ReactNode } from "react";
import type { Emblem } from "../../lib/catalogue";

// Small flat shapes on a 32 x 32 box, one per guide. A written guide is drawn in the room
// colour and ink; a guide still being written is drawn in greys.
const shapes: Record<Emblem, (a: string, b: string) => ReactNode> = {
  square: (a) => <rect width="32" height="32" fill={a} />,
  "half-disc": (a, b) => (
    <>
      <path d="M0 26 A16 16 0 0 1 32 26 Z" fill={a} />
      <path d="M0 26 A16 16 0 0 1 16 10 L16 26 Z" fill={a} opacity="0.6" />
      <rect y="27" width="32" height="5" fill={b} />
    </>
  ),
  bars: (a, b) => (
    <>
      <rect width="6" height="32" fill={b} />
      <rect x="9" width="6" height="32" fill={b} />
      <circle cx="25" cy="16" r="7" fill={a} />
    </>
  ),
  stack: (a, b) => (
    <>
      <rect width="14" height="14" fill={b} />
      <path d="M0 32 A16 16 0 0 1 32 32 Z" fill={a} />
    </>
  ),
  "triangle-dot": (a, b) => (
    <>
      <path d="M0 32 L16 2 L32 32 Z" fill={b} />
      <circle cx="16" cy="22" r="4.5" fill={a} />
    </>
  ),
  disc: (a) => <circle cx="16" cy="16" r="16" fill={a} />,
  stairs: (a, b) => (
    <>
      <rect y="20" width="11" height="12" fill={b} />
      <rect x="11" y="10" width="11" height="22" fill={b} />
      <rect x="22" width="10" height="32" fill={a} />
    </>
  ),
  quarter: (a, b) => (
    <>
      <rect width="32" height="32" fill={a} />
      <path d="M32 0 A32 32 0 0 1 0 32 L32 32 Z" fill={b} />
    </>
  ),
  triangle: (a) => <path d="M0 32 L16 4 L32 32 Z" fill={a} />,
  "four-squares": (a, b) => (
    <>
      <rect width="15" height="15" fill={b} />
      <rect x="17" width="15" height="15" fill={b} />
      <rect y="17" width="15" height="15" fill={b} />
      <rect x="17" y="17" width="15" height="15" fill={a} />
    </>
  ),
};

export function GuideEmblem({
  emblem,
  written,
}: {
  emblem: Emblem;
  written: boolean;
}) {
  const [a, b] = written
    ? ["var(--lkb-accent)", "var(--lkb-ink)"]
    : ["var(--lkb-planned)", "var(--lkb-planned-2)"];
  return (
    <svg
      className="lkb-emblem"
      viewBox="0 0 32 32"
      aria-hidden
      focusable="false"
    >
      {shapes[emblem](a, b)}
    </svg>
  );
}
