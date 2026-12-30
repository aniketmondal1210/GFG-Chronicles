# Valid Password Check

## Problem Description

Given a string `s`, determine whether it is a **valid password**. A password is valid if it contains at least one of each of the following:

- Lowercase English letter (`'a'`–`'z'`)
- Uppercase English letter (`'A'`–`'Z'`)
- Digit (`'0'`–`'9'`)
- Special character from `'$'`, `'#'`, or `'@'`

Return `true` if all four conditions are met; otherwise, return `false`.

---

## Examples

### Example 1
- **Input:** `s = "XSeD2h@BC"`
- **Output:** `true`
- **Explanation:** Contains lowercase letters (`'h'`), uppercase letters (`'X'`, `'S'`, `'e'`/etc.), a digit (`'2'`), and a special character (`'@'`).

### Example 2
- **Input:** `s = "XSeD2hBC"`
- **Output:** `false`
- **Explanation:** Missing any special character from `'$'`, `'#'`, or `'@'`.

---

## Constraints

- $1 \le \vert{}s\vert{} \le 10^5$

---
