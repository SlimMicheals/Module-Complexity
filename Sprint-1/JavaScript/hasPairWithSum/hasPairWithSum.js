/**
 * Find if there is a pair of numbers that sum to a given target value.
 *
 * Time Complexity: O(n), using average O(1) Set lookups.
 * Space Complexity: O(n), for previously seen numbers.
 * Optimal Time Complexity: O(n), because every number may need to be checked.
 *
 * @param {Array<number>} numbers - Array of numbers to search through
 * @param {number} target - Target sum to find
 * @returns {boolean} True if pair exists, false otherwise
 */
export function hasPairWithSum(numbers, target) {
  const seenNumbers = new Set();

  for (const number of numbers) {
    if (seenNumbers.has(target - number)) {
      return true;
    }
    seenNumbers.add(number);
  }

  return false;
}
