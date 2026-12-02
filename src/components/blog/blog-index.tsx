import Link from "fumadocs-core/link";
import {
  countTopics,
  formatDay,
  groupByYear,
  readPosts,
  topicHref,
  topicSlug,
  type Post,
} from "../../lib/posts";
import { RoomMasthead } from "../room-masthead";

/** /blog: every post, by year, with topics and the years down the side. */
export async function BlogIndex() {
  const posts = await readPosts();
  return (
    <>
      <RoomMasthead
        path={[
          "Blog",
          `${posts.length} ${posts.length === 1 ? "post" : "posts"}`,
        ]}
        title="Blog"
        seed={2}
      />
      <PostArchive posts={posts} />
    </>
  );
}

/** /blog/tags: every topic and how many posts it has. */
export async function BlogTopics() {
  const topics = countTopics(await readPosts());
  return (
    <>
      <RoomMasthead
        path={[
          <Link key="blog" href="/blog">
            Blog
          </Link>,
          "Topics",
        ]}
        title="Topics"
        seed={4}
      />
      <div className="lkb-section">
        <ul className="lkb-topic-index">
          {topics.map((topic) => (
            <li key={topic.name}>
              <Link href={topicHref(topic.name)}>{topic.name}</Link>
              <span>
                {topic.count} {topic.count === 1 ? "post" : "posts"}
              </span>
            </li>
          ))}
        </ul>
      </div>
    </>
  );
}

/** /blog/tags/[tag]: the posts on one topic. */
export async function BlogTopic({ tag }: { tag: string }) {
  const all = await readPosts();
  const posts = all.filter((post) =>
    post.topics.some((t) => topicSlug(t) === tag),
  );
  const name = posts[0]?.topics.find((t) => topicSlug(t) === tag) ?? tag;
  return (
    <>
      <RoomMasthead
        path={[
          <Link key="blog" href="/blog">
            Blog
          </Link>,
          <Link key="topics" href="/blog/tags">
            Topics
          </Link>,
        ]}
        title={name}
        seed={seedFromTag(tag)}
      />
      <PostArchive posts={posts} current={name} />
    </>
  );
}

const seedFromTag = (tag: string) => tag.length + 1;

/** Posts grouped by year beside a column of topics and years. */
function PostArchive({ posts, current }: { posts: Post[]; current?: string }) {
  const years = groupByYear(posts);
  const topics = countTopics(posts);
  return (
    <div className="lkb-archive">
      <div className="lkb-archive-list">
        {years.map(({ year, posts: items }) => (
          <section
            key={year}
            id={`year-${year}`}
            className="lkb-year"
            aria-labelledby={`year-${year}-title`}
          >
            <h2 id={`year-${year}-title`} className="lkb-year-head">
              {year}
              <span>
                {items.length} {items.length === 1 ? "post" : "posts"}
              </span>
            </h2>
            <ul className="lkb-post-list">
              {items.map((post) => (
                <li key={post.url} className="lkb-post-row">
                  <span className="lkb-post-date">
                    {post.date ? (
                      <time dateTime={post.date.toISOString().slice(0, 10)}>
                        {formatDay(post.date)}
                      </time>
                    ) : (
                      "Draft"
                    )}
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
        ))}
      </div>
      <aside className="lkb-archive-side" aria-label="Browse posts">
        {topics.length > 0 && (
          <>
            <h2 className="lkb-side-title">Topics</h2>
            <ul className="lkb-chips">
              {topics.map((topic) => (
                <li key={topic.name}>
                  <Link
                    href={topicHref(topic.name)}
                    className="lkb-chip"
                    aria-current={topic.name === current ? "page" : undefined}
                  >
                    {topic.name}
                  </Link>
                </li>
              ))}
            </ul>
          </>
        )}
        {years.length > 1 && (
          <>
            <h2 className="lkb-side-title">By year</h2>
            <ul className="lkb-year-links">
              {years.map(({ year, posts: items }) => (
                <li key={year}>
                  <a href={`#year-${year}`}>{year}</a>
                  <span>{items.length}</span>
                </li>
              ))}
            </ul>
          </>
        )}
        <p className="lkb-side-note">
          To find a post by its words, use the search at the top.
        </p>
      </aside>
    </div>
  );
}
