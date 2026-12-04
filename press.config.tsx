import { defineConfig, getPressContext } from "fumapress";
import { fumadocsMdx } from "fumapress/adapters/mdx";
import { metaSchema, pageSchema } from "fumapress/adapters/mdx/schema";
import { defineDocs } from "fumadocs-mdx/macro";
import { applyMdxPreset } from "fumadocs-mdx/config";
import remarkMath from "remark-math";
import remarkDirective from "remark-directive";
import defaultMdxComponents, { createRelativeLink } from "fumadocs-ui/mdx";
import rehypeKatex from "rehype-katex";
import { remarkComponents } from "./src/site/lib/remark-components";
import { remarkStatements } from "./src/site/lib/remark-statements";
import { siteMdxComponents } from "./src/site/components/mdx";
import { guideComponents, guideExtensions, subjects } from "./src/guides";
import { createNotebookLayoutPage } from "fumapress/layouts/notebook";
import { searchPlugin } from "./src/site/lib/search-plugin";
import { SiteHeader } from "./src/site/components/site-header";
import { PageGrid } from "./src/site/components/page-grid";
import {
  ContentsFolder,
  ContentsItem,
  ContentsSeparator,
} from "./src/site/components/contents-item";
import { HomePage } from "./src/site/components/home/home-page";
import { readCatalogue } from "./src/site/lib/catalogue";
import { blogPlugin } from "fumapress/plugins/blog";
import { z } from "zod";
import { RoomLayout } from "./src/site/components/room-layout";
import { BlogPostPage } from "./src/site/components/blog/post-page";
import {
  BlogIndex,
  BlogTopic,
  BlogTopics,
} from "./src/site/components/blog/blog-index";
import { isPost, readPosts } from "./src/site/lib/posts";
import { readProjects } from "./src/site/lib/projects";
import { projectsPlugin } from "./src/site/lib/projects-plugin";
import { rooms } from "./src/site/lib/rooms-fs";
import { sidebarTitlesPlugin } from "./src/site/lib/sidebar-titles";
import { stripOrder } from "./src/site/lib/content-order";

const NotebookLayout = createNotebookLayoutPage<typeof config.$context>({
  render: () => ({
    // our own top bar and masthead across the full width, above the three columns
    layoutProps: {
      nav: { mode: "top" },
      slots: { header: SiteHeader, container: PageGrid },
      // the contents: numbered chapters and lessons, with progress marks
      sidebar: {
        components: {
          Item: ContentsItem,
          Folder: ContentsFolder,
          Separator: ContentsSeparator,
        },
      },
    },
    // the masthead already says where you are
    pageProps: { breadcrumb: { enabled: false } },
  }),
  // no "Copy Markdown / Open" row above the lesson
  renderPageActions: () => null,
});

const docs = defineDocs({
  dir: "content",
  docs: {
    async: true,
    // posts add a date and topics; project write-ups a kind, a year and links
    schema: pageSchema.extend({
      date: z.union([z.string(), z.date()]).optional(),
      tags: z.array(z.string()).optional(),
      kind: z.string().optional(),
      year: z.union([z.string(), z.number()]).optional(),
      repo: z.url().optional(),
      site: z.url().optional(),
      // a shorter name for the sidebar, so every entry fits on one line
      sidebarTitle: z.string().optional(),
    }),
    lastModified: true,
    mdxOptions: applyMdxPreset({
      remarkPlugins: [
        remarkMath,
        remarkDirective,
        // the site's directives, plus each guide's own (src/guides/index.ts)
        [remarkComponents, guideExtensions],
        remarkStatements,
      ],
      rehypePlugins: (v) => [rehypeKatex, ...v],
    }),
    postprocess: {
      includeProcessedMarkdown: true,
    },
  },
  meta: {
    schema: metaSchema.extend({ sidebarTitle: z.string().optional() }),
  },
});

const config = defineConfig({
  content: docs.toFumadocsSource(),
  site: {
    name: "Lee Beydoun",
    // the URL where your site is deployed, needed for SEO features like sitemap:
    baseUrl: "https://leebeydoun.github.io/leekb",
  },
  mode: "static",
  loaderOptions: {
    plugins: [sidebarTitlesPlugin()],
    // folders and files are numbered for reading order; the numbers stay out of URLs
    slugs: (_file, next) => next().map(stripOrder),
  },
  async renderPage(props) {
    // the root page is the home page; every other page is a lesson
    if (props.slugs.length === 0) {
      const press = getPressContext();
      const source = await press.getLoader();
      const body = await press.getPageBody(props.page);
      return (
        <HomePage
          subjects={readCatalogue(source.getPageTree(props.lang), subjects)}
          intro={body?.node}
          posts={rooms.blog ? (await readPosts()).slice(0, 6) : []}
          projects={rooms.projects ? await readProjects() : []}
        />
      );
    }
    return <NotebookLayout {...props} />;
  },
})
  .adapters(
    fumadocsMdx({
      // the defaults, plus the site's and the guides' components, so content files can use
      // them without importing
      async getMdxComponents(page) {
        return {
          ...defaultMdxComponents,
          a: createRelativeLink(await this.getLoader(), page),
          ...siteMdxComponents,
          ...guideComponents,
        };
      },
    }),
  )
  .plugins(
    searchPlugin(),
    // the Blog and Projects rooms only exist once they have a page
    rooms.blog &&
      blogPlugin({
        isBlog: (page) => isPost(page as { slugs: string[] }),
        layouts: {
          layout: ({ children }) => (
            <RoomLayout room="blog">{children}</RoomLayout>
          ),
          page: ({ page }) => <BlogPostPage page={page} />,
          index: BlogIndex,
          tags: BlogTopics,
          tag: BlogTopic,
        },
      }),
    rooms.projects && projectsPlugin(),
  );

export default config;
