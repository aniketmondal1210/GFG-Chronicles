# Kth Missing Positive Number in a Sorted Array

## Problem Description

Given a strictly increasing array `arr[]` of distinct positive integers and a positive integer `k`, find the `k`-th positive integer (`1, 2, 3, ...`) that is **missing** from `arr[]`.

---

## Examples

### Example 1
- **Input:** `arr[] = [2, 3, 4, 7, 11]`, `k = 5`
- **Output:** `9`
- **Explanation:** The missing positive integers in order are `1, 5, 6, 8, 9, 10, ...`. The `5`-th missing positive integer is `9`.

### Example 2
- **Input:** `arr[] = [1, 2, 3]`, `k = 2`
- **Output:** `5`
- **Explanation:** The missing positive integers are `4, 5, 6, ...`. The `2`-nd missing positive integer is `5`.

### Example 3
- **Input:** `arr[] = [3, 5, 9, 10, 11, 12]`, `k = 2`
- **Output:** `2`
- **Explanation:** The missing positive integers are `1, 2, 4, 6, ...`. The `2`-nd missing positive integer is `2`.

---

## Constraints

- $1 \le \text{arr.size()}, k \le 10^5$
- $1 \le \text{arr}[i] \le 10^6$

---
