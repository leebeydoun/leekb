import type { CatalogueSubject } from "../site/lib/catalogue";

// Every guide, written or planned, grouped by subject. A guide counts as written once its
// folder exists in content/; until then it is listed as still being written.
export const subjects: CatalogueSubject[] = [
  {
    name: "Mathematics",
    guides: [
      {
        name: "Basic Mathematics",
        emblem: "square",
        folder: "basic-mathematics",
      },
      { name: "Proofs", emblem: "half-disc" },
      { name: "Linear Algebra", emblem: "bars" },
      { name: "Calculus", emblem: "stack" },
      { name: "Probability", emblem: "triangle-dot" },
    ],
  },
  {
    name: "Economics and finance",
    guides: [
      { name: "Financial Econometrics", emblem: "disc" },
      { name: "Game Theory", emblem: "stairs" },
    ],
  },
  {
    name: "Programming",
    guides: [
      { name: "Python", emblem: "quarter", folder: "python" },
      { name: "OCaml", emblem: "triangle" },
      { name: "Rust", emblem: "four-squares" },
    ],
  },
];
