import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  // Gera HTML/CSS/JS estáticos em out/, sem servidor Node em produção.
  output: "export",
  turbopack: {
    rules: {
      "*.css": {
        loaders: ["@tailwindcss/turbopack"],
        as: "*.css",
      },
    },
  },
};

export default nextConfig;
