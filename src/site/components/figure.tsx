import type { ReactNode } from "react";

/** A figure set straight on the page (no card), with an optional caption under it. */
export function Figure({
  caption,
  className,
  children,
}: {
  caption?: string;
  className?: string;
  children: ReactNode;
}) {
  return (
    <figure className="lkb-figure-block not-prose">
      <div className={className}>{children}</div>
      {caption && <figcaption className="lkb-figcaption">{caption}</figcaption>}
    </figure>
  );
}
