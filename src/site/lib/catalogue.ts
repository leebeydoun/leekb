import type * as PageTree from "fumadocs-core/page-tree";

/** The shape drawn beside a guide on the home page. */
export type Emblem =
  | "square"
  | "half-disc"
  | "bars"
  | "stack"
  | "triangle-dot"
  | "disc"
  | "stairs"
  | "quarter"
  | "triangle"
  | "four-squares";

/** A guide on the home page's list: written (its content folder exists) or planned. */
export type CatalogueGuide = {
  name: string;
  emblem: Emblem;
  /** the content folder holding the guide, once it has one */
  folder?: string;
};

/** The home page's list of guides, grouped by subject; set in src/guides/catalogue.ts. */
export type CatalogueSubject = { name: string; guides: CatalogueGuide[] };

export type Chapter = {
  name: string;
  /** a project chapter ("Project: ...") rather than a teaching chapter */
  project: boolean;
  lessons: string[];
};

export type Guide = {
  name: string;
  emblem: Emblem;
  /** the first lesson, for written guides */
  href?: string;
  chapters: Chapter[];
};

export type Subject = { name: string; guides: Guide[] };

const text = (name: unknown) => (typeof name === "string" ? name : "");

function pagesIn(node: PageTree.Node): string[] {
  if (node.type === "page") return [node.url];
  if (node.type === "folder")
    return [
      ...(node.index ? [node.index.url] : []),
      ...node.children.flatMap(pagesIn),
    ];
  return [];
}

function chaptersOf(folder: PageTree.Folder): Chapter[] {
  return folder.children
    .filter((node): node is PageTree.Folder => node.type === "folder")
    .map((chapter) => ({
      name: text(chapter.name),
      project: /^project:/i.test(text(chapter.name)),
      lessons: pagesIn(chapter),
    }));
}

/**
 * The guides for the home page, read from the page tree and the list of subjects. A guide
 * folder in content/ that the list doesn't name still shows up, under "More guides", so a new
 * guide appears without extra setup, and with no list at all every guide is listed there.
 */
export function readCatalogue(
  tree: PageTree.Root,
  subjects: CatalogueSubject[],
): Subject[] {
  const folders = new Map(
    tree.children
      .filter((node): node is PageTree.Folder => node.type === "folder")
      .map((folder) => [folder.$ref?.folder ?? text(folder.name), folder]),
  );

  const toGuide = (entry: CatalogueGuide): Guide => {
    const folder = entry.folder ? folders.get(entry.folder) : undefined;
    if (entry.folder) folders.delete(entry.folder);
    if (!folder)
      return { name: entry.name, emblem: entry.emblem, chapters: [] };
    return {
      name: text(folder.name) || entry.name,
      emblem: entry.emblem,
      href: pagesIn(folder)[0],
      chapters: chaptersOf(folder),
    };
  };

  const listed = subjects.map((subject) => ({
    name: subject.name,
    guides: subject.guides.map(toGuide),
  }));

  const unlisted = [...folders.values()].map((folder) =>
    toGuide({
      name: text(folder.name),
      emblem: "square",
      folder: folder.$ref?.folder ?? text(folder.name),
    }),
  );
  return unlisted.length
    ? [...listed, { name: "More guides", guides: unlisted }]
    : listed;
}

/** "18 chapters" or "13 chapters, 4 projects"; empty for a guide still being written. */
export function describeGuide(guide: Guide): string {
  const projects = guide.chapters.filter((chapter) => chapter.project).length;
  const chapters = guide.chapters.length - projects;
  if (!guide.chapters.length) return "";
  const parts = [`${chapters} ${chapters === 1 ? "chapter" : "chapters"}`];
  if (projects)
    parts.push(`${projects} ${projects === 1 ? "project" : "projects"}`);
  return parts.join(", ");
}
