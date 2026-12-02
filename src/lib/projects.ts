import { getPressContext } from "fumapress";

export type Project = {
  url: string;
  title: string;
  description?: string;
  kind?: string;
  year?: string;
  repo?: string;
  site?: string;
};

type SourcePage = {
  url: string;
  slugs: string[];
  data: {
    title?: string;
    description?: string;
    kind?: string;
    year?: string | number;
    repo?: string;
    site?: string;
  };
};

/** Is this page a project write-up? They live in content/projects/. */
export const isProject = (page: { slugs: string[] }) =>
  page.slugs[0] === "projects";

export const toProject = (page: unknown): Project => {
  const p = page as SourcePage;
  return {
    url: p.url,
    title: p.data.title ?? "",
    description: p.data.description,
    kind: p.data.kind,
    year: p.data.year === undefined ? undefined : String(p.data.year),
    repo: p.data.repo,
    site: p.data.site,
  };
};

/** Every project, newest year first, then by name. */
export async function readProjects(): Promise<Project[]> {
  const source = await getPressContext().getLoader();
  return (source.getPages() as unknown as SourcePage[])
    .filter(isProject)
    .map(toProject)
    .sort(
      (a, b) =>
        Number(b.year ?? 0) - Number(a.year ?? 0) ||
        a.title.localeCompare(b.title),
    );
}
