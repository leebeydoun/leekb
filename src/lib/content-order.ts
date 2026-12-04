/**
 * Content folders and files carry their place in the guide as a prefix, e.g.
 * content/basic-mathematics/02-numbers/03-divisibility.mdx, so they sort in reading order.
 * The prefix is left out of URLs and of the names pages use to refer to each other.
 */
export const stripOrder = (name: string) => name.replace(/^\d+-/, "");
