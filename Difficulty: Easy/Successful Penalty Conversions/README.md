# Successful Penalty Conversions

## Problem Description

Given a football match event log represented as a string `s` consisting of characters `'0'`, `'1'`, and `'2'`:
- `'2'` represents a penalty awarded.
- `'1'` represents a successful penalty conversion.
- `'0'` represents an unsuccessful penalty conversion.

A successful penalty conversion occurs when a penalty award (`'2'`) is immediately followed by a successful conversion (`'1'`), i.e., the contiguous substring `"21"` appears in `s`. Count the total number of occurrences of `"21"` in `s`.

---

## Examples

### Example 1
- **Input:** `s = "1012012112110"`
- **Output:** `2`
- **Explanation:** The substring `"21"` appears twice: `10120[21]12110` (indices `5..6`) and `10120121[21]10` (indices `9..10`).

### Example 2
- **Input:** `s = "111122"`
- **Output:** `0`
- **Explanation:** The substring `"21"` does not appear anywhere in `s`.

---

## Constraints

- $1 \le \vert{}s\vert{} \le 10^5$
- Each character in `s` is `'0'`, `'1'`, or `'2'`.

---
