import test from "node:test";
import assert from "node:assert/strict";
import { THEMES, getThemeForPromptCount, shouldRotateTheme } from "../apps/chat-board/theme-system.js";

test("theme definitions use only approved TRTT palette colours", () => {
  const approved = new Set(["#E98BAF", "#B77991", "#D6A542", "#11152D", "#FFFFFF", "#67E8F9", "#FFD700"]);
  for (const theme of THEMES) {
    for (const [key, value] of Object.entries(theme)) {
      if (key !== "id" && key !== "name") assert.ok(approved.has(value), `${theme.id} has unapproved ${key}: ${value}`);
    }
  }
});

test("theme stays on Diamond Horizon before the tenth prompt", () => {
  assert.equal(getThemeForPromptCount(0).id, "diamond-horizon");
  assert.equal(getThemeForPromptCount(9).id, "diamond-horizon");
});

test("theme rotates exactly on each tenth prompt and cycles deterministically", () => {
  assert.equal(shouldRotateTheme(9), false);
  assert.equal(shouldRotateTheme(10), true);
  assert.equal(getThemeForPromptCount(10).id, "royal-rose");
  assert.equal(shouldRotateTheme(20), true);
  assert.equal(getThemeForPromptCount(20).id, "golden-voyage");
  assert.equal(getThemeForPromptCount(30).id, "diamond-horizon");
});

test("invalid prompt counters safely use the first theme", () => {
  for (const value of [-1, 1.5, NaN, Infinity, "10", null]) {
    assert.equal(getThemeForPromptCount(value).id, "diamond-horizon");
    assert.equal(shouldRotateTheme(value), false);
  }
});
