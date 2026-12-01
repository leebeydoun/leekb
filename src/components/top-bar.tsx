"use client";
import type { ComponentProps, FC, ReactNode } from "react";
import Link from "fumadocs-core/link";
import { usePathname } from "fumadocs-core/framework";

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

type SearchTriggers =
  | {
      sm: FC<{ hideIfDisabled?: boolean; className?: string }>;
      full: FC<{ hideIfDisabled?: boolean; className?: string }>;
    }
  | false;

/**
 * The site's top bar: wordmark, rooms with the current one marked, search, theme and,
 * on lesson pages, the contents menu. The layout (notebook or home) supplies its own
 * search and theme components.
 */
export function TopBar({
  searchTrigger,
  themeSwitch: ThemeSwitch,
  menu,
  ...props
}: ComponentProps<"header"> & {
  searchTrigger: SearchTriggers;
  themeSwitch: FC<{ className?: string }> | false;
  menu?: ReactNode;
}) {
  const pathname = withoutBase(usePathname());

  return (
    <header {...props}>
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
          {searchTrigger && (
            <searchTrigger.full
              hideIfDisabled
              className="lkb-search max-md:hidden"
            />
          )}
          {searchTrigger && (
            <searchTrigger.sm
              hideIfDisabled
              className="lkb-icon-button md:hidden"
            />
          )}
          {ThemeSwitch && (
            // on phones the theme switch lives in the contents menu, when there is one
            <ThemeSwitch className={menu ? "lkb-theme max-md:hidden" : "lkb-theme"} />
          )}
          {menu}
        </div>
      </div>
    </header>
  );
}
