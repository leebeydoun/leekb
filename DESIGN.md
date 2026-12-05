---
name: LeeKB
description: Guides, a blog and projects by Lee Beydoun, set on one visible grid.
colors:
  paper: "#F2F2F0"
  surface: "#FFFFFF"
  code-ground: "#E6E6E3"
  ink: "#0A0A0A"
  text: "#2B2B29"
  ink-secondary: "#555553"
  grid-line: "#DDDDDA"
  mark-empty: "#858581"
  guides-red: "#E30613"
  guides-red-text: "#C1040F"
  blog-blue: "#0050B4"
  paper-dark: "#121211"
  surface-dark: "#1C1C1A"
  ink-dark: "#E6E6E2"
  text-dark: "#C6C6C0"
  ink-secondary-dark: "#A3A39E"
  grid-line-dark: "#2C2C2A"
  mark-empty-dark: "#6E6E6A"
  guides-red-text-dark: "#FF6159"
  blog-blue-dark: "#6EA6FF"
  diagram-ink: "#2B2521"
  diagram-muted: "#7A6D62"
  diagram-grid: "#E2D9CE"
  terracotta: "#C2421F"
  terracotta-tint: "#F5D5C6"
  teal: "#2F6F78"
  teal-tint: "#CFE2E3"
  ochre: "#B9770E"
  ochre-tint: "#F4E2BF"
  sage: "#557033"
  sage-tint: "#DCE5CC"
  plum: "#8A3E6B"
  plum-tint: "#EBD3E0"
  diagram-ink-dark: "#EFE6DA"
  diagram-muted-dark: "#A99C8F"
  diagram-grid-dark: "#3A322B"
  terracotta-dark: "#F08562"
  terracotta-tint-dark: "#4A2418"
  teal-dark: "#7FC0C6"
  teal-tint-dark: "#15302F"
  ochre-dark: "#E8B866"
  ochre-tint-dark: "#3D2E14"
  sage-dark: "#A8C383"
  sage-tint-dark: "#26301A"
  plum-dark: "#D88DB6"
  plum-tint-dark: "#3A1A2C"
typography:
  display:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "104px"
    fontWeight: 700
    lineHeight: 1
    letterSpacing: "-0.04em"
  display-section:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "64px"
    fontWeight: 700
    lineHeight: 1.0625
    letterSpacing: "-0.03em"
  headline:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "28px"
    fontWeight: 700
    lineHeight: 1.214
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "21px"
    fontWeight: 700
    lineHeight: 1.333
    letterSpacing: "-0.01em"
  title-small:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "17px"
    fontWeight: 600
    lineHeight: 1.412
  lead:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "21px"
    fontWeight: 500
    lineHeight: 1.429
  body:
    fontFamily: "Noto Sans, Helvetica Neue, Arial, sans-serif"
    fontSize: "1.03125rem"
    fontWeight: 460
    lineHeight: 1.65
  body-small:
    fontFamily: "Noto Sans, Helvetica Neue, Arial, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1.429
  nav:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.333
  small:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "14px"
    fontWeight: 400
    lineHeight: 1.357
  caption:
    fontFamily: "Archivo, Helvetica Neue, Arial, sans-serif"
    fontSize: "13px"
    fontWeight: 400
    lineHeight: 1.385
  code:
    fontFamily: "Geist Mono, ui-monospace, monospace"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.6
  code-inline:
    fontFamily: "Geist Mono, ui-monospace, monospace"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.5
  diagram-variable:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "18px"
    fontWeight: 400
    lineHeight: 1.222
  diagram-number:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "15px"
    fontWeight: 400
    lineHeight: 1.2
  diagram-label:
    fontFamily: "Source Serif 4, Georgia, serif"
    fontSize: "15px"
    fontWeight: 600
    lineHeight: 1.2
rounded:
  none: "0px"
spacing:
  2xs: "2px"
  xs: "4px"
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "20px"
  2xl: "24px"
  3xl: "32px"
  4xl: "40px"
  5xl: "48px"
  6xl: "64px"
  7xl: "96px"
  page-margin: "40px"
  grid-column: "100px"
  measure: "37.5rem"
  sidebar: "300px"
  toc: "260px"
  rule: "2px"
  hairline: "1px"
components:
  statement-block:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.text}"
    typography: "{typography.body}"
    rounded: "{rounded.none}"
    padding: "16px 20px 18px"
  code-block:
    backgroundColor: "{colors.code-ground}"
    textColor: "{colors.ink}"
    typography: "{typography.code}"
    rounded: "{rounded.none}"
    padding: "14px 16px 16px"
  search-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink-secondary}"
    typography: "{typography.small}"
    rounded: "{rounded.none}"
    padding: "7px 12px"
    height: "34px"
  toggle-selected:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "7px 14px"
  toggle-default:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.none}"
    padding: "7px 14px"
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
  guide-spine:
    backgroundColor: "{colors.guides-red}"
    textColor: "{colors.surface}"
    width: "72px"
  topic-chip:
    textColor: "{colors.ink}"
    typography: "{typography.small}"
    rounded: "{rounded.none}"
    padding: "6px 12px"
    height: "30px"
---

<!-- Source of truth until the code lands: the Figma file "Documentation Shape"
(https://www.figma.com/design/vAluWxzgrP5AQmiSbKIHVP/Documentation-Shape), pages Foundations,
Components, Diagrams and Screens. Re-run /impeccable document once the build exists, so this file
records the shipped tokens rather than the designed ones. -->

# Design System: LeeKB

## Overview

**Creative North Star: "The Gridded Study"**

LeeKB is a study wall built on a Swiss poster grid. One visible master grid governs every page: the
12-column lines show through the masthead, a 2px ink rule closes it, and everything below hangs from
the same columns. The grid never changes from page to page. What changes is the masthead figure,
a small flat geometric composition that gives each guide, chapter, post or project its own face.

Underneath the poster is a reading room. The reading text is a calm serif column of about 65
characters, with generous leading and more space above headings than below, because the guides
and the blog are long and should be a pleasure to stay in. Interface text, labels and titles are a
tight grotesque. Maths figures are warmer than the interface: brown-black ink and five muted hues,
drawn like a careful textbook, not a dashboard.

The site has three rooms, Guides, Blog and Projects, and each one has its own signal colour.
Everything else is shared: one grid, one type system, one set of components.

**Key Characteristics:**
- A visible 12-column grid in every masthead, closed by a 2px ink rule.
- Square corners everywhere. Squares are the interface's mark; circles belong to maths.
- One signal colour per room: red for Guides, blue for Blog, ink for Projects.
- Serif reading text, grotesque interface text, mono code.
- Warm, five-hue diagrams, each a framed window onto one endless squared plane.
- Progress marks (done, here, to do) wherever a reader moves through a guide.

## Colors

Poster paper and ink, one signal colour per room, and a separate warm palette for diagrams.

### Primary
- **Guides Red** (`guides-red`): the Guides signal. Room markers, the guide card spine, the
  "you are here" progress mark and masthead figures in Guides. As text it darkens to
  **Guides Red Text** (`guides-red-text`) so links, labels and numbers pass AA on paper.
- **Blog Blue** (`blog-blue`): the Blog signal. Same jobs as Guides Red, inside the Blog. It is dark
  enough to work as text and as a mark.
- **Projects Ink** (`ink`): Projects has no hue. Its marker, figures and accents are ink.

### Neutral
- **Poster Paper** (`paper`): the page ground everywhere.
- **White Card** (`surface`): statement blocks, guide cards, project tiles, the search field.
- **Code Ground** (`code-ground`): code blocks only.
- **Ink** (`ink`): headings, bold, links, interface labels, 2px rules, borders and done progress marks.
- **Text** (`text`): running prose in the reading column. One step softer than ink, so headings and bold stand out and long reading doesn't glare, especially in dark mode.
- **Secondary Ink** (`ink-secondary`): metadata, captions, sidenotes and placeholder text.
- **Grid Line** (`grid-line`): the masthead grid, hairline row dividers and planned guide emblems.
- **Empty Mark** (`mark-empty`): outlines of to-do progress marks.

Every neutral and accent has a dark value (the `-dark` tokens). In dark mode the paper becomes
near-black, ink becomes off-white, and the room colours shift to their lighter text-safe versions.
Guides Red stays the same as a mark.

### Diagram palette
Diagrams use their own warmer tokens, never the interface ones: **Diagram Ink** (`diagram-ink`), a
brown-black for axes, outlines and the main shape; **Diagram Muted** (`diagram-muted`) for
secondary labels; **Diagram Grid** (`diagram-grid`) for graph paper; and five hues, each with a pale
tint for areas: **Terracotta** (the focus), **Teal** (a second thing to compare), **Ochre** (a third
series, or warm objects such as oranges), **Sage** (sets, regions, a fourth series) and **Plum** (a
spare fifth). Diagram paper is the page ground, so knock-outs behind labels always match.

### Named Rules
**The One Room, One Signal Rule.** Inside a room, accents use only that room's colour. A blog page
never shows Guides Red. A page that spans rooms, such as the home page, switches accent per section.

**The Accent Is a Signal Rule.** Room colour marks position and action: the current room, where you
are in a guide, links that move you on. It is never a background wash or decoration.

**The Three Hues Rule.** A diagram uses at most three hues. Terracotta is always the focus, then
teal, ochre, sage and plum in that order. Every colour also gets a text label, so nothing depends on
colour alone.

**The Ochre Label Rule.** Ochre is bright enough for lines and areas but not for small text. An
ochre thing gets its label in diagram ink.

## Typography

**Display Font:** Archivo (with Helvetica Neue, Arial)
**Body Font:** Noto Sans (with Helvetica Neue, Arial)
**Maths Font:** Source Serif 4 in figures; KaTeX in text
**Label/Mono Font:** Archivo for labels; Geist Mono for code

**Character:** A tight poster grotesque for everything you navigate by, an open humanist sans for
everything you read, and a plain mono for code. Maths is set in a serif, in figures and in the
text, so the x in a diagram is the same x as in the sentence and maths stands apart from words.

### Hierarchy
- **Display** (700, 104px, line-height 1, tracking -4%): the masthead title of a lesson, post,
  project or the home page. One per page, flush left.
- **Display Section** (700, 64px, 68px): large section titles and the phone masthead title (set at
  56px on phones).
- **Headline** (700, 28px, 34px): H2 inside reading text and room headings on the home page.
- **Title** (700, 21px, 28px): H3, list titles, project names.
- **Title Small** (600, 17px, 24px): H4, guide names in lists.
- **Lead** (500, 21px, 30px): the opening paragraph of a lesson or post, in Archivo.
- **Body** (Noto Sans; 460 in light, 420 in dark, bold 150 heavier; 1.03125rem (16.5px),
  line-height 1.65; chosen for its roomy letter and word spacing and clear full stops): all reading
  text. Measure about 65 to 70 characters (a 37.5rem column). Sizes are in rem so the text follows
  the reader's browser text size. Paragraphs use `text-wrap: pretty`, and on screens 1024px and
  wider they are justified with hyphenation (narrower screens stay left-aligned); list items are spaced like
  short paragraphs.
- **Body Small** (Noto Sans 400, 1rem, 1.6): figure captions, card descriptions.
- **Label** (700, 14px, 20px): statement labels, section labels, link actions such as "Resume →".
- **Nav / Small / Caption** (400; 15/20, 14/19, 13/18): navigation, metadata, captions and sidenotes.
- **Code** (Geist Mono 400, 15px, 24px) and **Code Inline** (16px, 24px).
- **Diagram Variable / Number / Label** (Source Serif 4: italic 18/22, regular 15/18, semibold
  15/18): letters and expressions, numbers on axes, names of objects.

### Named Rules
**The Two Voices Rule.** Archivo for the interface, Noto Sans for reading. A paragraph a reader
should settle into is always Noto Sans; a thing they click or scan is always Archivo.

**The Same x Rule.** Maths in figures is set in Source Serif, italic for letters, so it matches
the KaTeX in the text. Inline KaTeX is sized to the reading text's height, set in ink (a step
stronger than the running text) and thickened to a semibold, so maths stands out from the words
without competing with bold key terms.

**The Bleed Rule.** On desktop, wide display maths may use the 60px (3.75rem) beside the reading
column, the most that clears the contents and "On this page" at every width from 1024px. A
top-level display bleeds both ways and stays centered on the column. A display inside a statement,
proof, example or list bleeds right only, and only when it doesn't fit its frame, so short ones
stay centered in their box. Anything wider still scrolls.

## Layout

A 1280px canvas with 40px page margins and a visible 12-column grid of 100px columns. The masthead
shows the grid lines; below its 2px rule, a reading page has three columns: contents with progress
marks on the left (300px), the reading column in the middle (37.5rem, 600px at the default text size) and "On this page" plus
sidenotes on the right (260px).

Vertical rhythm comes from the spacing scale (2 to 96px). Headings take more space above than below
(48px above an H2). Statement blocks, code and figures sit inside the reading column at its full
width.

On phones (390px) the margins become 20px and the grid shows four lines. The masthead stacks the
path over the title with the figure top right. Contents collapse into a one-line bar with progress
marks and "Open". The reading column runs full width at the same type sizes. The pager stacks
previous over next.

The home page uses the same grid: a compact masthead, a "Continue where you left off" strip shown
only to returning readers, then the Guides catalogue grouped by subject in three columns, the Blog
(latest posts with search, topics and a by-year archive beside them) and Projects as a row of
tiles. Every list grows by adding rows or columns, never by changing the layout.

## Elevation & Depth

Flat. There are no shadows anywhere. Depth comes from rules and ground: a 2px ink rule separates
major regions, a 1px grid line separates rows, and white cards with 2px ink borders lift statement
blocks, guide cards and project tiles off the paper.

### Named Rules
**The Rule, Not Shadow Rule.** If something needs separating, draw a rule or a border. Never a shadow,
blur or gradient.

## Shapes

Square corners on every element (0px radius). Borders are 2px ink for anything that holds content
and 1px grid line for row dividers. The recurring marks are squares: the 10 to 12px room marker,
progress marks and statement markers.

Circles appear only in maths: points on graphs and number lines stay round (filled when included,
hollow when excluded), as in any maths book. Masthead figures and guide emblems are flat
compositions of squares, bars, circles, quarter circles and triangles in the room colour and ink.

### Named Rules
**The Square Interface Rule.** If it is interface, it is square. If it is maths, it may be round.

## Components

### Navigation
- **Top bar:** LeeKB wordmark, then Guides, Blog and Projects in nav type. The current room is bold
  with its room-coloured square marker before it. Search sits on the right as a square field with a
  ⌘K hint. A 2px ink rule closes the bar.
- **Phone:** wordmark and current room on the left, Search and Menu on the right.

### Masthead
- The visible grid, a path line (guide, chapter, lesson position), a Display title flush left and
  the page's geometric figure on the right, closed by a 2px ink rule.

### Progress marks
- **Done:** a filled ink square with a tick. **Here:** a filled room-colour square. **To do:** an
  empty square with a 1.5px outline. Used in the contents column, the phone contents bar, guide cards
  and the home page's Continue strip.

### Statement blocks (signature component)
- **Style:** white card, 2px ink border, square corners, padding 16px 20px 18px.
- **Header:** a room-colour square marker, then the kind and number in Label type ("Definition 1.1")
  and the title. Body in Body Small serif.
- **Kinds:** Definition, Theorem, Example and Proof share the shape. Proof's label is fixed.

### Code blocks
- **Style:** code ground, 2px ink border, a header row with the filename in Label type and "Copy" in
  the room's accent text colour, separated by a 2px rule. Code padding 14px 16px 16px.

### Notes and sidenotes
- **Note:** hairline grid rules above and below, a room-colour Label ("Tip"), serif body.
- **Sidenotes:** numbered in the room's accent text colour, set in Small Archivo in the right column.
  On phones they move inline below their paragraph.

### Cards
- **Guide card:** white card with a 2px border and a room-colour spine carrying the number. Holds
  the title, a one-line description, facts, progress marks and a "Continue" or "Start" action.
- **Guide row (catalogue):** a 44px emblem, the guide name in Title Small and its status. Planned
  guides have grey emblems and say "Chapters to come".
- **Project tile:** an ink figure panel above a white body with the name, a description and type and
  year.

### Inputs and chips
- **Search field:** white, 1.5px ink border, square, Small type in secondary ink, with a key hint.
- **Topic chip:** 1px grid-line border, square, Small type.
- **Toggle:** a square button, ink fill with paper text when selected, white with an ink border
  otherwise.

### Pager
- Previous and next side by side, each under a 2px ink rule, with a small label ("Next 1.3") and
  the title in Title type. The next title uses the room's accent text colour. On phones they stack.

### Figures and diagrams
- A figure is a window onto one endless plane (`GridLines` in `src/site/components/grid-lines.tsx`),
  with a 1px diagram-muted border around a faint grid on diagram paper. Every grid line is diagram
  grid at 45%. A figure measured against the grid can add major lines, every nth line at 60% and the
  rest at 30%. The grid falls on the figure's own unit, so ticks and lattice points land on its
  lines.
- Lines that go on forever, such as number lines and axes, run out through the border instead of
  ending in arrowheads.
- The caption sits under the frame. It starts with "Figure 5.2" in terracotta Label type, then the
  caption in Body Small.
- Lines come in four weights: 1px grid, 1.5px axes and ticks, 2.5px curves and shapes, 4px to
  highlight one part. Construction lines are 1.5px dashed muted. Line ends are rounded.
- Kit: points (filled or hollow, in terracotta, teal or ink), solid arrowheads, the figure caption,
  a slider (a square handle on a 2px track, filled in the variable's hue) and toggle buttons.

## Do's and Don'ts

### Do:
- **Do** show the 12-column grid in every masthead and close it with a 2px ink rule.
- **Do** keep reading text at 1.125rem with 1.65 leading in a column of about 37.5rem, in rem so it follows the reader's text size.
- **Do** use only the current room's colour for accents, switching per section on mixed pages.
- **Do** give each guide, chapter, post and project its own flat geometric figure from squares, bars,
  circles, quarter circles and triangles.
- **Do** draw diagrams in diagram ink first and add at most three hues, with terracotta as the focus
  and a text label for every colour.
- **Do** mark placeholders as placeholders. Never invent posts, projects, dates or counts.

### Don't:
- **Don't** round corners on any interface element.
- **Don't** use shadows, gradients or blur.
- **Don't** put Guides Red on a Blog page, or Blog Blue in Guides.
- **Don't** put diagrams in cards or rounded boxes. The plane's hairline frame is the only border.
- **Don't** set small text in ochre.
- **Don't** copy Anthropic's typefaces, signature colours or branding. claude.com/resources is a
  reference for feel only.
