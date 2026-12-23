# Bitwise Shift Operations

## Problem Description

Given two positive integers `a` and `b`, compute:
1. The right bitwise shift of `a` by `b` positions (`a >> b`), equivalent to $\lfloor a / 2^b \rfloor$.
2. The left bitwise shift of `a` by `b` positions (`a << b`), equivalent to $a \cdot 2^b$.

Print both results separated by a single space, followed by a newline.

---

## Examples

### Example 1
- **Input:** `a = 5`, `b = 2`
- **Output:** `1 20`
- **Explanation:** In binary, `5` is `101`. `5 >> 2` drops the last two bits to give `1`, and `5 << 2` shifts left by two bits to give `10100` (`20`).

### Example 2
- **Input:** `a = 4`, `b = 1`
- **Output:** `2 8`
- **Explanation:** In binary, `4` is `100`. `4 >> 1` gives `2`, and `4 << 1` gives `8`.

---

## Constraints

- $1 \le a \le 100$
- $1 \le b \le 10$

---
