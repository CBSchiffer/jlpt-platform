import { expect, test } from "@playwright/test";

test("the exported app renders the Japanese heading", async ({ page }) => {
  await page.route("**/*", (route) =>
    new URL(route.request().url()).origin === "http://127.0.0.1:4173"
      ? route.continue()
      : route.abort(),
  );
  await page.goto("/");
  await expect(
    page.getByRole("heading", { name: "日本語の読解練習" }),
  ).toBeVisible();
  await expect(page.getByText("JLPT Platform")).toBeVisible();
});
