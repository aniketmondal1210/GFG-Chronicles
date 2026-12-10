# Kaprekar Number

## Problem Description

Given an integer `n`, determine whether `n` is a **Kaprekar number** under the condition that when `n * n` is split into two non-empty decimal parts (`left` and `right`), the sum of the two parts equals `n` and **neither** part is `0` (`left > 0` and `right > 0`).

Return `true` if `n` is a Kaprekar number, and `false` otherwise.

---

## Examples

### Example 1
- **Input:** `n = 45`
- **Output:** `true`
- **Explanation:** $45 \times 45 = 2025$. Splitting `2025` into `20` and `25` gives $20 + 25 = 45$, with both parts positive.

### Example 2
- **Input:** `n = 20`
- **Output:** `false`
- **Explanation:** $20 \times 20 = 400$. Splits are `(4, 0)` and `(40, 0)`, neither of which sums to `20` (and `0` is not allowed).

### Example 3
- **Input:** `n = 10`
- **Output:** `false`
- **Explanation:** $10 \times 10 = 100$. Although `10 + 0 = 10`, `0` is not permitted in either part.

---

## Constraints

- $1 \le n \le 10^4$

---
