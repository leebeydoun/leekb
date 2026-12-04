import Link from "fumadocs-core/link";
import { getPressContext } from "fumapress";
import { readProjects, toProject } from "../../lib/projects";
import { ChapterFigure } from "../masthead";
import { RoomMasthead, seedOf } from "../room-masthead";

/** A project write-up: masthead, the project's details down the left, the reading column. */
export async function ProjectPage({ page }: { page: unknown }) {
  const project = toProject(page);
  const body = await getPressContext().getPageBody(page as never);

  return (
    <>
      <RoomMasthead
        path={[
          <Link key="projects" href="/projects">
            Projects
          </Link>,
          ...(project.kind ? [project.kind] : []),
        ]}
        title={project.title}
        seed={seedOf(project.url)}
      />
      <div className="lkb-article-grid">
        <aside className="lkb-article-meta" aria-label="About this project">
          <dl>
            {project.kind && (
              <div>
                <dt>Kind</dt>
                <dd>{project.kind}</dd>
              </div>
            )}
            {project.year && (
              <div>
                <dt>Year</dt>
                <dd>{project.year}</dd>
              </div>
            )}
            {(project.repo || project.site) && (
              <div>
                <dt>Links</dt>
                <dd>
                  <ul className="lkb-topic-list">
                    {project.site && (
                      <li>
                        <a href={project.site}>Website</a>
                      </li>
                    )}
                    {project.repo && (
                      <li>
                        <a href={project.repo}>Source code</a>
                      </li>
                    )}
                  </ul>
                </dd>
              </div>
            )}
          </dl>
        </aside>
        <article className="lkb-article">
          {project.description && (
            <p className="lkb-lead">{project.description}</p>
          )}
          <div className="prose">{body?.node}</div>
          <p className="lkb-article-end">
            <Link href="/projects" className="lkb-arrow-link">
              <span aria-hidden>← </span>All projects
            </Link>
          </p>
        </article>
      </div>
    </>
  );
}

/** /projects: a card per project. */
export async function ProjectsIndex() {
  const projects = await readProjects();
  return (
    <>
      <RoomMasthead
        path={[
          "Projects",
          `${projects.length} ${projects.length === 1 ? "project" : "projects"}`,
        ]}
        title="Projects"
        seed={6}
      />
      <div className="lkb-section">
        <ProjectCards projects={projects} />
      </div>
    </>
  );
}

export function ProjectCards({
  projects,
}: {
  projects: Awaited<ReturnType<typeof readProjects>>;
}) {
  return (
    <ul className="lkb-cards">
      {projects.map((project) => (
        <li key={project.url} className="lkb-card">
          <div className="lkb-card-art">
            <ChapterFigure seed={seedOf(project.url)} />
          </div>
          <div className="lkb-card-body">
            <Link href={project.url} className="lkb-card-title">
              {project.title}
            </Link>
            {project.description && (
              <p className="lkb-card-text">{project.description}</p>
            )}
            {(project.kind || project.year) && (
              <p className="lkb-card-meta">
                {[project.kind, project.year].filter(Boolean).join(" · ")}
              </p>
            )}
          </div>
        </li>
      ))}
    </ul>
  );
}
