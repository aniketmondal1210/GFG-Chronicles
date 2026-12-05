# Smallest Number After Rearranging Digits

## Problem Description

Given a numeric string `s`, rearrange its digits to form the smallest possible number. The resulting number must not contain leading zeros.

---

## Examples

### Example 1
- **Input:** `s = "846903"`
- **Output:** `"304689"`
- **Explanation:** Placing the smallest non-zero digit `'3'` first, followed by `'0'` and the remaining digits in non-decreasing order (`4, 6, 8, 9`), yields `"304689"`.

### Example 2
- **Input:** `s = "55010"`
- **Output:** `"10055"`
- **Explanation:** Placing `'1'` first, followed by both `'0'`s and then `'5', '5'`, yields `"10055"`.

---

## Constraints

- $1 \le \vert{}s\vert{} \le 10^5$
- `s` consists of decimal digits (`'0'`–`'9'`).

---
