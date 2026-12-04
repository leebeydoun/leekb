"use client";
import type { ComponentProps, FC, ReactNode } from "react";
import Link from "fumadocs-core/link";
import { usePathname } from "fumadocs-core/framework";

// The site is served under a base path on GitHub Pages (e.g. /leekb/). Link adds it to
// hrefs itself; the current path still carries it, so strip it before matching rooms.
const base = import.meta.env.BASE_URL.replace(/\/$/, "");
const withoutBase = (path: string) =>
  base && path.startsWith(base) ? path.slice(base.length) || "/" : path;

// The rooms shown in the top bar. Each joins once it has a page, so the bar never links to a
// page that isn't there.
const rooms = [
  ...(__LKB_ROOMS__.guides
    ? [
        {
          name: "Guides",
          href: __LKB_ROOMS__.guides,
          // every guide: anything that isn't home, the blog or projects
          match: (path: string) => !/^\/((blog|projects)(\/|$)|$)/.test(path),
        },
      ]
    : []),
  ...(__LKB_ROOMS__.blog
    ? [
        {
          name: "Blog",
          href: "/blog",
          match: (path: string) => /^\/blog(\/|$)/.test(path),
        },
      ]
    : []),
  ...(__LKB_ROOMS__.projects
    ? [
        {
          name: "Projects",
          href: "/projects",
          match: (path: string) => /^\/projects(\/|$)/.test(path),
        },
      ]
    : []),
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
          {/* no room for it on phones: there it lives in the contents menu, or follows the system */}
          {ThemeSwitch && <ThemeSwitch className="lkb-theme max-md:hidden" />}
          {menu}
        </div>
      </div>
    </header>
  );
}
