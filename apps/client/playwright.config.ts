import { defineConfig } from "@playwright/test";

const baseURL = "http://127.0.0.1:4173";

export default defineConfig({
  testDir: "./tests",
  use: { baseURL, channel: "chrome" },
  webServer: {
    command:
      "uv run --no-sync python -I -m http.server 4173 --bind 127.0.0.1 --directory dist",
    url: baseURL,
    reuseExistingServer: false,
  },
});
