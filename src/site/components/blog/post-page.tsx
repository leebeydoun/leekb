import Link from "fumadocs-core/link";
import { getPressContext } from "fumapress";
import { formatDate, readingMinutes, topicHref } from "../../lib/posts";
import { RoomMasthead, seedOf } from "../room-masthead";

type PostPage = {
  url: string;
  data: { title: string; description?: string; tags?: string[] };
};

/** A blog post: masthead, the post's details down the left, the reading column. */
export async function BlogPostPage({ page }: { page: unknown }) {
  const press = getPressContext();
  const post = page as PostPage;
  const [body, date, minutes] = await Promise.all([
    press.getPageBody(page as never),
    press.getPageCreatedAt(page as never),
    readingMinutes(page),
  ]);
  const topics = post.data.tags ?? [];

  return (
    <>
      <RoomMasthead
        path={[
          <Link key="blog" href="/blog">
            Blog
          </Link>,
          ...(date ? [formatDate(date)] : []),
        ]}
        title={post.data.title}
        seed={seedOf(post.url)}
      />
      <div className="lkb-article-grid">
        <aside className="lkb-article-meta" aria-label="About this post">
          <dl>
            <div>
              <dt>Written by</dt>
              <dd>Lee Beydoun</dd>
            </div>
            {date && (
              <div>
                <dt>Published</dt>
                <dd>
                  <time dateTime={date.toISOString().slice(0, 10)}>
                    {formatDate(date)}
                  </time>
                </dd>
              </div>
            )}
            {minutes && (
              <div>
                <dt>Reading time</dt>
                <dd>
                  About {minutes} {minutes === 1 ? "minute" : "minutes"}
                </dd>
              </div>
            )}
            {topics.length > 0 && (
              <div>
                <dt>Topics</dt>
                <dd>
                  <ul className="lkb-topic-list">
                    {topics.map((topic) => (
                      <li key={topic}>
                        <Link href={topicHref(topic)}>{topic}</Link>
                      </li>
                    ))}
                  </ul>
                </dd>
              </div>
            )}
          </dl>
        </aside>
        <article className="lkb-article">
          {post.data.description && (
            <p className="lkb-lead">{post.data.description}</p>
          )}
          <div className="prose">{body?.node}</div>
          <p className="lkb-article-end">
            <Link href="/blog" className="lkb-arrow-link">
              <span aria-hidden>← </span>All posts
            </Link>
          </p>
        </article>
      </div>
    </>
  );
}
