"use client";
import type { ComponentProps } from "react";
import { useHomeLayout } from "fumadocs-ui/layouts/home";
import { TopBar } from "../top-bar";

/** The top bar outside the guides, with search and theme from Fumadocs' home layout. */
export function HomeHeader(props: ComponentProps<"header">) {
  const { slots } = useHomeLayout();
  return (
    <TopBar
      {...props}
      className="lkb-bar sticky top-0 z-10"
      searchTrigger={slots.searchTrigger}
      themeSwitch={slots.themeSwitch}
    />
  );
}

/** The outer box of the home, blog and project pages: the top bar and the page, full width. */
export function HomeShell({
  children,
  "data-room": room,
}: ComponentProps<"main"> & { "data-room"?: string }) {
  return (
    <div data-room={room} className="lkb-home-shell">
      {children}
    </div>
  );
}
