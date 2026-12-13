# Check Subset With Frequency

## Problem Description

Given two integer arrays `a[]` and `b[]`, determine whether every element in `b[]` appears in `a[]` with at least the same frequency as it does in `b[]`.

Return `true` if every element of `b[]` has $\text{freq}_a(x) \ge \text{freq}_b(x)$; otherwise, return `false`.

---

## Examples

### Example 1
- **Input:** `a[] = [11, 7, 1, 13, 21, 3, 7, 3]`, `b[] = [11, 3, 7, 1, 7]`
- **Output:** `true`
- **Explanation:** In `a[]`, `7` appears `2` times and `3` appears `2` times; in `b[]`, `7` appears `2` times and `3` appears `1` time. All other elements in `b[]` also appear in `a[]` at least as often.

### Example 2
- **Input:** `a[] = [1, 2, 3, 4, 4, 5, 6]`, `b[] = [1, 2, 4]`
- **Output:** `true`
- **Explanation:** `1`, `2`, and `4` each appear in `a[]` at least once.

### Example 3
- **Input:** `a[] = [10, 5, 2, 23, 19]`, `b[] = [19, 5, 3]`
- **Output:** `false`
- **Explanation:** `3` does not appear in `a[]` ($\text{freq}_a(3) = 0 < 1$).

---

## Constraints

- $1 \le \text{a.size()}, \text{b.size()} \le 10^5$
- $1 \le \text{a}[i], \text{b}[i] \le 10^6$

---
