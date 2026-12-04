/**
 * Every guide's additions to the site, in one place. The site (src/site) never imports a guide;
 * press.config.tsx reads this file and hands its parts to the site. A guide adds:
 *
 * - components: figures and diagrams its pages use, by name;
 * - directives: its own markdown directives and fences (see site/lib/directive-kit.ts);
 * - its place in the home page's list of subjects (catalogue.ts).
 *
 * With no guides, every entry here is empty and the site still builds: the home page, blog,
 * projects and lesson layout need nothing from a guide.
 */

import { combineExtensions } from "../site/lib/directive-kit";
import { mathsMdxComponents } from "./basic-mathematics/mdx";
import { mathsDirectives } from "./basic-mathematics/directives";
import { pythonDirectives } from "./python/directives";

export { subjects } from "./catalogue";

export const guideComponents = {
  ...mathsMdxComponents,
};

export const guideExtensions = combineExtensions(
  mathsDirectives,
  pythonDirectives,
);
