/// <reference types="vite/client" />

/**
 * Which rooms have content yet, set in vite.config.ts from the content folders: `guides` is
 * the first lesson of the first guide, or null while there are no guides.
 */
declare const __LKB_ROOMS__: {
  guides: string | null;
  blog: boolean;
  projects: boolean;
};
