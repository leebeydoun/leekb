import { defineConfig } from "vite";
import tailwindcss from "@tailwindcss/vite";
import press from "fumapress/vite";
import { fumadocsMdx } from "fumadocs-mdx/vite";
import { rooms } from "./src/site/lib/rooms-fs";

export default defineConfig({
  plugins: [
    press({ basePath: process.env.BASE_PATH ?? "/" }),
    fumadocsMdx(),
    tailwindcss(),
  ],
  // which rooms have content yet, for the top bar and home page
  define: { __LKB_ROOMS__: JSON.stringify(rooms) },
});
