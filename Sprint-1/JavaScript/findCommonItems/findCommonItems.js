/**
 * Finds common items between two arrays.
 *
 * Time Complexity: O(n + m), using average O(1) Set lookups.
 * Space Complexity: O(m + k), for the lookup set and up to k results.
 * Optimal Time Complexity: O(n + m), because both inputs may need to be read.
 *
 * @param {Array} firstArray - First array to compare
 * @param {Array} secondArray - Second array to compare
 * @returns {Array} Array containing unique common items
 */
export function findCommonItems(firstArray, secondArray) {
  const secondItems = new Set(secondArray);
  const commonItems = new Set();

  for (const item of firstArray) {
    if (secondItems.has(item)) {
      commonItems.add(item);
    }
  }

  return [...commonItems];
}
