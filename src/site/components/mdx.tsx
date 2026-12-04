import { Accordion, Accordions } from "fumadocs-ui/components/accordion";
import { Download } from "./download";
import { Quiz } from "./quiz";
import {
  Conjecture,
  Corollary,
  Definition,
  Example,
  Exercise,
  Lemma,
  Proof,
  Proposition,
  Ref,
  Remark,
  SeeAlso,
  Solution,
  Theorem,
} from "./statement";

/**
 * The site's own content components, available on every page of every guide: statement blocks,
 * proofs and solutions, references, quizzes, downloads and accordions. Most are created from
 * directives by remark-components. Guides add their own figures and diagrams on top (see
 * src/guides/index.ts).
 */
export const siteMdxComponents = {
  Accordion,
  Accordions,
  Download,
  Quiz,
  Conjecture,
  Corollary,
  Definition,
  Example,
  Exercise,
  Lemma,
  Proof,
  Proposition,
  Ref,
  Remark,
  SeeAlso,
  Solution,
  Theorem,
};
