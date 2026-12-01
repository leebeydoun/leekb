import type { ReactNode } from "react";
import Link from "fumadocs-core/link";
import { HomeLayout } from "fumadocs-ui/layouts/home";
import { describeGuide, type Subject } from "../../lib/catalogue";
import { ContinueStrip } from "./continue-strip";
import { GuideEmblem } from "./emblem";
import { HomeHeader, HomeShell } from "./home-header";

/**
 * The home page: who this is, where you left off, and every guide by subject. Blog and
 * Projects join it once those rooms exist.
 */
export function HomePage({
  subjects,
  intro,
}: {
  subjects: Subject[];
  /** the body of content/index.mdx */
  intro: ReactNode;
}) {
  const written = subjects.flatMap((subject) =>
    subject.guides.filter((guide) => guide.href),
  );

  return (
    <HomeLayout slots={{ header: HomeHeader, container: HomeShell }}>
      <main id="main" className="lkb-home">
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
                  <h3 id={`lkb-subject-${slug(subject.name)}`}>
                    {subject.name}
                  </h3>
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
      </main>

      <footer className="lkb-footer">
        <div>
          <p className="lkb-footer-name">LeeKB</p>
          <p className="lkb-footer-note">
            Written and built by Lee Beydoun, in public and still growing.
          </p>
        </div>
      </footer>
    </HomeLayout>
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
      <path d="M140 140 A100 100 0 0 1 240 40 L240 140 Z" fill="var(--lkb-blog)" />
      <rect x="0" y="152" width="240" height="28" fill="var(--lkb-ink)" />
    </svg>
  );
}
