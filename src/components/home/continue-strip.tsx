"use client";
import Link from "fumadocs-core/link";
import type { Guide } from "../../lib/catalogue";
import { isRead, useProgress } from "../../lib/progress";
import { GuideEmblem } from "./emblem";

type Resume = {
  guide: Guide;
  /** index of the chapter holding the next lesson */
  chapter: number;
  href: string;
  /** per chapter: all lessons read, the chapter you're in, or not started */
  marks: ("read" | "here" | "todo")[];
};

/** Where to pick a guide up: the first unread lesson after the last one read. */
function resumeOf(guide: Guide, read: (url: string) => boolean): Resume | undefined {
  const lessons = guide.chapters.flatMap((chapter, c) =>
    chapter.lessons.map((url) => ({ url, c })),
  );
  const last = lessons.findLastIndex((lesson) => read(lesson.url));
  if (last < 0) return undefined;
  const next =
    lessons.slice(last + 1).find((lesson) => !read(lesson.url)) ??
    lessons.find((lesson) => !read(lesson.url));
  // a finished guide has nothing to resume
  if (!next) return undefined;
  return {
    guide,
    chapter: next.c,
    href: next.url,
    marks: guide.chapters.map((chapter, c) =>
      c === next.c
        ? "here"
        : chapter.lessons.every(read)
          ? "read"
          : "todo",
    ),
  };
}

/**
 * "Continue where you left off": one entry per guide you've started, read from the
 * progress kept in this browser. Nothing shows on a first visit.
 */
export function ContinueStrip({ guides }: { guides: Guide[] }) {
  const progress = useProgress();
  const read = (url: string) => isRead(progress, url);
  const started = guides
    .map((guide) => resumeOf(guide, read))
    .filter((entry): entry is Resume => entry !== undefined);

  if (!started.length) return null;

  return (
    <section className="lkb-continue" aria-labelledby="lkb-continue-title">
      <div className="lkb-continue-intro">
        <h2 id="lkb-continue-title" className="lkb-continue-title">
          Continue where you left off
        </h2>
        <p className="lkb-continue-note">Saved in this browser only.</p>
      </div>
      <ul className="lkb-continue-list">
        {started.map(({ guide, chapter, href, marks }) => (
          <li key={guide.name} className="lkb-continue-item">
            <GuideEmblem emblem={guide.emblem} written />
            <div className="lkb-continue-body">
              <p className="lkb-continue-guide">{guide.name}</p>
              <p className="lkb-continue-where">
                Chapter {chapter + 1} of {guide.chapters.length}
                <span aria-hidden> · </span>
                <span className="sr-only">, </span>
                {guide.chapters[chapter]?.name}
              </p>
              <span
                className="lkb-continue-marks"
                role="img"
                aria-label={`${marks.filter((m) => m === "read").length} of ${marks.length} chapters read`}
              >
                {marks.map((mark, i) => (
                  <i key={i} data-state={mark} />
                ))}
              </span>
            </div>
            <Link href={href} className="lkb-arrow-link">
              Resume<span className="sr-only"> {guide.name}</span>
              <span aria-hidden> →</span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
}
