# Reverse Array in Groups of Size K

## Problem Description

Given an integer array `arr[]` and a positive integer `k`, reverse every consecutive group of `k` elements in place. If fewer than `k` elements remain at the end of the array, reverse all remaining elements.

---

## Examples

### Example 1
- **Input:** `arr[] = [1, 2, 3, 4, 5]`, `k = 3`
- **Output:** `[3, 2, 1, 5, 4]`
- **Explanation:** The first group `[1, 2, 3]` reverses to `[3, 2, 1]`, and the remaining group `[4, 5]` (size `2 < 3`) reverses to `[5, 4]`.

### Example 2
- **Input:** `arr[] = [5, 6, 8, 9]`, `k = 5`
- **Output:** `[9, 8, 6, 5]`
- **Explanation:** Since `k = 5` exceeds the array length `4`, all remaining elements are reversed into `[9, 8, 6, 5]`.

---

## Constraints

- $1 \le \text{arr.size()}, \text{arr}[i], k \le 10^5$

---
