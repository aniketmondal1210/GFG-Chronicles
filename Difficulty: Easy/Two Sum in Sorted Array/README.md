# Two Sum in Sorted Array

## Problem Description

Given an array `arr[]` sorted in non-decreasing order and an integer `target`, find two distinct elements whose sum equals `target`.

- If such a pair exists, return their **1-based positions** (`index + 1`) in increasing order.
- If no such pair exists, return `[-1, -1]`.

---

## Examples

### Example 1
- **Input:** `arr[] = [2, 7, 11, 15]`, `target = 9`
- **Output:** `[1, 2]`
- **Explanation:** `arr[0] + arr[1] = 2 + 7 = 9`, so their 1-based positions are `[1, 2]`.

### Example 2
- **Input:** `arr[] = [1, 3, 4, 6, 8, 11]`, `target = 10`
- **Output:** `[3, 4]`
- **Explanation:** `arr[2] + arr[3] = 4 + 6 = 10`, so their 1-based positions are `[3, 4]`.

---

## Constraints

- $1 \le \text{arr.size()} \le 10^5$
- $1 \le \text{arr}[i], \text{target} \le 10^6$

---
