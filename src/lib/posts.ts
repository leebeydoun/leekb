import { getPressContext } from "fumapress";
import { tagSlug } from "fumapress/plugins/blog";

export type Post = {
  url: string;
  title: string;
  description?: string;
  date?: Date;
  topics: string[];
};

type PageLike = {
  url: string;
  data: { title?: string; description?: string; tags?: string[] };
};

export const topicSlug = tagSlug;
export const topicHref = (topic: string) => `/blog/tags/${tagSlug(topic)}`;

type SourcePage = PageLike & { slugs: string[] };

/** Is this page a blog post? Posts live in content/blog/. */
export const isPost = (page: { slugs: string[] }) => page.slugs[0] === "blog";

/** Every post, newest first; undated drafts come last. */
export async function readPosts(): Promise<Post[]> {
  const press = getPressContext();
  const source = await press.getLoader();
  const pages = (source.getPages() as unknown as SourcePage[]).filter(isPost);
  const posts = await Promise.all(
    pages.map(async (page) => ({
      url: page.url,
      title: page.data.title ?? "",
      description: page.data.description,
      date: await press.getPageCreatedAt(page as never),
      topics: page.data.tags ?? [],
    })),
  );
  return posts.sort(
    (a, b) => (b.date?.getTime() ?? 0) - (a.date?.getTime() ?? 0),
  );
}

/** Topics with how many posts carry each, most used first. */
export function countTopics(posts: Post[]) {
  const counts = new Map<string, number>();
  for (const post of posts)
    for (const topic of post.topics)
      counts.set(topic, (counts.get(topic) ?? 0) + 1);
  return [...counts]
    .map(([name, count]) => ({ name, count }))
    .sort((a, b) => b.count - a.count || a.name.localeCompare(b.name));
}

/** Posts grouped by year, newest year first; undated drafts come under "Undated". */
export function groupByYear(posts: Post[]) {
  const groups = new Map<string, Post[]>();
  for (const post of posts) {
    const key = post.date ? String(post.date.getUTCFullYear()) : "Undated";
    groups.set(key, [...(groups.get(key) ?? []), post]);
  }
  return [...groups].map(([year, items]) => ({ year, posts: items }));
}

const long = new Intl.DateTimeFormat("en-GB", {
  day: "numeric",
  month: "long",
  year: "numeric",
  timeZone: "UTC",
});
const short = new Intl.DateTimeFormat("en-GB", {
  day: "numeric",
  month: "short",
  timeZone: "UTC",
});
export const formatDate = (date: Date) => long.format(date);
export const formatDay = (date: Date) => short.format(date);

/** Reading time in minutes at about 230 words a minute, from the post's plain text. */
export async function readingMinutes(
  page: unknown,
): Promise<number | undefined> {
  const press = getPressContext();
  for (const adapter of press.adapters as {
    "core:get-text"?: (
      this: unknown,
      page: unknown,
    ) => Promise<string | undefined>;
  }[]) {
    const text = await adapter["core:get-text"]?.call(press, page);
    if (text) return Math.max(1, Math.round(text.split(/\s+/).length / 230));
  }
  return undefined;
}
