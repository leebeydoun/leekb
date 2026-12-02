import type { AppShape, PressPlugin } from "fumapress";
import {
  ProjectPage,
  ProjectsIndex,
} from "../components/projects/project-pages";
import { RoomLayout } from "../components/room-layout";
import { isProject } from "./projects";

function ProjectsIndexRoute() {
  return (
    <RoomLayout room="projects">
      <ProjectsIndex />
    </RoomLayout>
  );
}

/** Project write-ups (content/projects/) in the Projects room, and the /projects index. */
export function projectsPlugin<
  C extends AppShape = AppShape,
>(): PressPlugin<C> {
  return {
    name: "lkb:projects",
    renderPage({ page }) {
      if (!isProject(page as { slugs: string[] })) return;
      return (
        <RoomLayout room="projects">
          <ProjectPage page={page} />
        </RoomLayout>
      );
    },
    createPages({ createPage }) {
      createPage({
        path: "/(projects)/projects",
        component: ProjectsIndexRoute,
      });
    },
  };
}
