import type { ReactNode } from "react";
import type { LoaderPlugin } from "fumadocs-core/source";

/**
 * Short sidebar labels. A lesson's frontmatter or a chapter's meta.json can set
 * `sidebarTitle`, a shorter name that fits the contents on one line. Only the sidebar reads
 * it; page titles, mastheads, search and links keep the full name.
 */
export function sidebarTitlesPlugin(): LoaderPlugin {
  const read = (data: unknown) => {
    const title = (data as { sidebarTitle?: unknown } | undefined)
      ?.sidebarTitle;
    return typeof title === "string" && title ? title : undefined;
  };
  return {
    name: "lkb:sidebar-titles",
    transformPageTree: {
      file(node, filePath) {
        const title = filePath && read(this.storage.read(filePath)?.data);
        return title ? { ...node, sidebarTitle: title } : node;
      },
      folder(node, _folderPath, metaPath) {
        const title = metaPath && read(this.storage.read(metaPath)?.data);
        return title ? { ...node, sidebarTitle: title } : node;
      },
    },
  };
}

/** The label to show in the sidebar for a page-tree node. */
export const sidebarLabel = (node: { name: ReactNode }): ReactNode => {
  const title = (node as { sidebarTitle?: unknown }).sidebarTitle;
  return typeof title === "string" ? title : node.name;
};
