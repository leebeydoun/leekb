"use client";
import type { ComponentProps } from "react";
import { useNotebookLayout } from "fumadocs-ui/layouts/notebook";
import { Masthead } from "./masthead";
import { TopBar } from "./top-bar";

/**
 * The lesson pages' header: the top bar, followed by the page masthead, which fills the
 * grid's full-width masthead row.
 */
export function SiteHeader(props: ComponentProps<"header">) {
  const { slots } = useNotebookLayout();

  return (
    <>
      <TopBar
        id="nd-subnav"
        {...props}
        className="lkb-bar sticky [grid-area:header] top-(--fd-docs-row-1) z-10 layout:[--fd-header-height:56px]"
        searchTrigger={slots.searchTrigger}
        themeSwitch={slots.themeSwitch}
        menu={
          slots.sidebar && (
            <slots.sidebar.trigger className="lkb-menu md:hidden">
              Menu
            </slots.sidebar.trigger>
          )
        }
      />
      <Masthead />
    </>
  );
}
