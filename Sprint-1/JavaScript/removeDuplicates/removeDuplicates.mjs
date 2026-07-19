/**
 * Remove duplicate values from a sequence, preserving the order of the first occurrence of each value.
 *
 * Time Complexity: O(n), using average O(1) Set insertions.
 * Space Complexity: O(n), for the result and seen-values Set.
 * Optimal Time Complexity: O(n), because every input value must be read.
 *
 * @param {Array} inputSequence - Sequence to remove duplicates from
 * @returns {Array} New sequence with duplicates removed
 */
export function removeDuplicates(inputSequence) {
  const seenItems = new Set();
  const uniqueItems = [];

  for (const item of inputSequence) {
    // The original strict-equality implementation treated every NaN as unique.
    if (Number.isNaN(item) || !seenItems.has(item)) {
      seenItems.add(item);
      uniqueItems.push(item);
    }
  }

  return uniqueItems;
}
