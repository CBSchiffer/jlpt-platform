const expo = require("eslint-config-expo/flat");

module.exports = [
  { ignores: ["dist/**", "test-results/**", "playwright-report/**"] },
  ...expo,
  {
    files: ["**/*.ts", "**/*.tsx"],
    rules: { "@typescript-eslint/no-explicit-any": "error" },
  },
];
