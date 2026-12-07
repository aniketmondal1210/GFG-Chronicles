# Maximum Gap Between Consecutive Elements in Sorted Array

## Problem Description

Given an integer array `arr[]` of non-negative elements, find the maximum difference `arr_sorted[i] - arr_sorted[i - 1]` between any two consecutive elements of `arr[]` after sorting it in non-decreasing order.

Return `0` if `arr[]` contains fewer than `2` elements.

---

## Examples

### Example 1
- **Input:** `arr[] = [1, 10, 5]`
- **Output:** `5`
- **Explanation:** Sorted `arr` is `[1, 5, 10]`. Consecutive differences are `5 - 1 = 4` and `10 - 5 = 5`. The maximum difference is `5`.

### Example 2
- **Input:** `arr[] = [2, 4, 8, 11]`
- **Output:** `4`
- **Explanation:** Already sorted as `[2, 4, 8, 11]`. Consecutive differences are `2`, `4`, and `3`, so the maximum is `4`.

---

## Constraints

- $1 \le \text{arr.size()} \le 10^6$
- $0 \le \text{arr}[i] \le 10^6$

---
