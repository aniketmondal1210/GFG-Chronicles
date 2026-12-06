# Alternating Step Climbing Minimum Time

## Problem Description

Given two integer arrays `a[]` and `b[]` of equal length `n`, where `a[i]` is the time required to climb step `i` using technique 1 and `b[i]` is the time required to climb step `i` using technique 2, find the minimum total time to climb all `n` steps (`0` through `n - 1`).

You may start with either technique at step `0`, but you must **alternate** between technique 1 and technique 2 at every consecutive step.

---

## Examples

### Example 1
- **Input:** `a[] = [2, 1, 2]`, `b[] = [3, 2, 1]`
- **Output:** `5`
- **Explanation:**
  - Starting with technique 1: `a[0] + b[1] + a[2] = 2 + 2 + 2 = 6`.
  - Starting with technique 2: `b[0] + a[1] + b[2] = 3 + 1 + 1 = 5`.
  - The minimum total time is `5`.

### Example 2
- **Input:** `a[] = [1, 3, 1, 2]`, `b[] = [2, 2, 3, 1]`
- **Output:** `5`
- **Explanation:**
  - Starting with technique 1: `a[0] + b[1] + a[2] + b[3] = 1 + 2 + 1 + 1 = 5`.
  - Starting with technique 2: `b[0] + a[1] + b[2] + a[3] = 2 + 3 + 3 + 2 = 10`.
  - The minimum total time is `5`.

---

## Constraints

- $1 \le \text{a.size()}, \text{b.size()} \le 10^5$
- $1 \le \text{a}[i], \text{b}[i] \le 10^6$

---
