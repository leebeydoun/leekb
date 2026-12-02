import type { ReactNode } from "react";
import Link from "fumadocs-core/link";
import { describeGuide, type Subject } from "../../lib/catalogue";
import { formatDay, type Post } from "../../lib/posts";
import type { Project } from "../../lib/projects";
import { ProjectCards } from "../projects/project-pages";
import { ContinueStrip } from "./continue-strip";
import { GuideEmblem } from "./emblem";
import { RoomLayout } from "../room-layout";

/**
 * The home page: who this is, where you left off, and every guide by subject. Blog and
 * Projects join it once those rooms exist.
 */
export function HomePage({
  subjects,
  intro,
  posts = [],
  projects = [],
}: {
  subjects: Subject[];
  /** the latest posts, once the blog has any */
  posts?: Post[];
  /** every project, once there are write-ups */
  projects?: Project[];
  /** the body of content/index.mdx */
  intro: ReactNode;
}) {
  const written = subjects.flatMap((subject) =>
    subject.guides.filter((guide) => guide.href),
  );

  return (
    <RoomLayout>
      <section className="lkb-hero" aria-labelledby="lkb-hero-title">
        <div className="lkb-hero-name">
          <p className="lkb-path">Home</p>
          <h1 id="lkb-hero-title" className="lkb-hero-title">
            LeeKB
          </h1>
        </div>
        <div className="lkb-hero-intro">{intro}</div>
        <HeroFigure />
      </section>

      <ContinueStrip guides={written} />

      <section className="lkb-section" aria-labelledby="lkb-guides-title">
        <header className="lkb-section-head">
          <h2 id="lkb-guides-title" className="lkb-section-title">
            <span className="lkb-section-mark" aria-hidden />
            Guides
          </h2>
          <p className="lkb-section-note">
            Learning materials, written in my own words
          </p>
        </header>

        <div className="lkb-subjects">
          {subjects.map((subject) => (
            <section
              key={subject.name}
              className="lkb-subject"
              aria-labelledby={`lkb-subject-${slug(subject.name)}`}
            >
              <header className="lkb-subject-head">
                <h3 id={`lkb-subject-${slug(subject.name)}`}>{subject.name}</h3>
                <span>
                  {subject.guides.length}{" "}
                  {subject.guides.length === 1 ? "guide" : "guides"}
                </span>
              </header>
              <ul className="lkb-guide-list">
                {subject.guides.map((guide) => {
                  const summary = describeGuide(guide);
                  return (
                    <li
                      key={guide.name}
                      className="lkb-guide-row"
                      data-written={Boolean(guide.href)}
                    >
                      <GuideEmblem
                        emblem={guide.emblem}
                        written={Boolean(guide.href)}
                      />
                      <div className="lkb-guide-text">
                        {guide.href ? (
                          <Link href={guide.href} className="lkb-guide-name">
                            {guide.name}
                          </Link>
                        ) : (
                          <span className="lkb-guide-name">{guide.name}</span>
                        )}
                        <span className="lkb-guide-meta">
                          {guide.href ? summary : "Being written"}
                        </span>
                      </div>
                      {guide.href && (
                        <span className="lkb-guide-open" aria-hidden>
                          Open →
                        </span>
                      )}
                    </li>
                  );
                })}
              </ul>
            </section>
          ))}
        </div>
      </section>
      {posts.length > 0 && (
        <section
          className="lkb-section lkb-section-tight"
          data-room="blog"
          aria-labelledby="lkb-blog-title"
        >
          <header className="lkb-section-head">
            <h2 id="lkb-blog-title" className="lkb-section-title">
              <span className="lkb-section-mark" aria-hidden />
              Blog
            </h2>
            <p className="lkb-section-note">The latest posts</p>
            <Link href="/blog" className="lkb-arrow-link lkb-section-link">
              All posts<span aria-hidden> →</span>
            </Link>
          </header>
          <ul className="lkb-post-list">
            {posts.map((post) => (
              <li key={post.url} className="lkb-post-row">
                <span className="lkb-post-date">
                  {post.date ? formatDay(post.date) : "Draft"}
                </span>
                <Link href={post.url} className="lkb-post-title">
                  {post.title}
                </Link>
                {post.topics[0] && (
                  <span className="lkb-post-topic">{post.topics[0]}</span>
                )}
              </li>
            ))}
          </ul>
        </section>
      )}

      {projects.length > 0 && (
        <section
          className="lkb-section lkb-section-tight"
          data-room="projects"
          aria-labelledby="lkb-projects-title"
        >
          <header className="lkb-section-head">
            <h2 id="lkb-projects-title" className="lkb-section-title">
              <span className="lkb-section-mark" aria-hidden />
              Projects
            </h2>
            <p className="lkb-section-note">Things I've built</p>
            <Link href="/projects" className="lkb-arrow-link lkb-section-link">
              All projects<span aria-hidden> →</span>
            </Link>
          </header>
          <div className="lkb-section-body">
            <ProjectCards projects={projects} />
          </div>
        </section>
      )}
    </RoomLayout>
  );
}

const slug = (text: string) => text.toLowerCase().replace(/[^a-z0-9]+/g, "-");

/** The three rooms as flat shapes: guides in red, the blog in blue, projects in ink. */
function HeroFigure() {
  return (
    <svg
      className="lkb-hero-figure"
      viewBox="0 0 240 180"
      aria-hidden
      focusable="false"
    >
      <rect x="0" y="0" width="140" height="140" fill="var(--lkb-guides)" />
      <path
        d="M140 140 A100 100 0 0 1 240 40 L240 140 Z"
        fill="var(--lkb-blog)"
      />
      <rect x="0" y="152" width="240" height="28" fill="var(--lkb-ink)" />
    </svg>
  );
}
