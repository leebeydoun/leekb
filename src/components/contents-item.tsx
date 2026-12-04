"use client";
import { useMemo, type ReactNode } from "react";
import type * as PageTree from "fumadocs-core/page-tree";
import { usePathname } from "fumadocs-core/framework";
import { useTreeContext, useTreePath } from "fumadocs-ui/contexts/tree";
import {
  SidebarFolder,
  SidebarFolderContent,
  SidebarFolderTrigger,
  SidebarItem,
  useFolderDepth,
} from "fumadocs-ui/components/sidebar/base";
import { useRead } from "../lib/progress";
import { sidebarLabel } from "../lib/sidebar-titles";

type MarkState = "read" | "here" | "todo";

/** A square progress mark: ticked when read, filled in the room colour where you are. */
export function ProgressMark({ state }: { state: MarkState }) {
  return (
    <svg
      className="lkb-mark"
      data-state={state}
      viewBox="0 0 12 12"
      aria-hidden
    >
      <rect
        className="lkb-mark-box"
        x="0.75"
        y="0.75"
        width="10.5"
        height="10.5"
      />
      {state === "read" && (
        <path className="lkb-mark-tick" d="M3 6.2 5 8.2 9 3.8" />
      )}
    </svg>
  );
}

const sameUrl = (a: string, b: string) =>
  (a.replace(/\/$/, "") || "/") === (b.replace(/\/$/, "") || "/");

/**
 * Numbers for the guide in the sidebar: each chapter by its place among the guide's
 * chapters ("2"), each lesson by its chapter and its place in it ("2.3").
 */
function useNumbers() {
  const { root } = useTreeContext();
  return useMemo(() => {
    const chapters = new Map<string, number>();
    const lessons = new Map<string, string>();
    const folders = root.children.filter(
      (node): node is PageTree.Folder => node.type === "folder",
    );
    folders.forEach((folder, i) => {
      chapters.set(folder.$id ?? String(folder.name), i + 1);
      folder.children
        .filter((node): node is PageTree.Item => node.type === "page")
        .forEach((page, j) => lessons.set(page.url, `${i + 1}.${j + 1}`));
    });
    return { chapters, lessons };
  }, [root]);
}

/** A chapter in the sidebar: its number and name; open while you're inside it. */
export function ContentsFolder({
  item,
  children,
}: {
  item: PageTree.Folder;
  children: ReactNode;
}) {
  const path = useTreePath();
  const { chapters } = useNumbers();
  const number = chapters.get(item.$id ?? String(item.name));
  const active = path.includes(item);

  return (
    <SidebarFolder
      active={active}
      defaultOpen={item.defaultOpen}
      collapsible={item.collapsible}
      className="lkb-chapter"
      data-active={active}
    >
      <SidebarFolderTrigger className="lkb-chapter-trigger">
        {number !== undefined && (
          <span className="lkb-number" aria-hidden>
            {number}
          </span>
        )}
        <span>{sidebarLabel(item)}</span>
      </SidebarFolderTrigger>
      <SidebarFolderContent>{children}</SidebarFolderContent>
    </SidebarFolder>
  );
}

/** A separator in a guide, such as "Volume I": a small heading over its chapters. */
export function ContentsSeparator({ item }: { item: PageTree.Separator }) {
  return <p className="lkb-separator">{item.name}</p>;
}

/** A page in the contents sidebar. Lessons carry their number and a progress mark. */
export function ContentsItem({ item }: { item: PageTree.Item }) {
  const depth = useFolderDepth();
  const pathname = usePathname();
  const { lessons } = useNumbers();
  const active = sameUrl(item.url, pathname);
  const read = useRead(item.url);
  const isLesson = depth >= 1;
  const number = lessons.get(item.url);
  const state: MarkState = active ? "here" : read ? "read" : "todo";

  return (
    <SidebarItem
      href={item.url}
      external={item.external}
      active={active}
      aria-current={active ? "page" : undefined}
      className="lkb-item"
      icon={isLesson ? <ProgressMark state={state} /> : null}
    >
      {number && (
        <span className="lkb-number" aria-hidden>
          {number}
        </span>
      )}
      <span>{sidebarLabel(item)}</span>
      {isLesson && state === "read" && <span className="sr-only"> (read)</span>}
    </SidebarItem>
  );
}
