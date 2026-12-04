import type { ReactNode } from "react";
import { Accordion, Accordions } from "fumadocs-ui/components/accordion";

type StatementProps = {
  /** anchor for linking and for :ref{#...} */
  id?: string;
  /** optional name shown after the number, e.g. "Even and odd" */
  title?: string;
  /** filled in at build time by remark-statements */
  number?: string;
  children: ReactNode;
};

// every kind of statement shares one box; the kind and number are its label
const kinds = [
  "Definition",
  "Theorem",
  "Lemma",
  "Proposition",
  "Corollary",
  "Conjecture",
  "Example",
  "Remark",
  "Exercise",
] as const;

function createStatement(kind: (typeof kinds)[number]) {
  function Statement({ id, title, number, children }: StatementProps) {
    // number is missing if the remark plugin didn't run, e.g. a dev server started before it was added
    const label = number ? `${kind} ${number}` : kind;
    return (
      <div id={id} className="lkb-statement" data-kind={kind.toLowerCase()}>
        <p className="lkb-statement-head">
          <span className="lkb-statement-mark" aria-hidden />
          {id ? (
            <a href={`#${id}`} className="lkb-statement-label no-underline">
              {label}
            </a>
          ) : (
            <span className="lkb-statement-label">{label}</span>
          )}
          {title && <span className="lkb-statement-title">{title}</span>}
        </p>
        {children}
      </div>
    );
  }
  Statement.displayName = kind;
  return Statement;
}

export const Definition = createStatement("Definition");
export const Theorem = createStatement("Theorem");
export const Lemma = createStatement("Lemma");
export const Proposition = createStatement("Proposition");
export const Corollary = createStatement("Corollary");
export const Conjecture = createStatement("Conjecture");
export const Example = createStatement("Example");
export const Remark = createStatement("Remark");
export const Exercise = createStatement("Exercise");

/** A link to an outside source, e.g. "See also: Wikipedia: Linear equation". */
export function SeeAlso({
  source,
  sourceTitle,
}: {
  source: string;
  sourceTitle?: string;
}) {
  return (
    <p className="lkb-see-also">
      See also:{" "}
      <a href={source} target="_blank" rel="noreferrer">
        {sourceTitle ?? source}
      </a>
    </p>
  );
}

/** An unnumbered proof, ending with a filled square (∎) and a link to an outside source for it. */
export function Proof({
  source,
  sourceTitle,
  children,
}: {
  source?: string;
  /** filled in at build time from the source URL, e.g. "Wikipedia: Euclidean division" */
  sourceTitle?: string;
  children: ReactNode;
}) {
  return (
    <div className="lkb-proof">
      <p className="lkb-proof-label">Proof</p>
      {children}
      {source && <SeeAlso source={source} sourceTitle={sourceTitle} />}
      <span className="lkb-proof-end" role="img" aria-label="end of proof" />
    </div>
  );
}

export { Ref } from "./ref";

/** A worked solution, collapsed until the reader opens it. Put it inside an ::::exercise. */
export function Solution({ children }: { children: ReactNode }) {
  return (
    // data-ref-skip keeps the solution out of hover previews of the exercise
    <div data-ref-skip>
      <Accordions className="my-4">
        <Accordion title="Solution">{children}</Accordion>
      </Accordions>
    </div>
  );
}
