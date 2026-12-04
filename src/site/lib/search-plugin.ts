/**
 * The site search, as fumapress's own flexsearch plugin sets it up, with one change: words are
 * indexed by their beginnings ("forward") instead of by every part of them ("full").
 *
 * With "full", each word adds an index entry for every run of letters inside it, so the index grows
 * with the square of word length. Once the Python guide's code-heavy pages were added, the exported
 * index grew past the longest string Node can build, and the build ran out of memory. "forward"
 * still finds a word as you type it from the start, which is how people search.
 */

import { flexsearchPlugin } from "fumapress/plugins/flexsearch";

type Page = {
  url: string;
  path: string;
  data: { title?: string; description?: string };
};
type Adapter = {
  "core:get-structured-data"?: (this: unknown, page: Page) => Promise<unknown>;
};
type Context = { adapters: Adapter[]; mode: string; getLoader: () => unknown };
type Api = {
  createApiIsomorphic: (options: {
    render: string;
    path: string;
    handler: unknown;
  }) => void;
};

// copied from fumapress's flexsearch plugin, whose default isn't exported
async function buildIndex(this: Context, page: Page) {
  for (const adapter of this.adapters) {
    const structuredData = await adapter["core:get-structured-data"]?.call(
      this,
      page,
    );
    if (structuredData !== undefined)
      return {
        id: page.url,
        title: page.data.title ?? page.path,
        description: page.data.description,
        url: page.url,
        structuredData,
      };
  }
  throw new Error("No adapter gives structured data for the search index");
}

// typed as fumapress's own plugin, so it fits any site's config
export const searchPlugin: typeof flexsearchPlugin = () => {
  const plugin = flexsearchPlugin();
  return {
    ...plugin,
    async createPages(this: Context, { createApiIsomorphic }: Api) {
      const { flexsearchFromSource } =
        await import("fumadocs-core/search/flexsearch");
      const render = this.mode === "default" ? "dynamic" : this.mode;
      const server = flexsearchFromSource(
        this.getLoader as never,
        {
          buildIndex: buildIndex.bind(this) as never,
          document: { tokenize: "forward" },
        } as never,
      );
      createApiIsomorphic({
        render,
        path: "/api/search",
        handler: render === "static" ? server.staticGET : server.GET,
      });
    },
  } as never;
};
