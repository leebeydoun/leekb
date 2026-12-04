# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Fumadocs (via Fumapress), with MDX and KaTeX, built statically for GitHub Pages at `https://leebeydoun.github.io/leekb`. Confirmed: the site stays on Fumadocs. The new design is built on top of it with custom styling and layouts, keeping MDX content, KaTeX maths, the custom remark directives and the interactive illustration components working.

## Users

- **Self-learners** working through the guides on their own, one chapter at a time, often over many sittings. They need to find their place, read long explanations comfortably and check their understanding with exercises and quizzes.
- **Lee, studying in public.** The site is Lee's own record of learning. Writing the explanations is part of how Lee learns, so the site has to make writing and publishing new material easy.
- **Fellow developers** who come for blog posts and project write-ups, often from a shared link, and may never open a guide.

Employers and recruiters are not a target audience.

## Product Purpose

LeeKB is Lee Beydoun's personal website. It has three parts:

1. **Guides:** learning materials written in Lee's own words. They are called guides, not books, because they exist only online. Built so far: Basic Mathematics (18 chapters, from basic proofs to determinants) and Python Volume I (13 chapters, 4 projects, and a downloadable exercise folder that has been tested). Planned, and the list will keep growing: Proofs, Linear Algebra, Calculus, Probability, Financial Econometrics, Game Theory, OCaml and Rust.
2. **Blog:** a mix of code, maths, writing and whatever else Lee is thinking about. Not built yet. Expected to grow to hundreds of posts, so it needs search, topics and a by-year archive.
3. **Projects:** a showcase of mixed work: software, maths explorations and written pieces. Not built yet. Named projects so far: MataUI, SimIt, PowerChart, Vision Grid and PowerBook (descriptions not yet supplied).

Success means a reader can start a guide and keep coming back to it, and that the blog and projects feel like they belong to the same thoughtful home rather than being bolted on.

## Positioning

These are the explanations Lee wanted when first meeting the material, written while relearning the material, so they keep the learner's point of view. The guides are paced and structured (chapter folders, lesson pages, per-lesson exercises, summaries, quizzes, interactive figures). Most personal sites have blog posts or notes. LeeKB has full, book-length guides.

## Operating Context

- Content is written as MDX in `content/`. A guide is a subject such as Basic Mathematics, each chapter is a folder and each lesson is a page. Maths uses KaTeX and custom directives for statements (definitions, theorems, proofs, examples), and every lesson has its own exercises.
- Quizzes live in `public/quizzes`, and downloadable exercise bundles in `public/downloads`. The Python exercises are a `uv` project that the build checks.
- The code is split in two. `src/site` is the core design: layout, rooms, statement blocks, quizzes and the diagram kit, and it builds with no guides at all. `src/guides/<guide>` holds a guide's own figures, interactive diagrams and directives, registered in `src/guides/index.ts`. The site never imports a guide.
- Lee runs the dev server locally, and the writing follows the house rules in `prose-check.md`.

## Capabilities and Constraints

- Working now: the Basic Mathematics guide, Python Volume I, search, quizzes, exercise downloads, maths figures and the summary accordion.
- Not built yet: the blog, the projects showcase and a real home page. The home page is currently a short "About Me" page.
- Open decisions: how blog posts and projects are modelled (tags, categories, dates), and whether there will be RSS or a newsletter.

## Brand Commitments

- The site is called **LeeKB** and the owner's name is **Lee Beydoun**.
- The voice is first person, plain and explanatory, with no em dashes (see `prose-check.md`).
- Reference the owner named (a starting point, not binding): the Claude resources hub, https://claude.com/resources, for the overall feel. LeeKB must keep its own identity and must not copy Anthropic's typefaces, signature colours or branding.

## Evidence on Hand

- `content/basic-mathematics/` (18 chapters) and `content/python/` (Volume I chapters and projects) contain real, finished content to design against.
- Quizzes are in `public/quizzes/` and exercise downloads in `public/downloads/`.
- The project names above are real, but there are no project descriptions yet. There are no blog posts, project write-ups, testimonials, reader counts or portraits yet. Design must not invent any of these. Use clearly marked placeholders.

## Product Principles

1. **Reading should be a pleasure, not just possible.** Long-form explanations with maths and code are the core, in the guides and the blog alike. Comfortable is the floor. The goal is pages people enjoy staying on: generous type and rhythm, well-set maths, code and figures, and small typographic details that reward attention. Everything else serves the reading.
2. **Always know where you are.** In a guide, the reader should always see the guide, the chapter, the lesson and what comes next.
3. **One home, three rooms.** Guides, blog and projects share one identity and one set of components. Each has its own structure, but they are clearly the same place.
4. **Honest and in progress.** The site is a learning record that is still growing. Show what exists and never fake completeness or social proof.
5. **Easy to keep writing.** Design choices must keep adding a new lesson, guide, post or project cheap for one author.

## Accessibility & Inclusion

The site is for long reading sessions, so it needs comfortable text sizes and line lengths, a full dark mode, and maths and figures that stay readable in both themes. It should aim for WCAG 2.2 AA contrast. No product-specific needs beyond that have been established.
