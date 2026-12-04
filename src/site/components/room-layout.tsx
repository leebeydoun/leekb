import type { ReactNode } from "react";
import Link from "fumadocs-core/link";
import { HomeLayout } from "fumadocs-ui/layouts/home";
import { HomeHeader, HomeShell } from "./home/home-header";

/**
 * The frame of every page outside the guides: top bar, the page, footer. `room` sets the
 * accent colour (the blog is blue, projects are ink); the home page has none.
 */
export function RoomLayout({
  room,
  children,
}: {
  room?: "blog" | "projects";
  children: ReactNode;
}) {
  return (
    <HomeLayout
      slots={{ header: HomeHeader, container: HomeShell }}
      {...(room ? { "data-room": room } : {})}
    >
      <main id="main" className="lkb-home">
        {children}
      </main>
      <SiteFooter />
    </HomeLayout>
  );
}

function SiteFooter() {
  const links = [
    ...(__LKB_ROOMS__.guides
      ? [{ name: "Guides", href: __LKB_ROOMS__.guides }]
      : []),
    ...(__LKB_ROOMS__.blog ? [{ name: "Blog", href: "/blog" }] : []),
    ...(__LKB_ROOMS__.projects
      ? [{ name: "Projects", href: "/projects" }]
      : []),
  ];
  return (
    <footer className="lkb-footer">
      <div>
        <p className="lkb-footer-name">LeeKB</p>
        <p className="lkb-footer-note">
          Written and built by Lee Beydoun, in public and still growing.
        </p>
      </div>
      <nav aria-label="Rooms" className="lkb-footer-links">
        {links.map((link) => (
          <Link key={link.name} href={link.href}>
            {link.name}
          </Link>
        ))}
      </nav>
    </footer>
  );
}
