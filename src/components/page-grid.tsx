"use client";
import type { ComponentProps, CSSProperties } from "react";
import { useNotebookLayout } from "fumadocs-ui/layouts/notebook";

/**
 * The notebook layout's outer grid, with one extra row: a full-width masthead between the
 * top bar and the three columns (contents, reading column, "On this page"). Adapted from
 * Fumadocs' own container slot, keeping its sticky offsets and sidebar collapse.
 */
export function PageGrid(props: ComponentProps<"div">) {
  const { slots } = useNotebookLayout();
  const { collapsed } = slots.sidebar?.useSidebar?.() ?? {};
  const pageCol =
    "calc(var(--fd-layout-width,97rem) - var(--fd-sidebar-col) - var(--fd-toc-col))";

  return (
    <div
      id="nd-notebook-layout"
      data-sidebar-collapsed={collapsed}
      {...props}
      style={
        {
          gridTemplate: `"header header header header header"
"masthead masthead masthead masthead masthead"
"sidebar sidebar toc-popover toc-popover ."
"sidebar sidebar main toc ." 1fr / minmax(min-content, 1fr) var(--fd-sidebar-col) minmax(0, ${pageCol}) var(--fd-toc-col) minmax(min-content, 1fr)`,
          "--fd-docs-row-1": "var(--fd-banner-height, 0px)",
          "--fd-docs-row-2":
            "calc(var(--fd-docs-row-1) + var(--fd-header-height))",
          "--fd-docs-row-3":
            "calc(var(--fd-docs-row-2) + var(--fd-toc-popover-height))",
          "--fd-sidebar-col": collapsed ? "0px" : "var(--fd-sidebar-width)",
          ...props.style,
        } as CSSProperties
      }
      className={[
        "grid overflow-x-clip min-h-(--fd-docs-height) auto-cols-auto auto-rows-auto",
        "[--fd-docs-height:100dvh] [--fd-header-height:0px] [--fd-toc-popover-height:0px]",
        "[--fd-sidebar-width:0px] [--fd-toc-width:0px] [--fd-toc-col:var(--fd-toc-width)]",
        "[transition:--fd-sidebar-col_150ms]",
        props.className,
      ]
        .filter(Boolean)
        .join(" ")}
    />
  );
}
