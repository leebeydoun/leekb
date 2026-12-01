"use client";
import type * as PageTree from "fumadocs-core/page-tree";
import { usePathname } from "fumadocs-core/framework";
import { SidebarItem, useFolderDepth } from "fumadocs-ui/components/sidebar/base";
import { useRead } from "../lib/progress";

type MarkState = "read" | "here" | "todo";

/** A square progress mark: ticked when read, filled in the room colour where you are. */
export function ProgressMark({ state }: { state: MarkState }) {
  return (
    <svg className="lkb-mark" data-state={state} viewBox="0 0 12 12" aria-hidden>
      <rect className="lkb-mark-box" x="0.75" y="0.75" width="10.5" height="10.5" />
      {state === "read" && <path className="lkb-mark-tick" d="M3 6.2 5 8.2 9 3.8" />}
    </svg>
  );
}

const sameUrl = (a: string, b: string) =>
  (a.replace(/\/$/, "") || "/") === (b.replace(/\/$/, "") || "/");

/** A page in the contents sidebar. Lessons inside a chapter carry a progress mark. */
export function ContentsItem({ item }: { item: PageTree.Item }) {
  const depth = useFolderDepth();
  const pathname = usePathname();
  const active = sameUrl(item.url, pathname);
  const read = useRead(item.url);
  const isLesson = depth >= 2;
  const state: MarkState = active ? "here" : read ? "read" : "todo";

  return (
    <SidebarItem
      href={item.url}
      external={item.external}
      active={active}
      aria-current={active ? "page" : undefined}
      className="lkb-item"
      style={{ paddingInlineStart: `calc(${2 + 3 * depth} * var(--spacing))` }}
      icon={isLesson ? <ProgressMark state={state} /> : null}
    >
      <span>{item.name}</span>
      {isLesson && state === "read" && <span className="sr-only"> (read)</span>}
    </SidebarItem>
  );
}
