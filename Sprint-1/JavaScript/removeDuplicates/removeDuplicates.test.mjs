import assert from "node:assert/strict";
import {removeDuplicates} from "./removeDuplicates.mjs";

console.log("Testing removeDuplicates...");

// Test with number duplicates
assert.deepStrictEqual(
  removeDuplicates([5, 2, 2, 3, 4, 4, 1]),
  [5, 2, 3, 4, 1],
  "Should remove duplicate numbers"
);

// Test with string duplicates
assert.deepStrictEqual(
  removeDuplicates(["a", "e", "b", "a", "c", "c", "a"]),
  ["a", "e", "b", "c"],
  "Should remove duplicate strings"
);

// Test edge case - empty array
assert.deepStrictEqual(removeDuplicates([]), [], "Should handle empty array");

// Test with all duplicates
assert.deepStrictEqual(
  removeDuplicates([1, 1, 1, 1]),
  [1],
  "Should handle array with all duplicates"
);

assert.deepStrictEqual(
  removeDuplicates([-2, -2, 0, -1]),
  [-2, 0, -1],
  "Should handle negative numbers"
);

const nanResults = removeDuplicates([NaN, NaN]);
assert.strictEqual(nanResults.length, 2, "Should preserve strict-equality NaN behavior");
assert.ok(nanResults.every(Number.isNaN), "Should retain both NaN values");

console.log("✓ All removeDuplicates tests passed!");
