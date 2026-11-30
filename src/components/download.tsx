/**
 * A link to a file in public/downloads, written as ::download{src="python-exercises.zip"}. The
 * site may be served from a sub-path (e.g. /leekb/), so the link is built from the base URL
 * rather than written as a plain markdown link.
 */
export function Download({ src, label }: { src: string; label?: string }) {
  return (
    <p>
      <a
        href={`${import.meta.env.BASE_URL}downloads/${src}`}
        download
        className="inline-flex items-center gap-2 rounded-md border border-fd-border bg-fd-card px-3 py-2 text-sm font-medium no-underline hover:bg-fd-accent"
      >
        <span aria-hidden="true">↓</span>
        {label ?? `Download ${src}`}
      </a>
    </p>
  );
}
