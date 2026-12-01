import { defineConfig, getPressContext } from "fumapress";
import { fumadocsMdx } from "fumapress/adapters/mdx";
import { metaSchema, pageSchema } from "fumapress/adapters/mdx/schema";
import { defineDocs } from "fumadocs-mdx/macro";
import { applyMdxPreset } from "fumadocs-mdx/config";
import remarkMath from "remark-math";
import remarkDirective from "remark-directive";
import defaultMdxComponents, { createRelativeLink } from "fumadocs-ui/mdx";
import rehypeKatex from "rehype-katex";
import { remarkComponents } from "./src/lib/remark-components";
import { remarkStatements } from "./src/lib/remark-statements";
import { mdxComponents } from "./src/components/mdx";
import { createNotebookLayoutPage } from "fumapress/layouts/notebook";
import { searchPlugin } from "./src/lib/search-plugin";
import { SiteHeader } from "./src/components/site-header";
import { PageGrid } from "./src/components/page-grid";
import { ContentsItem } from "./src/components/contents-item";
import { HomePage } from "./src/components/home/home-page";
import { readCatalogue } from "./src/lib/catalogue";

const NotebookLayout = createNotebookLayoutPage<typeof config.$context>({
  render: () => ({
    // our own top bar and masthead across the full width, above the three columns
    layoutProps: {
      nav: { mode: "top" },
      slots: { header: SiteHeader, container: PageGrid },
      // contents entries with progress marks
      sidebar: { components: { Item: ContentsItem } },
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
    schema: pageSchema,
    lastModified: true,
    mdxOptions: applyMdxPreset({
      remarkPlugins: [
        remarkMath,
        remarkDirective,
        remarkComponents,
        remarkStatements,
      ],
      rehypePlugins: (v) => [rehypeKatex, ...v],
    }),
    postprocess: {
      includeProcessedMarkdown: true,
    },
  },
  meta: {
    schema: metaSchema,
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
  async renderPage(props) {
    // the root page is the home page; every other page is a lesson
    if (props.slugs.length === 0) {
      const press = getPressContext();
      const source = await press.getLoader();
      const body = await press.getPageBody(props.page);
      return (
        <HomePage
          subjects={readCatalogue(source.getPageTree(props.lang))}
          intro={body?.node}
        />
      );
    }
    return <NotebookLayout {...props} />;
  },
}).adapters(
  fumadocsMdx({
    // the defaults, plus our components so content files can use them without importing
    async getMdxComponents(page) {
      return {
        ...defaultMdxComponents,
        a: createRelativeLink(await this.getLoader(), page),
        ...mdxComponents,
      };
    },
  }),
).plugins(searchPlugin());

export default config;
