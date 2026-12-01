import { useEffect, useSyncExternalStore } from "react";

// Reading progress, kept in this browser only. A lesson counts as read once the reader
// reaches the end of it. Nothing is sent anywhere.
const KEY = "lkb:progress";

type Store = Record<string, true>;

const listeners = new Set<() => void>();
let cachedRaw: string | null = null;
let cached: Store = {};

function read(): Store {
  const raw = localStorage.getItem(KEY);
  if (raw !== cachedRaw) {
    cachedRaw = raw;
    try {
      cached = raw ? (JSON.parse(raw) as Store) : {};
    } catch {
      cached = {};
    }
  }
  return cached;
}

function subscribe(listener: () => void) {
  listeners.add(listener);
  // another tab marked a lesson as read
  const onStorage = (event: StorageEvent) => {
    if (event.key === KEY) listener();
  };
  window.addEventListener("storage", onStorage);
  return () => {
    listeners.delete(listener);
    window.removeEventListener("storage", onStorage);
  };
}

const normalise = (url: string) => url.replace(/\/$/, "") || "/";

export function markRead(url: string) {
  const key = normalise(url);
  const store = read();
  if (store[key]) return;
  localStorage.setItem(KEY, JSON.stringify({ ...store, [key]: true }));
  for (const listener of listeners) listener();
}

/** Whether the lesson at `url` has been read. Always false while rendering on the server. */
export function useRead(url: string): boolean {
  const key = normalise(url);
  return useSyncExternalStore(
    subscribe,
    () => Boolean(read()[key]),
    () => false,
  );
}

const empty: Store = {};

/** Every lesson read in this browser, keyed by URL. Empty while rendering on the server. */
export function useProgress(): Readonly<Store> {
  return useSyncExternalStore(subscribe, read, () => empty);
}

export const isRead = (store: Readonly<Store>, url: string) =>
  Boolean(store[normalise(url)]);

/** Marks the lesson at `url` as read once the end of the reading column comes into view. */
export function useMarkReadAtEnd(url: string | undefined) {
  useEffect(() => {
    if (!url) return;
    // watch the last thing in the reading column; seeing it means the lesson was read through
    const end = document.querySelector("#nd-page .prose")?.lastElementChild;
    if (!end) return;
    const observer = new IntersectionObserver((entries) => {
      if (entries.some((entry) => entry.isIntersecting)) {
        markRead(url);
        observer.disconnect();
      }
    });
    observer.observe(end);
    return () => observer.disconnect();
  }, [url]);
}
