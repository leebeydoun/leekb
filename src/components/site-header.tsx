"use client";
import type { ComponentProps } from "react";
import Link from "fumadocs-core/link";
import { usePathname } from "fumadocs-core/framework";
import { useNotebookLayout } from "fumadocs-ui/layouts/notebook";
import { Masthead } from "./masthead";

// The site is served under a base path on GitHub Pages (e.g. /leekb/). Link adds it to
// hrefs itself; the current path still carries it, so strip it before matching rooms.
const base = import.meta.env.BASE_URL.replace(/\/$/, "");
const withoutBase = (path: string) =>
  base && path.startsWith(base) ? path.slice(base.length) || "/" : path;

// The rooms shown in the top bar. Blog and Projects join this list once they exist,
// so the bar never links to a page that isn't there.
const rooms = [
  {
    name: "Guides",
    href: "/maths/basic-proofs/introduction",
    match: (path: string) => /^\/(maths|python)(\/|$)/.test(path),
  },
];

/**
 * The site's top bar (wordmark, rooms with the current one marked, search, theme, menu),
 * followed by the page masthead, which fills the grid's full-width masthead row.
 */
export function SiteHeader(props: ComponentProps<"header">) {
  const { slots } = useNotebookLayout();
  const pathname = withoutBase(usePathname());

  return (
    <>
      <header
        id="nd-subnav"
        {...props}
        className="lkb-bar sticky [grid-area:header] top-(--fd-docs-row-1) z-10 layout:[--fd-header-height:56px]"
      >
        <div className="lkb-bar-inner">
          <Link href="/" className="lkb-wordmark">
            LeeKB
          </Link>
          <nav aria-label="Rooms" className="lkb-rooms">
            {rooms.map((room) => {
              const active = room.match(pathname);
              return (
                <Link
                  key={room.name}
                  href={room.href}
                  className="lkb-room"
                  data-active={active}
                  aria-current={active ? "page" : undefined}
                >
                  <span className="lkb-room-mark" aria-hidden />
                  {room.name}
                </Link>
              );
            })}
          </nav>
          <div className="lkb-bar-end">
            {slots.searchTrigger && (
              <slots.searchTrigger.full
                hideIfDisabled
                className="lkb-search max-md:hidden"
              />
            )}
            {slots.searchTrigger && (
              <slots.searchTrigger.sm
                hideIfDisabled
                className="lkb-icon-button md:hidden"
              />
            )}
            {slots.themeSwitch && (
              <slots.themeSwitch className="lkb-theme max-md:hidden" />
            )}
            {slots.sidebar && (
              <slots.sidebar.trigger className="lkb-menu md:hidden">
                Menu
              </slots.sidebar.trigger>
            )}
          </div>
        </div>
      </header>
      <Masthead />
    </>
  );
}
