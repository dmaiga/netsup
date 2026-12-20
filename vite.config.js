import { resolve } from "node:path";
import tailwindcss from "@tailwindcss/vite";
import { defineConfig } from "vite";

// Compilé dans frontend/dist, collecté par Django (STATICFILES_DIRS) et lu via django-vite.
export default defineConfig({
  base: "/static/",
  plugins: [tailwindcss()],
  build: {
    manifest: "manifest.json",
    outDir: resolve("frontend/dist"),
    emptyOutDir: true,
    rollupOptions: {
      input: { main: resolve("frontend/src/main.js") },
    },
  },
  server: { origin: "http://localhost:5173" },
});
